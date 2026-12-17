"""Run only the three carrier/reader diagnostics under one shared deadline."""

import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import math
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
SUITES = (
    ("carrier", "carrier/check.py", "carrier/results.json"),
    ("carrier-audit", "carrier/audit_check.py", "carrier/audit-results.json"),
    ("reader", "reader/check.py", "reader/results.json"),
)
REL_TOL, ABS_TOL = 1e-10, 1e-12


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare_records(actual, expected, path="result"):
    """Compare every field, preserving exact strings and tolerating roundoff."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"Record keys differ at {path}")
        for key, value in expected.items():
            compare_records(actual[key], value, f"{path}.{key}")
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"Record length differs at {path}")
        for index, (a, b) in enumerate(zip(actual, expected)):
            compare_records(a, b, f"{path}[{index}]")
    elif isinstance(expected, (int, float)) and not isinstance(expected, bool):
        if (not isinstance(actual, (int, float)) or isinstance(actual, bool)
                or not math.isfinite(actual) or not math.isfinite(expected)
                or not math.isclose(actual, expected, rel_tol=REL_TOL, abs_tol=ABS_TOL)):
            raise ValueError(f"Numerical record differs at {path}: {actual!r} != {expected!r}")
    elif type(actual) is not type(expected) or actual != expected:
        raise ValueError(f"Record differs at {path}: {actual!r} != {expected!r}")


def remaining_time(deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("Shared diagnostic deadline reached")
    return remaining


def run_process(command, *, cwd, env, deadline):
    remaining = remaining_time(deadline)
    process = subprocess.Popen(
        command, cwd=cwd, env=env, start_new_session=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    try:
        stdout, stderr = process.communicate(timeout=remaining)
    except BaseException:
        # No grace period after the common deadline: kill descendants as well.
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.communicate()
        raise
    return process.returncode, stdout, stderr


def record_destination(value, replace=False):
    path = Path(value)
    path = (path if path.is_absolute() else ROOT / path).resolve()
    canonical = path == ROOT / "release-check-record.json"
    owned = any(path.is_relative_to((ROOT / name).resolve()) for name in ("carrier", "reader"))
    if not (owned or canonical) or path.suffix != ".json":
        raise ValueError("--record must be release-check-record.json or a .json file inside carrier/ or reader/")
    if replace and not canonical:
        raise ValueError("--replace-record is allowed only for release-check-record.json")
    if (path.exists() and not replace) or not path.parent.is_dir():
        raise ValueError("--record requires a new file in an existing directory")
    return path


def input_paths():
    paths = [ROOT / "run_checks.py", ROOT / "README.md", ROOT / "source-provenance.json",
             REPO / "research/v030/reference/check.py", REPO / "research/v020/check.py"]
    for folder in ("carrier", "reader"):
        paths.extend(sorted((ROOT / folder).glob("*.py")))
        paths.extend(sorted((ROOT / folder).glob("*.md")))
        paths.extend(sorted((ROOT / folder / "source-snapshot").glob("*.json")))
    paths.extend(ROOT / baseline for _, _, baseline in SUITES)
    return sorted(set(paths))


def validate_provenance():
    manifest = json.loads((ROOT / "source-provenance.json").read_text())
    for entry in manifest["files"]:
        path = REPO / entry["destination"]
        if not path.resolve().is_relative_to(ROOT):
            raise ValueError("Manifest destination outside supplement")
        if sha256(path) != entry["destination_sha256"]:
            raise ValueError(f"Packaged source differs from provenance: {entry['destination']}")
    for entry in manifest["published_dependencies"]:
        path = REPO / entry["path"]
        if entry["path"] not in ("research/v030/reference/check.py", "research/v020/check.py"):
            raise ValueError("Unexpected published dependency")
        if sha256(path) != entry["sha256"]:
            raise ValueError(f"Published dependency changed: {entry['path']}")


def verify_result_hashes(result):
    for name, expected in result.get("hashes", {}).items():
        path = (REPO / name).resolve()
        allowed = {p.resolve() for p in input_paths()}
        if path not in allowed or sha256(path) != expected:
            raise ValueError(f"Result hash does not match packaged input: {name}")
    if "check_sha256" in result:
        if result["check_sha256"] != sha256(ROOT / "carrier/check.py"):
            raise ValueError("Carrier check hash mismatch")
        if result["reference_sha256"] != sha256(REPO / "research/v030/reference/check.py"):
            raise ValueError("Carrier reference hash mismatch")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=120)
    parser.add_argument("--record", help="release-check-record.json or a new JSON under carrier/ or reader/, relative to this supplement")
    parser.add_argument("--replace-record", action="store_true", help="Explicitly refresh the canonical release-check-record.json only")
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if not __debug__:
        parser.error("Run without -O/-OO or PYTHONOPTIMIZE so assertions remain enabled")
    if args.replace_record and not args.record:
        parser.error("--replace-record requires --record release-check-record.json")
    try:
        saved_record = record_destination(args.record, args.replace_record) if args.record else None
    except ValueError as error:
        parser.error(str(error))

    started = time.monotonic()
    deadline = started + args.timeout
    output_root = ROOT / "carrier/verification-output"
    output_root.mkdir(exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="run-", dir=output_root))
    report = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "timeout_seconds": args.timeout,
        "assertions_enabled": True,
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "output_directory": str(output.relative_to(ROOT)),
        "comparison": {"relative_tolerance": REL_TOL, "absolute_tolerance": ABS_TOL,
                       "ignored_fields": []},
        "lean_executed": False,
        "working_note_files_read": False,
        "scope": "Three diagnostics only: exact scalar inequalities conditional on analytic bounds, plus finite NumPy checks. Not an operator proof, archive, paper/PDF or release certification.",
        "suites": {},
    }
    env = dict(os.environ, PYTHONOPTIMIZE="0", PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
    report["numerical_thread_limit"] = 1
    try:
        remaining_time(deadline)
        report["numpy_version"] = version("numpy")
        paths = input_paths()
        report["source_sha256"] = {os.path.relpath(p, ROOT): sha256(p) for p in paths}
        validate_provenance()
        for suite, script, baseline in SUITES:
            remaining_time(deadline)
            suite_started = time.monotonic()
            command = [sys.executable, "-B", script]
            entry = {"status": "running", "command": command, "cwd": "research/v031"}
            report["suites"][suite] = entry
            code, stdout, stderr = run_process(command, cwd=ROOT, env=env, deadline=deadline)
            entry.update(exit_code=code, elapsed_seconds=round(time.monotonic() - suite_started, 6))
            (output / f"{suite}.stdout.log").write_text(stdout)
            (output / f"{suite}.stderr.log").write_text(stderr)
            if code or stderr:
                raise RuntimeError(f"{suite} exited {code} or emitted stderr; see output logs")
            result = json.loads(stdout)
            result_path = output / f"{suite}.json"
            result_path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
            entry.update(output=str(result_path.relative_to(ROOT)), output_sha256=sha256(result_path))
            verify_result_hashes(result)
            compare_records(result, json.loads((ROOT / baseline).read_text()))
            remaining_time(deadline)
            entry.update(status="passed", baseline_comparison="passed")
            print(f"{suite}: passed; all baseline fields compared", flush=True)
        after = {os.path.relpath(p, ROOT): sha256(p) for p in paths}
        if after != report["source_sha256"]:
            raise RuntimeError("Inputs changed during the diagnostic run")
        remaining_time(deadline)
        report["status"] = "passed"
    except (Exception, KeyboardInterrupt) as error:
        report["status"] = "failed"
        report["error"] = f"{type(error).__name__}: {error}"
        for entry in report["suites"].values():
            if entry["status"] == "running":
                entry["status"] = "failed"
        print(report["error"], file=sys.stderr)
    report["elapsed_seconds"] = round(time.monotonic() - started, 6)
    report["finished_utc"] = datetime.now(timezone.utc).isoformat()
    if saved_record:
        report["saved_record"] = str(saved_record.relative_to(ROOT))
    text = json.dumps(report, indent=2, allow_nan=False) + "\n"
    record = output / "checks-results.json"
    record.write_text(text)
    if saved_record:
        try:
            with saved_record.open("w" if args.replace_record else "x") as handle:
                handle.write(text)
        except OSError as error:
            report.update(status="failed", save_error=f"{type(error).__name__}: {error}")
            record.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            print(report["save_error"], file=sys.stderr)
    print(f"{report['status']}: {record.relative_to(ROOT)}", flush=True)
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

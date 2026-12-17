"""Run two packaged NumPy diagnostics under one shared deadline; no Lean."""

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
SUITES = ("semicausal", "event-ordered")
COPY_NAMES = ("README.md", "derivation.md", "mathematical-review.md",
              "physics-review.md", "check.py", "results.json")
REL_TOL, ABS_TOL = 1e-10, 1e-12


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def remaining_time(deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("Shared diagnostic deadline reached")
    return remaining


def compare_records(actual, expected, path="result", changes=None):
    """Compare all fields; count tolerated float changes without hiding hashes."""
    if changes is None:
        changes = {"float_fields_changed": 0, "max_absolute_difference": 0.0,
                   "example_paths": []}
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"Record keys differ at {path}")
        for key, value in expected.items():
            compare_records(actual[key], value, f"{path}.{key}", changes)
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) != len(expected):
            raise ValueError(f"Record length differs at {path}")
        for index, (left, right) in enumerate(zip(actual, expected)):
            compare_records(left, right, f"{path}[{index}]", changes)
    elif isinstance(expected, float):
        if (type(actual) is not float or not math.isfinite(actual)
                or not math.isfinite(expected)
                or not math.isclose(actual, expected, rel_tol=REL_TOL, abs_tol=ABS_TOL)):
            raise ValueError(f"Numerical record differs at {path}: {actual!r} != {expected!r}")
        if actual != expected:
            changes["float_fields_changed"] += 1
            changes["max_absolute_difference"] = max(
                changes["max_absolute_difference"], abs(actual - expected))
            if len(changes["example_paths"]) < 8:
                changes["example_paths"].append(path)
    elif type(actual) is not type(expected) or actual != expected:
        raise ValueError(f"Record differs at {path}: {actual!r} != {expected!r}")
    return changes


def run_process(command, *, cwd, env, deadline):
    remaining_time(deadline)
    process = subprocess.Popen(command, cwd=cwd, env=env, start_new_session=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        returncode_output = process.communicate(timeout=remaining_time(deadline))
    except BaseException as error:
        # Kill the whole group, then reap it before returning a failure record.
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.communicate()
        if isinstance(error, subprocess.TimeoutExpired):
            raise TimeoutError("Shared diagnostic deadline reached") from None
        raise
    return process.returncode, *returncode_output


def copied_paths():
    return {f"{suite}/{name}" for suite in SUITES for name in COPY_NAMES} | {
        "clock-tail/README.md"}


def input_hashes(deadline):
    names = copied_paths() | {"README.md", "run_checks.py", "test_run_checks.py",
                              "source-provenance.json"}
    hashes = {}
    for name in sorted(names):
        remaining_time(deadline)
        path = ROOT / name
        if not path.resolve().is_relative_to(ROOT):
            raise ValueError(f"Packaged input escapes supplement: {name}")
        hashes[name] = sha256(path)
    return hashes


def validate_provenance(hashes):
    manifest = json.loads((ROOT / "source-provenance.json").read_text())
    expected = {f"research/v032/{name}" for name in copied_paths()}
    entries = manifest["files"]
    if len(entries) != len(expected) or {e["destination"] for e in entries} != expected:
        raise ValueError("Provenance must inventory exactly the thirteen copied files")
    for entry in entries:
        name = entry["destination"].removeprefix("research/v032/")
        if hashes[name] != entry["destination_sha256"]:
            raise ValueError(f"Packaged file differs from provenance: {name}")
        if not name.endswith("/README.md") and name != "semicausal/derivation.md":
            if entry["source_sha256"] != entry["destination_sha256"]:
                raise ValueError(f"Historical code, result or review was changed: {name}")
    if manifest["published_dependencies"]:
        raise ValueError("These two diagnostics have no external source dependencies")


def record_destination(requested, replace=False):
    if replace and not requested:
        raise ValueError("--replace-record requires --record release-check-record.json")
    if requested is None:
        return None
    if requested != "release-check-record.json":
        raise ValueError("Only --record release-check-record.json is allowed")
    path = ROOT / requested
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError("Canonical record must be a regular file, not a symlink or directory")
    if path.exists() and not replace:
        raise ValueError("Canonical record exists; use --replace-record to refresh it explicitly")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=120)
    parser.add_argument("--record", choices=["release-check-record.json"])
    parser.add_argument("--replace-record", action="store_true")
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if not __debug__ or sys.flags.optimize:
        parser.error("Run without -O/-OO or PYTHONOPTIMIZE; assertions must be enabled")
    try:
        saved_record = record_destination(args.record, args.replace_record)
    except ValueError as error:
        parser.error(str(error))

    started = time.monotonic()
    deadline = started + args.timeout
    output_root = ROOT / "verification-output"
    if output_root.is_symlink():
        parser.error("verification-output must not be a symlink")
    output_root.mkdir(exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="run-", dir=output_root))
    report = {
        "schema_version": 1,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "timeout_seconds": args.timeout,
        "python_executable_name": Path(sys.executable).name,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "assertions_enabled": True,
        "numerical_thread_limit": 1,
        "output_directory": output.relative_to(ROOT).as_posix(),
        "comparison": {"relative_tolerance": REL_TOL, "absolute_tolerance": ABS_TOL,
                       "ignored_fields": []},
        "working_note_files_read": False,
        "lean_executed": False,
        "new_human_review": False,
        "clock_tail_diagnostic_executed": False,
        "scope": "Two packaged diagnostics only. Exact scalar arithmetic supports written "
                 "model arguments; NumPy checks are not an operator proof, microscopic "
                 "physics, a physical reader, or paper/PDF/release certification.",
        "suites": {},
    }
    env = dict(os.environ, PYTHONOPTIMIZE="0", PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
    try:
        remaining_time(deadline)
        report["numpy_version"] = version("numpy")
        hashes = input_hashes(deadline)
        report["source_sha256"] = hashes
        validate_provenance(hashes)
        for suite in SUITES:
            remaining_time(deadline)
            suite_started = time.monotonic()
            script, baseline = f"{suite}/check.py", f"{suite}/results.json"
            entry = {"status": "running", "command": ["python3", "-B", script],
                     "command_interpreter": "same interpreter as this runner",
                     "cwd": "research/v032", "script_sha256": hashes[script],
                     "baseline": baseline, "baseline_sha256": hashes[baseline]}
            report["suites"][suite] = entry
            code, stdout, stderr = run_process(
                [sys.executable, "-B", script], cwd=ROOT, env=env, deadline=deadline)
            entry["exit_code"] = code
            remaining_time(deadline)
            if code or stderr:
                (output / f"{suite}.stdout.log").write_text(stdout)
                (output / f"{suite}.stderr.log").write_text(stderr)
                raise RuntimeError(f"{suite} exited {code} or emitted stderr; see run logs")
            result = json.loads(stdout)
            result_path = output / f"{suite}.json"
            result_path.write_text(stdout)
            entry.update(output=result_path.relative_to(ROOT).as_posix(),
                         output_sha256=sha256(result_path))
            entry["result_bytes_changed"] = entry["output_sha256"] != entry["baseline_sha256"]
            if result["status"] != "passed" or result["source_sha256"] != hashes[script]:
                raise ValueError(f"{suite} result status or source hash does not match")
            entry["differences"] = compare_records(
                result, json.loads((ROOT / baseline).read_text()))
            remaining_time(deadline)
            entry.update(status="passed", baseline_comparison="passed",
                         elapsed_seconds=round(time.monotonic() - suite_started, 6))
            print(f"{suite}: passed; all baseline fields compared; "
                  f"result bytes changed={entry['result_bytes_changed']}", flush=True)
        if input_hashes(deadline) != hashes:
            raise RuntimeError("Packaged inputs changed during the diagnostic run")
        remaining_time(deadline)
        report["status"] = "passed"
    except (Exception, KeyboardInterrupt) as error:
        report["status"] = "failed"
        report["error"] = f"{type(error).__name__}: {error}".replace(str(ROOT), "research/v032")
        for entry in report["suites"].values():
            if entry["status"] == "running":
                entry["status"] = "failed"
        print(report["error"], file=sys.stderr)
    report["elapsed_seconds"] = round(time.monotonic() - started, 6)
    report["finished_utc"] = datetime.now(timezone.utc).isoformat()
    if saved_record:
        report["saved_record"] = saved_record.name
    serialized = json.dumps(report, indent=2, allow_nan=False) + "\n"
    record = output / "checks-results.json"
    record.write_text(serialized)
    if saved_record:
        try:
            with saved_record.open("w" if args.replace_record else "x") as handle:
                handle.write(serialized)
        except OSError as error:
            report.update(status="failed", save_error=type(error).__name__)
            record.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            print(f"Could not save canonical record: {type(error).__name__}", file=sys.stderr)
    print(f"{report['status']}: {record.relative_to(ROOT)}", flush=True)
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

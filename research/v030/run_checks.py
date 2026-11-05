"""Run four finite diagnostics with assertions and one shared deadline."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import time


SUITES = ("reference", "clock", "noisy", "bridge")
ROOT = Path(__file__).resolve().parent
REL_TOL, ABS_TOL = 1e-10, 1e-12


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare_records(actual, expected, path="result"):
    """Compare structure and finite values, excluding only top-level timing."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict) or actual.keys() != expected.keys():
            raise ValueError(f"Record keys differ at {path}")
        for key, value in expected.items():
            if path == "result" and key == "elapsed_seconds":
                continue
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
        raise ValueError(f"Record differs at {path}")


def run_process(command, *, cwd, env, deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("Shared diagnostic deadline reached")
    process = subprocess.Popen(
        command, cwd=cwd, env=env, start_new_session=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    try:
        stdout, stderr = process.communicate(timeout=remaining)
    except subprocess.TimeoutExpired:
        # Stop the whole diagnostic process group before reporting the deadline.
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        try:
            process.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.communicate()
        raise TimeoutError("Shared diagnostic deadline reached during child execution") from None
    return process.returncode, stdout, stderr


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=300)
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    if not __debug__:
        parser.error("Run without -O/-OO or PYTHONOPTIMIZE so assertions remain enabled")

    output = ROOT / "verification-output"
    output.mkdir(exist_ok=True)
    started = time.monotonic()
    deadline = started + args.timeout
    report = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "timeout_seconds": args.timeout,
        "assertions_enabled": True,
        "python_executable": sys.executable,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "suites": {},
        "comparison": {"relative_tolerance": REL_TOL, "absolute_tolerance": ABS_TOL,
                       "ignored_fields": ["elapsed_seconds"]},
        "lean_rerun": False,
        "scope": "Finite floating-point diagnostics; not interval, microscopic, continuum or ICC validation.",
    }
    env = dict(os.environ, PYTHONOPTIMIZE="0", PYTHONDONTWRITEBYTECODE="1")
    try:
        import numpy
        report["numpy_version"] = numpy.__version__
        sources = [ROOT / "run_checks.py", ROOT.parent / "v020/check.py"]
        sources += [ROOT / suite / "check.py" for suite in SUITES]
        report["source_sha256"] = {
            os.path.relpath(path, ROOT): sha256(path) for path in sources
        }
        report["original_result_sha256"] = {
            f"{suite}/results.json": sha256(ROOT / suite / "results.json") for suite in SUITES
        }
        for suite in SUITES:
            suite_started = time.monotonic()
            command = [sys.executable, "-B", str(ROOT / suite / "check.py")]
            entry = {"status": "running", "command": command}
            report["suites"][suite] = entry
            code, stdout, stderr = run_process(command, cwd=ROOT, env=env, deadline=deadline)
            entry.update(exit_code=code, elapsed_seconds=round(time.monotonic() - suite_started, 3))
            if code or stderr:
                (output / f"{suite}.log").write_text((stderr + stdout)[-16000:])
                raise RuntimeError(f"{suite} exited {code} or emitted diagnostics; see {suite}.log")
            result = json.loads(stdout)
            if result.get("status") != "passed":
                raise RuntimeError(f"{suite} did not report passed")
            compare_records(result, json.loads((ROOT / suite / "results.json").read_text()))
            result_path = output / f"{suite}.json"
            result_path.write_text(json.dumps(result, indent=2) + "\n")
            entry.update(status="passed", original_record_comparison="passed",
                         output=str(result_path.relative_to(ROOT)), output_sha256=sha256(result_path))
            print(f"{suite}: passed; original record comparison passed", flush=True)
        if time.monotonic() > deadline:
            raise TimeoutError("Shared diagnostic deadline reached during result validation")
        report["status"] = "passed"
    except Exception as error:
        report["status"] = "failed"
        report["error"] = f"{type(error).__name__}: {error}"
        for entry in report["suites"].values():
            if entry["status"] == "running":
                entry["status"] = "failed"
        print(report["error"], file=sys.stderr)
    finally:
        report["elapsed_seconds"] = round(time.monotonic() - started, 3)
        report["finished_utc"] = datetime.now(timezone.utc).isoformat()
        (output / "checks-results.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"{report['status']}: {report['elapsed_seconds']} seconds", flush=True)
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Validate packaging and run exactly two stdlib diagnostics within 30 seconds."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import signal
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
MAX_TIMEOUT = 30.0
SUITES = ("label-noise", "causal")
SOURCE_DIRS = {
    "label-noise": "working-notes/access-algebra-gate-2026-11-06",
    "causal": "working-notes/causal-access-gate-2026-11-06",
}
NOTE_FILES = ("README.md", "check.py", "results.json",
              "mathematical-review.md", "physics-review.md")
HISTORICAL_PATHS = (
    "working-notes/clock-detector-followup-2026-10-19/induced-algebra.md",
    "working-notes/clock-detector-followup-2026-10-19/composition-audit.md",
    "working-notes/autonomous-stop-clock-2026-11-03/README.md",
)
CLOCK_PATH = "research/v030/clock/README.md"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha256(path):
    return digest(path.read_bytes())


def reject_constant(value):
    raise ValueError(f"Nonfinite JSON constant: {value}")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(text):
    return json.loads(text, parse_constant=reject_constant, object_pairs_hook=unique_keys)


def load_json(path):
    return read_json(path.read_text())


def compare_records(actual, expected, path="result"):
    if type(actual) is not type(expected):
        raise ValueError(f"Type differs at {path}")
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise ValueError(f"Keys differ at {path}")
        for key in expected:
            compare_records(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise ValueError(f"Length differs at {path}")
        for index, (a, b) in enumerate(zip(actual, expected)):
            compare_records(a, b, f"{path}[{index}]")
    elif isinstance(actual, float) and not math.isfinite(actual):
        raise ValueError(f"Nonfinite number at {path}")
    elif actual != expected:
        raise ValueError(f"Value differs at {path}: {actual!r} != {expected!r}")


def compare_results(suite, actual, expected, actual_hashes, expected_hashes):
    if suite not in SUITES:
        raise ValueError("Unknown suite")
    compare_records(actual["source_sha256"], actual_hashes, "current source hashes")
    compare_records(expected["source_sha256"], expected_hashes, "baseline source hashes")
    a, b = dict(actual), dict(expected)
    # Hash refreshes are accounted for above; they are never unchecked exclusions.
    a["source_sha256"] = b["source_sha256"] = actual_hashes
    if suite == "label-noise":
        for result in (a, b):
            elapsed = result.pop("elapsed_seconds")
            if type(elapsed) not in (int, float) or not math.isfinite(elapsed) or elapsed < 0:
                raise ValueError("Invalid label-noise.elapsed_seconds")
    compare_records(a, b)
    if a["status"] != "passed":
        raise ValueError("Diagnostic did not pass")


def local_path(relative):
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT) or path == ROOT:
        raise ValueError(f"Path outside access supplement: {relative}")
    return path


def current_hashes(suite):
    return {name: sha256(ROOT / suite / name) for name in ("README.md", "check.py")}


def original_hashes(suite, manifest):
    return {name: manifest[f"{SOURCE_DIRS[suite]}/{name}"]
            for name in ("README.md", "check.py")}


def validate_provenance():
    provenance = load_json(ROOT / "provenance.json")
    manifest = load_json(ROOT / "source-sha256.json")["files"]
    expected_sources = {f"{folder}/{name}" for folder in SOURCE_DIRS.values()
                        for name in NOTE_FILES} | set(HISTORICAL_PATHS) | {CLOCK_PATH}
    if set(manifest) != expected_sources:
        raise ValueError("Independent source-manifest coverage differs")
    expected_destinations = {f"{suite}/{name}" for suite in SUITES
                             for name in (*NOTE_FILES, "source-snapshot/results.json")}
    entries = provenance["files"]
    if (len(entries) != len(expected_destinations)
            or {e["destination"] for e in entries} != expected_destinations):
        raise ValueError("Provenance destination coverage differs")
    for entry in entries:
        relative = entry["destination"]
        suite, name = relative.split("/", 1)
        original_name = "results.json" if name == "source-snapshot/results.json" else name
        source = f"{SOURCE_DIRS[suite]}/{original_name}"
        if entry["original_path"] != source or entry["original_sha256"] != manifest[source]:
            raise ValueError(f"Independent original hash differs: {relative}")
        data = local_path(relative).read_bytes()
        if digest(data) != entry["destination_sha256"]:
            raise ValueError(f"Packaged hash differs: {relative}")
        change = entry["transformation"]
        kind = change["kind"]
        required_kind = ("readme_context_and_links" if name == "README.md" else
                         "review_notice" if name.endswith("-review.md") else
                         "result_refresh" if name == "results.json" else "identity")
        if kind != required_kind:
            raise ValueError(f"Unexpected transformation: {relative}")
        if kind == "readme_context_and_links":
            for replacement in reversed(change["replacements"]):
                old, new = (replacement[k].encode() for k in ("old", "new"))
                if not new or data.count(new) != 1:
                    raise ValueError(f"Nonunique reverse edit: {relative}")
                data = data.replace(new, old, 1)
        elif kind == "review_notice":
            prefix = change["prefix"].encode()
            if not prefix or not data.startswith(prefix):
                raise ValueError(f"Review notice differs: {relative}")
            data = data[len(prefix):]
        elif kind == "result_refresh":
            data = (ROOT / suite / "source-snapshot/results.json").read_bytes()
            compare_results(suite, load_json(ROOT / relative), read_json(data),
                            current_hashes(suite), original_hashes(suite, manifest))
        if digest(data) != manifest[source]:
            raise ValueError(f"Original bytes not reproduced: {relative}")
    historical = provenance["historical_references"]
    if [e["original_path"] for e in historical] != list(HISTORICAL_PATHS):
        raise ValueError("Historical reference coverage differs")
    for entry in historical:
        if entry["original_sha256"] != manifest[entry["original_path"]]:
            raise ValueError("Historical source hash differs")
    dependency = provenance["published_dependencies"]
    if (len(dependency) != 1 or dependency[0]["path"] != CLOCK_PATH
            or dependency[0]["sha256"] != manifest[CLOCK_PATH]
            or sha256(REPO / CLOCK_PATH) != manifest[CLOCK_PATH]):
        raise ValueError("Released Erlang clock note differs")
    return manifest


def validate_links():
    # These packaged notes use inline Markdown links with plain, unspaced targets.
    documents = [ROOT / "README.md"] + [ROOT / suite / name for suite in SUITES
                                               for name in NOTE_FILES if name.endswith(".md")]
    checked = 0
    for document in documents:
        for target in re.findall(r"\]\(([^\s)]+)\)", document.read_text()):
            if target.startswith("https://"):
                continue
            relative, _, fragment = target.partition("#")
            path = (document.parent / relative).resolve() if relative else document
            if not path.is_relative_to(ROOT) and path != (REPO / CLOCK_PATH).resolve():
                raise ValueError(f"Unexpected local link: {document.name}: {target}")
            if not path.is_file():
                raise ValueError(f"Missing local link: {target}")
            if fragment and (fragment != "historical-context" or path != ROOT / "README.md"
                             or "## Historical Context\n" not in path.read_text()):
                raise ValueError(f"Unexpected local fragment: {target}")
            checked += 1
    return checked


def input_paths():
    paths = [ROOT / name for name in ("README.md", "run_checks.py", "test_run_checks.py",
                                    "provenance.json", "source-sha256.json")]
    paths += [ROOT / suite / name for suite in SUITES
              for name in (*NOTE_FILES, "source-snapshot/results.json")]
    return paths + [REPO / CLOCK_PATH]


def input_hashes():
    return {os.path.relpath(path, ROOT): sha256(path) for path in input_paths()}


def validate_record_hashes(record):
    """Reject stale saved-run inputs; this does not rerun the diagnostics."""
    compare_records(record["input_sha256"], input_hashes(), "saved run input hashes")
    if set(record["suites"]) != set(SUITES):
        raise ValueError("Saved run suite coverage differs")
    for suite in SUITES:
        compare_records(record["suites"][suite]["result"]["source_sha256"],
                        current_hashes(suite), f"{suite} saved result hashes")


def remaining_time(deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise TimeoutError("Shared access-diagnostic deadline reached")
    return remaining


def run_process(command, *, cwd, deadline):
    remaining = remaining_time(deadline)
    process = subprocess.Popen(command, cwd=cwd, start_new_session=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        stdout, stderr = process.communicate(timeout=remaining)
    except BaseException:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.communicate()
        raise
    return process.returncode, stdout, stderr


def record_destination(value):
    path = Path(value)
    path = (path if path.is_absolute() else ROOT / path).resolve()
    directory = ROOT / "verification-output"
    if (directory.resolve() != directory or path.parent != directory
            or path.suffix != ".json" or path.exists()
            or (directory.exists() and not directory.is_dir())):
        raise ValueError("--record must be a new .json directly under access/verification-output/")
    directory.mkdir(exist_ok=True)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=MAX_TIMEOUT)
    parser.add_argument("--record", help="New verification-output/NAME.json; never overwrites")
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or not 0 < args.timeout <= MAX_TIMEOUT:
        parser.error("--timeout must be finite, positive and at most 30 seconds")
    if not __debug__:
        parser.error("Run without -O/-OO or PYTHONOPTIMIZE so assertions remain enabled")
    try:
        destination = record_destination(args.record) if args.record else None
    except ValueError as error:
        parser.error(str(error))
    started = time.monotonic()
    deadline = started + args.timeout
    report = {
        "schema_version": 1,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "timeout_seconds": args.timeout,
        "python_version": platform.python_version(),
        "assertions_enabled": True,
        "stdlib_only": True,
        "working_note_files_read": False,
        "lean_executed": False,
        "pdf_or_archive_built": False,
        "scope": "Two exact finite diagnostics and packaging integrity only; no continuum, physical or release certification.",
        "comparison": {"exact_types_and_values": True, "numerical_tolerance": None,
                       "ignored_fields": ["label-noise.elapsed_seconds"],
                       "source_sha256": "Validated separately against original and packaged bytes"},
        "suites": {},
    }
    try:
        remaining_time(deadline)
        before = input_hashes()
        report["input_sha256"] = before
        manifest = validate_provenance()
        report["provenance"] = "passed"
        report["local_links_checked"] = validate_links()
        for suite in SUITES:
            command = [sys.executable, "-I", "-S", "-B", f"{suite}/check.py"]
            entry = {"command": command, "cwd": "research/v031/access", "status": "running"}
            report["suites"][suite] = entry
            code, stdout, stderr = run_process(command, cwd=ROOT, deadline=deadline)
            entry.update(exit_code=code, stdout_sha256=digest(stdout.encode()), stderr=stderr)
            if code or stderr:
                raise RuntimeError(f"{suite} exited {code} or emitted stderr")
            result = read_json(stdout)
            hashes = current_hashes(suite)
            compare_results(suite, result, load_json(ROOT / suite / "results.json"), hashes, hashes)
            compare_results(suite, result, load_json(ROOT / suite / "source-snapshot/results.json"),
                            hashes, original_hashes(suite, manifest))
            entry.update(status="passed", packaged_comparison="passed",
                         original_comparison="passed", result=result)
            remaining_time(deadline)
        if input_hashes() != before:
            raise RuntimeError("Inputs changed during the run")
        remaining_time(deadline)
        report["status"] = "passed"
    except (Exception, KeyboardInterrupt) as error:
        report.update(status="failed", error=f"{type(error).__name__}: {error}")
        for entry in report["suites"].values():
            if entry["status"] == "running":
                entry["status"] = "failed"
    report["elapsed_seconds"] = round(time.monotonic() - started, 6)
    report["finished_utc"] = datetime.now(timezone.utc).isoformat()
    if destination:
        try:
            with destination.open("x") as handle:
                handle.write(json.dumps(report, indent=2, allow_nan=False) + "\n")
        except OSError as error:
            report.update(status="failed", save_error=str(error))
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())

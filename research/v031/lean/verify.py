"""Offline, bounded Lean source recheck, axiom audit, and false controls.

Requires the existing pinned cache and toolchain. Never installs or updates.
Only a successful run can publish verification-record.json via --record.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import time


ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
MATHLIB_REV = "f897ebcf72cd16f89ab4577d0c826cd14afaafc7"
MODULES = ("IccReaderNorm", "IccReaderMatrix", "IccReaderScalar", "IccReaderControls")
NEGATIVES = ("NegativeConditional", "NegativeZeroIdeal", "NegativePinching",
             "NegativeResidual", "NegativeScalar", "NegativePhase")
ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_axioms(output, expected):
    matches = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", output)
    matches += [(name, "") for name in re.findall(r"'([^']+)' does not depend on any axioms", output)]
    inventory = {name: [a.strip() for a in deps.split(",") if a.strip()] for name, deps in matches}
    if set(inventory) != expected or len(matches) != len(expected):
        raise RuntimeError("Audit must cover every theorem exactly once")
    for name, dependencies in inventory.items():
        if not set(dependencies) <= ALLOWED_AXIOMS:
            raise RuntimeError(f"Unexpected logical dependencies: {name}: {dependencies}")
    return inventory


def check_false_control(output):
    # A syntax/import/type error is not evidence of rejection of the false mathematics.
    errors = re.findall(r"error: ([^\n]+)", output)
    if errors != ["unsolved goals"] or "⊢ False" not in output:
        raise RuntimeError(f"False control failed for the wrong reason:\n{output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lake", type=Path, default=REPO / "tmp/lean-feasibility-v017/elan/bin/lake")
    parser.add_argument("--timeout", type=float, default=300)
    parser.add_argument("--record", action="store_true", help="publish a successful retained record")
    parser.add_argument("--development-start", help="ISO UTC start of this development session")
    parser.add_argument("--deadline", help="optional absolute ISO UTC deadline")
    args = parser.parse_args()
    if args.timeout <= 0 or args.timeout > 7200:
        parser.error("--timeout must be in (0, 7200]")
    start = time.monotonic()
    started_utc = datetime.now(timezone.utc)
    timeout = args.timeout
    if args.deadline:
        timeout = min(timeout, (datetime.fromisoformat(args.deadline) - started_utc).total_seconds())
    deadline = start + timeout
    output_dir = ROOT / "verification-output"
    output_dir.mkdir(exist_ok=True)
    report = {"started_utc": started_utc.isoformat(), "timeout_seconds": timeout,
              "steps": [], "scope": "Scoped conditional finite/norm/scalar proofs; no propagation proof"}
    env = os.environ.copy()
    env.setdefault("ELAN_HOME", str(REPO / "tmp/lean-feasibility-v017/elan"))
    env["GIT_TERMINAL_PROMPT"] = "0"
    lake = str(args.lake.resolve())

    def run(name, command, expected_failure=False):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Overall verification deadline reached")
        step_started = time.monotonic()
        process = subprocess.Popen(command, cwd=ROOT, env=env, start_new_session=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            result, _ = process.communicate(timeout=remaining)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.communicate(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.communicate()
            raise TimeoutError(f"Deadline reached during {name}") from None
        log = output_dir / f"{name}.log"
        log.write_text(result)
        report["steps"].append({"name": name, "command": command,
            "exit_code": process.returncode, "expected_failure": expected_failure,
            "elapsed_seconds": round(time.monotonic() - step_started, 3), "log_sha256": sha256(log)})
        if expected_failure == (process.returncode == 0):
            raise RuntimeError(f"Unexpected exit status in {name}:\n{result}")
        if re.search(r"\bwarning:", result):
            raise RuntimeError(f"Warnings in {name}:\n{result}")
        print(f"{name}: expected exit status ({process.returncode})", flush=True)
        return result

    try:
        sources = sorted(ROOT.glob("*.lean"))
        forbidden = re.compile(r"\b(sorry|admit|axiom|extraaxiom|unsafe|native_decide|implemented_by)\b")
        for path in sources:
            if forbidden.search(path.read_text()):
                raise RuntimeError(f"Forbidden proof escape in {path.name}")
        expected_files = {f"{m}.lean" for m in MODULES + NEGATIVES} | {"Audit.lean"}
        if {p.name for p in sources} != expected_files:
            raise RuntimeError("Unclassified Lean source: update the audit inventory")
        expected = {f"{m}.{n}" for m in MODULES for n in
                    re.findall(r"^theorem\s+(\w+)", (ROOT / f"{m}.lean").read_text(), re.M)}
        for m in MODULES:
            source = (ROOT / f"{m}.lean").read_text()
            declarations = re.findall(r"\b(?:theorem|lemma)\s+(\w+)", source)
            if len(declarations) != len(re.findall(r"^theorem\s+(\w+)", source, re.M)):
                raise RuntimeError("Unexpected theorem formatting: extend inventory parser")
        if not expected:
            raise RuntimeError("Empty theorem inventory")
        hashed = sources + [ROOT / p for p in ("lakefile.toml", "lake-manifest.json", "lean-toolchain",
                                              "verify.py", "test_verify.py", "README.md", ".gitignore")]
        report["source_sha256"] = {p.name: sha256(p) for p in hashed}
        reader = ROOT.parent / "reader"
        report["analytic_reference_sha256"] = {str(p.relative_to(REPO)): sha256(p) for p in
                                               (reader / "README.md", reader / "mathematical-review.md",
                                                reader / "check.py")}
        manifest = json.loads((ROOT / "lake-manifest.json").read_text())
        mathlib = next(p for p in manifest["packages"] if p["name"] == "mathlib")
        if mathlib["rev"] != MATHLIB_REV:
            raise RuntimeError("Unexpected mathlib pin")
        if (ROOT / "lean-toolchain").read_text().strip() != "leanprover/lean4:v4.24.0":
            raise RuntimeError("Unexpected toolchain pin")
        report["dependencies"] = {}
        for package in manifest["packages"]:
            name = package["name"]
            checkout = ROOT / ".lake/packages" / name
            if not checkout.is_dir():
                raise RuntimeError(f"Offline dependency missing: {name}")
            actual = run(f"revision-{name}", ["git", "-C", str(checkout), "rev-parse", "HEAD"]).strip()
            if actual != package["rev"]:
                raise RuntimeError(f"Cache revision mismatch: {name}")
            run(f"clean-{name}", ["git", "-C", str(checkout), "diff", "--exit-code", "HEAD"])
            report["dependencies"][name] = actual
        report["lean_version"] = run("version", [lake, "env", "lean", "--version"]).strip()
        if not re.search(r"Lean \(version 4\.24\.0[,)]", report["lean_version"]):
            raise RuntimeError("Unexpected executing Lean version")
        run("build", [lake, "build"])
        for module in MODULES:
            run(f"source-{module}", [lake, "env", "lean", "-DwarningAsError=true", f"{module}.lean"])
        audit = run("audit", [lake, "env", "lean", "-DwarningAsError=true", "Audit.lean"])
        report["axioms"] = parse_axioms(audit, expected)
        report["theorem_count"] = len(expected)
        report["theorems_by_module"] = {m: sorted(n for n in expected if n.startswith(m + ".")) for m in MODULES}
        for negative in NEGATIVES:
            result = run(negative, [lake, "env", "lean", "-DwarningAsError=true", f"{negative}.lean"], True)
            check_false_control(result)
        report["false_controls_rejected"] = len(NEGATIVES)
        if any(sha256(p) != report["source_sha256"][p.name] for p in hashed):
            raise RuntimeError("Supplement sources changed during verification")
        report["status"] = "passed"
    except Exception as error:
        report["status"] = "failed"
        report["error"] = str(error)
        raise
    finally:
        finished = datetime.now(timezone.utc)
        report["elapsed_seconds"] = round(time.monotonic() - start, 3)
        report["finished_utc"] = finished.isoformat()
        if args.development_start:
            development_start = datetime.fromisoformat(args.development_start)
            report["development_started_utc"] = development_start.isoformat()
            report["development_through_recheck_seconds"] = round((finished - development_start).total_seconds(), 3)
        serialized = json.dumps(report, indent=2, sort_keys=True) + "\n"
        (output_dir / "verification.json").write_text(serialized)
        if args.record and report["status"] == "passed":
            (ROOT / "verification-record.json").write_text(serialized)
    print(f"Verified {report['theorem_count']} declarations and {len(NEGATIVES)} false controls "
          f"in {report['elapsed_seconds']} seconds")


if __name__ == "__main__":
    main()

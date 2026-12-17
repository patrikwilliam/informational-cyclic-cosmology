"""Offline, bounded source recheck, exhaustive theorem audit, and false controls.

Uses only an already-installed Lean 4.24.0 and pinned dependency caches. It
never invokes Lake, elan, an installer, or a network/update command. Dependency
libraries are trusted cached artifacts, not rebuilt or independently certified.
Only a successful run may publish verification-record.json with --record.
"""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import tempfile
import time


ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[2]
MAX_SECONDS = 7200
TOOLCHAIN = "leanprover/lean4:v4.24.0"
DEFAULT_LEAN = (REPO / "tmp/lean-feasibility-v017/elan/toolchains" /
                "leanprover--lean4---v4.24.0/bin/lean")
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
MODULES = ("IccStatistical", "IccCascadeMatrix", "IccCaptureBounds")
NEGATIVES = ("NegativeCascade", "NegativeMargin")
COPIED_MODULES = {"IccStatistical": "research/v030/lean/IccStatistical.lean"}
PINNED_REVISIONS = {
    "mathlib": "f897ebcf72cd16f89ab4577d0c826cd14afaafc7",
    "plausible": "dfd06ebfe8d0e8fa7faba9cb5e5a2e74e7bd2805",
    "LeanSearchClient": "99657ad92e23804e279f77ea6dbdeebaa1317b98",
    "importGraph": "d768126816be17600904726ca7976b185786e6b9",
    "proofwidgets": "556caed0eadb7901e068131d1be208dd907d07a2",
    "aesop": "725ac8cd67acd70a7beaf47c3725e23484c1ef50",
    "Qq": "dea6a3361fa36d5a13f87333dc506ada582e025c",
    "batteries": "8da40b72fece29b7d3fe3d768bac4c8910ce9bee",
    "Cli": "91c18fa62838ad0ab7384c03c9684d99d306e1da",
}
ANALYTIC_REFERENCES = (
    "research/v032/semicausal/derivation.md",
    "research/v032/semicausal/README.md",
    "research/v032/semicausal/mathematical-review.md",
    "research/v032/semicausal/check.py",
    "research/v032/event-ordered/derivation.md",
    "research/v032/event-ordered/README.md",
    "research/v032/event-ordered/mathematical-review.md",
    "research/v032/event-ordered/check.py",
)
IDENTIFIER = r"[A-Za-z_][A-Za-z0-9_']*"
QUALIFIED = rf"{IDENTIFIER}(?:\.{IDENTIFIER})*"
FORBIDDEN = re.compile(
    r"\b(sorry|admit|axiom|axioms|extraaxiom|constant|unsafe|native_decide|"
    r"implemented_by|extern|opaque|partial|elab|elab_rules|macro|macro_rules|"
    r"syntax|initialize|builtin_initialize|run_tac|run_elab|set_option)\b"
)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def finite_timeout(value):
    try:
        seconds = float(value)
    except (TypeError, ValueError):
        raise argparse.ArgumentTypeError("timeout must be a finite number") from None
    if not math.isfinite(seconds) or not 0 < seconds <= MAX_SECONDS:
        raise argparse.ArgumentTypeError("timeout must be finite and in (0, 7200]")
    return seconds


def utc_timestamp(value):
    try:
        timestamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        raise argparse.ArgumentTypeError("expected an ISO UTC timestamp") from None
    if timestamp.tzinfo is None or timestamp.utcoffset() != timedelta(0):
        raise argparse.ArgumentTypeError("timestamp must have an explicit UTC timezone")
    return timestamp.astimezone(timezone.utc)


def time_budget(timeout, now, development_start=None, absolute_deadline=None):
    timeout = finite_timeout(timeout)
    end = now + timedelta(seconds=timeout)
    if development_start is not None:
        if development_start > now:
            raise ValueError("Development start cannot be in the future")
        end = min(end, development_start + timedelta(seconds=MAX_SECONDS))
    if absolute_deadline is not None:
        end = min(end, absolute_deadline)
    remaining = (end - now).total_seconds()
    if remaining <= 0:
        raise ValueError("Overall verification deadline has already passed")
    return remaining, end


def parse_axioms(output, expected):
    """Consume the whole output; extra diagnostics or forged partial lines fail."""
    pattern = re.compile(
        rf"'({QUALIFIED})' (?:depends on axioms: \[([^\]]*)\]|"
        r"does not depend on any axioms)(?=\s|$)"
    )
    inventory = {}
    position = 0
    for match in pattern.finditer(output):
        if output[position:match.start()].strip():
            raise RuntimeError("Unexpected audit output")
        name, raw = match.groups()
        dependencies = [] if raw is None or not raw.strip() else [a.strip() for a in raw.split(",")]
        if (name in inventory or len(dependencies) != len(set(dependencies)) or
                not set(dependencies) <= ALLOWED_AXIOMS):
            raise RuntimeError(f"Duplicate audit or unexpected logical dependencies: {name}: {dependencies}")
        inventory[name] = dependencies
        position = match.end()
    if output[position:].strip() or not expected or set(inventory) != set(expected):
        raise RuntimeError("Audit must cover every theorem exactly once without other output")
    return inventory


def check_false_control(output, filename=None):
    # A missing import, warning, crash, or a larger goal mentioning False is not evidence.
    location = re.escape(filename) if filename else r"[^\n:]+\.lean"
    header = rf"(?:{location}:\d+:\d+: )?error: unsolved goals\n"
    errors = re.findall(r"\berror:\s*([^\n]+)", output)
    goals = re.findall(r"^\s*\u22a2\s*(.*?)\s*$", output, re.M)
    if (not re.match(header, output) or errors != ["unsolved goals"] or
            goals != ["False"] or not output.rstrip().endswith("\u22a2 False") or
            re.search(r"\b(?:warning|info):", output)):
        raise RuntimeError(f"False control failed for the wrong reason:\n{output}")


def strip_comments(source):
    """Preserve columns/newlines and handle Lean's nested block comments."""
    result = list(source)
    index, depth = 0, 0
    while index < len(source):
        pair = source[index:index + 2]
        if pair == "/-":
            depth += 1
            result[index:index + 2] = "  "
            index += 2
        elif depth and pair == "-/":
            depth -= 1
            result[index:index + 2] = "  "
            index += 2
        elif not depth and pair == "--":
            end = source.find("\n", index)
            end = len(source) if end < 0 else end
            result[index:end] = " " * (end - index)
            index = end
        elif not depth and source[index] in ('"', '`', '\u00ab', '\u00bb'):
            raise RuntimeError("Strings, quotations, and escaped identifiers are outside the audited subset")
        else:
            if depth and source[index] != "\n":
                result[index] = " "
            index += 1
    if depth:
        raise RuntimeError("Unterminated block comment")
    return "".join(result)


def source_inventory(source, module, earlier_modules=(), negative=False):
    """Fail closed on declaration/namespace syntax outside this supplement's subset."""
    clean = strip_comments(source)
    forbidden = FORBIDDEN.search(clean)
    if forbidden or "#" in clean:
        raise RuntimeError(f"Forbidden proof escape or command in {module}")
    imports = re.findall(rf"^import ({QUALIFIED})\s*$", clean, re.M)
    if len(imports) != len(re.findall(r"\bimport\b", clean)) or not imports:
        raise RuntimeError(f"Unexpected import formatting in {module}")
    if any(not name.startswith("Mathlib.") and name not in earlier_modules for name in imports):
        raise RuntimeError(f"Unclassified or out-of-order import in {module}")
    names = re.findall(rf"^theorem ({IDENTIFIER})(?=\s|:|\()", clean, re.M)
    declarations = re.findall(r"\b(?:theorem|lemma)\b", clean)
    if len(names) != len(declarations) or len(names) != len(set(names)):
        raise RuntimeError(f"Unexpected or duplicate theorem formatting in {module}")
    if negative and len(names) + len(re.findall(r"\bexample\b", clean)) != 1:
        raise RuntimeError("Each negative control must contain exactly one attempted declaration")
    if not negative and (not names or re.search(r"\bexample\b", clean)):
        raise RuntimeError(f"Missing named theorems or unaudited examples in {module}")

    stack, namespace_seen = [], False
    for line in clean.splitlines():
        command = re.match(r"^\s*(namespace|section|end)\b(.*)$", line)
        if command:
            kind, label = command.group(1), command.group(2).strip()
            if line != line.lstrip() or (label and not re.fullmatch(IDENTIFIER, label)):
                raise RuntimeError(f"Unexpected scope formatting in {module}")
            if kind == "namespace":
                allowed_namespace = label in earlier_modules if negative else label == module
                if namespace_seen or not allowed_namespace or stack:
                    raise RuntimeError(f"Unexpected namespace in {module}")
                namespace_seen = True
                stack.append((kind, label))
            elif kind == "section":
                stack.append((kind, label))
            elif not stack or (label and label != stack[-1][1]):
                raise RuntimeError(f"Unbalanced scope in {module}")
            else:
                stack.pop()
        elif not negative and line.startswith("theorem ") and ("namespace", module) not in stack:
            raise RuntimeError(f"Theorem outside module namespace in {module}")
    if stack or (not negative and not namespace_seen):
        raise RuntimeError(f"Missing or unclosed module namespace in {module}")
    # `noncomputable section` is a global modifier in these modules, not a named scope.
    for match in re.finditer(r"\bnamespace\b", clean):
        if clean[clean.rfind("\n", 0, match.start()) + 1:match.start()]:
            raise RuntimeError(f"Unexpected namespace formatting in {module}")
    return [f"{module}.{name}" for name in names]


def render_audit(inventory):
    return ("".join(f"import {module}\n" for module in MODULES) + "\n" +
            "".join(f"#print axioms {name}\n" for module in MODULES for name in inventory[module]))


def validate_manifest(manifest):
    if not isinstance(manifest, dict) or manifest.get("packagesDir") != ".lake/packages":
        raise RuntimeError("Unexpected manifest package directory")
    packages = manifest.get("packages")
    if not isinstance(packages, list) or len(packages) != len(PINNED_REVISIONS):
        raise RuntimeError("Manifest must contain exactly the nine pinned dependencies")
    found = {}
    for package in packages:
        if not isinstance(package, dict):
            raise RuntimeError("Invalid manifest dependency")
        name = package.get("name")
        if (not isinstance(name, str) or name in found or name not in PINNED_REVISIONS or
                package.get("type") != "git" or package.get("subDir") is not None or
                package.get("rev") != PINNED_REVISIONS[name]):
            raise RuntimeError(f"Unexpected or duplicate dependency pin: {name}")
        found[name] = package["rev"]
    if found != PINNED_REVISIONS:
        raise RuntimeError("Incomplete pinned dependency inventory")
    return found


def copied_module_inventory(root=ROOT, repo=REPO):
    result = {}
    for module, original in COPIED_MODULES.items():
        source, copied = repo / original, root / f"{module}.lean"
        if source.read_bytes() != copied.read_bytes():
            raise RuntimeError(f"Copied module differs byte-for-byte from {original}")
        result[module] = {"copied_from": original, "original_sha256": sha256(source),
                          "copy_sha256": sha256(copied), "byte_identical": True}
    return result


def check_unchanged(hashes):
    for path, digest in hashes.items():
        if sha256(path) != digest:
            raise RuntimeError(f"Input changed during verification: {path}")


def resolve_lean(lean=None, lake=None):
    if lean is not None and lake is not None:
        raise ValueError("Specify --lean or --lake, not both")
    if lake is not None:
        # Compatibility with v0.3.1 callers; never execute the elan/Lake launcher.
        installed = lake.parent.parent / "toolchains/leanprover--lean4---v4.24.0/bin/lean"
        lean = installed if installed.is_file() else lake.parent / "lean"
        if lean.is_file() and lake.is_file() and os.path.samefile(lean, lake):
            raise ValueError("Elan launcher has no installed pinned Lean; installation is prohibited")
    lean = (lean or DEFAULT_LEAN).resolve()
    if not lean.is_file() or not os.access(lean, os.X_OK):
        raise ValueError(f"Already-installed executable Lean required: {lean}")
    # An explicit --lean must not resolve to an elan shim either.
    elan = lean.with_name("elan")
    if elan.is_file() and os.path.samefile(lean, elan):
        raise ValueError("Use the installed toolchain binary, not an elan launcher")
    return lean


class Runner:
    def __init__(self, deadline, output_dir, report, env, cwd):
        self.deadline = deadline
        self.output_dir = output_dir
        self.report = report
        self.env = env
        self.cwd = cwd

    def remaining(self):
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Overall verification deadline reached")
        return remaining

    def run(self, name, command, expected_failure=False):
        remaining = self.remaining()
        started = time.monotonic()
        timed_out = False
        process = subprocess.Popen(command, cwd=self.cwd, env=self.env, start_new_session=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            output, _ = process.communicate(timeout=remaining)
        except subprocess.TimeoutExpired:
            timed_out = True
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            output, _ = process.communicate()
        log = self.output_dir / f"{name}.log"
        log.write_text(output, encoding="utf-8")
        self.report["steps"].append({"name": name, "command": command,
            "exit_code": process.returncode, "expected_failure": expected_failure,
            "timed_out": timed_out, "elapsed_seconds": round(time.monotonic() - started, 3),
            "log_sha256": sha256(log)})
        if timed_out:
            raise TimeoutError(f"Deadline reached during {name}")
        if process.returncode < 0 or expected_failure == (process.returncode == 0):
            raise RuntimeError(f"Unexpected exit status in {name}: {process.returncode}\n{output}")
        if re.search(r"\bwarning:", output):
            raise RuntimeError(f"Warnings in {name}:\n{output}")
        self.remaining()
        print(f"{name}: expected exit status ({process.returncode})", flush=True)
        return output


def dependency_snapshot(runner, root, suffix):
    inventory, libraries = {}, []
    for name, revision in PINNED_REVISIONS.items():
        runner.remaining()
        checkout = root / ".lake/packages" / name
        library = checkout / ".lake/build/lib/lean"
        if not checkout.is_dir():
            raise RuntimeError(f"Offline dependency missing: {name}")
        prefix = ["git", "-c", "core.fsmonitor=false", "-C", str(checkout)]
        actual = runner.run(f"revision-{name}-{suffix}", prefix + ["rev-parse", "HEAD"]).strip()
        if actual != revision:
            raise RuntimeError(f"Cache revision mismatch: {name}")
        runner.run(f"clean-{name}-{suffix}", prefix +
                   ["diff", "--no-ext-diff", "--no-textconv", "--exit-code", "HEAD"])
        untracked = runner.run(f"untracked-{name}-{suffix}", prefix +
                               ["ls-files", "--others", "--exclude-standard", "-z"])
        if untracked:
            raise RuntimeError(f"Untracked dependency files: {name}")
        filenames = runner.run(f"files-{name}-{suffix}", prefix + ["ls-files", "-z"])
        if not filenames or not filenames.endswith("\0"):
            raise RuntimeError(f"Empty or malformed tracked dependency file inventory: {name}")
        digest = hashlib.sha256()
        paths = sorted(filenames[:-1].split("\0"))
        for filename in paths:
            runner.remaining()
            path = Path(filename)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError("Dependency path escapes checkout")
            digest.update(filename.encode("utf-8") + b"\0")
            digest.update(sha256(checkout / path).encode("ascii") + b"\n")
        inventory[name] = {"revision": actual, "tracked_file_count": len(paths),
                           "tracked_source_sha256": digest.hexdigest(),
                           "cached_library_present": library.is_dir()}
        if library.is_dir():
            libraries.append(library.resolve())
    return inventory, libraries


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", type=Path, help="installed Lean binary, not an elan shim")
    parser.add_argument("--lake", type=Path, help="legacy locator only; Lake is never executed")
    parser.add_argument("--timeout", type=finite_timeout, default=300.0)
    parser.add_argument("--record", action="store_true", help="publish a successful retained record")
    parser.add_argument("--development-start", type=utc_timestamp, help="UTC session start; enforces its 2h cap")
    parser.add_argument("--deadline", type=utc_timestamp, help="earlier absolute UTC deadline")
    args = parser.parse_args(argv)
    started, now = time.monotonic(), datetime.now(timezone.utc)
    try:
        timeout, absolute_deadline = time_budget(args.timeout, now, args.development_start, args.deadline)
        lean = resolve_lean(args.lean, args.lake)
    except ValueError as error:
        parser.error(str(error))
    output_dir = ROOT / "verification-output"
    output_dir.mkdir(exist_ok=True)
    report = {"started_utc": now.isoformat(), "timeout_seconds": timeout,
              "deadline_utc": absolute_deadline.isoformat(), "global_cap_seconds": MAX_SECONDS,
              "steps": [], "status": "failed",
              "scope": "Source recheck and axiom audit of the enumerated finite conditional theorems only",
              "dependency_trust": "Pinned clean source checkouts and pre-existing compiled libraries; dependencies not rebuilt"}
    if args.development_start:
        report["development_started_utc"] = args.development_start.isoformat()
    env = {key: os.environ[key] for key in ("PATH", "HOME", "TMPDIR", "LANG", "LC_ALL") if key in os.environ}
    env.update({"GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull})
    runner = Runner(started + timeout, output_dir, report, env, ROOT)
    try:
        sources = sorted(ROOT.glob("*.lean"))
        expected_files = {f"{m}.lean" for m in MODULES + NEGATIVES} | {"Audit.lean"}
        if {p.name for p in sources} != expected_files:
            raise RuntimeError("Missing or unclassified Lean source: update the explicit audit inventory")
        inventory = {}
        for index, module in enumerate(MODULES):
            inventory[module] = source_inventory((ROOT / f"{module}.lean").read_text(encoding="utf-8"),
                                                  module, MODULES[:index])
        for negative in NEGATIVES:
            source_inventory((ROOT / f"{negative}.lean").read_text(encoding="utf-8"), negative, MODULES, True)
        if (ROOT / "Audit.lean").read_bytes() != render_audit(inventory).encode("utf-8"):
            raise RuntimeError("Audit.lean must be the exact generated audit of all current theorems")
        report["copied_modules"] = copied_module_inventory()
        report["module_inventory"] = {
            module: {"origin": "byte-identical copy" if module in COPIED_MODULES else "v0.3.2 source",
                     "theorems": inventory[module]} for module in MODULES}
        hashed = sources + [ROOT / p for p in ("lakefile.toml", "lake-manifest.json", "lean-toolchain",
                                              "verify.py", "test_verify.py", "README.md", ".gitignore")]
        references = [REPO / p for p in ANALYTIC_REFERENCES]
        originals = [REPO / p for p in COPIED_MODULES.values()]
        hashes = {p: sha256(p) for p in hashed + references + originals + [lean]}
        report["source_sha256"] = {p.name: hashes[p] for p in hashed}
        report["analytic_reference_sha256"] = {str(p.relative_to(REPO)): hashes[p] for p in references}
        report["lean_executable_sha256"] = hashes[lean]
        validate_manifest(json.loads((ROOT / "lake-manifest.json").read_text(encoding="utf-8")))
        if (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip() != TOOLCHAIN:
            raise RuntimeError("Unexpected toolchain pin")
        dependencies, libraries = dependency_snapshot(runner, ROOT, "before")
        report["dependencies"] = dependencies
        report["lean_version"] = runner.run("version", [str(lean), "--version"]).strip()
        if not re.match(r"Lean \(version 4\.24\.0[,)]", report["lean_version"]):
            raise RuntimeError("Unexpected executing Lean version")
        # Fresh project artifacts exclude stale .lake/build modules from import resolution.
        with tempfile.TemporaryDirectory(prefix="source-recheck-", dir=output_dir) as directory:
            stage = Path(directory)
            for path in sources:
                (stage / path.name).write_bytes(path.read_bytes())
            runner.cwd = stage
            runner.env["LEAN_PATH"] = os.pathsep.join(str(p) for p in [stage, *libraries])
            for module in MODULES:
                runner.run(f"source-{module}", [str(lean), "-DwarningAsError=true",
                           "-o", str(stage / f"{module}.olean"), f"{module}.lean"])
            audit = runner.run("audit", [str(lean), "-DwarningAsError=true", "Audit.lean"])
            expected = {name for names in inventory.values() for name in names}
            report["axioms"] = parse_axioms(audit, expected)
            report["theorem_count"] = len(expected)
            report["theorems_by_module"] = inventory
            for negative in NEGATIVES:
                result = runner.run(negative, [str(lean), "-DwarningAsError=true", f"{negative}.lean"], True)
                check_false_control(result, f"{negative}.lean")
            report["false_controls_rejected"] = len(NEGATIVES)
            runner.cwd = ROOT
        after, _ = dependency_snapshot(runner, ROOT, "after")
        if dependencies != after:
            raise RuntimeError("Dependencies changed during verification")
        check_unchanged(hashes)
        if {p.name for p in ROOT.glob("*.lean")} != expected_files:
            raise RuntimeError("Lean source inventory changed during verification")
        runner.remaining()
        report["status"] = "passed"
    except BaseException as error:
        report["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        finished = datetime.now(timezone.utc)
        report["elapsed_seconds"] = round(time.monotonic() - started, 3)
        report["finished_utc"] = finished.isoformat()
        if args.development_start:
            report["development_through_recheck_seconds"] = round((finished - args.development_start).total_seconds(), 3)
        serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n"
        (output_dir / "verification.json").write_text(serialized, encoding="utf-8")
        if args.record and report["status"] == "passed":
            temporary = output_dir / "verification-record.pending.json"
            temporary.write_text(serialized, encoding="utf-8")
            temporary.replace(ROOT / "verification-record.json")
    print(f"Verified {report['theorem_count']} declarations and {len(NEGATIVES)} false controls "
          f"in {report['elapsed_seconds']} seconds")


if __name__ == "__main__":
    main()

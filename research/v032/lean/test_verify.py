"""Fail-closed parser, provenance, deadline, and offline runner regression tests.

These tests use fixtures/mocks, not the full Lean verification workflow.
"""

import argparse
import contextlib
from datetime import datetime, timedelta, timezone
import io
import json
from pathlib import Path
import signal
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import verify


class AuditTests(unittest.TestCase):
    def test_allowed_empty_and_wrapped_axioms(self):
        result = verify.parse_axioms(
            "'M.a' depends on axioms: [propext,\n Classical.choice, Quot.sound]\n"
            "'M.b' does not depend on any axioms\n", {"M.a", "M.b"})
        self.assertEqual(result["M.b"], [])
        self.assertEqual(set(result["M.a"]), verify.ALLOWED_AXIOMS)

    def test_empty_brackets(self):
        self.assertEqual(verify.parse_axioms("'M.a' depends on axioms: []", {"M.a"}), {"M.a": []})

    def test_extra_duplicate_or_malformed_axioms_rejected(self):
        for raw in ("sorryAx", "Lean.ofReduceBool", "propext, propext", "propext,",
                    ",propext", "propext Classical.choice", "propext, Unknown.axiom"):
            with self.subTest(raw=raw), self.assertRaises(RuntimeError):
                verify.parse_axioms(f"'M.a' depends on axioms: [{raw}]", {"M.a"})

    def test_missing_duplicate_extra_and_empty_inventory_rejected(self):
        line = "'M.a' depends on axioms: [propext]\n"
        for output, expected in ((line, {"M.a", "M.b"}), (line + line, {"M.a"}),
                                 (line, {"M.b"}), ("", set()), ("", {"M.a"})):
            with self.subTest(output=output, expected=expected), self.assertRaises(RuntimeError):
                verify.parse_axioms(output, expected)

    def test_unparsed_audit_output_rejected(self):
        line = "'M.a' depends on axioms: [propext]"
        for output in ("warning: " + line, "info: " + line, line + " extra",
                       line + "\nerror: broken", '"' + line + '"', line + "garbage"):
            with self.subTest(output=output), self.assertRaises(RuntimeError):
                verify.parse_axioms(output, {"M.a"})

    def test_rendered_audit_has_exact_inventory(self):
        inventory = {module: [f"{module}.a", f"{module}.b"] for module in verify.MODULES}
        audit = verify.render_audit(inventory)
        self.assertEqual(audit.count("#print axioms "), 6)
        self.assertEqual(audit.count("import "), 3)
        self.assertTrue(audit.endswith("#print axioms IccCaptureBounds.b\n"))


class NegativeTests(unittest.TestCase):
    def test_arithmetic_rejection(self):
        verify.check_false_control("Negative.lean:4:2: error: unsolved goals\n\u22a2 False\n", "Negative.lean")

    def test_rejection_with_context(self):
        verify.check_false_control("Negative.lean:4:2: error: unsolved goals\nx : Nat\n\u22a2 False\n")

    def test_other_failure_rejected(self):
        for output in ("error: unknown identifier\n\u22a2 False", "error: unsolved goals\n\u22a2 x = y",
                       "error: unsolved goals\n\u22a2 False\nerror: unknown module", "",
                       "error: unsolved goals\n\u22a2 Falsehood", "error: unsolved goals\n\u22a2 False ∧ False",
                       "error: unsolved goals\n\u22a2 False\n\u22a2 True",
                       "error: unsolved goals\n\u22a2 False\nwarning: bad",
                       "error: unsolved goals\n\u22a2 False\ntrailing output"):
            with self.subTest(output=output), self.assertRaises(RuntimeError):
                verify.check_false_control(output)

    def test_wrong_file_rejected(self):
        with self.assertRaises(RuntimeError):
            verify.check_false_control("Other.lean:4:2: error: unsolved goals\n\u22a2 False\n", "Negative.lean")


class SourceTests(unittest.TestCase):
    SOURCE = "import Mathlib.Tactic\nnoncomputable section\nnamespace M\ntheorem a : True := by trivial\nend M\n"

    def test_simple_source(self):
        self.assertEqual(verify.source_inventory(self.SOURCE, "M"), ["M.a"])

    def test_comments_do_not_create_declarations(self):
        source = self.SOURCE.replace("namespace M", "/- theorem hidden /- sorry -/ end -/\nnamespace M")
        self.assertEqual(verify.source_inventory(source + "-- axiom fake\n", "M"), ["M.a"])

    def test_named_sections_and_omit(self):
        source = self.SOURCE.replace("theorem a", "section S\nomit [Nonempty X] in\ntheorem a")
        source = source.replace("end M", "end S\nend M")
        self.assertEqual(verify.source_inventory(source, "M"), ["M.a"])

    def test_earlier_module_import(self):
        source = self.SOURCE.replace("Mathlib.Tactic", "Earlier")
        self.assertEqual(verify.source_inventory(source, "M", ("Earlier",)), ["M.a"])
        with self.assertRaises(RuntimeError):
            verify.source_inventory(source, "M")

    def test_unsupported_declaration_formatting(self):
        for replacement in ("lemma a", "private theorem a", "protected theorem a", " theorem a",
                            "theorem\na", "theorem M.a", "theorem «name»", "theorem α"):
            with self.subTest(replacement=replacement), self.assertRaises(RuntimeError):
                verify.source_inventory(self.SOURCE.replace("theorem a", replacement), "M")

    def test_duplicate_and_anonymous_positive_declarations_rejected(self):
        for inserted in ("theorem a : True := by trivial\n", "example : True := by trivial\n"):
            with self.subTest(inserted=inserted), self.assertRaises(RuntimeError):
                verify.source_inventory(self.SOURCE.replace("end M", inserted + "end M"), "M")

    def test_wrong_nested_unbalanced_and_absent_namespace_rejected(self):
        for source in (self.SOURCE.replace("namespace M", "namespace Other"),
                       self.SOURCE.replace("theorem a", "namespace Inner\ntheorem a"),
                       self.SOURCE.replace("end M", ""),
                       self.SOURCE.replace("namespace M", ""),
                       self.SOURCE.replace("namespace M", "namespace\nM"),
                       self.SOURCE.replace("namespace M", "noncomputable namespace M")):
            with self.subTest(source=source), self.assertRaises(RuntimeError):
                verify.source_inventory(source, "M")

    def test_proof_escapes_and_commands_rejected(self):
        for token in ("sorry", "admit", "axiom", "extraaxiom", "unsafe", "native_decide", "implemented_by",
                      "elab", "macro", "syntax", "initialize", "run_tac", "set_option", "#eval",
                      "opaque", "partial", '"quoted"', "`quotation"):
            with self.subTest(token=token), self.assertRaises(RuntimeError):
                verify.source_inventory(self.SOURCE.replace("by trivial", "by " + token), "M")

    def test_unterminated_nested_comment_rejected(self):
        with self.assertRaises(RuntimeError):
            verify.source_inventory(self.SOURCE + "/- /- nested -/", "M")

    def test_named_and_anonymous_negative_controls(self):
        global_source = "import M\ntheorem rejected : False := by norm_num\n"
        scoped_source = "import M\nnamespace M\ntheorem rejected : False := by norm_num\nend M\n"
        for source in (global_source, scoped_source, global_source.replace("theorem rejected", "example")):
            verify.source_inventory(source, "Negative", ("M",), negative=True)

    def test_multiple_negative_attempts_rejected(self):
        source = "import M\nexample : False := by norm_num\nexample : False := by norm_num\n"
        with self.assertRaises(RuntimeError):
            verify.source_inventory(source, "Negative", ("M",), negative=True)

    def test_real_module_inventory_and_copy_identity(self):
        # Source inventory only: this does not compile modules or certify their proofs.
        counts = {}
        for index, module in enumerate(verify.MODULES):
            source = (verify.ROOT / f"{module}.lean").read_text(encoding="utf-8")
            counts[module] = len(verify.source_inventory(source, module, verify.MODULES[:index]))
        self.assertEqual(counts, {"IccStatistical": 24, "IccCascadeMatrix": 22, "IccCaptureBounds": 19})
        for module in verify.NEGATIVES:
            source = (verify.ROOT / f"{module}.lean").read_text(encoding="utf-8")
            verify.source_inventory(source, module, verify.MODULES, negative=True)
        copied = verify.copied_module_inventory()
        self.assertTrue(copied["IccStatistical"]["byte_identical"])


class ManifestTests(unittest.TestCase):
    def manifest(self):
        return {"packagesDir": ".lake/packages", "packages": [
            {"name": name, "rev": revision, "type": "git", "subDir": None}
            for name, revision in verify.PINNED_REVISIONS.items()]}

    def test_all_nine_fixed_pins(self):
        self.assertEqual(len(verify.PINNED_REVISIONS), 9)
        self.assertEqual(verify.validate_manifest(self.manifest()), verify.PINNED_REVISIONS)

    def test_every_pin_is_checked(self):
        for index in range(9):
            manifest = self.manifest()
            manifest["packages"][index]["rev"] = "0" * 40
            with self.subTest(index=index), self.assertRaises(RuntimeError):
                verify.validate_manifest(manifest)

    def test_duplicate_missing_extra_and_path_override(self):
        for mutation in (lambda m: m["packages"].pop(),
                         lambda m: m["packages"].append(m["packages"][0].copy()),
                         lambda m: m["packages"].__setitem__(1, m["packages"][0].copy()),
                         lambda m: m.__setitem__("packagesDir", "../elsewhere"),
                         lambda m: m["packages"][0].__setitem__("name", "../../escape"),
                         lambda m: m["packages"][0].__setitem__("type", "path"),
                         lambda m: m["packages"][0].__setitem__("subDir", "other")):
            manifest = self.manifest()
            mutation(manifest)
            with self.subTest(manifest=manifest), self.assertRaises(RuntimeError):
                verify.validate_manifest(manifest)

    def test_malformed_manifest_rejected(self):
        for manifest in ([], {}, {"packagesDir": ".lake/packages", "packages": "invalid"}):
            with self.subTest(manifest=manifest), self.assertRaises(RuntimeError):
                verify.validate_manifest(manifest)

    def test_real_manifest(self):
        manifest = json.loads((verify.ROOT / "lake-manifest.json").read_text(encoding="utf-8"))
        verify.validate_manifest(manifest)


class DeadlineTests(unittest.TestCase):
    NOW = datetime(2026, 11, 11, 14, 0, tzinfo=timezone.utc)

    def test_timeout_boundary(self):
        self.assertEqual(verify.finite_timeout("7200"), 7200)
        self.assertEqual(verify.finite_timeout("0.01"), 0.01)

    def test_nan_infinities_and_invalid_timeouts(self):
        for value in ("nan", "NaN", "inf", "+Infinity", "-inf", "1e999", "0", "-1", "7201", "bad", None):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                verify.finite_timeout(value)

    def test_utc_validation(self):
        self.assertEqual(verify.utc_timestamp("2026-11-11T14:00:00Z"), self.NOW)
        self.assertEqual(verify.utc_timestamp("2026-11-11T14:00:00+00:00"), self.NOW)
        for value in ("2026-11-11", "2026-11-11T14:00:00", "2026-11-11T15:00:00+01:00", "bad"):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                verify.utc_timestamp(value)

    def test_development_session_cap(self):
        start = verify.utc_timestamp("2026-11-11T13:41:32Z")
        seconds, deadline = verify.time_budget(7200, self.NOW, start)
        self.assertEqual(deadline, verify.utc_timestamp("2026-11-11T15:41:32Z"))
        self.assertEqual(seconds, 6092)

    def test_earliest_deadline_wins(self):
        for seconds, development, absolute in ((20, None, self.NOW + timedelta(seconds=20)),
                                               (10, self.NOW - timedelta(seconds=7190), None),
                                               (300, self.NOW, self.NOW + timedelta(hours=5))):
            with self.subTest(seconds=seconds):
                actual, _ = verify.time_budget(300, self.NOW, development, absolute)
                self.assertEqual(actual, seconds)

    def test_expired_or_future_session_rejected(self):
        for development, absolute in ((self.NOW + timedelta(seconds=1), None),
                                      (self.NOW - timedelta(hours=2), None),
                                      (None, self.NOW), (None, self.NOW - timedelta(seconds=1))):
            with self.subTest(development=development, absolute=absolute), self.assertRaises(ValueError):
                verify.time_budget(300, self.NOW, development, absolute)

    def test_invalid_cli_does_not_launch(self):
        for arguments in (("--timeout", "nan"), ("--timeout", "inf"), ("--deadline", "bad"),
                          ("--development-start", "2026-11-11T13:41:32")):
            with self.subTest(arguments=arguments), patch.object(verify.subprocess, "Popen") as popen:
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                    verify.main(arguments)
                self.assertEqual(error.exception.code, 2)
                popen.assert_not_called()


class ProvenanceTests(unittest.TestCase):
    def test_copy_mismatch_missing_and_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            root = repo / "new"
            root.mkdir()
            source = repo / verify.COPIED_MODULES["IccStatistical"]
            source.parent.mkdir(parents=True)
            source.write_bytes(b"original\n")
            copied = root / "IccStatistical.lean"
            with self.assertRaises(FileNotFoundError):
                verify.copied_module_inventory(root, repo)
            copied.write_bytes(b"changed\n")
            with self.assertRaises(RuntimeError):
                verify.copied_module_inventory(root, repo)
            copied.write_bytes(source.read_bytes())
            record = verify.copied_module_inventory(root, repo)["IccStatistical"]
            self.assertEqual(record["copy_sha256"], record["original_sha256"])

    def test_changed_and_missing_inputs_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "source"
            path.write_bytes(b"original")
            hashes = {path: verify.sha256(path)}
            verify.check_unchanged(hashes)
            path.write_bytes(b"changed")
            with self.assertRaises(RuntimeError):
                verify.check_unchanged(hashes)
            path.unlink()
            with self.assertRaises(FileNotFoundError):
                verify.check_unchanged(hashes)


class RunnerTests(unittest.TestCase):
    def run_mock(self, output="", code=0, expected_failure=False, timed_out=False):
        with tempfile.TemporaryDirectory() as directory:
            report = {"steps": []}
            root = Path(directory)
            process = Mock(pid=1234, returncode=code)
            process.communicate.side_effect = ([subprocess.TimeoutExpired(["lean"], 1), (output, None)]
                                               if timed_out else [(output, None)])
            runner = verify.Runner(20, root, report, {}, root)
            with patch.object(verify.time, "monotonic", return_value=10), \
                    patch.object(verify.subprocess, "Popen", return_value=process) as popen, \
                    patch.object(verify.os, "killpg") as killpg, contextlib.redirect_stdout(io.StringIO()):
                result = runner.run("test", ["lean"], expected_failure)
                self.assertTrue(popen.call_args.kwargs["start_new_session"])
                self.assertFalse(popen.call_args.kwargs.get("shell", False))
                if timed_out:
                    killpg.assert_called_once_with(1234, signal.SIGKILL)
            self.assertEqual(report["steps"][0]["log_sha256"], verify.sha256(root / "test.log"))
            return result

    def test_success(self):
        self.assertEqual(self.run_mock("result"), "result")

    def test_expected_nonzero(self):
        self.assertEqual(self.run_mock("failure", 1, True), "failure")

    def test_unexpected_success_failure_signal_and_warnings(self):
        for output, code, negative in (("", 0, True), ("", 1, False), ("", -9, True),
                                       ("warning: bypass", 0, False), ("warning: bypass", 1, True)):
            with self.subTest(code=code, output=output), self.assertRaises(RuntimeError):
                self.run_mock(output, code, negative)

    def test_timeout_kills_group_and_is_not_negative_success(self):
        with self.assertRaises(TimeoutError):
            self.run_mock("partial", -9, True, timed_out=True)

    def test_expired_budget_does_not_launch(self):
        runner = verify.Runner(9, Path("unused"), {"steps": []}, {}, Path("."))
        with patch.object(verify.time, "monotonic", return_value=10), \
                patch.object(verify.subprocess, "Popen") as popen, self.assertRaises(TimeoutError):
            runner.run("expired", ["lean"])
        popen.assert_not_called()

    def test_missing_lean_never_installs(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(verify.subprocess, "Popen") as popen:
            with self.assertRaisesRegex(ValueError, "Already-installed executable Lean required"):
                verify.resolve_lean(Path(directory) / "missing/lean")
            popen.assert_not_called()

    def test_installed_default_and_legacy_locator(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(verify.subprocess, "Popen") as popen:
            elan_home = Path(directory) / "elan"
            installed = elan_home / "toolchains/leanprover--lean4---v4.24.0/bin/lean"
            installed.parent.mkdir(parents=True)
            installed.write_bytes(b"#!/bin/sh\nexit 99\n")
            installed.chmod(0o700)
            launcher = elan_home / "bin/lake"
            launcher.parent.mkdir()
            launcher.write_bytes(b"#!/bin/sh\nexit 99\n")
            launcher.chmod(0o700)
            with patch.object(verify, "DEFAULT_LEAN", installed):
                direct = verify.resolve_lean()
                legacy = verify.resolve_lean(lake=launcher)
            self.assertEqual(direct, installed.resolve())
            self.assertEqual(direct, legacy)
            self.assertNotIn("/elan/bin/", str(direct))
            popen.assert_not_called()

    def test_elan_shim_and_conflicting_paths_rejected(self):
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(verify.subprocess, "Popen") as popen:
            elan = Path(directory) / "bin/elan"
            elan.parent.mkdir()
            elan.write_bytes(b"#!/bin/sh\nexit 99\n")
            elan.chmod(0o700)
            lean, lake = elan.with_name("lean"), elan.with_name("lake")
            lean.hardlink_to(elan)
            lake.hardlink_to(elan)
            with self.assertRaisesRegex(ValueError, "not an elan launcher"):
                verify.resolve_lean(lean)
            with self.assertRaisesRegex(ValueError, "installation is prohibited"):
                verify.resolve_lean(lake=lake)
            with self.assertRaisesRegex(ValueError, "Specify --lean or --lake, not both"):
                verify.resolve_lean(lean, lake)
            popen.assert_not_called()


if __name__ == "__main__":
    unittest.main()

"""Focused stdlib packaging tests; no new science or release/build execution."""

from contextlib import redirect_stderr
import copy
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch


SPEC = importlib.util.spec_from_file_location("access_runner", Path(__file__).with_name("run_checks.py"))
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class RunnerTests(unittest.TestCase):
    def temporary_directory(self):
        return tempfile.TemporaryDirectory()

    def test_exact_comparison_rejects_changed_fields_and_types(self):
        cases = (({"a": 1}, {"b": 1}), ([1], [1, 2]), (1.0, 1), (True, 1),
                 (1.0 + 1e-13, 1.0), ("2/6", "1/3"), (False, True),
                 (float("nan"), float("nan")), (float("inf"), float("inf")))
        for actual, expected in cases:
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                runner.compare_records(actual, expected)

    def test_json_rejects_duplicates_and_nonfinite_constants(self):
        for text in ('{"a": 1, "a": 2}', '{"x": NaN}', '{"x": Infinity}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                runner.read_json(text)

    def test_only_named_label_noise_elapsed_is_excluded(self):
        hashes = {"README.md": "r", "check.py": "c"}
        expected = {"status": "passed", "source_sha256": hashes, "elapsed_seconds": 1.0}
        actual = dict(expected, elapsed_seconds=2.0)
        runner.compare_results("label-noise", actual, expected, hashes, hashes)
        with self.assertRaises(ValueError):
            runner.compare_results("causal", actual, expected, hashes, hashes)
        for value in (True, -1, float("nan"), "1"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                runner.compare_results("label-noise", dict(actual, elapsed_seconds=value),
                                       expected, hashes, hashes)
        for change in ({"extra": 1}, {"elapsed": 1}, {"status": "failed"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                runner.compare_results("label-noise", dict(actual, **change),
                                       expected, hashes, hashes)
        with self.assertRaises(KeyError):
            runner.compare_results("label-noise", {"status": "passed", "source_sha256": hashes},
                                   expected, hashes, hashes)

    def test_source_hash_refresh_must_be_accounted_for(self):
        original = {"README.md": "old", "check.py": "c"}
        current = {"README.md": "new", "check.py": "c"}
        expected = {"status": "passed", "source_sha256": original}
        actual = {"status": "passed", "source_sha256": current}
        runner.compare_results("causal", actual, expected, current, original)
        for a, e in ((dict(actual, source_sha256=original), expected),
                     (actual, dict(expected, source_sha256=current))):
            with self.subTest(a=a), self.assertRaises(ValueError):
                runner.compare_results("causal", a, e, current, original)

    def test_original_and_packaged_results_match(self):
        manifest = runner.validate_provenance()
        for suite in runner.SUITES:
            runner.compare_results(suite, runner.load_json(runner.ROOT / suite / "results.json"),
                                   runner.load_json(runner.ROOT / suite / "source-snapshot/results.json"),
                                   runner.current_hashes(suite), runner.original_hashes(suite, manifest))

    def test_historical_review_bodies_are_exact(self):
        provenance = runner.load_json(runner.ROOT / "provenance.json")
        count = 0
        for entry in provenance["files"]:
            if entry["transformation"]["kind"] != "review_notice":
                continue
            prefix = entry["transformation"]["prefix"].encode()
            data = (runner.ROOT / entry["destination"]).read_bytes()
            self.assertTrue(data.startswith(prefix))
            self.assertEqual(runner.digest(data[len(prefix):]), entry["original_sha256"])
            count += 1
        self.assertEqual(count, 4)

    def test_provenance_rejects_missing_entry_and_changed_hash(self):
        original = runner.load_json(runner.ROOT / "provenance.json")
        load = runner.load_json
        cases = [copy.deepcopy(original), copy.deepcopy(original)]
        cases[0]["files"].pop()
        cases[1]["files"][0]["destination_sha256"] = "0" * 64
        for bad in cases:
            def replacement(path):
                return bad if path.name == "provenance.json" else load(path)
            with self.subTest(bad=bad["files"][0]["destination"]), \
                    patch.object(runner, "load_json", side_effect=replacement), \
                    self.assertRaises(ValueError):
                runner.validate_provenance()

    def test_invalid_deadlines(self):
        for value in ("0", "-1", "nan", "inf", "30.001", "120"):
            with self.subTest(value=value), redirect_stderr(io.StringIO()), \
                    self.assertRaises(SystemExit) as error:
                runner.main(["--timeout", value])
            self.assertEqual(error.exception.code, 2)

    def test_expired_deadline_never_starts_child(self):
        with patch.object(runner.subprocess, "Popen") as popen:
            with self.assertRaises(TimeoutError):
                runner.run_process([], cwd=runner.ROOT, deadline=time.monotonic() - 1)
            popen.assert_not_called()

    def test_shared_deadline(self):
        process = Mock(returncode=0)
        process.communicate.return_value = ("{}", "")
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.time, "monotonic", side_effect=[10, 12]):
            for _ in range(2):
                runner.run_process([], cwd=runner.ROOT, deadline=15)
        self.assertEqual([c.kwargs["timeout"] for c in process.communicate.call_args_list], [5, 3])

    def test_timeout_kills_and_reaps_process_group(self):
        process = Mock(pid=123)
        process.communicate.side_effect = [subprocess.TimeoutExpired("check", 1), ("", "")]
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.os, "killpg") as killpg:
            with self.assertRaises(subprocess.TimeoutExpired):
                runner.run_process([], cwd=runner.ROOT, deadline=time.monotonic() + 1)
        killpg.assert_called_once_with(123, runner.signal.SIGKILL)
        self.assertEqual(process.communicate.call_count, 2)

    def test_real_timeout_reaps_child(self):
        start = time.monotonic()
        with self.assertRaises(subprocess.TimeoutExpired):
            runner.run_process([sys.executable, "-I", "-S", "-B", "-c",
                                "import time; time.sleep(10)"],
                               cwd=runner.ROOT, deadline=start + 0.1)
        self.assertLess(time.monotonic() - start, 3)

    def test_record_path_is_confined_and_nonoverwriting(self):
        for name in ("../record.json", "provenance.json", "label-noise/results.json",
                     "verification-output/../record.json", "verification-output/test.md"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                runner.record_destination(name)
        with self.temporary_directory() as folder:
            with patch.object(runner, "ROOT", Path(folder).resolve()):
                output = Path(folder) / "verification-output"
                self.assertFalse(output.exists())
                path = output / "new.json"
                self.assertEqual(runner.record_destination(str(path)), path.resolve())
                self.assertTrue(output.is_dir())
                path.touch()
                with self.assertRaises(ValueError):
                    runner.record_destination(str(path))
                (output / "escape.json").symlink_to(runner.ROOT.parent / "outside.json")
                with self.assertRaises(ValueError):
                    runner.record_destination("verification-output/escape.json")

    def test_optimized_runner_rejected(self):
        result = subprocess.run([sys.executable, "-I", "-S", "-B", "-O",
                                 str(runner.ROOT / "run_checks.py")],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn("assertions remain enabled", result.stderr)

    def test_local_links(self):
        self.assertGreater(runner.validate_links(), 10)

    def test_saved_record_hash_helper_rejects_staleness(self):
        report = {"input_sha256": runner.input_hashes(), "suites": {
            suite: {"result": {"source_sha256": runner.current_hashes(suite)}}
            for suite in runner.SUITES}}
        runner.validate_record_hashes(report)
        stale = copy.deepcopy(report)
        stale["input_sha256"]["README.md"] = "0" * 64
        with self.assertRaises(ValueError):
            runner.validate_record_hashes(stale)
        stale = copy.deepcopy(report)
        stale["suites"]["causal"]["result"]["source_sha256"]["check.py"] = "0" * 64
        with self.assertRaises(ValueError):
            runner.validate_record_hashes(stale)
        stale = copy.deepcopy(report)
        stale["suites"].pop("causal")
        with self.assertRaises(ValueError):
            runner.validate_record_hashes(stale)

    def test_no_lean_or_working_note_inputs(self):
        self.assertEqual(runner.SUITES, ("label-noise", "causal"))
        self.assertTrue(all("working-notes" not in path.parts and "lean" not in path.parts
                            for path in runner.input_paths()))

    def test_detached_package_runs_without_working_tree(self):
        with self.temporary_directory() as folder:
            repo = Path(folder)
            root = repo / "research/v031/access"
            for path in runner.input_paths():
                target = root / path.relative_to(runner.ROOT) if path.is_relative_to(runner.ROOT) \
                    else repo / runner.CLOCK_PATH
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
            self.assertFalse((root / "verification-output").exists())
            result = subprocess.run([sys.executable, "-I", "-S", "-B", str(root / "run_checks.py"),
                                     "--timeout", "5", "--record", "verification-output/test.json"],
                                    cwd=repo, capture_output=True, text=True, timeout=7)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["status"], "passed")
            self.assertEqual(set(report["suites"]), set(runner.SUITES))
            self.assertFalse(report["working_note_files_read"])
            self.assertFalse(report["lean_executed"])
            self.assertEqual(json.loads((root / "verification-output/test.json").read_text()), report)


if __name__ == "__main__":
    unittest.main()

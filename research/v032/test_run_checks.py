"""Focused standard-library tests for packaging, comparison and deadline safety."""

import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

import run_checks as runner


class ComparisonTests(unittest.TestCase):
    def test_roundoff_is_reported(self):
        difference = runner.compare_records({"x": 0.1 + 1e-14}, {"x": 0.1})
        self.assertEqual(difference["float_fields_changed"], 1)
        self.assertEqual(difference["example_paths"], ["result.x"])

    def test_structural_and_exact_fields_are_not_tolerated(self):
        for actual, expected in [({"x": 1}, {}), ([1], [1, 2]), (True, 1),
                                 (1.0, 1), ("7/126", "7/125"),
                                 ({"numpy_version": "other"}, {"numpy_version": "2.3.5"})]:
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                runner.compare_records(actual, expected)

    def test_bad_floats_fail(self):
        for actual, expected in [(0.2, 0.1), (float("nan"), 0.0),
                                 (float("inf"), float("inf"))]:
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                runner.compare_records(actual, expected)


class DeadlineTests(unittest.TestCase):
    def test_remaining_budget_is_shared(self):
        with patch.object(runner.time, "monotonic", side_effect=[10.0, 11.5, 13.0]):
            self.assertEqual(runner.remaining_time(13.0), 3.0)
            self.assertEqual(runner.remaining_time(13.0), 1.5)
            with self.assertRaises(TimeoutError):
                runner.remaining_time(13.0)

    def test_expired_deadline_starts_no_child(self):
        with patch.object(runner.subprocess, "Popen") as spawn:
            with self.assertRaises(TimeoutError):
                runner.run_process([sys.executable, "-c", "pass"], cwd=runner.ROOT,
                                   env=os.environ, deadline=time.monotonic() - 1)
            spawn.assert_not_called()

    def test_timeout_kills_group_and_reaps(self):
        child = unittest.mock.Mock()
        child.pid = 12345
        child.communicate.side_effect = [subprocess.TimeoutExpired("test", 0.1), ("", "")]
        with patch.object(runner.subprocess, "Popen", return_value=child), \
                patch.object(runner.os, "killpg") as kill:
            with self.assertRaises(TimeoutError):
                runner.run_process(["test"], cwd=runner.ROOT, env=os.environ,
                                   deadline=time.monotonic() + 1)
            kill.assert_called_once_with(12345, runner.signal.SIGKILL)
            self.assertEqual(child.communicate.call_count, 2)

    def test_real_sleep_is_bounded(self):
        started = time.monotonic()
        with self.assertRaises(TimeoutError):
            runner.run_process([sys.executable, "-c", "import time; time.sleep(30)"],
                               cwd=runner.ROOT, env=os.environ, deadline=started + 0.15)
        self.assertLess(time.monotonic() - started, 3)


class SafetyTests(unittest.TestCase):
    def test_invalid_budgets_fail_before_work(self):
        for value in ("0", "-1", "nan", "inf"):
            with self.subTest(value=value), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    runner.main(["--timeout", value])
                self.assertEqual(failure.exception.code, 2)

    def test_record_destinations_protect_sources(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(runner, "ROOT", Path(directory)):
            for value in ("semicausal/results.json", "../results.json",
                          str(Path(directory).anchor + "results.json")):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    runner.record_destination(value)
            record = runner.record_destination("release-check-record.json")
            record.write_text("preserved")
            with self.assertRaises(ValueError):
                runner.record_destination(record.name)
            self.assertEqual(runner.record_destination(record.name, True), record)
            self.assertEqual(record.read_text(), "preserved")
            with self.assertRaises(ValueError):
                runner.record_destination(None, True)

    def test_record_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(runner, "ROOT", Path(directory)):
            (Path(directory) / "release-check-record.json").symlink_to("missing")
            with self.assertRaises(ValueError):
                runner.record_destination("release-check-record.json", True)

    def test_optimization_is_rejected(self):
        result = subprocess.run([sys.executable, "-O", "-B", str(runner.ROOT / "run_checks.py")],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn("assertions must be enabled", result.stderr)

    def test_provenance_and_tampered_hash(self):
        hashes = runner.input_hashes(time.monotonic() + 5)
        runner.validate_provenance(hashes)
        hashes["semicausal/check.py"] = "0" * 64
        with self.assertRaises(ValueError):
            runner.validate_provenance(hashes)

    def test_manifest_never_opens_original_sources(self):
        manifest = json.loads((runner.ROOT / "source-provenance.json").read_text())
        self.assertEqual(len(manifest["files"]), 13)
        self.assertEqual(manifest["published_dependencies"], [])
        self.assertEqual(len(runner.copied_paths()), 13)


if __name__ == "__main__":
    unittest.main()

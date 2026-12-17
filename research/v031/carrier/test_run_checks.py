"""Focused wrapper tests; no Lean or full diagnostic execution."""

from contextlib import redirect_stderr
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch

SPEC = importlib.util.spec_from_file_location("v031_runner", Path(__file__).resolve().parents[1] / "run_checks.py")
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class RunnerTests(unittest.TestCase):
    def test_finite_roundoff_allowed(self):
        runner.compare_records({"a": [1.0 + 1e-13], "fraction": "1/3"},
                               {"a": [1.0], "fraction": "1/3"})

    def test_structure_exact_strings_hashes_and_nonfinite_rejected(self):
        cases = (({"a": 1}, {"b": 1}), ([1], [1, 2]), (1.01, 1.0),
                 (float("nan"), 0), (float("inf"), 0), (True, 1),
                 ("2/6", "1/3"), ({"hashes": {"a": "x"}}, {"hashes": {"a": "y"}}),
                 ({"elapsed_seconds": 2}, {"elapsed_seconds": 1}))
        for actual, expected in cases:
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                runner.compare_records(actual, expected)

    def test_invalid_deadlines(self):
        for value in ("0", "-1", "nan", "inf"):
            with self.subTest(value=value), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as error:
                    runner.main(["--timeout", value])
                self.assertEqual(error.exception.code, 2)

    def test_expired_deadline_never_starts_child(self):
        with patch.object(runner.subprocess, "Popen") as popen:
            with self.assertRaises(TimeoutError):
                runner.run_process([], cwd=runner.ROOT, env=os.environ, deadline=time.monotonic() - 1)
            popen.assert_not_called()

    def test_shared_deadline(self):
        process = Mock(returncode=0)
        process.communicate.return_value = ("{}", "")
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.time, "monotonic", side_effect=[10, 12]):
            for _ in range(2):
                runner.run_process([], cwd=runner.ROOT, env=os.environ, deadline=15)
        self.assertEqual([c.kwargs["timeout"] for c in process.communicate.call_args_list], [5, 3])

    def test_timeout_kills_and_reaps_process_group(self):
        process = Mock(pid=123)
        process.communicate.side_effect = [subprocess.TimeoutExpired("check", 1), ("", "")]
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.os, "killpg") as killpg:
            with self.assertRaises(subprocess.TimeoutExpired):
                runner.run_process([], cwd=runner.ROOT, env=os.environ, deadline=time.monotonic() + 1)
            killpg.assert_called_once_with(123, runner.signal.SIGKILL)
            self.assertEqual(process.communicate.call_count, 2)

    def test_real_timeout_reaps_child(self):
        start = time.monotonic()
        with self.assertRaises(subprocess.TimeoutExpired):
            runner.run_process([sys.executable, "-c", "import time; time.sleep(10)"],
                               cwd=runner.ROOT, env=os.environ, deadline=start + 0.1)
        self.assertLess(time.monotonic() - start, 3)

    def test_record_path_confined_and_nonoverwriting(self):
        for name in ("../v030/record.json", "lean/record.json", "carrier/check.py", "carrier/results.json"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                runner.record_destination(name)
        output = runner.ROOT / "carrier/verification-output"
        output.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=output) as folder:
            target = Path(folder) / "new.json"
            self.assertEqual(runner.record_destination(str(target)), target.resolve())
            target.touch()
            with self.assertRaises(ValueError):
                runner.record_destination(str(target))

    def test_optimized_runner_rejected(self):
        result = subprocess.run([sys.executable, "-B", "-O", str(runner.ROOT / "run_checks.py")],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 2)
        self.assertIn("assertions remain enabled", result.stderr)

    def test_canonical_record_and_explicit_refresh(self):
        self.assertEqual(runner.record_destination("release-check-record.json", replace=True),
                         runner.ROOT / "release-check-record.json")
        for name in ("source-provenance.json", "carrier/results.json", "reader/results.json"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                runner.record_destination(name, replace=True)
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            runner.main(["--replace-record"])

    def test_no_lean_or_working_note_execution(self):
        self.assertEqual([s[1] for s in runner.SUITES],
                         ["carrier/check.py", "carrier/audit_check.py", "reader/check.py"])
        self.assertTrue(all("working-notes" not in str(p) and "lean" not in p.parts
                            for p in runner.input_paths()))


if __name__ == "__main__":
    unittest.main()

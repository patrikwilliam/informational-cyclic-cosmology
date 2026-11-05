"""Focused runner regression tests; no diagnostic or Lean rerun."""

from contextlib import redirect_stderr
import io
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
from unittest.mock import patch

import run_checks as runner


class RunnerTests(unittest.TestCase):
    def test_record_tolerance_and_top_level_timing(self):
        runner.compare_records({"x": [1.0 + 1e-13], "elapsed_seconds": 5},
                               {"x": [1.0], "elapsed_seconds": 1})

    def test_record_rejects_changes(self):
        for actual, expected in (({"a": 1}, {"b": 1}), ([1], [1, 2]),
                                 (1.01, 1.0), (float("nan"), 0),
                                 (float("inf"), 0), (True, 1),
                                 ("failed", "passed"),
                                 ({"x": {"elapsed_seconds": 2}},
                                  {"x": {"elapsed_seconds": 1}})):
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
                runner.run_process([], cwd=runner.ROOT, env=os.environ,
                                   deadline=time.monotonic() - 1)
            popen.assert_not_called()

    def test_one_deadline_is_shared(self):
        process = unittest.mock.Mock(returncode=0)
        process.communicate.return_value = ("{}", "")
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.time, "monotonic", side_effect=[10, 12]):
            for _ in range(2):
                runner.run_process([], cwd=runner.ROOT, env=os.environ, deadline=15)
        self.assertEqual([call.kwargs["timeout"] for call in process.communicate.call_args_list], [5, 3])

    def test_timeout_terminates_and_reaps_child(self):
        process = unittest.mock.Mock(pid=123)
        process.communicate.side_effect = [subprocess.TimeoutExpired("check", 1), ("", "")]
        with patch.object(runner.subprocess, "Popen", return_value=process), \
                patch.object(runner.os, "killpg") as killpg:
            with self.assertRaises(TimeoutError):
                runner.run_process([], cwd=runner.ROOT, env=os.environ,
                                   deadline=time.monotonic() + 1)
            killpg.assert_called_once_with(123, runner.signal.SIGTERM)
            self.assertEqual(process.communicate.call_count, 2)

    def test_optimized_runner_is_rejected(self):
        result = subprocess.run([sys.executable, "-B", "-O", str(Path(runner.__file__))],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("assertions remain enabled", result.stderr)


if __name__ == "__main__":
    unittest.main()

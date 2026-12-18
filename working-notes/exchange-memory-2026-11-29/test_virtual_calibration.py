import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from freeze_calibration import freeze, predict
from virtual_trial import ROUNDING_V, TC_S, WRITE_S, calibrate, score


class VirtualCalibration(unittest.TestCase):
    def test_isolated_sampler_gets_only_an_upper_bound(self):
        rows = [(0, 0, 0, 0.5, 0.75, 1, 1)]*30
        out = predict(rows, 1, 1, 1e-4)
        self.assertFalse(out["off_uptake_resolved"])
        self.assertGreater(out["g_off_over_g_on_upper"], 0)
        self.assertTrue(all(d["gap_v"] is None for d in out["delays"]))

    def test_inconsistent_calibration_stops_the_run(self):
        rows = [(0, -0.01, 0, 0.5, 0.60, 1, 1)]*30
        with self.assertRaisesRegex(ValueError, "2tc check"):
            predict(rows, 1, 1, 1e-4)

    def test_frozen_bytes_and_seeded_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/"cal.csv", Path(tmp)/"pred.json"
            calibrate(src)
            with contextlib.redirect_stdout(io.StringIO()):
                freeze(src, dst, WRITE_S, TC_S, "synthetic", ROUNDING_V)
            with self.assertRaises(FileExistsError):
                freeze(src, dst, WRITE_S, TC_S, "synthetic", ROUNDING_V)
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                score(dst, "bad digest")
            blob = dst.read_bytes()
            result = score(dst, hashlib.sha256(blob).hexdigest())
            archived = Path(__file__).parent/"virtual-results-2026-12-11"/"holdout.json"
            self.assertEqual(result["comparison"], json.loads(archived.read_bytes())["comparison"])
            self.assertEqual(json.loads(blob)["calibration_sha256"],
                             hashlib.sha256(src.read_bytes()).hexdigest())

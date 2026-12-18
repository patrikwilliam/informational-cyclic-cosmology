"""Synthetic one-pole sampler. Acquisition and scoring are separate invocations."""

import argparse
import csv
import hashlib
import json
import math
import random
import statistics
from pathlib import Path

from freeze_calibration import COLUMNS, MULTIPLES, Z


WRITE_S = TC_S = 0.0007
BLOCKS = 256
READ_NOISE_V = 0.0015
ROUNDING_V = 0.0000005
CAL_SEED, TEST_SEED = 26121101, 26121102


def relax(initial, drive, duration, on):
    # Backward Euler for C dv/dt = G(drive-v), evaluated for a constant drive.
    # The estimator does not import this function or the generator's rates.
    rate = 1000 if on else 10  # inverse seconds; C itself is not identifiable
    steps = 8192
    retention = math.exp(-steps*math.log1p(rate*duration/steps))
    return drive + (initial-drive)*retention


def read(v, rng):
    return round(v + rng.gauss(0, READ_NOISE_V), 6)


def calibrate(target):
    rng = random.Random(CAL_SEED)
    with target.open("x", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(COLUMNS)
        for i in range(BLOCKS):
            # Separate reset preparations for off uptake and on-step probes.
            off = [relax(0, drive, WRITE_S, False) for drive in (0, -1)]
            on = [0, relax(0, 1, TC_S, True), relax(0, 1, 2*TC_S, True), 1]
            row = [read(v, rng) for v in off+on]
            writer.writerow([i+1, *row, read(0, rng)-read(-1, rng)])


def score(frozen, digest):
    blob = frozen.read_bytes()
    if hashlib.sha256(blob).hexdigest() != digest:
        raise ValueError("prediction hash mismatch; no holdout generated")
    pred = json.loads(blob)
    if (pred["provenance"] != "synthetic" or pred["tc_s"] != TC_S or
            pred["write_s"] != WRITE_S or
            [d["seconds"] for d in pred["delays"]] != [TC_S*m for m in MULTIPLES]):
        raise ValueError("not a prediction for the prespecified virtual trial")
    rng = random.Random(TEST_SEED)
    comparison = []
    for row in pred["delays"]:
        t = row["seconds"]
        differences = []
        for _ in range(BLOCKS):
            pair = {}
            order = [0, -1]
            rng.shuffle(order)
            for first in order:
                # Both histories receive exactly the same second write.
                v = relax(relax(0, first, WRITE_S, False), 1, t, True)
                pair[first] = read(v, rng)
            differences.append(pair[0]-pair[-1])
        obs = statistics.mean(differences)
        radius = Z*statistics.stdev(differences)/math.sqrt(BLOCKS) + 2*ROUNDING_V
        lo, hi = row["mean_gap_v_interval"]
        comparison.append({**row, "observed_v": obs, "observed_interval_v":
                           [obs-radius, obs+radius],
                           "intervals_overlap": obs+radius >= lo and obs-radius <= hi})
    return {"provenance": "synthetic", "blocks_per_delay": BLOCKS,
            "frozen_sha256": digest, "comparison": comparison}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="action", required=True)
    subs.add_parser("calibrate").add_argument("csv", type=Path)
    s = subs.add_parser("score")
    s.add_argument("frozen", type=Path)
    s.add_argument("digest")
    s.add_argument("out", type=Path)
    args = p.parse_args()
    if args.action == "calibrate":
        calibrate(args.csv)
    else:
        report = score(args.frozen, args.digest)
        with args.out.open("x", encoding="utf-8") as out:
            json.dump(report, out, indent=2, allow_nan=False)
            out.write("\n")
        for row in report["comparison"]:
            point = (f"{1e3*row['gap_v']:.3f} mV" if row["gap_v"] is not None
                     else f"upper bound {1e3*row['mean_gap_v_interval'][1]:.3f} mV")
            print(f"{1e3*row['seconds']:.2f} ms: {point} predicted,"
                  f" {1e3*row['observed_v']:.3f} mV observed; overlap={row['intervals_overlap']}")

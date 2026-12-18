"""Freeze one-pole voltage-gap predictions from calibration blocks only."""

import argparse
import csv
import hashlib
import io
import json
import math
import statistics
from datetime import datetime, timezone
from pathlib import Path


COLUMNS = ("block", "off_zero_v", "off_minus_v", "on_start_v", "on_tc_v",
           "on_2tc_v", "on_final_v", "off_drive_span_v")
MULTIPLES = (0.5, 1, 2, 4)
# Four calibration quantities and four reserved holdout contrasts.
Z = statistics.NormalDist().inv_cdf(1 - 0.05/(2*8))


def parse_calibration(data):
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    if tuple(reader.fieldnames or ()) != COLUMNS:
        raise ValueError("expected only the calibration columns: " + ",".join(COLUMNS))
    blocks, seen = [], set()
    for row in reader:
        key = (row["block"] or "").strip()
        if not key or key in seen or None in row:
            raise ValueError("missing/duplicate block ID or unexpected columns")
        seen.add(key)
        values = tuple(float(row[k]) for k in COLUMNS[1:])
        if not all(map(math.isfinite, values)):
            raise ValueError("nonfinite calibration reading")
        blocks.append(values)
    if len(blocks) < 30:
        raise ValueError("need at least 30 independent complete calibration blocks")
    return blocks


def interval(nums, dens, num_error, den_error):
    # Ratio of block means, with the paired delta-method standard error.
    denominator = statistics.mean(dens)
    if denominator <= den_error:
        raise ValueError("invalid calibration reference span")
    value = statistics.mean(nums) / denominator
    residuals = [x - value*y for x, y in zip(nums, dens)]
    repeatability = Z*statistics.stdev(residuals)/math.sqrt(len(nums))
    radius = (repeatability + num_error + abs(value)*den_error)/(denominator-den_error)
    return value, value-radius, value+radius


def predict(blocks, write_s, tc_s, reading_error_v):
    if not all(math.isfinite(t) and t > 0 for t in (write_s, tc_s)):
        raise ValueError("write and calibration delays must be positive finite seconds")
    if not math.isfinite(reading_error_v) or reading_error_v < 0:
        raise ValueError("reading uncertainty bound must be finite and nonnegative")
    uptake, off_span, on_span, residual1, residual2 = [], [], [], [], []
    for zero, minus, start, at_tc, at_2tc, final, drive in blocks:
        uptake.append(zero-minus)
        off_span.append(drive)
        on_span.append(final-start)
        residual1.append(final-at_tc)
        residual2.append(final-at_2tc)
    e = 2*reading_error_v  # each voltage difference contains two readings
    a, al, ah = interval(uptake, [1]*len(blocks), e, 0)
    f, fl, fh = interval(uptake, off_span, e, e)
    r, rl, rh = interval(residual1, on_span, e, e)
    s, sl, sh = interval(residual2, on_span, e, e)
    if not 0 < rl <= rh < 1:
        raise ValueError("on-state decay unresolved: choose a better calibration delay")
    if ah < 0 or fh < 0 or fl >= 1 or fh >= 1:
        raise ValueError("off-state calibration inconsistent with small passive uptake or saturated")
    if sl > rh**2 or sh < rl**2:
        raise ValueError("2tc check inconsistent with one pole; do not unlock history labels")
    tau = -tc_s/math.log(r)
    tau_range = [-tc_s/math.log(rl), -tc_s/math.log(rh)]
    ratio_hi = -tau_range[1]*math.log1p(-fh)/write_s
    resolved = al > 0 and fl > 0
    return {
        "blocks": len(blocks), "write_s": write_s, "tc_s": tc_s,
        "reading_error_bound_v": reading_error_v,
        "off_gap_v_raw": a, "off_gap_v_interval": [max(0, al), ah],
        "off_uptake_resolved": resolved,
        "tau_on_s": tau, "tau_on_s_interval": tau_range,
        "g_off_over_g_on": -tau*math.log1p(-f)/write_s if resolved else None,
        "g_off_over_g_on_upper": ratio_hi,
        "r_tc": r, "r_2tc_check": s, "r_2tc_predicted": r*r,
        "delays": [
            {"seconds": m*tc_s, "gap_v": a*r**m if resolved else None,
             "mean_gap_v_interval": [max(0, al)*rl**m, ah*rh**m]}
            for m in MULTIPLES
        ],
    }


def freeze(source, target, write_s, tc_s, provenance, reading_error_v):
    if provenance == "bench" and reading_error_v <= 0:
        raise ValueError("provide a positive per-reading bound including quantization and systematic error")
    data = source.read_bytes()
    result = predict(parse_calibration(data), write_s, tc_s, reading_error_v)
    sha = lambda blob: hashlib.sha256(blob).hexdigest()
    result.update(provenance=provenance, frozen_utc=datetime.now(timezone.utc).isoformat(),
                  calibration_sha256=sha(data), script_sha256=sha(Path(__file__).read_bytes()))
    with target.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, allow_nan=False)
        out.write("\n")
    print("Freeze SHA-256:", sha(target.read_bytes()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calibration", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--write-s", type=float, required=True)
    parser.add_argument("--tc-s", type=float, required=True)
    parser.add_argument("--reading-error-v", type=float, required=True)
    parser.add_argument("--provenance", choices=("bench", "synthetic"), required=True)
    args = parser.parse_args()
    try:
        freeze(args.calibration, args.output, args.write_s, args.tc_s, args.provenance,
               args.reading_error_v)
    except (OSError, ValueError, TypeError) as error:
        parser.exit(1, f"Not frozen: {error}\n")

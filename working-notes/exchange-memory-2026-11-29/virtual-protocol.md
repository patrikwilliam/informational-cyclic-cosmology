# Independent calibration and holdout: virtual sampler

11 December 2026. **Theory only.** A synthetic internal consistency test of
the [one-pole rule](trace-survival.md), not a measurement of a device.
Choices below precede the generation of history-labeled holdout data.

1. Use a single 1 V rail magnitude, zero reset, and independent Gaussian
   read noise of 1.5 mV rms. Round readings to the nearest microvolt. The
   generator uses a finite-step RC integration law. Its settings are public:
   this is blind to the holdout **outcomes**, not blind to the model family.
2. Set first-write duration and calibration time to 0.70 ms. Generate 256
   calibration blocks. On separate resets, compare off-state voltages after
   exposure to zero or minus, **before any final plus**. Their mean difference
   is uptake A; divide by the measured drive span for the uptake fraction f.
   In separate on-state zero-to-plus preparations measure the starting,
   long-settled reference and residual at one and two calibration times.
   Only the first residual ratio r is used for the time constant:
   tau = -tc/log(r); the second is a check against r squared. Estimate
   Goff/Gon = -tau log(1-f)/write. These voltages do not separately
   identify capacitance or an absolute resistance.
3. If the calibration bands exclude the one-pole shape at 2tc, stop before
   generating the holdout. If off uptake is unresolved, report a calibration
   upper bound, not a measured zero. Otherwise freeze the four predictions
   A times r raised to delay/tc at 0.35, 0.70, 1.40 and 2.80 ms. Record
   the calibration and estimator hashes and emit a digest of the prediction
   file. No holdout file is an input to the estimator.
4. Only after recording that digest, generate a distinct seeded holdout:
   256 independent pairs per delay, randomizing the order within each pair.
   Use every pair. Compare the signed mean of lone-plus minus minus-then-plus
   with its frozen band. Flag a discrepancy at any delay with disjoint
   intervals; do not refit after the comparison. Overlap is compatibility,
   not proof of equivalence or of the one-pole law.

Intervals are for **means**, not individual readings. The estimator uses
paired block variability, a large-sample delta approximation for ratios
and Bonferroni allocation across four calibration quantities and four
observed contrasts. Each input voltage includes its worst-case rounding
allowance (twice that for a difference). Calibration uncertainty is
propagated monotonically to the prediction bands. This treatment assumes
independent blocks, the fixed schedule and the declared noise model; it is
not an exact finite-sample confidence guarantee.

Reproduce in a fresh output directory from this note's folder:

~~~sh
python3 -B virtual_trial.py calibrate /path/to/out/calibration.csv
python3 -B freeze_calibration.py /path/to/out/calibration.csv /path/to/out/frozen.json --tc-s 0.0007 --write-s 0.0007 --reading-error-v 0.0000005 --provenance synthetic
python3 -B virtual_trial.py score /path/to/out/frozen.json PRINTED_DIGEST /path/to/out/holdout.json
~~~

The timestamp changes on a rerun; use that run's digest. The seeded
measurements and numerical predictions do not depend on the timestamp.

## Completed synthetic run

The [calibration CSV](virtual-results-2026-12-11/calibration.csv) yielded a
settling time constant of 1.00022 ms and an off/on conductance ratio of
0.009828. [Predictions](virtual-results-2026-12-11/frozen.json) were frozen
with SHA-256 `b19bdf791b9a808ad1db0532e4d9a568b9b3e350fa2eb77b5efdcde4e613a44d`
before the [holdout](virtual-results-2026-12-11/holdout.json) was generated.
Predicted/observed mean gaps in mV were 4.831/4.905, 3.404/3.405,
1.691/1.768 and 0.417/0.455 in increasing delay order. All four pairs
of intervals overlapped; no parameters were refit. This checks the
prediction procedure on its own model family, not whether that family
describes nature.

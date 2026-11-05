# Bounded noisy-clock checks for ICC v0.3.0

3 November 2026 source calculation, packaged for ICC v0.3.0. Publication
context and paths are updated; numerical mathematics and records are retained.

## Current result

The finite reference and stopping-clock construction retains both original
statistical witnesses under the specified simultaneous clock and record
faults at small finite rates. A conservative error guarantee and a direct
noisy calculation agree where both apply. The larger tested fault setting
loses one old witness, which is inconclusive rather than a no-go result.

The [integrated derivation](../derivation.md) separates the original fixed-phase
experiment, shared-reference co-rotating benchmark, autonomous stop and noisy
finite inspection. It states the supplied resources and the limits on an
ICC interpretation.

## Work status

1. Fault calculation: complete; backward clock jumps, terminal leakage and
   recognized record loss are specified, with every run retained.
2. Consolidated argument: complete in `../derivation.md`, with initial
   preparations, reference reuse, clock resources and finite-readout limits
   explicitly separated.
3. Separate [mathematical](mathematical-review.md) and
   [physics](physics-review.md) reviews: complete, conditional passes with no
   outstanding findings. These are internal AI reviews, not human peer review.
4. [Scoped Lean supplement](../lean/README.md): 28 declarations kernel-checked
   in the retained working-note verification record,
   including the paired-witness lower bound, optimized deficiency bound,
   perturbation stability, fixed archive marginalization and flagged-erasure
   scaling. Three intentionally false controls were rejected. This checks
   statistical implications, not the clock dynamics or numerical margins.

Review corrections included an independently assembled clock generator for
the cross-check, conservative rounding of the sufficient fault bound, and
explicit unreduced apparatus preparation. The mathematical reviewer reran
the final calculation; the physics reviewer inspected it without rerunning.

## Bounded conclusion

At the declared joint setting `r=lambda=0.001`, `eta=0.001` per model time
unit, the unchanged witness pairs give positive lower bounds approximately
`6.20e-5` and `6.47e-4`. At the larger `0.01` setting, one old witness becomes
inconclusive. Neither that zero nor the conservative bound's loss of power
proves classical simulability.

The result supports finite-window reliability under the specified faults,
not permanent autonomous storage or a universal noise tolerance. The loss
model is recognized erasure; preparation, the detector writer, reservoirs and
the readout apparatus still need physical implementation. No algebra selector
or cosmological transition has been derived.

The historical reviews record passing reference and ideal-clock reruns.
Their source hashes and no-release-change statements concern that original
working-note task, not this relocated supplement. Fresh release-location
checks are recorded separately in [release-check-record.json](../release-check-record.json).

## Reproduction

Run a NumPy-enabled Python from this directory:

```sh
python3 -B ../run_checks.py --timeout 300
```

The check covers the declared joint and isolated-fault cases, all 23 archive
effects, normalization, positivity, failure accounting, unchanged witness
states, a conservative coupling bound, two quadrature orders, an independent
clock exponential, a fully leaky-gate control and exact flagged-erasure
scaling. No Monte Carlo, new dependencies or external compute is needed.

The numbers are floating-point diagnostics, not interval-certified bounds
or a microscopic hardware validation. The Lean supplement is reproduced
separately using its pinned toolchain and `../lean/verify.py`; its README gives
the assumptions and exclusions. The integrated derivation and review files
are the intended entry point for the model's bounded claims.

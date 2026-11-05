# ICC v0.3.0 Reproducibility Supplement

This supplement supports a **conditional finite-resource statistical result**:
in the specified effective detector model, a shared finite quantum reference,
an internally controlled stopping clock and specified finite-window faults
retain positive witnesses against classical simulation in both directions
on one fixed four-preparation set. All outcomes, including failure flags,
are retained. Start with the [integrated derivation](derivation.md).

It does **not** supply a microscopic apparatus or reservoir model, a full
interaction-energy budget, arbitrary-delay storage, an autonomous finite-window
reader, interval-certified numerical margins, different generated full
observable algebras, gravitational entropy, an entropy reset or an ICC
transition. The two POVMs are compatible marginals of one archive; statistical
non-simulability is not measurement incompatibility. A zero witness is
inconclusive, not a proof of simulability or a failure threshold.

## Contents and Provenance

| Release path | Source working-note directory | Included evidence |
| --- | --- | --- |
| [reference/](reference/README.md) | `reference-instrument-2026-10-20` | Finite reference, shared-use identity, complete archive, directed witnesses; original results and bounded review |
| [clock/](clock/README.md) | `autonomous-stop-clock-2026-11-03` | Erlang stopping, resolvent and trajectory checks, fixed witness states; original results and bounded review |
| [noisy/](noisy/README.md) | `v030-bounded-readiness-2026-11-03` | Complete 23-outcome finite-inspection archive, reverse events, terminal leakage, flagged erasure; original results and separate mathematical/physics reviews |
| [bridge/](bridge/README.md) | `clock-entropy-bridge-applicability` | Bounded applicability review and three finite commutant cases, not a noisy-model algebra theorem |
| [lean/](lean/README.md) | `v030-bounded-readiness-2026-11-03/lean` | Unchanged proofs, pinned configuration, runner, historical records and scoped reviews; no cache or raw logs |

All source directories live under repository `working-notes/` and remain
unchanged. `derivation.md` is the integrated source note with publication
context and paths updated. The four scripts change only import plumbing;
the equations, parameters, numerical methods and assertions are preserved.
Each subdirectory's `results.json` is an unchanged original numerical record.
Historical review files are unchanged, including their original paths,
snapshot hashes, execution statements and no-release-change statements.
Those statements are historical evidence, not new reviews of this release.
The integrated note subsequently gained the scoped Lean discussion; its
earlier review hashes therefore need not match the packaged derivation.

## Reproduce the Four Diagnostics

From the repository root, use a NumPy-enabled Python:

```sh
python3 -B research/v030/run_checks.py --timeout 300
python3 -B -m unittest discover -s research/v030 -p 'test_run_checks.py' -v
```

Python 3.12.14 with NumPy 2.3.5 was available for packaging. The machine's
default `python3` lacked NumPy. A working local interpreter was:

```sh
/Users/pwp/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 -B research/v030/run_checks.py --timeout 300
```

Only NumPy and the Python standard library are required for these diagnostics.
The import chain is `noisy -> clock -> reference -> ../v020/check.py`, and
`bridge -> reference`. Keep [the v0.2.0 diagnostic](../v020/check.py) at its
repository-relative path when packaging; this folder alone is not standalone.
No working-note imports, SciPy, network access, Lean or downloaded data are
needed for the four numerical suites. Imports use explicit file locations,
so identically named `check.py` modules do not collide through `sys.path`.

The runner executes suites sequentially under **one shared wall-clock
deadline**, forces assertions on in child interpreters, refuses optimized
runner invocation, disables bytecode writes, and terminates/reaps the process
group on timeout (with up to two seconds of termination grace). Fresh suite
JSON and the compact `checks-results.json` summary go into ignored
`verification-output/`; successful stdout is not duplicated in raw logs.
Original records are never overwritten. A failure or timeout returns nonzero
and records the incomplete run; consult the summary before using any older
output still present in that directory.

Every passing suite must also match its original record structurally and
numerically, with relative tolerance `1e-10` and absolute tolerance `1e-12`.
Only top-level `elapsed_seconds` is excluded. These comparison tolerances are
regression tolerances, not certified physical or numerical error bounds.
The retained [release check record](release-check-record.json) is a compact
snapshot of an actual run, with interpreter versions, source/result hashes,
exit statuses and per-suite timings. It is separate from the original records.

## Exact Scope

The shared reference co-rotates; increasing its size does not recover the
original fixed-phase experiment. The ideal clock internalizes stopping using
a supplied countdown and gate. Noisy inspection is externally specified at
`D=2T` and tests clock occupancy, not a protected first-passage latch.
The joint `r=lambda=0.001`, `eta=0.001` per model time unit setting retains
direct lower bounds of approximately `6.20e-5` and `6.47e-4`. The two ratios
and one rate are not a universal laboratory noise percentage. A separate
conservative hazard guarantee can become inconclusive before the direct
model-specific calculation does. Recognized erasure is not generic corruption.

The [Lean supplement](lean/README.md) preserves the working-note record of
28 kernel-checked declarations and three rejected false controls. The final
release integration reran them successfully in 44.333 seconds, recorded
separately in `lean/release-verification-record.json`. Its scope is selected finite statistical
implications, not the reference/clock dynamics, fault-to-error derivation,
floating-point margins, full algebras or cosmology. Rechecking at this location
requires the pinned Lean/mathlib dependencies and `lean/verify.py`; no `.lake`
cache or logs are included. The [bridge review](bridge/README.md) keeps the
gravitational applicability gap explicit. All retained reviews are internal
AI-assisted reviews, not independent human peer review.

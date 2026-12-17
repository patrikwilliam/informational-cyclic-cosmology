# ICC v0.3.1: Scoped Lean Supplement

4 November 2026. AI-assisted proof development, not external peer review.
This directory is a self-contained project using existing offline dependencies.
It does not import the earlier ICC supplement. The unchanged v0.3.0 manifest
and toolchain file are copied mechanically; the inherited Lake package name
is retained to avoid editing the pinned manifest.

## Publication Scope

**33 theorem declarations**, including helpers and six exact counterexamples:
5 in `IccReaderNorm`, 12 in `IccReaderMatrix`, 10 in `IccReaderScalar`, and
6 in `IccReaderControls`. These are not 33 independent physical results.
The [retained record](verification-record.json) is the authoritative successful
run: source hashes, complete theorem names, logical dependencies, six expected
false-control failures, executing version, dependency revisions and times.
Fresh rechecks do not overwrite that record unless `--record` is supplied.

Suggested manuscript wording:

> A scoped Lean 4.24.0 supplement checks generic norm-to-squared-event bounds,
> the rare-outcome conditional denominator, finite pointer-pinching identities,
> residual-inclusive scalar energy accounting, and exact rational consequences
> of supplied analytic caps. It also checks the blank-input action and phase of
> a finite polynomial reader gate. It does not formalize continuum propagation,
> the full labelled-channel/half-diamond estimate, or the physical mapping.

## Coverage Map

| Module and declarations | Formal statement and boundary |
| --- | --- |
| `IccReaderNorm.zero_ideal_event` | For complex normed spaces and a continuous linear contraction P, `P y = 0` and `norm(x-y) <= e` imply `norm(P x)^2 <= e^2`. Derived using linearity and the operator norm, not assumed. |
| `conditional_zero_ideal_event` | If additionally `p > 0` and the joint event weight is at most p, its ratio to p is at most `min 1 (e^2/p)`. No denominator-free rare-outcome claim. |
| `support_event` | The same contraction and `norm(P y) <= s` give actual support weight at most `(s+e)^2`. |
| `energy_balance`, `energy_interval` | Conservation plus separate internal error and absolute residual bounds imply `abs(k+target) <= radius+cap` and the corresponding interval. The residual is never discarded. |
| `IccReaderMatrix.pinch_apply` | Starting from the actual finite sum of diagonal pointer projectors `sum_l P_l A P_l`, derive the equal-label mask entrywise. All pointer values, including blank 0, are included. |
| `pinch_writer`, `pinch_reader` | Derive that pinching fixes any writer/FDR matrix tensored with reader identity, and kills the explicit controlled off-diagonal J on `(S x Fin 5) x Fin 5`, for arbitrary finite S. Neither identity is a hypothesis. |
| `pinch_diagonal`, `pinch_add`, `pinch_smul`, `pinch_writer_reader` | Fix diagonal observables (including a diagonal reader Hamiltonian), preserve addition/scalars, and reduce writer-plus-reader to writer. |
| `terminal_observable_jump`, `terminal_weighted_jump` | Exact finite dual-observable difference `-J`, or `-(r J)` with diagonal terms and arbitrary writer/reader coefficients. This is not a formal trace-duality or unbounded kinetic-domain theorem. |
| `reader_quarter_turn_blank`, `reader_blank_block`, `controlled_copy_phase` | Direct finite-matrix calculation for `U = 1 - J_m^2 - i J_m`: blank M=0 is unchanged; for m>0, the blank-L column is `-i` in row m; composing with writer amplitude `-i c` gives `-c`. Equality with `exp(-i pi J/2)` and the full Kraus writer are not proved here. |
| `IccReaderScalar.b2_enclosure`, `tail_enclosures` | Supplied `0 <= p <= 22/7`, `s <= 7/4` imply `25s+20p+6p^2 < 166`. Supplied `q <= 9/(5*10^33)` implies both square-root tail caps using Lean's real square root. |
| `total_error_enclosure`, `resource_error_enclosure` | Sum component budgets; substitute the actual fixed-point scalar formula with duration `27/500000000`, strength `p*10^8`, curvature expression, `2 sqrt(2q)` and holding term. |
| `exact_error`, `error_small` | The rational cap is exactly `1107475000021/175000000000000000`, positive and below `633/10^8`. |
| `interaction_enclosure` | Nonnegative bounded strength, root-tail amplitude and error imply the residual cap `strengthCap*(sqrtQCap+errorCap)^2`. |
| `exact_energy_bounds`, `negative_depletion` | Exact rational endpoints defined by `-184/75 +/- energyRadius` lie inside `(-2.46603,-2.44064)`. From conservation and separate internal/residual bounds, actual k lies in those rational endpoints and is strictly negative. |
| `reader_energy_interval` | A supplied reader observable estimate `abs(energy-5/2) <= 4e` gives the interval using the formal error cap. |
| `IccReaderControls.*` | Six exact counterexamples: rare conditioning, missing zero-ideal hypothesis, off-diagonal J, dropping residual, reusing the old error cap, and dropping the composite minus sign. |

`eventWeight` is a squared norm. The proof works for any continuous linear
contraction, so it does not need an idempotence or self-adjointness hypothesis.
Identifying this contraction with an orthogonal event projector, normalized
states with Born probabilities, and p with an actual marginal probability
is the model-to-formal mapping, not proved in this directory. In particular,
the assumptions of the conditional bound must be supplied for each joint event.

## Analytic And Physical Assumptions

The following are explicitly **not Lean proved**:

- Gaussian/Mills tail bound at r=12, the analytic pi and sqrt(3) caps, and
  correspondence of the real scalar parameters to the physical resource point.
  The positive Taylor-series calculation in the Python diagnostic is not ported.
- Spatial endpoint derivative estimates, Gaussian derivative norms, support
  geometry, Sobolev domains, self-adjointness, strong Duhamel integrals, and
  the comparison of quadratic with linear transport.
- Uniform joint-isometry error, spectator extension, channel contraction,
  full labelled-instrument half-diamond error, and their link to `resourceError`.
- Actual endpoint conservation, spectral-diameter observable bounds, the probe's
  target internal gain `184/75`, target reader gain `5/2`, and the actual
  interaction expectation bound. Lean derives consequences conditional on these
  separate inputs; it does not assume negative depletion itself.
- The continuum terminal operation, trace duality, kinetic-domain preservation,
  outcome-conditioned energy, physical readout/amplification work or reset costs.
- Full 1800-dimensional Kraus instrument, finite-reference edge completions,
  a complete matrix-exponential gate proof, irreversible retention, QFT,
  an autonomous ICC selector, cosmological conclusions or a two-write archive.

The supplied analytic sources are the reader
[note](../reader/README.md),
[mathematical review](../reader/mathematical-review.md),
and [diagnostic](../reader/check.py).
These links point to the released copies. The verification record's
`analytic_reference_sha256` hashes these released files, separately from the
checked Lean sources. Original working-note snapshots and publication-copy
provenance are documented in [source-provenance.json](../source-provenance.json).
The Lean runner does not require the working-note directory.
This supplement does not run the floating-point diagnostic or certify its output.

## Verification And Reproduction

Lean `leanprover/lean4:v4.24.0`; mathlib
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. No installation, update or network
access was used. The ignored `.lake/packages` symlink resolves to the same
existing cache as `research/v030/lean/.lake/packages`. All nine manifest
dependency revisions and tracked-source cleanliness are checked before building.
Precompiled library objects remain trusted; this is not a cold library rebuild.

From this directory:

```sh
python3 -B -m unittest test_verify.py
python3 -B verify.py --timeout 300
```

The runner defaults to the repository's isolated Lake executable and ELAN_HOME;
`--lake /absolute/path/to/lake` and an explicit environment can override them.
A machine without the pinned cache/toolchain must provision those separately;
this runner does not fetch anything. `--deadline` can impose an additional
absolute UTC deadline. `--development-start` records total elapsed development
through the final recheck, separately from recheck duration.

The runner builds, directly rechecks all four source modules, then uses
`#print axioms` for every theorem. Only `propext`, `Classical.choice` and
`Quot.sound` are permitted. Proof placeholders, extra axioms, native proof
computation and unsafe implementation escapes are rejected. Warnings fail both
the build and direct checks. Missing, duplicate and unexpected audit entries
fail closed. Source changes during verification invalidate the run.

The six `Negative*.lean` files are excluded from build targets. Each must fail
with exactly an unsolved `False` goal, not an import, parser or type error:
`NegativeConditional`, `NegativeZeroIdeal`, `NegativePinching`,
`NegativeResidual`, `NegativeScalar`, `NegativePhase`.
The runner's audit and failure-reason parsers have five unit tests, including
unexpected axiom, duplicate/missing theorem, and unrelated error rejection.

Logs and fresh JSON are ignored under `verification-output/`. The retained
record hashes the proof sources, controls, audit, runner, tests, this README,
configuration and ignore rules. It records actual cached recheck duration;
development time must not be presented as kernel-check or installation time.

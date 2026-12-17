# ICC v0.3.2: Scoped Lean Supplement

11 November 2026. AI-assisted proof development and review, not external peer
review or a validation of physical assumptions. The pinned project uses Lean
4.24.0 and mathlib `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`.

## Coverage Map

The project contains 65 theorem declarations: 24 copied statistical lemmas,
22 finite-matrix lemmas, and 19 capture-bound lemmas. Helpers and exact
counterexamples are included; these are not 65 new scientific results.
The [verification record](verification-record.json) lists every theorem,
source hash, logical dependency, false control and executing toolchain.

| Module | Checked statement | Boundary |
| --- | --- | --- |
| `IccCascadeMatrix` | With `up X = X tensor I`, `down Y = I tensor Y`, `D*[L]X = L* X L - (L* L X + X L* L)/2` and `Hcas = (b* a - a* b)/(2i)`, the full cascade's Heisenberg generator maps `up X` to `up (G_A* X)` for arbitrary finite matrix sizes and finite families of local jumps. Here `*` denotes the adjoint. | The matching coherent and dissipative terms and supplied tensor embedding are part of the generator definition. This is generator closure, not a formal semigroup, trace-duality or optical-output theorem. |
| `removed_cascade_entry`, `reversed_cascade_entry` | For two lowering operators and an upstream excited-state projector, omitting or reversing the coherent term leaves a nonzero off-diagonal entry, respectively `-1/2` and `-1`. | These refute universal closure for those altered generators, not every possible imperfect device. |
| `IccCaptureBounds.capture_gap` | From `pminus >= 3/5 - 10 exp(-4)` and `pplus <= 1/3`, derive `pminus - pplus > 1/15`. Lean proves `exp(4) > 50` using its positive Taylor partial sum. | The two capture bounds remain premises; neither their probability integral nor the excitation-tail estimate is formalized. |
| `normalized_retained_binary_margin` | Under the preceding capture bounds, for normalized binary capture laws and common independent flagged erasure with survival `exp(-4/25)`, derive normalized retained laws and TV strictly greater than `7/125`. Lean proves survival at least `21/25`. | Identification of the physical memory dynamics with this erasure channel remains an analytic, reachable-state argument. No unsuccessful outcome is removed. |
| `normalized_constant_first_certificate` | Under the preceding capture bounds and retained-law definition, for a normalized first law common to both inputs, every stochastic postprocessing has maximum two-input simulation error strictly greater than `7/250`. | The first law's physical input-independence is supplied, not inferred from a formalized instrument history. This is classical postprocessing, not a quantum-channel approximation result. |
| `full_tv_error_bound_counterexample`, `zero_survival_counterexample`, `no_margin_without_survival` | The half-TV factor cannot be replaced by full TV, and total erasure destroys the retained margin even with normalized laws satisfying the capture bounds. | These are abstract statistical counterexamples, not necessarily attainable capture trajectories, simulated fault rates or a proof that the model's `7/250` bound is optimal. |
| `IccStatistical` | TV contraction, paired-input witness and deficiency bounds, perturbation stability and independent flagged-erasure scaling. | Byte-identical reuse from v0.3.0, not new results; the old separate example module and its false controls are not copied. |

The generic matrix identity does not require self-adjoint local Hamiltonians:
it is an algebraic identity even for arbitrary matrices. Interpreting it as a
physical GKSL generator additionally requires self-adjoint Hamiltonians and
the stated open-system assumptions. The actual physical sizes are nonzero;
the theorem also holds for empty index types without relying on them.

The matrix and scalar modules are **not an end-to-end formal proof** of the
apparatus. In particular, there is no formal bridge here from generator
closure to equality of complete record histories, or from the GKSL dynamics
to the capture-tail premises. The analytic derivation supplies those steps.

## Outside Coverage

- The Schrödinger-picture partial trace identity, semigroup evolution,
  reference-extended instrument composition and full optical output histories.
- Existence of a causal dilation or a microscopic directional reservoir;
  the finite-bandwidth, finite-delay and energy-accounting questions.
- The capture-amplitude solution, its integrated probabilities, the bound
  on unrecorded excitation, and the numerical TV estimate near 0.223755.
- The physical independent-erasure representation, QND effects and generated
  target-algebra identification. These remain written model arguments.
- The clock-tail obstruction, finite-reservoir counterexample, autonomous
  inspection time, physical observer-access selection or ICC cosmology.

The supplied [derivation](../semicausal/derivation.md) and historical reviews
retain their earlier execution statements. This directory adds only the
coverage listed above, superseding their older blanket lack-of-Lean statement
for these components. No historical source or result is retroactively changed.

## Reproduction

With the pinned installed Lean executable and dependency cache available:

```sh
cd research/v032/lean
python3 -B -m unittest test_verify.py
python3 -B verify.py --timeout 300
```

The runner uses an existing installed executable, not an installer or update
command. `--lean /absolute/path/to/lean` overrides the local default. Dependencies
must already exist under `.lake/packages`; they are not distributed in the
release ZIP. This local run reuses the existing v0.3.0 package cache. The Lake
configuration and unchanged inherited manifest also allow a conventional
build, but the verification runner directly compiles fresh project objects.

The bounded runner checks all pinned dependency revisions and tracked-source
cleanliness; compiles the three source modules with warnings as errors;
audits every theorem using `#print axioms`; and requires both excluded false
controls to fail specifically with an unsolved `False` goal. Parse, import
and type errors do not count as successful negative controls. Only
`propext`, `Classical.choice` and `Quot.sound` are permitted. No proof
placeholders, added axioms, native proof computation or unsafe escapes are
allowed. The statistical source must match its historical copy byte for byte.

Precompiled dependency artifacts are trusted; this is not a cold rebuild of
Lean or mathlib. Source/dependency checks establish this recorded build's
provenance, not a general supply-chain security guarantee.

The verifier has 44 tests covering audit completeness, false-control failure
reasons, source inventory, pinned manifests, copies, deadlines and subprocess
handling. These tests check the harness, not the physical model.

One shared timeout covers the recheck. `--deadline` adds an absolute UTC
deadline; `--development-start` also enforces the two-hour session cap and
records development time separately from recheck duration. Fresh
logs and JSON go under ignored `verification-output/`. The retained successful
record changes only when `--record` is supplied.

# Scoped Lean verification: retained-record statistics

3 November 2026. Scoped statistical proof supplement for ICC v0.3.0.
Proof, configuration, runner and record bytes are copied unchanged from the
reviewed working supplement. Only this README's publication context and
paths are updated. No dependency cache or raw logs are distributed.

## Verification result

**The preserved working-note run checked 28 theorem declarations**, including helpers and
exact examples. All three intentionally false controls were rejected. The
final complete audited recheck took **46.103 seconds** with cached dependencies;
that is not development or cold-installation time. It includes the review
correction to the direct erasure example. The
[verification record](verification-record.json) records the exact sources,
toolchain, exit statuses and logical dependencies. No proof placeholders,
additional axioms, warnings or native-computation shortcuts were used.

The integrated release-location recheck also passed in **44.333 seconds**
with cached dependencies. Its [separate record](release-verification-record.json)
preserves the new paths and the same source hashes without replacing the
historical working-note record. All 28 declarations and three false controls
were checked again; proof scope is unchanged. The numerical `../run_checks.py`
does not execute Lean. A future kernel recheck uses the runner below and
produces its own ignored verification record.

Separate [mathematical](mathematical-review.md) and
[physics-scope](physics-review.md) AI reviews found no blocking issue. They
did not execute Lean or rerun simulations; the implementing agent performed
the recorded kernel checks. This is not independent human peer review.

## Scope

The four targets are exact finite statistical statements underlying
[Sections 6-7 of the integrated derivation](../derivation.md#6-statistical-criterion-and-results):

1. A column-stochastic matrix contracts total variation (TV).
2. A fixed pair of preparations supplies a lower bound on classical
   simulation error, including the actual infimum over simulators.
3. Perturbing each measurement distribution by at most `epsilon` reduces
   that witness by at most `2 epsilon`. Separate error budgets give
   `epsilon_A + epsilon_B`. The optimized deficiency obeys the same bound.
4. Adding a shared, state-independent retained erasure flag scales the
   paired-input witness by the survival probability.

These are standard statistical consequences, not new physical principles.
Machine checking improves assurance in their formulation and proofs; it
does not provide evidence for an ICC transition or choose an algebra.

## Definitions and assumptions

[IccStatistical.lean](IccStatistical.lean) defines finite real arrays and
`tv p q = (sum_x |p(x)-q(x)|)/2`. `IsProb` separately requires nonnegative
entries summing to one. Inequalities that hold on all real arrays are proved
in that stronger form; they are called probability distances only when the
arrays satisfy `IsProb`.

`Kernel X Y` has entries `P(y,x) >= 0` and each input column sums to one.
Its action is `post P p (y) = sum_x P(y,x) p(x)`. Contraction is **derived**
from these conditions, not assumed as a field of the structure. The same
kernel must serve every preparation. A and B may have different finite
outcome sets, but an original and its perturbed measurement use the same
set, with explicit zero-padding of absent failure labels where necessary.

The formal witness is

\[
\Delta=\max\{0,(\operatorname{TV}(B_+,B_-)
 -\operatorname{TV}(A_+,A_-))/2\}.
\]

For probability experiments on a common nonempty preparation type, the
formal `worstError P A B` is the supremum of `TV(B(theta),P A(theta))` and
`deficiency A B` is its infimum over all kernels. This argument order denotes
the paper's `d(B|A)`. The output alphabet is nonempty. A constant-output
kernel proves the simulator class nonempty; probability normalization
bounds each cost by one, and costs are bounded below by zero. No optimizer
existence is assumed. The preparation type need not be finite: boundedness
also covers the four-element set in the note.

The bare real-valued infimum/supremum definitions are not statistical claims
for arbitrary unbounded arrays: the theorems supply the required hypotheses.
Deficiency stability needs uniform errors over **every** preparation in the
chosen class. Bounds only on a witness pair certify that pair's witness, not
deficiency stability on a larger class.

For erasure, `erase s p` has `some x` entries `s*p(x)` and one `none` entry
`1-s`. The **same** survival probability is used for all four distributions.
The algebraic scaling identity needs `s >= 0`; the separate probability
normalization theorem also requires `s <= 1`. The flag is retained, and no
conditioning on survival occurs. A common erasure of the whole archive is
allowed: independent erasure of its two marginal readouts is not required.

## Coverage map

| Declaration | Checked statement |
| --- | --- |
| `post_isProb`, `tv_post_contract` | Stochastic postprocessing preserves probability normalization and contracts TV. |
| `witness_le_error` | One simulator with error at most `e` on both preparations must have `Delta <= e`. |
| `witness_le_deficiency` | That witness lower-bounds the actual infimum of worst-case simulation errors over all kernels. |
| `witness_stability`, `witness_stability_uniform` | The witness loses at most `epsilon_A + epsilon_B`, or `2 epsilon`. |
| `archive_witness_stability` | Two fixed stochastic readouts of a common archive inherit the `2 epsilon` bound from its two input-wise error bounds. |
| `deficiency_stability` | The optimized deficiency loses at most `epsilon_A + epsilon_B` under uniform preparation-wise errors. |
| `erase_isProb`, `tv_erase`, `witness_erase` | Normalization of flagged erasure and its exact TV and paired-witness scaling. |

[IccStatisticalControls.lean](IccStatisticalControls.lean) additionally checks
exact rational examples. Binary probability vectors attain a witness loss
of `1/4` when every individual error is `1/8`, so `2 epsilon` is sharp for
the general four-array bound. This does not establish sharpness for this
specific detector or every common-archive constraint. Survival `1/2` halves
the example's witness. A column-normalized signed map with negative entries
expands half-L1 distance from one to three. The erasure example directly
unfolds the finite arrays rather than invoking the general scaling theorem.

Three deliberately false files are excluded from build targets. The runner
requires their rejection for the intended false arithmetic goals:

- `NegativeControlStability.lean`: incorrectly replaces `2 epsilon` by
  `epsilon`.
- `NegativeControlErasure.lean`: incorrectly drops the survival factor.
- `NegativeControlContraction.lean`: incorrectly allows the signed map as
  a TV contraction.

These are regression controls, not physical falsification experiments.

## Outside the proof boundary

- The NumPy arrays, floating-point integration and displayed decimal
  margins are not encoded or certified in Lean. No interval certificate is
  supplied for a positive numerical margin or the sufficient fault cutoff.
- The Hamiltonian, quantum instrument, shared-reference identity, GKSL
  clock, trajectory integrals and full 23-effect POVM are not formalized by
  this supplement.
- The Poisson-hazard coupling bound supplying `epsilon`, the Erlang tail
  and physical mapping from the device to normalized probability arrays
  remain separate analytic/numerical obligations. The archive corollary
  accepts an error bound; it does not derive one from rates.
- Only the specified shared flagged-erasure law has the exact scaling
  theorem. There is no theorem of exact scaling for generic corruption or
  for the optimized deficiency itself.
- Positive deficiencies establish non-simulability by classical
  postprocessing, not measurement incompatibility, different full observable
  algebras, an entropy reset or cosmology. A zero witness remains inconclusive.

The defensible claim is **selected finite statistical bounds formally
verified, conditional on the stated model-to-statistics assumptions**.
This is AI-assisted proof development and review, not external peer review.

## Reproduce and audit

Lean 4.24.0 and mathlib v4.24.0 are pinned. The mathlib revision is
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. With the toolchain and dependencies
available, run from this directory:

```sh
python3 verify.py --timeout 300
```

An isolated executable can be supplied using `--lake /absolute/path/to/lake`
with the corresponding `ELAN_HOME`. The original working run reused an
existing dependency cache via an ignored `.lake/packages` symlink. That
cache is not copied here; a clean checkout needs the pinned dependencies
(for example, `lake update` followed by `lake exe cache get`, checking the
manifest pin before verification). An optional local cache symlink must
remain ignored. The 300-second limit covers rechecking, not cold setup or
developing proofs. The release-location recheck reused the existing toolchain
and cache; no new Lean installation was performed.

The runner builds the modules, checks their sources directly, audits every
theorem with `#print axioms`, and rejects the false controls. Only the usual
`propext`, `Classical.choice` and `Quot.sound` foundations are allowed. There
are no added axioms, proof placeholders or native-computation shortcuts.
Compiled standard Lean/mathlib dependencies are trusted; this is not a
from-scratch rebuild of all library proofs. Warnings fail the check.

Fresh logs and the machine-readable result go into ignored
`verification-output/`. A retained `verification-record.json` records source
hashes, command results, logical dependencies and elapsed recheck time.
Helper lemmas and examples count as declarations, not new scientific results.

> Historical review retained for the unpublished v0.3.1 access supplement.
> Dates, findings, line references and hashes below identify the original
> working-note review, not these publication copies or a new release review.
> Only this notice and any declared link rewrites are packaging changes.
> See the [access index](../README.md#historical-context) and provenance record.

# Bounded Mathematical Integration Review

6 November 2026. AI-assisted internal review, not independent external peer
review or Lean verification. Scope: README.md, check.py and results.json;
no new literature research or full re-audit of the inherited continuum model.

## Verdict

**Conditional pass: no blocking mathematical error found in the integrated
argument.** The earlier mathematical and interpretation caveats are addressed.
The result obstructs robustness of this particular label-conditioned
generated-algebra assignment, not all noisy clocks, selectors or ICC.

**Clarification resolved:** README.md section 6 now defines the directed
distance as an infimum over one stochastic map Lambda, followed by a supremum
over input states in \(\mathcal K\). The same map must work for every input.
This is the convention used by the reviewed bounds; both witness states must
belong to \(\mathcal K\). No source correction remains requested.

## Checked Arguments

- **Exact reconstruction (README.md:136-189):** the orientation is correct:
  \(VU^*=qR\) and \(UV^*=\bar qR^*\). Consequently
  \(R=(Y-\bar qX)/(q-\bar q)\). The inverse of \(aI+bR\) is in the
  unital \(C^*(R)\), with norm at most \(1/|a-b|\). This proves equality
  already at the C*-algebra level, hence for the represented von Neumann
  algebras. Both adjoints are explicitly included. Zero weights, equal
  weights and real phases are properly excluded from the reconstruction;
  the Pauli counterexample correctly shows why noncommutation alone is
  insufficient.
- **Continuum phase (README.md:191-218):** the Weyl ratio has the stated
  minus sign and factor four; scalar detector phases cancel. Differentiating
  the one-particle integral gives the displayed positive integral. For each
  fixed positive time, the zeros of its nonnegative factor lie on countably
  many measure-zero frequency shells. A nonzero L2 smearing cannot be
  supported there. This establishes nonreal phase for sufficiently nearby
  distinct times, not every pair. The regularity and spectral exceptions
  are correctly retained.
- **Norm and algebra distance (README.md:220-248):** the response norm bound
  \(2p\), effect bound \(p\), and conditional/full-record TV bounds \(p\)
  follow from convex mixing and bit-flip postprocessing. The commutator
  estimate gives \(d_{\rm KK}(W^*(U),W^*(U,V))\ge |1-q|/2\) for the
  fixed pair. There is no claimed uniform bound as the times merge, or
  unjustified continuity of generated strong closures. Ill-conditioned
  reconstruction is not operational measurement access.
- **Statistical witnesses (README.md:250-289):** agreement at one endpoint
  makes the two difference vectors exactly \(p\) and \(1-p\) times the
  other endpoint difference. Stochastic contraction and two triangle-error
  terms yield \((1-2p)\delta/2\). Adding a common null outcome of probability
  one half halves both separations, yielding \((1-2p)\delta/4\).
  Reversing the witness gives the opposite directed bound. These statements
  use the inherited finite-energy witnesses, not Appendix E's numerical
  margins or a new energy-budget certification.
- **Retained access (README.md:79-134):** the fair latent label and independent
  corruption make branch success input independent. All eight outcomes are
  retained. Their joint effect span and algebra already contain both exact
  responses at p=0 and remain unchanged for p<1/2. Conditional algebra
  equality therefore does not imply noise improves total access. The
  flagged readouts are correctly identified as compatible coarse-grainings,
  despite their directed non-postprocessing distinctions.

## Exact Diagnostic And Provenance

The initial audit reran `python3 -B check.py` without an output argument:
passed in approximately 0.07 seconds, without overwriting results.json.
This definition-only follow-up did not rerun the diagnostics or expand the
audit. The regenerated results.json matches current source hashes; relative
to the initial stored record, only the README hash and elapsed time changed.

The rational realification faithfully represents complex adjoints by real
transposes. All six reconstruction cases pass at the three specified positive
weights; the sixteen matrix units establish the finite M4 claim. The
polynomial inverse uses the special finite identity R^4=-I. Its use does not
replace the general functional-calculus proof or establish the continuum
claim. The probability tests are exact classical diagnostics, not computed
coherent-state witnesses. No KK distance, continuum propagation or arbitrary
noise family is machine-verified by this script.

SHA-256 of reviewed files:

```text
README.md    16fba629f7ab8e1974ac9bbdf316b1857292ea34532b8f22893a6834caabc68d
check.py     4f117df88d7cd0acf82707f9f2d12377648f3da69593b72dc889c20c5b432485
results.json 40db869ec9fa09f2e9669a2b78c0c49806433d3da9f3ef3a6d4dfd8d16807b7d
```

## Definition-Only Integration Readback

Removing exactly the added definition-and-single-map block from the current
README reproduces its previous SHA-256:
`cb1c78a80a2017433acd8d26c8381665632a0a28835e5ae2a517fb00a96d4681`.
Thus **no physical or protocol assumptions changed** from the reviewed
baseline. The Hamiltonian, preparation, readout, fair latent label,
independence assumptions, accessible records, conditioning, error class and
scope limitations are unchanged. check.py is byte-for-byte unchanged.

Restoring the previous README hash and elapsed time in the regenerated JSON
also reproduces the previous results.json hash
`bea2019a206013186da6df68db1c133cb5c606afbdfca0f5755e74c12822b86e`.
This verifies a notation-only clarification and provenance refresh, not a new
physical review. Physics-review baseline hashes were not changed; its parent
follow-up note remains separate.

## Remaining Blockers And Scope

No blocker remains for this conditional mathematical obstruction. A positive
robust physical-selector claim still requires a justified clock/sampler/access
interface, including every accessible scheduling record, and robustness to its
actual errors. Continuous or coherent timing uncertainty, real-phase pairs,
and other access rules are not decided here. No uniformly bounded witness
energy or experimental sampling cost is established. Generated closure still
does not supply protocols implementing all of its elements. These limitations
block stronger physical or cosmological conclusions, not the stated lemma.

Only this review file was written. No release files were changed.

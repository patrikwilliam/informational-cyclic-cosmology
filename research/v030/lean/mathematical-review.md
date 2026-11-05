# Mathematical review of the scoped Lean supplement

3 November 2026. Independent AI-agent source review, separate from the
implementing agent's Lean execution. Not human peer review or a full audit
of the detector/clock construction.

## Outcome

No blocking mathematical defect, circular premise, factor-two error or
reversed infimum inequality was found in the inspected statements.

- `Kernel` encodes nonnegative entries and unit column sums. TV contraction
  follows from them; it is not supplied as an assumption.
- A common kernel lies outside the preparation supremum. The witness
  therefore bounds simulation by one preparation-independent stochastic
  map, as required in the integrated note.
- `constantKernel` establishes a nonempty simulator class. Normalized
  experiments bound every pointwise error by one; all worst-case costs are
  nonnegative. The conditional real suprema/infima are used in the correct
  directions, without assuming an optimizing map exists.
- An arbitrary nonempty preparation type is valid because errors are
  uniformly bounded. Finite outcomes suffice; the note's four-state class
  is a special case. `witness_le_deficiency` can use its explicit two
  preparations instead of a separate nonempty-type instance.
- `witness_stability` handles all four input-wise errors. Its loss is
  `epsilon_A + epsilon_B`, hence `2 epsilon` for equal budgets.
- The archive corollary uses two fixed kernels on the same original and
  perturbed archive arrays; it assumes no independence between readouts.
- `worst_stability` needs only primed probability normalization: the
  uniform perturbation assumptions transfer a bound to the original
  errors. `deficiency_stability` states normalization for both experiments.
- Erasure uses one shared survival parameter and a retained separate flag.
  Scaling holds algebraically for nonnegative survival; physical probability
  semantics also require survival at most one and normalized input arrays.

## Review qualifications and response

1. Bare real-valued suprema and infima are not meaningful statistical
   claims for arbitrary unbounded arrays. The README now explicitly ties
   their use to the hypotheses establishing probability semantics and bounds.
2. Deficiency stability requires errors uniformly bounded over the entire
   preparation class. Pair-only bounds establish the paired-witness result,
   not that stronger statement on an enlarged class. The README states this.
3. The original and perturbed outcome alphabets must be aligned, including
   zero-padding of unused failure labels. Their actual correspondence to
   numerical device arrays is not a Lean theorem in this supplement.
4. The first erasure example specialized the general scaling theorem. The
   final example instead unfolds and evaluates the finite arrays directly,
   providing a separate exact specialization check.

The sharpness example confirms a `1/4` witness drop from four errors of
`1/8`. It establishes sharpness of the general four-array bound, not a
claimed optimum for this particular physical apparatus. Signed-map and
erasure controls expose the respective missing assumptions.

## Evidence boundary

The reviewer inspected the source but did not run Lean. The implementing
agent ran the full bounded verification separately; see
[verification-record.json](verification-record.json) for final source hashes,
axiom dependencies and expected negative-control failures.

Reviewed theorem source SHA-256:
`085bcf0ecc6c961f5e6a882378796b2f0df68123b9142f929a7d1cb5ad0b42d2`.
The final controls file SHA-256 is
`7db9bff105d952ef2b8bc69a074fb4443c9e24ee3d04711e89694e1b722b0c09`.
The hazard estimate, numerical baseline certification and physical mapping
to probability experiments remain outside this review and formal coverage.

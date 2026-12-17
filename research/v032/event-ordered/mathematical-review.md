# Mathematical Review

10 November 2026. Separate AI mathematical readback of the model and derived
claims, with parent integration and numerical consistency checks. Not external
human review, a comprehensive software audit, or Lean verification.

## Checked Conclusions

1. The common-mode source interaction commutes with the first lowering operator.
   The first Bohr gap is independent of q; the second remains q-dependent.
   In the original intermediate-only model, the first gap also depends on q.
2. Direct integration of the normalized two-photon amplitude yields the two
   mixed kernels in derivation.md, not pure single-photon states. Both traces
   are one and the common purity is kappa/(kappa+gamma). The displayed overlap
   formulas are Hilbert-Schmidt overlaps, not fidelity or trace distance.
3. In the ideal equal-rate model, the first common-mode marginal is constant,
   including the vacuum and unfinished contributions at finite T. The second
   marginal is nonconstant for chi!=0 and T>0. Unequal second-stage linewidths
   destroy first-marginal equality even when arrival-time densities agree.
4. Conservation of Q makes every output-induced target effect diagonal. A
   nonconstant output therefore generates span{I,Q}; unequal output states do
   not imply perfect discrimination, a larger target algebra, or nonnested
   embeddings. A constant output generates only C I.
5. The explicit one-mode Hamiltonians give first and second probability
   differences -t^6/180+O(t^8) and +t^6/36+O(t^8). The relative norm bound 5/2
   gives a branch-difference remainder below t^6/360 on 0<t<=1/200. Hence both
   output-induced algebras are span{I,Q} throughout that interval, analytically,
   not on the strength of floating-point small nonzero values.

The last interval is a mathematical proof domain. It does not claim a device
that schedules or terminates a readout there. The probabilities are finite
field occupations, not probabilities of irreversible click histories.

## Code and Arithmetic Checks

The parent diagnostic checks the Taylor coefficients and the scalar remainder
comparison with exact rational arithmetic. In the larger finite examples it
checks Hermiticity, eigenvector residuals, trace and positivity, total interacting
energy conservation, and zero-coupling/no-second-transition controls. The
closed-form partial traces are compared against independent tensor-index sums.
All checks passed in the retained report.

The full operator-norm argument and Markov field-channel derivation are written
proofs, not formal consequences certified by the Python checker. The finite
mode sweep is floating point and has no interval-arithmetic certificate.
It does not prove convergence or characterize every reservoir.

## Disposition

The conditional Markov result is mathematically coherent. The finite example
validly disproves the claim that common-mode first-gap protection alone
guarantees full first-output blindness. Neither result resolves the material
reader, causal support, observer-access selection, or ICC transition problem.

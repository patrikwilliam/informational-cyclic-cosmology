# Mathematical Readback

10 November 2026. Separate AI mathematical check, not external human review or
Lean verification. The parent numerical implementation was read back; the
independent reviewer did not rerun its complete diagnostic.

## Validated

- The sign of H_cas implements A driving B. Cross commutators disappear under
  partial trace over B for every input operator, not only product states.
- The adjoint algebra closure implies independence of arbitrary chains of local
  upstream CP instruments. A physical optical-output claim additionally needs
  the specified causal dilation; downstream postselection is excluded.
- The conserved-total-charge lemma holds for the full dilation in a prepared
  charge sector. It is not a general prohibition on coherent reference resources.
- The receiver amplitudes and eventual capture formula in derivation.md are
  correct. The first source event adds an exponential delay, with all incomplete
  and missed-capture branches retained in the finite-time archive.
- The flagged-erasure construction works on the once-written classical-register
  reachable process. Crucially, capture maps E to E rather than suppressing a
  physical transition. Its factorization is not a theorem for arbitrary memory
  coherences or repeated writes.
- The T=8 certificate is valid. Future capture requires survival in the
  no-jump excitation sector after J1; this does not say every not-yet-captured
  run remains excited. The split-delay bound and exact scalar inequalities give
  TV_M2>7/125 and worst-case first-to-second simulation error>7/250.
- For QND dynamics, every induced record effect is diagonal in Q. First-record
  independence gives C I and the nonzero second-record contrast gives
  span{I,Q}. These are output marginals of one joint process, not an autonomous
  observer selector. Scalar first-record effects do not imply no disturbance.

## Verification Scope

The parent checks all 81 upstream matrix units, two quadrature resolutions,
capture intensity against its closed expression, record normalization, erasure
marginals, and negative controls. The downstream-drive check concerns upstream
closure only; the capture probabilities use the undriven receiver. Exact
rational arithmetic checks the numerical constants in the analytic bound.

The code does not certify the causal field dilation, a physical finite-time
reader, a closed energy ledger, or a hardware margin. Its nonzero numerical
values are ordinary floating-point evaluations. The strict first-record zero
and the stated conservative bound come from the written argument.

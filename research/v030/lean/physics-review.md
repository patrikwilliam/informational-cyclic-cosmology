# Physics scope review of the Lean supplement

3 November 2026. Separate read-only AI-agent review of the formal supplement
against the integrated note. This is not a full physics audit, external
peer review, new simulation or proof re-audit.

## Outcome

No blocking scope or wording findings in the reviewed files.

- The archive corollary requires the same fixed marginal readout kernels
  before and after perturbation. Failure labels are retained, not discarded
  by postselection; absent labels must be zero-padded when comparing arrays.
- Exact erasure scaling requires a state-independent survival probability
  shared by both measurements and preparations, with its failure flag kept.
  Common whole-archive erasure fits. Independent marginal erasures are not
  required. No exact optimized-deficiency scaling is asserted.
- Relative-phase preparation is still supplied. Bare clock energy is not
  total work/heat accounting, and finite inspection is neither permanent
  storage nor a clock-free final readout.

## Supported statement

The supplement formalizes finite-outcome statistical implications:
stochastic TV contraction; a paired-input witness lower-bounding directed
classical deficiency; witness and deficiency stability under the stated
error budgets; fixed archive-readout error transfer; and exact paired-witness
scaling under shared flagged erasure.

Applying these results to the detector remains conditional on the
model-to-probability mapping and independently established error bounds.
Lean does not certify the positive numerical margins, decimal fault cutoff,
GKSL dynamics, hazard/Erlang estimates, physical implementation, algebra
selection or cosmology. The current README and integrated note explicitly
preserve this boundary.

The reviewer inspected the proof statements and scope documentation. No
builds, simulations, network access or file edits were performed by that
reviewer. Mathematical source review and the implementing agent's kernel
verification are separate evidence streams, not implied physics validation.

# Mathematical and physics reviews of the stopping clock

Date: 3 November 2026. Two separately prompted AI reviewers examined the
bounded construction. These are internal checks, not independent human peer
review or formal verification.

## Mathematical review

Verdict: no blockers found within the stated finite model.

The reviewer ran `check.py` with the bundled NumPy-enabled Python; it passed.
The review checked the resolvent sign and triangular gains, reconstruction of
the 21 effects from matrix-unit inputs, Erlang composition, and the separate
jump-time quadrature. It confirmed that the quadrature uses the tilted rate
for the single-event term and ordinary clock survival for two-event terms.
The two methods agree to about 3.2e-15 in Frobenius norm. This is numerical
agreement, not a certified floating-point error bound.

The shared-reference identity remains valid under independent stopping-time
averaging. There is no reference reset or squared-coherence substitution.
Both pairs of witness states are fixed before the clock-size loop; source
distinguishability after random stopping is included in the witness bound.

The labelled-trajectory coupling gives the uniform record-distribution bound
`TV <= gamma * T / sqrt(N)`. It does not compare final joint quantum states,
prove monotonicity in clock size, or establish a fixed-resource limit.

Retaining an explicit unfinished outcome gives the stated late-readout error
bound without postselection. At N=32 and inspection time 2T, the conservative
directed margins are about 7.4222e-5 and 6.7369e-4. The remaining sufficient
archive implementation-error budget is 3.7111e-5, smaller than the 4.0728e-5
budget for eventual completion readout.

## Physics review

Verdict: conditional pass for effective autonomous stopping, not for a fully
resource-accounted microscopic apparatus. The physics reviewer did not
independently rerun the numerical code.

The fixed clock-state-controlled record gate removes an externally timed
stop. A predetermined decay rate and initial excitation are supplied
resources, not timed interventions during the run. Protected archive labels
are unaffected by subsequent field evolution in this model.

Three requested clarifications were incorporated:

1. Unlimited delayed readout depends on exact absorption and perfect record
   retention. A nonzero upward transition from clock level zero can reopen
   writing. A separate completion latch or a finite read-delay error budget
   is required for a realistic extension.
2. The implemented completion flag is the clock's terminal projector. It is
   not an independently modelled extra register. Copying it to a separate
   latch would require additional dynamics and storage.
3. N times the clock energy spacing is the clock-only bare-energy decrease
   assigned to its reservoir in the ideal decay model. It is not total device
   heat, work, or a zero-temperature entropy-production calculation.

Remaining inputs include the reservoir, clock preparation, phase alignment,
engineered rates, terminal coupling, detector instrument, record protection
and flag readout. The energy spacing and reservoir scales remain unspecified.
The clock does not resolve the detector writer's full interaction-energy
accounting or provide a gravitational relational clock/algebra selector.

## Final local validation

Main-agent checks include normalization, Hermiticity, positive effect
eigenvalues, analytic no/one-event probabilities, zero-coherence and
zero-coupling controls, the deterministic-time benchmark, separate trajectory
quadrature and explicit positive-margin assertions for N=32.

The paper, PDF and release archive SHA-256 values match their pre-task values.
Only this working-note directory was added. No publication, release bump,
Lean build or new continuum claim was made.

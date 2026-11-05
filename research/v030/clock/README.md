# Autonomous stopping clock for the labelled detector experiment

Date: 3 November 2026. Bounded source calculation packaged for ICC v0.3.0.
Original numerical results and review history are retained.

## Result and scope

A finite, dissipative countdown can replace the externally scheduled archive
stop in the existing finite detector surrogate. With a 32-stage countdown,
the original four witness states still certify both directions of statistical
non-simulability by classical postprocessing. All 21 archive labels are kept.

This is effective dynamical autonomy: one fixed GKSL generator determines the
stop. It is not a closed microscopic construction of the clock, reservoir,
detector writer and memory, and it does not eliminate coordinate time from the
equations. The countdown is an added physical resource with a prescribed
terminal gate. It does not select an observable algebra or establish an ICC
transition.

The benchmark is the **co-rotating, shared finite-reference experiment** in
[the reference follow-up](../reference/README.md), not the
original fixed-phase ideal instrument in the paper. That distinction remains
essential: the physical reference has a nonzero Hamiltonian even though its
record statistics admit an effective zero-detector-gap representation.

## Fixed inputs

The field surrogate, detector interaction, tetrahedral labelled instrument,
detector hazard and four witness preparations are unchanged:

\[
H_F=\operatorname{diag}(0,0.9,2.2),\qquad
Q=\begin{pmatrix}0.2&0.6&0.1i\\0.6&-0.3&0.4\\-0.1i&0.4&0.1\end{pmatrix},
\]
\[
g=0.35,\quad \Omega=0.8,\quad \gamma=0.7,\quad T=1.3.
\]

The same reference is used twice, without resetting or discarding its
correlations. Its support length is \(L=8\), dimension 12, initial mean energy
\(5.5\Omega\), and adjacent-level coherence
\(c_L=\cos(\pi/9)\). The exact previously established record identity reduces
the calculation to

\[
H=H_F\otimes I+gQ\otimes Z,\qquad
\rho_D=(I+c_LX)/2.
\]

The identity holds at each deterministic horizon, so it also holds after an
independent mixture of stopping times. This argument would fail for a clock
that directly perturbs the reference, detector or their phase relation beyond
the specified terminal record gate.

## One fixed stopping interaction

Add a clock \(C\) with levels \(0,\ldots,N\), initially in \(|N\rangle\), and

\[
H_C=\varepsilon\sum_{n=0}^{N}n|n\rangle\langle n|,\qquad
C_n=\sqrt{\kappa}|n-1\rangle\langle n|,\quad
\kappa=N/T.
\]

Here \(\varepsilon>0\) is an energy spacing, not the approximation error below;
\(\hbar=1\). These clock jumps act as the identity on the experiment. Multiply
every existing detector record-write jump \(J_a\) by the same active projector

\[
P_{\rm active}=\sum_{n=1}^{N}|n\rangle\langle n|.
\]

The complete effective generator is time-independent:

\[
\mathcal G(\rho)=-i[H_{FDR}+H_C,\rho]
 +\sum_{n=1}^{N}\mathcal D[C_n\otimes I](\rho)
 +\sum_a\mathcal D[P_{\rm active}\otimes J_a](\rho),
\]

where \(\mathcal D[L](\rho)=L\rho L^\dagger-\{L^\dagger L,\rho\}/2\), and
\(J_a\) includes the original detector-event counter and write-once label
registers. The initial state has a product clock and prepared experiment.
Clock populations then follow the autonomous downward chain independently of
the field input; they need not remain uncorrelated with the growing archive.

The terminal state \(|0\rangle\) blocks all subsequent writes. Existing labels
remain unchanged while the field and detector may continue evolving. The
terminal projector is a persistent completion flag, not an external command.
Reading that flag and the archive after completion does not require a precise
readout time in this ideal model, provided the terminal state and records
remain perfectly retained. Initial preparation, flag-reading apparatus and
stable memory are still resources.

The stopping time is

\[
\tau_N\sim\operatorname{Erlang}(N,\kappa),\qquad
\mathbb E\tau_N=T,\qquad
\operatorname{Var}\tau_N=T^2/N.
\]

No run is discarded because zero or only one detector event occurred before
the clock stopped. The archived outcomes remain one no-tick label, four
single-tick labels and sixteen ordered two-tick labels. Completion is
indicated by the terminal clock projector, separately from the 21 archive
labels. Copying it to a separate latch would require additional storage and
dynamics; no such latch is included in the present generator.

## Exact stopping channel

Let \(\mathcal L\) be the existing active 21-block record generator, and let
\(\mathcal R\) read its classical archive. For the fixed initial preparation
map \(\mathcal I\), the new measurement channel is

\[
\overline{\mathcal E}_N
 =\int_0^\infty f_N(t)\,\mathcal R e^{t\mathcal L}\mathcal I\,dt
 =\mathcal R\left[\kappa(\kappa I-\mathcal L)^{-1}\right]^N\mathcal I.
\]

The resolvent is an exponential-time average of CPTP evolution. Its repeated
composition represents the sum of independent exponential dwell times. It
does not assert that the field state remains frozen after the stop; only the
archive is invariant under subsequent free evolution.

For computation, write the input record blocks as \(X_0,X_{1j},X_{2jk}\). A
single resolvent step solves the triangular equations

\[
Y_0=R_\gamma(\kappa X_0),\qquad
Y_{1j}=R_\gamma(\kappa X_{1j}+\gamma M_jY_0M_j^\dagger),
\]
\[
Y_{2jk}=R_0(\kappa X_{2jk}+\gamma M_kY_{1j}M_k^\dagger),\qquad
R_r=(\kappa+r+i\operatorname{ad}_H)^{-1}.
\]

Each \(M_j\) above is lifted to field and detector. In an eigenbasis of \(H\),
the inverse is elementwise division by
\(\kappa+r+i(E_a-E_b)\). Nine field matrix-unit inputs reconstruct every
archive effect, without Monte Carlo or an assumed time discretization.

## Preserved statistical margins

For a fixed set \(\mathcal K\) of field preparations, use

\[
d_{\mathcal K}(B\mid A)=\inf_{P\ \text{column stochastic}}\sup_{\rho\in\mathcal K}
\frac12\|p_B(\rho)-Pp_A(\rho)\|_1.
\]

The same stochastic matrix must work for every preparation. For a pair of
states, contraction of total variation under classical processing gives

\[
d_{\mathcal K}(B\mid A)\geq
\frac12\left[\operatorname{TV}(B_+,B_-)
-\operatorname{TV}(A_+,A_-)\right]_+.
\]

The opposite direction uses the other previously fixed pair. Both lower
bounds apply on the union of the original four preparations. After random
stopping the source distributions need not agree exactly; their separation
is explicitly subtracted. No witness states or detector parameters are
refitted for a successful clock.

| Countdown stages | Clock levels | Relative timing SD | Lower bound on \(d(B\mid A)\) | Lower bound on \(d(A\mid B)\) |
| --- | --- | --- | --- | --- |
| Fixed external horizon | not counted | 0 | 0.0001647491 | 0.0009067690 |
| 8 | 9 | 0.353553 | 0 | 0.0001023057 |
| 16 | 17 | 0.25 | 0.0000083949 | 0.0004726773 |
| 32 | 33 | 0.176777 | 0.0000814562 | 0.0006809236 |
| 64 | 65 | 0.125 | 0.0001217006 | 0.0007915315 |
| 128 | 129 | 0.088388 | 0.0001428572 | 0.0008485566 |

These are floating-point lower-bound witnesses, not optimal deficiencies or
certified interval results. A zero entry is an inconclusive old witness, not
proof that a classical simulation exists. The tested powers-of-two family
was used to assess resource dependence; no minimum-stage claim is made.

For \(N=32\), the no-tick, one-tick and two-tick probabilities are approximately
0.4076684, 0.3607203 and 0.2316113. The numerical archive effects are positive,
normalized and Hermitian. Both POVMs are still marginals of one archive:
non-simulability by classical postprocessing is not measurement incompatibility.

There is a substantial distinction between preserving a witness and exactly
reproducing a protocol. At \(N=32\), the largest archive total-variation change
on the old four states is about 0.0056164, much larger than either separation
margin. The claim is established by recomputing those witnesses directly, not
by applying a small-perturbation bound to the original experiment.

## Completion and error budgets

Let an implementation deviate from the ideal stopped archive by at most
\(\epsilon_{\rm impl}\) in total variation, uniformly on the same four states.
Each marginal has no larger error, so both directed bounds remain positive if

\[
2\epsilon_{\rm impl}<\min(\Delta_{BA},\Delta_{AB}).
\]

For \(N=32\), this sufficient budget is
\(\epsilon_{\rm impl}<4.0728\times10^{-5}\). It is tight enough to be a serious
physical requirement; the numerical arithmetic accuracy is not an estimate of
actual device noise. The 64-stage budget is about \(6.0850\times10^{-5}\).

Completion occurs almost surely, not by a guaranteed finite deadline. If an
archive is inspected at time \(D\), report a separate `not finished` outcome
whenever the completion flag is absent. Do not condition it away. Its
probability is

\[
s_N(D)=e^{-\kappa D}\sum_{k=0}^{N-1}\frac{(\kappa D)^k}{k!}.
\]

Embedding the eventual archive into the enlarged outcome set, its TV distance
from this finite-inspection protocol is at most \(s_N(D)\). Thus each directed
bound is at least \(\Delta-2s_N(D)\). At \(N=32,D=2T\),
\(s_N=3.6170\times10^{-6}\), leaving bounds approximately
\(7.4222\times10^{-5}\) and \(6.7369\times10^{-4}\). Additional implementation
error must be budgeted on top of this; its sufficient budget is then
\(\epsilon_{\rm impl}<3.7111\times10^{-5}\). The deadline is an optional audit of
availability, not a control that stops the detector. Event-driven reading of
the absorbing flag requires no such deadline.

There is also a uniform existence argument. Couple the archive at times
\(s,t\) along the same labelled trajectory. A label changes only at a detector
jump, whose total rate is at most \(\gamma\). Consequently

\[
\operatorname{TV}(p_s(\rho),p_t(\rho))\leq\gamma|s-t|,
\quad
\operatorname{TV}(\bar p_N(\rho),p_T(\rho))
\leq\gamma\mathbb E|\tau_N-T|\leq\gamma T/\sqrt N.
\]

This bound is uniform over field states for the assumed protected-record,
state-independent-hazard model. It establishes convergence and eventual
preservation of any strictly positive fixed-time margins; it is much too
conservative to certify the displayed 32-stage example. The direct finite
calculation supplies the smaller-clock evidence.

## Physical resources and unresolved realization

The clock adds \(N+1\) levels, a prepared excited state, a downward bias,
engineered transition rates and a fixed completion-controlled record gate.
The clock's bare energy decreases by \(N\varepsilon\), assigned to its
reservoir in this effective energy-lowering model. This is not the total
device heat or work cost, and supplies no finite zero-temperature entropy
production figure. Recharging, preparing blank memories and reading the flag
are not free operations. The quantum phase reference and
the dissipative countdown are distinct resources; one does not replace the
other.

The transition operators have Bohr energy \(\varepsilon\) for the isolated
clock. A cold reservoir with suitable couplings motivates a one-way effective
decay model, but an exactly zero upward rate is an idealization. Neither
\(\varepsilon\), reservoir bandwidth, bath temperature, nor achievable
\(\kappa\) has been fixed by a hardware derivation. Taking \(N\) large at fixed
\(T\) increases \(\kappa\) and cannot be assumed compatible with an unchanged
weak-coupling/Markov approximation. No numerical thermodynamic cost for a real
device is claimed.

In particular, a nonzero upward transition out of level zero can reopen the
record gate. Its effect cannot be uniformly neglected over an unlimited
readout delay. A realistic extension needs either a separately retained
completion latch or a bounded-delay retention budget. This limitation is
distinct from the finite probability that the ideal countdown has not yet
finished at a chosen inspection time.

The terminal gate is a supplied state-dependent coupling. Although it needs
no external timed switch, deriving it together with the detector writer from
a fixed microscopic Hamiltonian remains open. In particular, bare
detector-reference energy conservation does not establish conservation of
the full field-detector interaction energy. The previous writer and memory
limitations are inherited, not solved by the clock.

## Literature and interpretation

The use of autonomous registered-clock dynamics and a time-independent
effective semigroup is standard, not a new clock principle. Woods,
*Autonomous Ticking Clocks from Axiomatic Principles*,
[arXiv:2005.04628v3](https://arxiv.org/abs/2005.04628v3), distinguishes internally
triggered ticking from externally triggered readout and discusses classical
registers, cutoff registers and reservoir limits (Sections 1, 4 and 5).
That framework motivates the autonomy criterion here; it does not establish
this detector's microscopic implementation or its numerical margins.

The contribution of this calculation is a conditional application to the
existing labelled experiment, with a counted stopping resource and unchanged
witness preparations. It is not a Page-Wootters construction, a gravitational
constraint, a Type-II entropy calculation, or evidence of new algebra
embeddings. The [previous clock and entropy applicability review](../bridge/README.md)
still controls those more ambitious claims.

The next useful gate is a bounded implementation-error model for backward
clock events, imperfect terminal gating and record corruption. Those errors
must be derived from an independently specified apparatus or bounded within
the margins above; enlarging the clock alone cannot resolve them.

## Reproduction

Run `python3 -B ../run_checks.py --timeout 300` from this directory with a NumPy-enabled
Python. It reconstructs all 21 effects by the triangular resolvent and checks
the 32-stage case using separate jump-time quadrature. Their Frobenius
difference is about \(3.2\times10^{-15}\); two quadrature orders differ by
\(3.9\times10^{-15}\). The omitted trajectory probability above six mean
clock times is at most \(3.7\times10^{-47}\), separately from numerical
quadrature error. Normalization, Hermiticity, no/one-tick formulas,
zero-coherence marginal controls and a zero-coupling archive control pass.

No new Lean proof, continuum theorem or hardware experiment is included.
Separate mathematical and physics reviews are recorded in [review.md](review.md).
The retained review describes the original working-note run, not a new
review of the release paper, PDF or ZIP.

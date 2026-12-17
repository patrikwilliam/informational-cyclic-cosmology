# Derivation and Resource Boundary

> Release clarifications, 11 November 2026: this packaged copy makes explicit
> the fixed joint preparation needed for reference-correlated claims, the
> vacuum/zero-delay/rotating-frame assumptions of the capture calculation,
> and the single-branch scope of the matrix diagnostic. These clarifications
> follow the release physics review; the historical AI reviews are unchanged
> and are not presented as having assessed these edits. No code was changed.

## 1. Conserved Total Charge: A Restricted Dead End

Suppose the full dilation obeys H_q=H_0+q chi C with [H_0,C]=0, and its initial
state sigma lies in a fixed charge eigenspace C=c. Then

\[
U_q(t)P_c=e^{-iq\chi ct}U_0(t)P_c.
\]

Every q-independent output channel therefore gives the same state. This is true
also for charge-diagonal sigma. Applying it to a conserved completion of the
earlier source occupancy protects the first output but also removes the late
signal. System-only charge conservation does not establish this statement for
the reservoir. Coherent charge references or charge-changing interventions
would alter the premises; none is supplied by the lemma.

## 2. A Stronger Causal Condition

Let A be the whole upstream source and its local register and B the downstream
target, receiver and local register. Write a=A_op tensor I and b=I tensor B_op.
Use the zero-propagation-delay cascaded Markov generator

\[
H_{\rm cas}=\frac{b^\dagger a-a^\dagger b}{2i},\qquad
\mathcal G\rho=-i[H_A+H_B+H_{\rm cas},\rho]
 +\mathcal D[a+b]\rho+\mathcal D_A\rho+\mathcal D_B\rho.
\]

The signs and coherent/dissipative matching follow the directional series
product, not a fit to the target states. See [Combes, Kerckhoff and Sarovar,
Section V.2, Eq. (85)](https://arxiv.org/html/1611.00375v2).
Expanding the cross terms gives

\[
\mathcal G\rho=(\mathcal G_A\otimes\mathrm{id}
 +\mathrm{id}\otimes\mathcal G_B)\rho
 +[a\rho,b^\dagger]+[b,\rho a^\dagger].
\]

The two cross commutators vanish on partial trace over B. Hence

\[
\operatorname{Tr}_B\mathcal G\rho
 =\mathcal G_A(\operatorname{Tr}_B\rho)
\]

for every operator rho, including correlated states. This proves upstream
closure, not merely equality for a chosen input pair.

For any upstream CP instrument K_x,
Tr_B[(K_x tensor id)(rho)]=K_x[Tr_B rho]. Composing this with the reduced
semigroup proves the independence of arbitrary finite chains of local upstream
records when the initial reduced state rho_A and upstream protocol are the
same in the compared experiments. For records including correlations with an
untouched upstream reference R, the initial joint state rho_AR and upstream
protocol must be the same; fixing rho_A alone does not fix those correlations.
Downstream interventions must be trace preserving when their outcomes are
summed. A conditioned B outcome is not covered.

Diagnostic clarification (11 November 2026): `closure_check` tests all upstream
matrix units at hardcoded Delta=1.5, hence q=+1, also for its downstream-drive
control. It does not repeat that basis test for q=-1. The analytic identity
above is the all-q statement; the separate capture calculation evaluates both
detunings.

For complete optical outputs, also specify a causal dilation: fresh fields
encounter A before B and never return; all other reservoirs are local. The
GKSL generator alone does not label a unique physical environment output.
The first output means upstream local ports and M1, not the final common bus.
There is no unmeasured duplicate of an itinerant quantum state.

## 3. Capture and Memory in the Effective Model

The source states u,a,g start in u. The receiver starts in ground state 0.
Both registers start blank. For the specific capture probabilities and T=8
certificate below, assume vacuum Markov input, zero propagation delay, H_A=0
in the rotating frame and an undriven receiver. These assumptions are made
explicit by the 11 November 2026 release clarification. Causal one-way
protection alone does not transfer the displayed probabilities or certificate
to a finite-delay model. Set

\[
A_{\rm op}=\sqrt\gamma |g\rangle\langle a|,\qquad
B_{\rm op}=\sqrt\kappa\,\sigma_-,\qquad
H_B(q)=\Delta_q |1\rangle\langle1|,
\quad\Delta_q=\delta_0+\chi q.
\]

These are rotating-frame operators. Q=Z is conserved and belongs wholly to B.
First take two-state registers with the effective capture jumps

\[
J_1=\sqrt r |a\rangle\langle u|\otimes |1\rangle\langle0|_{M1},
\qquad
J_2=\sqrt\eta\,\sigma_-\otimes |1\rangle\langle0|_{M2}.
\]

The first event records source history and makes bus emission possible. The
second registers receiver capture. Other bus losses leave M2 blank rather than
being discarded. There is no independent choice of early and late time windows.
The first write and source transition are simultaneous ideal jumps; finite
capture latency has not been derived.

### Conditional receiver amplitudes

After J1, write K=kappa+eta, S=gamma+K and d=(K-gamma)/2+i Delta. Before a
loss/capture event the one-excitation amplitudes are

\[
c_s(t)=e^{-\gamma t/2},\qquad
c_d(t)=-\sqrt{\gamma\kappa}
 \frac{e^{-\gamma t/2}-e^{-(K/2+i\Delta)t}}d.
\]

At d=0 use the continuous limit. Integrating the local capture intensity gives
F_Delta(t)=eta int_0^t |c_d(s)|^2 ds. In particular,

\[
F_\Delta(\infty)=\frac{4\eta\kappa S}{K(S^2+4\Delta^2)}.
\]

For r=gamma=kappa=eta=1, delta_0=1 and chi=1/2 this equals 3/5 for q=-1 and
1/3 for q=+1. Symmetric detunings +/-Delta would have identical capture counts;
the offset is a specified receiver frequency, not a parameter fitted to results.

### Complete finite-time archive

The first write delay has density r exp(-r tau). At analysis time T,

\[
p_{00}=e^{-rT},\quad
p_{11}^q=\int_0^T r e^{-r\tau}F_{\Delta_q}(T-\tau)d\tau,\quad
p_{10}^q=1-p_{00}-p_{11}^q,\quad p_{01}=0.
\]

All probabilities sum to one. The 10 outcome includes missed, still propagating
or otherwise uncaptured downstream excitation. It is not a failed run removed
from the statistics. There is no renormalization on first or second capture.

### Finite retention with a kept erasure flag

Replace each memory by blank 0, written 1 and erased E. Use
W=|1><0|+|E><E| in each capture jump and local erasure jumps
sqrt(mu_i)|E><0| and sqrt(mu_i)|E><1|. Erasure acts also before a write; W|E>=|E>
allows the physical source/receiver transition to proceed with no readable mark.
In the reachable once-written classical-memory process, this is equivalent at T
to independent erasure channels on the ideal records with survival
s_i=exp(-mu_i T). This commutation is not asserted for arbitrary states or
repeated writes.

The first marginal is (s_1 p00, s_1(1-p00), 1-s_1), independent of q. The second
marginal has probabilities (s_2(1-p11^q), s_2 p11^q, 1-s_2). Thus

\[
\operatorname{TV}(P_{M2}^+,P_{M2}^-)
 =s_2|p_{11}^+-p_{11}^-|.
\]

The joint nine-label archive has the same TV in this particular model. The
erasure flags are retained, and eventual storage is not perfect: both memories
approach E at long times. Local erasure preserves upstream semicausality.

## 4. Conservative Analytic Finite-Time Margin

The example uses T=8 and mu_i=1/50, only as an analysis point, not an autonomous
inspection time derived from a clock. For the q=-1 branch, |d|^2=1/2, and

\[
|c_s(v)|^2+|c_d(v)|^2\le9e^{-v}.
\]

An eventual capture not yet recorded at T=8 requires either the first delay
to exceed 4 or, for earlier writes, excitation to remain at elapsed time at
least 4. Therefore F_{1/2}(infinity)-p11^-(8)<=10 exp(-4). Since
p11^+(8)<=1/3,

\[
p_{11}^-(8)-p_{11}^+(8)\ge4/15-10e^{-4}>1/15.
\]

The last step follows from exp(4)>sum_{n=0}^7 4^n/n! =16319/315>50.
Memory survival satisfies exp(-4/25)>=21/25, so the complete second-register
TV is strictly greater than 7/125. Classical postprocessing contracts TV;
since the first record has identical laws on both target inputs, the worst-case
simulation error over those two inputs is strictly greater than 7/250.

The scalar inequalities are checked exactly in Python; the probability and
operator arguments are written proofs, not Lean-certified. The much larger
floating estimate is not needed for existence of the conditional margin.

## 5. Algebras and What Was Not Selected

The first register channel is constant on every target input, so its induced
target algebra is C I. Conservation of Q makes all second-register effects
diagonal. The proved nonzero contrast supplies a nonscalar effect, so that
algebra is span{I,Q}. This is an actual conditional algebra distinction, not
just differing quality in a single generated algebra.

However, the source, target, upstream/downstream partition, local ports and
allowed receiver measurements were specified. No derivation says why an ICC
observer must have exactly these resources or acquire access to M2 after M1.
The model is a sufficient conditional example, not the missing global selector.

Scalar first-record effects do not imply an identity conditional state-update
map on the target. Absence of readable target information and absence of
conditional disturbance are different claims.

## 6. Resource and Implementation Obligations

The apparatus is finite but the Markov reservoirs/dilation are not a closed
finite environment. Dimension 54 per q does not count their resources. Blank
low-entropy memories, excited-source preparation, bath states, directionality,
and local rates are supplied. The register basis may be assigned degenerate
bare energies, but that does not make preparation, stabilization or erasure
free. Rotating-frame detunings do not establish a full interacting energy
ledger; bath spectra, physical carrier frequencies and any directional-device
pumps remain to be supplied. No microscopic heat balance is claimed.

Exact one-way propagation is a condition on the whole network. A reverse port,
recirculation or feedback can invalidate it. Finite bandwidth can invalidate
the adopted Markov derivation; it does not by itself prove reverse influence
if an independent exact causal dilation survives. No completed finite-response
terminal reader or physical inspection mechanism is included.

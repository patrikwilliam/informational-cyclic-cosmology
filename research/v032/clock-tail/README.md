# Quick Physical-Trigger Gate: A Noncancelling Clock-Tail Witness

> v0.3.2 packaging note: this preceding obstruction is retained as historical
> context. Only this notice and the local model link were adjusted; the dated
> review/execution statements below are not new checks or release claims.
> There is no new clock-tail program. See the [supplement index](../README.md)
> for the two diagnostics actually rerun and their provenance.

10 November 2026. Working note, not a release amendment. AI-assisted analytical
screen with a separate mathematical readback; not human peer review, a Lean
proof, an apparatus construction, or a new universal no-go theorem.

## Decision

Stop the independent, uncensored Erlang-clock replacement as a way of retaining
the exact scalar early record algebra in Appendix G's unchanged experiment.
Even arbitrarily rare late reads make its averaged early record nonscalar.
This follows using an outcome already present in its four-effect POVM; no
new measurement, timing tags, discarded runs, or numerical optimization is used.

This does NOT show that the early and late generated algebras are equal, that
all operational contrast disappears, or that all physical event-ordering
mechanisms fail. It does not rule out ICC. The narrower conclusion is that this
particular replacement cannot reproduce the original scalar-to-nonscalar claim.

## Candidate Screened, Not Built

Keep the [existing local two-field model](../../v031/access/causal/README.md),
fixed product preparation, centered probe vacuum, coherent target witness and
all four probe effects. Consider a receiver-side ladder initially in level N,
with fixed effective jump operators and clock Hamiltonian

```
C_n = sqrt(kappa) |n-1><n|,  n=1,...,N
H_C = epsilon sum_n n |n><n|,  epsilon>0, kappa>0.
```

In its independent Markov model the terminal jump occurs at
tau ~ Erlang(N,kappa). Suppose it activates the same sampler, whose profile
extends for 2r with center T=r+tau, r=1/100. The four-valued record is retained.
There is no acceptance band or imposed deadline. The final jump occurs almost
surely, but completion time has unbounded support.

For screening, grant an ideal sampler that really realizes the old conditional
POVM at each T and ideal record retention. Neither has been physically derived.
The clock starts from a supplied preparation; the existing compact field switch
is also still supplied. A bath, microscopic transition rates, latch, energy
exchange with the sampler and final record reader remain unaccounted for. The
clock ladder alone would release N epsilon on reaching zero; that is not a
complete apparatus energy balance.

Failure even with this granted conditional sampler is sufficient to stop the
unchanged timing-only replacement. It is not a theorem about every microscopic
implementation that modifies the conditional measurements or clock statistics.

## Mathematical Check

### 1. Admissible readout centers and states

For T>=r the probe smearing h_T has time support [T-r,T+r] at x near 1.
It lies in the scattering out-region M minus J^-(K): the maximum possible
backward time separation from K is r, less than the minimum spatial separation
1-2r. Thus all centers in the candidate's support are admissible, not only
the old two timing windows.

In the represented Weyl algebra the unchanged induced response is

\[
Z_T=\alpha_T W(f_T),\qquad
\omega_0(Z_T)=\alpha_T\beta_T,\qquad
\omega_1(Z_T)=\alpha_T\beta_T e^{i s_T}.
\]

Here omega_0 is the target vacuum and omega_1 is its fixed coherent displacement
from Appendix G. The factors alpha_T,beta_T are strictly positive for every
finite T because the probe and target vacua are centered Gaussian states and
the relevant real smooth smearings have finite covariance. Regularity alone
would not suffice for this positivity claim.

Source anchors: [Fewster-Verch, Section 5.1, Eqs. (5.5)-(5.7)](https://arxiv.org/html/1810.06512v2)
for the induced characteristic function; [Mandrysch-Navascues, Section 2,
Eq. (6) and Appendix 7](https://arxiv.org/html/2411.13605v2) for its Gaussian/Weyl
formulation. The deduction below is ours, conditional on the existing model,
not a result attributed to these papers.

### 2. Use the existing cosine outcome

Outcome 2 of the original POVM is F_2(T)=(I-Re Z_T)/4. Its state-pair contrast is

\[
d_2(T)=(\omega_1-\omega_0)(F_2(T))
       =\frac{\alpha_T\beta_T}{4}(1-\cos s_T)\ge0.
\]

Unlike the previously used sine outcome, this difference cannot change sign.
On the already proved responsive interval I_L=[1.99,2.01], Appendix G gives
0<|s_T|<1 uniformly, with continuous positive Gaussian factors. Consequently

\[
\delta_2:=\min_{T\in I_L}d_2(T)>0.
\]

For example, the elementary Taylor bound on |s|<=1 yields
1-cos(s)>=s^2/2-s^4/24>=(11/24)s^2. If
m=min_{I_L} alpha_T beta_T>0 and s_min=min_{I_L}|s_T|>0, then
delta_2>=(11/96)m s_min^2. This is an existence bound; m and delta_2 were not
numerically evaluated. Quadratic sensitivity makes this a particularly small
witness, not an experimental signal-size guarantee.

### 3. Unconditional averaging cannot remove the contrast

Let q be any target-independent probability law on these admissible centers.
The complete averaged four-outcome POVM has effects
bar F_j=int F_j(T) q(dT), which remain positive and sum to I. Use weak/ultraweak
integration in the common representation and the normal witness states.

If q(I_L)>0, then

\[
(\omega_1-\omega_0)(\overline F_2)
 =\int d_2(T)\,q(dT)\ge\delta_2 q(I_L)>0.
\]

Thus bar F_2 is nonscalar. Other phases and times cannot cancel it, even when
the time label itself is not retained. The interval I_L is used only to lower
bound the full integral; it is not a selection or conditioning of runs.

For finite N>=1 and finite kappa>0, the shifted Erlang density is positive at
every T>r, so q(I_L)>0 regardless of how early its mean is configured. More
clock levels can reduce this probability, but cannot set it exactly to zero
within this family. This strengthens the prior generic tail counterexample
to this specific unchanged field POVM and witness.

### 4. Retaining failures is not the same as never aborting

An independently imposed center cutoff H with all aborts retained would give

\[
F_j^H=\int_{T\le H}F_j(T)q(dT),\qquad
F_{\rm abort}^H=q(T>H)I,
\]

and these five effects sum to I. The corresponding lower bound is
delta_2 q(I_L intersect (-infinity,H]). The scalar abort effect cannot cancel
a surviving nonscalar effect. No success renormalization is performed.

However, a cutoff excluding every responsive read can restore scalarity. This
is not ruled out and does not require discarding runs. It introduces a physical
abort/deadline mechanism, which is precisely what has not been supplied.
The formula is an ideal center-cutoff POVM, not a derived finite-duration
sampler, partial-record dynamics, or inspection apparatus. A source-dependent
failure record would require a different complete-instrument calculation.

## Physics/Protocol Review

- The screened clock has a fixed effective generator, but the field coupling,
  conditional sampler and retention are still supplied. No claim of closed
  microscopic autonomy or resource-complete physical implementation follows.
- Independence of q and the conditional POVM are assumptions of this candidate,
  not consequences for a clock coupled arbitrarily to a field, writer or memory.
- Both early- and late-configured uncensored clocks are nonscalar by the witness.
  This defeats the original exact scalar early interface, not all possible
  distinctions between their embedded algebras.
- Rare information leakage may be operationally negligible while changing the
  exact generated algebra. This note does not turn that algebraic sensitivity
  into a claim about measurable experimental noise or statistical feasibility.
- Merely using the first versus second independent tick does not fix the issue:
  their timing laws still reach responsive reads if the conditional readout is
  unchanged. A genuinely causal enable/abort rule changes the architecture and
  must be derived together with the source, sampler, and records.
- An early read that causes the source interaction to start only later would
  be a different sequential geometry and instrument, not a realization of the
  present prescribed K. It is not being claimed as the missing ICC selector.

## Stop and Remaining Question

Do not run a larger countdown, tune an early mean, or formalize this route in
Lean to recover exact blindness. The analytical obstruction already applies.

The remaining scoped question is whether a physically derived causal
enable/abort mechanism, with every outcome retained, can protect the desired
access condition without importing a perfect deadline or the desired algebra
by hand. That is a new construction, not established here; there is no reason
to expand to entropy or cosmology before answering it.

## Checks Performed

A separate AI mathematical readback checked the cosine sign, admissible centers,
averaging, and the finite-cutoff exception. The physical-assumption review above
was performed separately by the parent assistant. Neither is human peer review.
The existing exact-rational diagnostic
`research/v031/access/causal/check.py` passed again without writing its output
to release files. It checks the imported scalar bounds, not the new integral
argument, field theory, physical clock, or apparatus realizability. No new
simulation or Lean proof was run. PAPER.md, PDF and archive remain unchanged.

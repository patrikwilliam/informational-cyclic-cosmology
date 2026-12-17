# Derivation: Output Channels Rather Than Tick Counts

Working calculation, 10 November 2026. Throughout, Q=Z commutes with the target
Hamiltonian, which may be set to zero. The source starts in u, independently
of the target; both output channels start in vacuum. All quantities use hbar=1.

## 1. The Source-Level Condition

Let S_1=|a><u| and S_2=|g><a|. For the intermediate-only coupling
chi Q tensor |a><a|, the first transition frequencies are E_u-E_a-chi q.
For the common-mode coupling chi Q tensor N with
N=|u><u|+|a><a|, [N,S_1]=0. The first transition frequency is E_u-E_a,
while the second is E_a+chi q. The latter still changes with the target.

Decomposing transitions by full-system Bohr frequencies matters: an imposed
target-independent jump probability is not proof that the emitted state is
target-independent. Secular resolution is an additional approximation, not
appropriate for arbitrarily close frequencies without checking timescales.
See [Trushechkin, Section II, Eqs. (4)-(6), and Section III.1](https://arxiv.org/html/2103.12042v3).

## 2. Conditional Markov Output Calculation

Assume two distinguishable vacuum output channels, positive rates kappa,gamma
independent of q, and the standard ideal cascade temporal amplitude

\[
\Psi_q(t,s)=\sqrt{\kappa\gamma}
 e^{-\kappa t/2-\gamma(s-t)/2}
 e^{-i\omega_{1q}t-i\omega_{2q}s}\,1_{0<t<s}.
\]

Its squared norm is one. The reduced one-photon kernels are obtained by tracing
the other photon, not by assigning a pure pulse to each emission:

\[
\rho_{1q}(t,t')=\kappa e^{-\kappa(t+t')/2-\gamma|t-t'|/2}
 e^{-i\omega_{1q}(t-t')},
\]
\[
\rho_{2q}(s,s')=\kappa\gamma e^{-\gamma(s+s')/2}
 F(\min(s,s'))e^{-i\omega_{2q}(s-s')},
\quad
F(x)=\int_0^x e^{-(\kappa-\gamma)v}\,dv.
\]

This integral definition handles kappa=gamma without a division by zero. Both
kernels have trace one and purity kappa/(kappa+gamma). Such mixed cascade
outputs and decay-rate dependence are established quantum optics, not claimed
novelties; see [Avanaki and Schatz](https://arxiv.org/html/2009.14008v1).

With delta_j=omega_{j,+}-omega_{j,-} and P=kappa/(kappa+gamma), direct integration
gives the Hilbert-Schmidt overlaps (not fidelities)

\[
\operatorname{tr}(\rho_{1+}\rho_{1-})
=P\frac{(\kappa+\gamma)^2}{(\kappa+\gamma)^2+\delta_1^2},\qquad
\operatorname{tr}(\rho_{2+}\rho_{2-})
=P\frac{\gamma^2}{\gamma^2+\delta_2^2}.
\]

Thus common-mode coupling gives identical first outputs and distinct second
outputs for chi!=0. If gamma instead depends on q, the first outputs differ
even when their carrier frequencies agree:

\[
\|\rho_{1+}-\rho_{1-}\|_2^2=
\frac{\kappa(\gamma_+-\gamma_-)^2}
{(\kappa+\gamma_+)(\kappa+\gamma_-)(2\kappa+\gamma_++\gamma_-)}.
\]

Their first-arrival densities, the kernels' diagonals, can nevertheless agree.
This is linewidth/coherence information missed by counting alone. It does not
describe an influence backwards in time.

### Unfinished sectors

At a finite analysis time T, put
p_u=exp(-kappa T), p_a=kappa(exp(-kappa T)-exp(-gamma T))/(gamma-kappa),
and p_g=1-p_u-p_a. At equal rates, p_a=kappa T exp(-kappa T).
If Pi_T restricts photon times to [0,T], the complete marginal field states are

\[
\sigma_{1q}^T=p_u|0\rangle\langle0|+\Pi_T\rho_{1q}\Pi_T,
\qquad
\sigma_{2q}^T=(p_u+p_a)|0\rangle\langle0|+\Pi_T\rho_{2q}\Pi_T.
\]

They are normalized without success conditioning. Including the intermediate
source sector is essential for the first expression. T is an analysis variable,
not a derived stop command or physical detector completion time.

### Which algebras?

For either field output, tracing the conserved target yields a channel
Lambda_j(rho)=sum_q tr(P_q rho) sigma_{jq}, where P_q=(I+qQ)/2.
Every induced target effect is diagonal in Q. If sigma_{j+}=sigma_{j-}, all
effects are scalar. If they differ, a separating field effect exists and the
generated target algebra is span{I,Q}. Full field POVM access is assumed for
this statement, not implemented by a material reader. It does not mean perfect
target discrimination, nor access to noncommuting target observables.

The ideal common-mode Markov outputs therefore give C I properly contained
in span{I,Q}. Comparing these marginal field channels is not proof of two
successive completed observer records or a cosmological transition.

## 3. Finite Reservoir Hamiltonian

Use fixed rotating-wave couplings

\[
V=\sum_j g_{1j}(|a\rangle\langle u|b_{1j}^\dagger+\mathrm{h.c.})
 +\sum_k g_{2k}(|g\rangle\langle a|b_{2k}^\dagger+\mathrm{h.c.}).
\]

Two excitation constraints restrict the initially occupied sector exactly to
|u,0,0>, |a,1_j,0>, and |g,1_j,1_k>. There are 1+M+M^2 basis vectors for M
modes in each reservoir. This restriction is invariant for the stated
Hamiltonian, not a Fock cutoff applied after the calculation. Mode count and
rotating-wave couplings themselves remain model assumptions.

The diagonal entries for fixed q are E_u+chi q, E_a+chi q+omega_1j, and
omega_1j+omega_2k. The off-diagonal entries are g_1j and g_2k along the two
emission/reabsorption links. There is no imposed decay rate or time-dependent
switch. All bare mode frequencies used here are positive.

For state amplitudes u,a_j,B_jk, the full field states are

\[
\sigma_1=|u|^2\oplus(aa^\dagger+BB^\dagger),\qquad
\sigma_2=(|u|^2+\|a\|^2)\oplus(B^T\overline B).
\]

The scalar blocks are vacuum probabilities. The second matrix formula has the
displayed transpose, not B-dagger B with unchanged indices. Both traces are one.
Reabsorption is allowed: these are field states and source occupations, not
irreversible emission histories. Total interacting energy is conserved; the
preparation and material readout costs are not thereby supplied.

## 4. Exact Small Counterexample and Remainder

Take M=1 and the energies in the README. After removing a branch-dependent
global energy, H_q has diagonals 0,0,delta_q with delta_q=1-q/2 and adjacent
couplings one. More generally let those couplings be g,h and delta_q=d-chi q.

Let m_n=(H_q^n)_{uu}. Then m_1=m_3=0, m_2=g^2, m_4=g^4+g^2 h^2,
and the only delta_q-dependent term in m_6 is g^2 h^2 delta_q^2.
Expanding |<u|exp(-iH_q t)|u>|^2 gives

\[
p_1^+(t)-p_1^-(t)=-g^2h^2d\chi\,t^6/90+O(t^8).
\]

Likewise, the first nonzero ground-state amplitude terms are
-gh t^2/2 + i gh delta_q t^3/6 + gh(g^2+h^2+delta_q^2)t^4/24.
Consequently

\[
p_2^+(t)-p_2^-(t)=g^2h^2d\chi\,t^6/18+O(t^8).
\]

All probability expansions are even because the matrices and basis vectors
are real. For the chosen values g=h=d=1, chi=1/2, these are the README's
-1/180 and +1/36 coefficients. Exact rational matrix-power arithmetic checks
them and the next even coefficients in check.py.

For both relative matrices, ||H_q||<=5/2 by the absolute row/column sums.
The trace-norm commutator generator has norm at most 5. Expanding its
exponential through degree 7 bounds the difference of the two probability
remainders by

\[
|R(t)|\le 2e^{5t}(5t)^8/8!
\le\frac{2(5t)^8}{8!(1-5t)}\quad(0\le t<1/5).
\]

For 0<t<=1/200 this is less than t^6/360, using exact rational arithmetic.
Hence the first difference is at most -t^6/360 and the second at least t^6/40.
Both full field outputs are informative on this interval, so their induced
algebras are both span{I,Q}. No experimental signal size or material reader is
inferred from these small bounds. This interval is a proof domain, not a
postselection window or a device assumed to stop there.

This is a counterexample to one sufficiency claim: common-mode first-gap
protection plus a cascade transition graph (with reabsorption allowed) does not
protect the entire first output for arbitrary finite reservoirs of this class. It is not a
classification or impossibility proof for all protected reservoirs.

## 5. Numerical Scope

The larger diagnostic uses fixed width 6, mid-point frequencies around 8 and 5,
and couplings sqrt(kappa_scale Delta_omega/(2 pi)) and
sqrt(gamma_scale Delta_omega/(2 pi)). The scales are not derived finite-bath
decay rates. M=4,8,12 and times .5,1,2,4 are reported in full, with no successful
sector or time selected after the computation. These finite modes can recur.
Increasing M at fixed width is a discretization comparison, not a validated
continuum, weak-coupling or Markov limit.

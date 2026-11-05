# Finite Reference, Labelled Instruments, and Operational Error

20 October 2026 source note following v0.2.0 Appendix D, packaged for
ICC v0.3.0. Only publication context and reproduction paths are updated;
the original numerical record and bounded review are retained.

## Answer and Scope

There is a conditional positive result: an explicitly supplied finite
coherent reference, reused through both ticks, preserves two directed
statistical separations in a fixed effective writer. This also gives a
quantitative target for implementation errors.

It is not yet a fully resource-accounted microscopic realization of the
original instrument. Two gaps are particularly concrete:

1. A freely evolving energy reference implements a rotating readout. Its
   large-reference limit is not the fixed-phase instrument in Appendix D.
2. Conserving detector-plus-reference energy does not account for the
   always-on field-detector interaction energy or derive the reservoirs.

The construction is an engineered feasibility benchmark. The tetrahedral
instrument is still encoded in the couplings. No physical algebra selector,
entropy reset, or evidence for cosmological cycles follows.

## 1. Operational Criterion

Fix a preparation set K before the implementation-error comparison. For
finite-outcome POVMs A and B, including their missing-event outcomes, put

$$
d_K(B\mid A)=\inf_{P}\sup_{\rho\in K}
 \frac12\|p_B(\rho)-Pp_A(\rho)\|_1,
$$

where P is one column-stochastic matrix, independent of the input state.
Positive distance means that classical processing of A cannot reproduce B
uniformly on K. The reverse direction is a separate question.

For a pair of states in K, write

$$
\delta=\operatorname{TV}(p_B(\rho_+),p_B(\rho_-)),\qquad
\eta=\operatorname{TV}(p_A(\rho_+),p_A(\rho_-)).
$$

The triangle inequality and stochastic contraction give

$$
d_K(B\mid A)\ge \max\{0,(\delta-\eta)/2\}.
$$

If K is just this pair and eta is zero, equality holds: a constant
postprocessor returning the midpoint of the two B distributions attains
delta/2. The calculation retains the small numerical equality residual eta.
The union of the two directional witness pairs is a common four-preparation
set on which both lower bounds apply.

If the implemented marginals differ from their benchmarks by at most
epsilon_A and epsilon_B in total variation, uniformly on the same K, then

$$
d_K(\widetilde B\mid\widetilde A)
 \ge d_K(B\mid A)-\epsilon_A-\epsilon_B.
$$

This follows by inserting the benchmark distributions for each P and using
contractivity before taking infima. It does not assume that exact
operator-system intersections survive perturbations.

An archive error epsilon, uniform on K, bounds each marginal error by
epsilon. Thus a sufficient archive-level condition for both directions is

$$
2\epsilon<\min\{d_K(B\mid A),d_K(A\mid B)\}.
$$

These statements concern probability distributions. Converting an actual
instrument error into an archive error requires the complete labelled
channels, their backaction, and any retained environment. A single-use
reduced channel estimate cannot be applied twice after silently refreshing
the same reference.

When additional labelled-instrument half-diamond errors epsilon_1 and
epsilon_2 are composable on the relevant joint inputs, tick statistics are
unchanged and state-independent, inter-tick evolution is identical, and
earlier records remain protected, the finer bounds are

$$
\epsilon_A\le q_1\epsilon_1,\qquad
\epsilon_B\le q_2(\epsilon_1+\epsilon_2),\qquad
\epsilon_{\rm archive}\le q_1\epsilon_1+q_2\epsilon_2.
$$

Here q_r is the probability of at least r ticks by T. These follow by
conditioning on the count and telescoping the channel differences.
They do not justify treating a reused correlated reference as fresh, and
do not cover changed waiting-time or record-retention statistics without
additional terms. An energy-constrained estimate must cover the reachable
intermediate inputs as well as the initial preparations.

## 2. A Finite Energy Reference

Use detector energy labels e_0=1 and e_1=0. Adding a scalar to
H_D=Omega Z/2 gives Omega diag(1,0), with unchanged dynamics up to phase.
Let the reference have levels n=0,...,L+3 and

$$
H_R=\Omega\sum_{n=0}^{L+3}n|n\rangle\langle n|,\qquad
|\chi_L\rangle=\sqrt{\frac{2}{L+1}}
 \sum_{r=1}^{L}\sin\frac{\pi r}{L+1}|r+1\rangle.
$$

The padding avoids the boundary sectors in this run; no minimal-dimension
claim is made. Its one-step overlap and mean energy are

$$
c_L=\langle\chi_L|S|\chi_L\rangle
 =\cos\frac{\pi}{L+1},\qquad
\langle H_R\rangle=\Omega\frac{L+3}{2}.
$$

Here S denotes the one-level upward shift on the relevant support. The
finite shift is not asserted to be unitary on the entire reference space.

For each interior total-energy sector q=1,...,L+3, use the ordered basis
|0,q-1>, |1,q> and let the four K_j have exactly the matrices M_j from
Appendix D in that sector. In each of the two one-dimensional edge sectors,
let K_1 be the identity and K_2,K_3,K_4 vanish. Hence, exactly,

$$
\sum_jK_j^\dagger K_j=I,\qquad [K_j,H_D+H_R]=0.
$$

On the accessed support this is the shift lift

$$
K_j=\sum_{a,b=0}^1(M_j)_{ab}|a\rangle\langle b|
                   \otimes S^{e_b-e_a}.
$$

The labelled isometry sum_j |j> K_j admits an energy-sector-preserving
unitary extension with a degenerate five-state blank/outcome register.
That is a finite-dimensional dilation statement, not a derivation of an
autonomous tick or a material realization of its coupling matrix.

At the initial reference phase, compare that isometry on chi_L with the
ideal labelled isometry leaving chi_L unchanged. Only the detector
off-diagonal transitions contribute. Since their squared Kraus amplitudes
sum to 1/3 in either direction,

$$
\|V_{\rm lifted}-V_{\rm ideal}\|
 =\sqrt{\frac{2(1-c_L)}{3}}
 =\frac{2}{\sqrt3}\sin\frac{\pi}{2(L+1)}.
$$

After dephasing the label and tracing the reference, this bounds one half
of the diamond norm between the two standalone labelled instruments.
It includes detector output states, not only the POVM effects. It is an
upper bound, not an evaluated diamond distance. At L=8 the bound is about
0.2005, so it alone does not establish a small implementation error on the
scale of the statistical margins below.

This construction uses the energy-shift method of
[Aberg (2014), sections B.1-B.4](https://arxiv.org/html/1304.1060v3).
It makes no claim to a new general measurement-dilation principle.

## 3. Include the Reference's Free Evolution

An energy reference prepared at time zero changes phase while waiting.
For a standalone readout its limiting detector Kraus operators are

$$
M_j(t)=e^{-iH_Dt}M_je^{iH_Dt}.
$$

Increasing L does not remove this deterministic rotation. The timing
qualification is explicit in
[Aberg, section B.3](https://arxiv.org/html/1304.1060v3#A2.SS3).

Now retain the same finite reference and replace M_j by K_j in the two
fixed effective jumps of Appendix D. Keep H_FD+H_R throughout and use
the same initial detector, clock, two blank registers, rate and horizon.
The constant hazard remains an algebraic consequence of completeness.
The exponential law and instantaneous writes are still effective inputs.

Since H_D+H_R commutes with both K_j and
H_phi+g Phi(h)Z, its joint free evolution factors out of every trajectory
and disappears upon tracing the final detector/reference. Thus the
appropriate ideal benchmark has **Omega_eff=0 in its reduced detector
propagator**. The physical energy gap Omega remains nonzero.

This is a change of readout specification, not an equivalence between this
experiment and the paper's fixed-phase experiment at Omega>0.

## 4. Exact Shared-Reference Identity

There is no reset of the reference after the first tick. For each trajectory
with initial detector index b and final index a, the ladder shifts telescope:

$$
(e_b-e_c)+(e_c-e_a)=e_b-e_a.
$$

The intervening field evolution is diagonal in detector Z and does not
shift the reference. Upon tracing the final detector, interference between
initial indices b,d acquires the factor
<S^(e_d-e_a) chi_L | S^(e_b-e_a) chi_L>. It is 1 for b=d and c_L otherwise.
The supported shifts never meet an edge sector.

Consequently the entire 21-outcome archive, including unfinished runs,
equals that of the Omega_eff=0 ideal instrument with initial detector state

$$
\rho_D^{(L)}=(I+c_LX)/2.
$$

This identity is for the retained record probabilities. It is not equality
of the final joint quantum states, absence of reference backaction, or a
claim of costless catalytic reuse.

For the two marginal POVMs the Appendix D computation then gives

$$
A_j^{(L)}=\frac{q_1}{4}I+
 \frac{c_L}{4}(v_{jx}C_1^{(0)}+v_{jy}S_1^{(0)}),
$$
$$
B_k^{(L)}=\frac{q_2}{4}I+
 \frac{c_L}{12}(v_{kx}C_2^{(0)}+v_{ky}S_2^{(0)}).
$$

The superscript (0) means that the time-dependent factor e^(i Omega t)
is absent. The missing-event effects are unchanged.

For every L>=2, c_L>0, and the same equal-source witness pairs work with
their target gaps scaled by c_L. For an energy-dephased reference, c=0
and both marginal POVMs are scalar. The latter does not assert that the
entire joint archive is field-independent.

At the analytic conditional level, the continuum independence argument in
Appendix D is unaffected by removing its nonvanishing scalar phase.
Thus it also applies to this co-rotating benchmark. The following finite
numbers are not continuum resource bounds or a numerical continuum proof.

## 5. Finite Calculation and Error Budget

Keep the published three-level surrogate without parameter optimization:
H_F=diag(0,0.9,2.2), the same Q, g=0.35, Omega=0.8, gamma=0.7,
and T=1.3. All 21 archive outcomes and both five-outcome marginals are used.
Witness pairs are calculated once at the ideal co-rotating limit and then
held fixed for every reference length.

Both witness pairs lie in this three-dimensional space with spectral
free-energy cap 2.2. Their largest mean energies are about 1.0394 and
1.0363 in the surrogate's units. This is not a laboratory preparation
protocol or a bound for the continuum field.

| Coherent support L | Reference dimension | Mean reference energy / Omega | Lower bound d(B given A) | Lower bound d(A given B) |
| --- | --- | --- | --- | --- |
| 2 | 6 | 2.5 | 0.000087661 | 0.000482482 |
| 4 | 8 | 3.5 | 0.000141839 | 0.000780672 |
| 8 | 12 | 5.5 | 0.000164749 | 0.000906769 |
| 16 | 20 | 9.5 | 0.000172337 | 0.000948533 |
| Ideal co-rotating limit | Unbounded limit | Not finite | 0.000175322 | 0.000964963 |

These are witness lower bounds for the full preparation class, and attain
the corresponding optimum on each exact equal-source pair. They are not
optimized global distances. The larger reference approaches a finite
margin; it does not amplify the signal without bound.

For L=8, an additional archive error below approximately 0.00008237
uniformly on the common four witness preparations is a sufficient
condition for preserving both directions. This is a conservative
sufficient error budget, not a necessary threshold or measured hardware
accuracy. The finite-reference effect has already been included in the
benchmark and is not counted a second time as an arbitrary error.

For contrast, the ideal co-rotating and original fixed-phase archives
differ by about **0.0680** in total variation on the surrogate's free
ground-state input. Thus the phase mismatch is not negligible at these
parameters and is not removed as L grows.

Checks in [check.py](check.py), recorded in [results.json](results.json):

- Initial-phase labelled-isometry norm agrees with the formula.
- Exact finite Kraus completeness and bare-energy commutators.
- Explicit full-ladder trajectory calculation at L=2,4,8, including free
  reference evolution, agrees with the shared-reference identity below
  4e-16 in the aggregate Frobenius comparison.
- An incoherent reference gives scalar first and second marginals.
- Independent parameterized calculation reproduces the released archive.
- Quadrature refinement, archive normalization, positive witness states,
  both directed witnesses, and a matching constant-postprocessor upper
  bound on each witness pair.

These are floating-point diagnostics without interval-certified roundoff.
They are not Lean-checked. The operator arguments above and separate
[review record](review.md) state the scope beyond those diagnostics.

Run with Python and NumPy:

```sh
python3 -B research/v030/run_checks.py --timeout 300
```

## 6. Remaining Physical Accounting

The known supplied resources are a phase-aligned coherent detector,
one finite reference with the energy shown above, a prepared clock, and
two pure blank five-state registers. The register labels can be energy
degenerate. Their purity, preparation, readout and eventual reblanking
are still resources. The construction does not furnish a cyclic memory
engine or an indefinite supply of independently repeatable runs.

In particular,

$$
[H_{FD}+H_R,I_\phi\otimes K_j]
 =g\Phi(h)\otimes[Z\otimes I_R,K_j]\ne0.
$$

A bare-energy-conserving dilation therefore does not pay the
field-dependent interaction-energy change. This is not a universal
conservation-law no-go: a time-independent writer can conserve its full
energy, including its interaction terms. That writer has not been supplied.

The next physical task would specify reservoir state/spectrum, writer
couplings, finite write duration, reverse events, memory retention and
phase resources. Its labelled archive error must be bounded with the
field coupling left on. Engineering K_j directly into an effective
Lindblad operator does not perform that derivation.

The relevant conservation/asymmetry boundary is supported by
[Mohammady, Miyadera and Loveridge (2023)](https://arxiv.org/html/2110.11705v3).
The autonomous-detector construction of
[Schwarzhans et al.](https://arxiv.org/html/2508.16375) is an example of
explicit thermal resources and detector performance, not a realization
of this four-label instrument.

The useful next question is therefore: **can a justified microscopic
writer approximate this explicitly declared rotating benchmark within a
positive operational margin, while accounting for the full interaction
energy?** An alternative is to derive and budget a phase-compensation
mechanism for the original fixed-phase target. Neither is solved here.

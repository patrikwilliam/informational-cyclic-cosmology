# Carrier Mathematical Review

> Historical bounded AI review of the working-source snapshots identified
> below, including its dated correction recheck. Not external peer review,
> formal certification, or endorsement of the relocated/edited package.
> Only this notice and Markdown link destinations were changed in this copy.
> Links navigate to packaged counterparts; quoted line numbers refer to the
> historical source, not current line anchors. Original hashes and verdicts
> are preserved. See [publication context](../README.md#review-provenance)
> and [copy provenance](../source-provenance.json).

4 November 2026. Dedicated skeptical mathematical review of the one-write
construction. This is an AI assessment, not external peer review or a formal
proof-assistant certificate. The report's prior "Established" verdict was not
taken as a premise. Only this review file was written.

## Findings, By Severity

### P2: The Operator-Norm Integral Claim Is Not Justified

**Location:** [report.md, lines 29-36](report.md),
especially line 36.

A bounded commutator does not, by itself, establish that the displayed
triangular integral exists as an operator-norm Riemann or operator-valued
Bochner integral. Strongly continuous unitary groups with unbounded generators
need not be operator-norm continuous. The word "therefore" asserts too much.

For a concrete warning, let K=P^2/(2m). The strongly continuous, norm-bounded
integrand exp(-isK) has a strong integral on [0,T]. Its equal-mesh right-endpoint
Riemann sums do not converge to that integral in operator norm: at spectral
value k=2*pi*n/T, the n-point sum has multiplier T, whereas the integral has
multiplier zero. Continuity of the multipliers gives the same essential-supremum
lower bound. This refutes the general boundedness-to-norm-integrability
inference, **not** the carrier's error estimate; it is not a proof that this
particular triangular integral fails to be norm integrable.

**Repair:** use strong integrals on the common H^2 domain, bound each vector
integral uniformly, and extend by density. The explicit repair in Checked
Step 2 below proves exactly the claimed C*lambda*T_w^2/2 operator-norm bound.
No larger error constant, momentum cutoff, or new physical assumption is
needed. Suggested replacement for the last sentence of line 36:

> The commutator identity and Duhamel comparison hold as strong vector
> integrals on H^2; their uniform norm estimate extends to the full Hilbert
> space and gives the stated operator-norm bound.

Thus this is a localized proof-topology correction, **not a fatal
counterexample to the conditional theorem**.

### P3: Make The Comparison Isometry's Phase Convention Explicit

**Location:** [report.md, lines 37-55](report.md),
particularly the undefined "translated Gaussian" at line 54.

After removing the scalar kinetic energy, restoring the laboratory-frame
comparison requires

\[
 \eta_T(x)=e^{-ip_0^2T/(2m)}e^{ip_0x}\phi_0(x-vT).
\]

Use eta_T tensor exp(-iT H_0) U_G on the blank input. Merely translating the
original modulated wavefunction phi(x-vT) differs by a global phase. Also
U_G acts on the blank sector as -iW, not W. These phases cancel from channels
and probabilities but cannot be silently dropped from a literal vector-norm
or isometry-norm inequality. Line 37 already signals scalar removal, so this
is an explicit-convention repair, not an established numerical failure.

### P3: The Jacob Attribution Reverses The Internal Timescale Wording

**Location:** [report.md, line 97](report.md).

"Require fast internal drift" should read "require traversal fast compared
with internal evolution," or "require negligible internal drift during the
collision." The source requires tau*Delta_Y/hbar << 1, as the report's actual
diagnostic correctly implements. This is a false verbal attribution, not a
failure of the estimates. [Jacob et al., v3, Section 2.3, condition 1](https://arxiv.org/html/2108.13369v3#S2.SS3).

**No P0/P1 mathematical defect was found in the stated finite-model
one-write bound.** The physical reader and calibrated coupling are expressly
assumed; their absence is not a contradiction of this conditional theorem.

## Checked Steps

### 1. Hilbert Spaces, Domains, And The Target

Take S=FDR of dimension 72, I=S tensor M of dimension 360, and an arbitrary
spectator E. Work on L^2(R; I tensor E); all unbounded derivatives act only on
the carrier coordinate. State explicitly m,a,v,sigma_x>0, r>=0, h>=0, a
normalized Gaussian initially uncorrelated with S and E, and M initially
blank. Uniformity concerns arbitrary S-E states, not arbitrary initial
carrier states or initial carrier-system correlations.

The finite reference includes both edge completions, so completeness holds
on all DR, not just the support of chi_8. See
[reference/README.md, lines 126-145](../../v030/reference/README.md)
and [reference/check.py, lines 72-89](../../v030/reference/check.py).
Writing P_b for the blank-sector projection, W^*W=P_b, W^2=0, and WW^* is
an orthogonal projection perpendicular to P_b. Consequently G^2=P_b+WW^*,
G^3=G, ||G||=1, and exp(-i*pi*G/2)P_b=-iW. This verifies the intended
finite-reference labelled dilation without replacing it by a detector-only
infinite-reference target.

H_0 is a bounded self-adjoint internal matrix acting trivially on M and the
carrier. The fixed matrices are at
[reference/check.py, lines 23-26 and 39-40](../../v030/reference/check.py).
The profile f and f' match zero at both support endpoints. Hence f is C^1
and W^{2,infinity}; its weak second derivative has bounded jumps but no
delta functions. K+fG and H=K+H_0+fG are self-adjoint on H^2 by bounded
self-adjoint perturbation and are lower bounded for each fixed parameter
choice. H_0 and exp(-isH_0) preserve H^2. These facts establish the domain
conditions needed below; this argument does not extend automatically to an
unbounded continuum field Hamiltonian.

### 2. Product Comparison With Strong Integrals

For zeta in H^2, set S(s)=exp(-isH_0)exp(-isH_c) and
F(s)=exp[-i(T-s)H]S(s)zeta. Strong differentiation on the invariant domain gives

\[
 F'(s)=i e^{-i(T-s)H}[H_c,e^{-isH_0}]e^{-isH_c}\zeta.
\]

Because H_0 acts only internally,

\[
 [H_c,e^{-isH_0}]=f(X)[G,e^{-isH_0}],\qquad
 \|[H_c,e^{-isH_0}]\|\le\lambda s\|[H_0,G]\|.
\]

The latter commutator identity uses only a bounded internal generator, so its
internal integral is norm continuous. The outer integral above is a strong
vector integral. Unitarity gives ||F(T)-F(0)|| <= lambda*C*T^2*||zeta||/2.
Density then gives the full operator-norm inequality in
[report.md, lines 28-36](report.md).
This does not require an operator norm for K or for [K,f]. The supplied
bound C<=2g||Q|| follows from bare-energy commutation and ||G||=||Z||=1.

For primary-source context on vector-level product-formula integration,
see Becker, Galke, van Luijk and Salzmann, Lemma 2.1, equation (2.2) and
footnote 3; the calculation above supplies the particular bound rather than
assuming a general theorem covers it.
[Convergence Rates for the Trotter Splitting for Unbounded Operators](https://link.springer.com/article/10.1007/s10208-025-09730-w).

### 3. Momentum Shift And H^2 Preservation

Multiplication by exp(ip_0 X) preserves H^2 and gives
exp(-ip_0 X)P exp(ip_0 X)=P+p_0. Thus the shifted physical operator, minus its
scalar energy, is A=P^2/(2m)+vP+fG. The Fourier multiplier P^2/(2m)+vP is
self-adjoint on H^2; adding fG is a bounded perturbation. Likewise B=vP+fG
is self-adjoint on H^1 for v>0. B need not be lower bounded because it is
only a comparison generator.

The characteristic solution and phase in
[report.md, lines 38-53](report.md)
have the correct sign and translation direction. Directly,

\[
 \Phi_s'=(f(x)-f(x-vs))/v,\qquad
 \Phi_s''=(f'(x)-f'(x-vs))/v.
\]

Nonnegativity of f gives ||Phi_s'||<=lambda/v, not 2lambda/v.
Since ||f'||<=lambda*pi/a, the stated b_2 is valid. For M_s=exp(-iPhi_s G),
M_s''=(-iPhi_s''G-(Phi_s')^2G^2)M_s. The product rule therefore gives exactly
B_2=||phi_0''||+2b_1||phi_0'||+b_1^2+b_2, with Gaussian norms
||phi_0'||=sigma_p and ||phi_0''||=sqrt(3)*sigma_p^2.

There is also sufficient continuity, not just domain membership: bounded
f' and weak f'' make s -> M_s continuous in W^{2,infinity}; translation is
strongly continuous on H^2. Thus s -> exp(-isB)(phi_0 tensor psi) is H^2
continuous and has continuous A-image. Differentiating
exp[-i(T-s)A]exp(-isB)(phi_0 tensor psi) is justified in L^2 and yields

\[
 \|(e^{-iTA}-e^{-iTB})(\phi_0\otimes\psi)\|
 \le\int_0^T \frac{\|P^2 e^{-isB}(\phi_0\otimes\psi)\|}{2m}\,ds
 \le\frac{T B_2}{2m}.
\]

All constants are independent of psi and spectator dimension. No H^3
regularity, unbounded-operator norm estimate, or small norm of P^2 is used.

### 4. Transport Tails And Half-Diamond Conversion

At T_w, the initial-coordinate interval [-2r*sigma_x,0] translates across
the whole support [0,a]. Its complement has Gaussian mass exactly 2q.
The phase is pi/2 on this interval, so the squared vector error is at most
4*(2q). This proves the tail term in
[report.md, lines 54-55](report.md).
Restoring eta_T and H_0 then gives the claimed blank-input isometry bound.

Let J and J_* be the actual and comparison isometries from S into carrier
tensor S tensor M. For any trace-class X on S plus an arbitrary spectator,

\[
 JXJ^*-J_*XJ_*^*=(J-J_*)XJ^*+J_*X(J-J_*)^*,
 \qquad \|JXJ^*-J_*XJ_*^*\|_1\le 2\epsilon_w\|X\|_1,
\]

with spectator identities understood. Carrier trace and the same label
read/dephasing channel are completely trace-norm contractive. Therefore
one half of the diamond distance is at most epsilon_w, with no extra factor
or square root. This retains FDR backaction and correlations, not merely
label probabilities. It is the elementary upper-bound direction of
[Kretschmann, Schlingemann and Werner, Theorem 1, equation (18)](https://arxiv.org/pdf/quant-ph/0605009).
The displayed elementary argument also avoids any issue about the
infinite-dimensional carrier dilation in that citation.

### 5. Holding Interval

The ordered decomposition in
[report.md, lines 59-74](report.md)
is correct: propagate the existing error with the full unitary and apply
Duhamel only to the ideal product. Its carrier at T_w is the *undispersed
comparison packet*, so its free spreading time is u, not T_w+u. Dispersion
before T_w is already charged to d_K.

For this packet the right-edge distance in standard deviations is

\[
 R(s)=\frac{r\sigma_x+vs}{\sqrt{\sigma_x^2+(\sigma_p s/m)^2}}.
\]

The squared inequality R(s)>=r reduces to
2r*sigma_x*v*s + (v^2-r^2*sigma_p^2/m^2)*s^2 >= 0. Thus p_0/sigma_p>=r
is sufficient for every s>=0. It gives Pr_free([0,a])<=q and the hold error
lambda*u*sqrt(q). The existing error is not multiplied by lambda*u.
Without that momentum-width condition the uniform q bound need not hold:
R(s) tends to p_0/sigma_p as s tends to infinity. The report states the
condition, so this is a checked hypothesis rather than an omission.

The result covers each selected read time, not continuous monitoring, a
first-passage event, or a measurement-selected stopping rule. Blank M has
zero ideal probability, hence actual blank probability <=epsilon^2.
General label TV remains bounded linearly by epsilon.

### 6. Copy Reader, Mismatch, And Conditioning

The reader at
[report.md, lines 75-76](report.md)
copies orthogonal labels, not arbitrary quantum states. Its defined action
on blank L is isometric and can be extended unitarily. Apply it to both
compared states at T_w, keep the carrier, and evolve with H tensor I_L.
The ideal copied state can be entangled across FDR-M-L, but remains a
product with the carrier. That is all the holding proof needs.

H_0 acts trivially on M and L, so every ideal branch stays in
M=j,L=j. Thus P_change annihilates the ideal state. Moreover each
P_j=|j><j|_L tensor (I-|j><j|_M) is a subprojection of P_change. Consequently

\[
 \Pr(L=j,M\ne j)\le\epsilon^2,\qquad
 \Pr(M\ne j\mid L=j)\le\min(1,\epsilon^2/p_j)
\]

for actual p_j=Pr(L=j)>0 and j=1,...,4. L's marginal is conserved after
copying. Dephasing L immediately or at the end gives the same relevant
statistics, since its dephasing commutes with all subsequent dynamics.
For immediate dephasing, use a purification retaining its environment or
linearity; one should not subtract mixed states as though they were vectors.

The denominator is essential. A normalized ideal state
sqrt(1-p)|1,1>+sqrt(p)|2,2> and perturbed state
sqrt(1-p)|1,1>+sqrt(p)|2,1>, with labels ordered L,M, have vector distance
sqrt(2p), yet conditional mismatch given L=2 is one. Hence small isometry
error alone never yields an outcome-independent conditional guarantee.
This is a counterexample to a possible strengthening, **not** to line 75,
which correctly retains p_j. The finite-ladder edge sectors also allow
zero ideal probabilities for labels 2-4, so no uniform positive outcome
floor is implicit in the model.

The assertion concerns label retention in the explicitly copied experiment.
It does not certify a material reader, arbitrary measurements at T_w,
normalized postselected quantum-state fidelity, or an observed path with
no transient mismatch at every intermediate time.

### 7. Both Scaling Families

For [report.md, lines 100-101](report.md),
take s>1 sufficiently large, r=sqrt(12 log s), and h=1. Mills' bound gives
q=O(s^-6/(log s)^(1/2)). In the first family,

- T_w=(1+0.2r)/s and lambda=pi*s.
- B_2 is constant, d_D=O(log s/s), and d_K=O(sqrt(log s)/s).
- The transport-tail error is O(s^-3/(log s)^(1/4)); the hold error is
  O(s^-2/(log s)^(1/4)).
- p_0/sigma_p=s/5 eventually exceeds r. Thus epsilon=O(log s/s).

In the second family, sigma_p=5s, p_0=s^2, and B_2=s^2 times its first-family
value. Division by m=s^2 cancels that increase. T_w, lambda, d_D, d_K, tail
and hold terms are exactly the same functions of s as in the first family.
Both have mean kinetic energy (s^2+25)/2 and kinetic standard deviation
sqrt(25s^2+625/2). Thus both energy scalings and the endpoint bound
lambda*(sqrt(q)+epsilon)^2=O((log s)^2/s) check out. The fixed-velocity
family is not defeated by a hidden uncancelled derivative term.

The cited scattering inequalities improve along both families, but are
diagnostics, not inputs substituted for the Duhamel proof. The limiting
coupling, energy and, in the second family, mass and spatial precision are
not fixed resources. No material or relativistic conclusion is drawn here.

## Remaining Scope And Evidence

Read the carrier report, check.py and results.json, the finite-reference
definition and implementation, and the original finite Kraus matrices at
[v020/check.py, lines 9-15](../../v020/check.py).
No diagnostic or simulation program was run; no installations, source-code
changes, propagation, giant matrices, new agents or release edits were used
in this review. The mathematical calculations above were independent
analytic checks.

The recorded numeric outputs at
[results.json, lines 39-57](results.json)
were read as claimed evaluations, not proofs of the operator steps. During
review, the parent supplied its separate full-matrix and exact-rational
audit. Its record at
[audit-results.json, lines 9-19](audit-results.json)
reports the upper bound 343668900021/175000000000000000 < 2e-6.
That arithmetic was not independently rerun here and does not certify
infinite-dimensional operator hypotheses. The numerical division of work
remains explicit.

The mathematical hypotheses of Miyadera's exact-switch obstruction do not
hold here: for a pure blank-input state, fG sends it into the orthogonal
outcome sector with nonzero norm because the Gaussian has nonzero support
on the interaction region. Zero initial interaction mean is not a vanishing
interaction commutator. Thus there is no exact noninteraction on the whole
past half-line. The report's qualification is consistent with the primary
statement. [Miyadera, v2, Section III, Conditions 1-2 and Theorem 1](https://arxiv.org/html/1505.03707v2#S3).

Missing material realization of G, support/recoil, the reader's energy and
purity costs, and reference/record handling across two writes remain physics
and composition questions expressly excluded at
[report.md, lines 8-9 and 108-110](report.md).
The present estimate does not transfer archive margins or establish an ICC
selector. Neither an unbounded continuum H_0 nor arbitrary carrier
preparations have been audited. No claim of tightness or an optimal resource
tradeoff is made.

Reviewed report SHA-256:
`462679b4bde642bb4528c9beac96d4f8185aa64beb9565784796af057f8b8f10`.
Carrier check.py SHA-256:
`b84f17c56af87fa38bae266c6cdc66fe4b55fcfeb4b7c13de3cae7751162fd0d`.
These identify the source snapshot, not an endorsement of later changes.

## Gate Verdict

**Mathematical disposition: the conditional one-write theorem survives this
bounded review with a necessary proof-topology correction and explicit
phase conventions.** Strong Duhamel proves the advertised operator-norm
drift bound; the H^2 orbit, half-diamond conversion, finite holding interval,
copy-reader mismatch and normalized conditional bound close under the
stated hypotheses. Both scaling families are algebraically consistent.

Do not retain line 36's stronger integral-convergence assertion as proved.
The review supplies its repair but does not edit the report. Correct the
minor Jacob timescale wording as well. No fatal counterexample to the stated
conditional estimate was found; this is not a proof that all possible
errors have been excluded.

**Extension/release gate: not granted by this review.** The separate physics
review, the independently owned scalar audit and reconciliation of these
localized corrections remain distinct gates. A physical reader, a coherent
two-write protocol and the ICC interpretation have not been certified.

## Correction Recheck, 4 November 2026

Re-read the amended report and all of audit_check.py, without running either
diagnostic. This addendum supersedes the earlier open-correction status for
the following source snapshot; the preceding review remains its audit trail.

- Report SHA-256:
  `6d481fd01290092250dbf75f3e8a699966d6be398798790f3289c47c9142c092`.
- audit_check.py SHA-256:
  `4edfca691418f2d081ab7b27a38fc9e78687435069b539591e54ecbf435fbf41`.
- Original check.py is unchanged at the hash recorded above.

**Corrections accepted.** The strong-vector integration and density argument
at [report.md, line 36](report.md)
removes the unsupported norm-integral assertion. The laboratory-frame packet
and -iW convention at
[line 54](report.md)
and the timescale wording at
[line 97](report.md)
resolve both P3 findings. Line 22 now states independent carrier preparation
and parameter signs. Lines 55 and 90 correctly distinguish mechanical
support recoil from modeled carrier exchange and exact scalar arithmetic
from the operator proof. The audit's source hashes now include the imported
v020 Kraus source at
[audit_check.py, lines 152-153](audit_check.py).

**Additional energy probe accepted conditionally.** For the specified
F=0,D=0,chi_8 input, the single write accesses only interior ladder sectors.
The tetrahedral Kraus identity sends the detector's initial Z expectation
from 1 to 1/3. F is unchanged by the write and bare DR energy commutes with
it. Therefore the target internal-energy change is
g*Q_00*(1/3-1)=-7/150; subsequent H_0 evolution preserves that expectation.
The channel estimate gives an internal-energy error at most Delta*epsilon
with Delta<=12.71, using spectral diameter rather than twice the bandwidth.
Since the initial interaction mean is zero, uninterrupted total-energy
conservation then gives exactly

\[
 |\Delta\langle K\rangle-7/150|
 \le 12.71\epsilon+\lambda(\sqrt q+\epsilon)^2.
\]

This validates the new argument at
[report.md, line 111](report.md)
and the sign, center and radius implemented at
[audit_check.py, lines 54-79](audit_check.py).
The finite-energy Gaussian lies in D(H), preserved by the autonomous
propagator, so this conservation step does not assume continuity of the
unbounded kinetic observable under trace-distance approximation. It applies
throughout the stated read interval without an inserted reader. Decimal
endpoints remain approximate displays of the exact rational bounds; the
requested JSON and diagnostic reruns remain the parent's responsibility.

**Recheck verdict:** no new mathematical issue found in these changes; the
three original findings are closed for this snapshot. The conditional
one-write mathematics remains supported. No extension, physical-reader
certificate, two-write result or external peer-review status follows.

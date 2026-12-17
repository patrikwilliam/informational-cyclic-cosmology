# Writer-Reader Mathematical Review

> Historical bounded AI review of the working-source snapshots identified
> below, including its dated integration recheck. Not external peer review,
> formal certification, or endorsement of the relocated/edited package.
> Only this notice and Markdown link destinations were changed in this copy.
> Links navigate to packaged counterparts; quoted line numbers refer to the
> historical source, not current line anchors. Original hashes and verdicts
> are preserved. See [publication context](../README.md#review-provenance)
> and [copy provenance](../source-provenance.json).

4 November 2026. Dedicated adversarial analytic review of the one-carrier,
one-write, energy-bearing-reader construction. **This is an AI assessment,
not external peer review or a formal proof-assistant certificate.** Only
this review file was written; the parent owns all numerical execution.

## Findings First

**No actionable mathematical error found in the reviewed construction.**
The noncommuting transport derivatives, strong-Duhamel comparisons, drift
maximum, gate ordering and phases, half-diamond conversion, finite holding
bound, conditional mismatch estimate, and conservation-based energy bound
close under the stated hypotheses. No correction to their constants or to
the carrier-depletion sign is required by this review.

The conclusion is conditional on the specified finite internal system,
exact calibrated couplings, independent Gaussian carrier and pure blanks,
disjoint supports, and the holding hypothesis `p_0/sigma_p >= r`. It is
uniform over FDR inputs and spectators, not over arbitrary carrier states,
nonblank registers, or an unbounded field Hamiltonian. The target is the
finite-reference instrument, not an infinite-reference detector instrument.

The previous carrier review's strong-integral and comparison-phase repairs
are present here. Its earlier findings are not outstanding reader defects.
The supplied preparation, anchored geometry, coupling realizability and
terminal classical interface are explicit model boundaries, not mathematical
counterexamples. No physical implementation, universal measurement cost,
two-write/archive result, relativistic locality or ICC selector is certified.

The latest read README includes the scalar/energy tables and verification
details. The updated check uses the literal `Omega Z/2` energy convention.
Source hashes below identify this review's snapshot. The separately proposed
terminal-dephasing ledger is assessed explicitly in Section 8.

## 1. Exact Gates, Order And Target

At [README.md:24](README.md),
put `A_j=I_F tensor K_j` and let `P_0` project onto blank M. Completeness,
including both finite-ladder edge completions, gives

\[
 W^\dagger W=P_0,\quad W^2=0,\quad
 G^2=P_0+WW^\dagger,\quad G^3=G,\quad
 e^{-i\pi G/2}P_0=-iW.
\]

On each M=j block, J is a Pauli-X operator between L=0 and L=j and is zero
on the other L states. Hence `J^3=J`, `||J||=1`, and
`U_r |j,0> = -i |j,j>` for j>0; it is the identity on M=0. Thus

\[
 U_rU_w|\psi,0,0\rangle=-\sum_{j=1}^4 A_j\psi\otimes|j,j\rangle.
\]

The minus sign is essential to the stated vector comparison. Reversing the
order instead leaves L blank: `U_w U_r |psi,0,0> = -i sum_j A_j psi |j,0>`.
The correct and reversed outputs are orthogonal normalized vectors, giving
distance `sqrt(2)` for every normalized input. Spatial ordering cannot be
replaced by commuting the gates or exponentiating their summed areas.

After the prescribed free internal evolution and terminal L readout, the
ideal retained-FDR instrument is, for j=1,...,4,

\[
 \mathcal I_{j,t}(\rho)=e^{-itH_0}A_j\rho A_j^\dagger e^{itH_0},
 \qquad \mathcal I_{0,t}=0.
\]

The branch phase from H_L cancels here, but not from the joint comparison
vector. Tracing L dephases the *ideal copied* M labels without changing this
instrument or its nonselective FDR marginal. Exact dephasing is not asserted
for an imperfect partial reader interaction. The full physical H need not
preserve M labels because G remains present.

## 2. Domains And The Drift Maximum

For the vector-valued carrier Hilbert space, f and f' join zero continuously
at the support endpoints. Thus `V in C^1 intersect W^{2,infinity}`; its weak
second derivative has bounded jumps, not delta functions. H and H_c are
self-adjoint on H^2 and lower bounded by bounded self-adjoint perturbation
of K. Their groups preserve that domain. H_I is a bounded internal matrix
and its group preserves H^2, also with arbitrary spectator identities.

On an M=j block, `[H_L,J]` has norm `j Delta_L`; the full norm is therefore
`4 Delta_L`. Also `[H_L,G]=[H_0,J]=0`. The old commutator bound follows from
bare-DR commutation and `2g||Q|| <= 2(0.35)(1.3)=0.91`. Pointwise disjointness,
not commutation of G and J, gives

\[
 \|[H_I,V(X)]\|
 =\mathop{\mathrm{ess\,sup}}_x
   \|f_w(x)[H_0,G]+f_r(x)[H_L,J]\|
 \le\lambda\max(0.91,4\Delta_L).
\]

Consequently the maximum in [README.md:85](README.md)
is valid; adding the two constants is unnecessary. Overlapping profiles
would require a new estimate, but are not the declared model.

For zeta in H^2, strongly differentiate
`F(s)=exp[-i(T-s)H] exp[-isH_I] exp[-isH_c] zeta`. Then

\[
 F'(s)=i e^{-i(T-s)H}[H_c,e^{-isH_I}]e^{-isH_c}\zeta,
 \qquad \|[H_c,e^{-isH_I}]\|\le s\lambda C.
\]

Integrating on each vector and extending by density yields
`||exp(-iTH)-exp(-iTH_I)exp(-iTH_c)|| <= C lambda T^2/2`.
The outer integral need only be strong. No operator-norm continuity of a
kinetic propagator, bound on `[K,V]`, or unbounded-operator norm is used.

## 3. Noncommuting Endpoint Derivatives And Strong Duhamel

The definition at [README.md:99](README.md)
gives the unitary two-endpoint propagator S. Its lower-endpoint derivative
is `partial_y S(x,y)=(i/v)S(x,y)V(y)`, with multiplication on the right.
Writing `y=x-vt`, `V_x=V(x)`, `V_y=V(y)` and `S=S_t(x)` gives exactly

\[
 \begin{split}
 S_t'&=-\frac{i}{v}V_xS+\frac{i}{v}SV_y,\\
 S_t''&=-\frac{i}{v}V_x'S+\frac{i}{v}SV_y'
 -\frac{1}{v^2}V_x^2S+\frac{2}{v^2}V_xSV_y
 -\frac{1}{v^2}SV_y^2.
 \end{split}
\]

No matrices have been commuted in this identity. The two mixed terms from
the product rule have the same ordering `V_x S V_y`; they sum to the factor
2 displayed above. Therefore

\[
 \|S_t'\|_\infty\le 2\lambda/v=c_1,\qquad
 \|S_t''\|_\infty\le 2\lambda\pi/(av)+4\lambda^2/v^2=c_2.
\]

This c_2 already contains the quadratic derivative terms. Adding another
`c_1^2` would double count. The earlier single-generator improvement of a
first-derivative constant cannot simply be imported into this sequence.

There is enough regularity for the asserted Duhamel step. A is self-adjoint
on H^2 (its free Fourier multiplier is quadratic), and B on H^1. The
characteristic solution is
`zeta_t(x)=phi_0(x-vt)S_t(x)psi`. B need not be lower bounded.
The bound `||partial_t S_t||_infinity <= lambda`, uniform continuity of V
and V', and the displayed endpoint formulas imply continuity of S_t in
W^{2,infinity} with respect to t. Translation is strongly continuous on
H^2. Thus zeta_t is H^2-continuous and A zeta_t is L^2-continuous. It is also
the strongly differentiable B orbit of the initial H^2 vector.

Using `||phi_0'||=sigma_p` and `||phi_0''||=sqrt(3) sigma_p^2`,

\[
 \|P^2\zeta_t\|
 \le\sqrt3\sigma_p^2+2c_1\sigma_p+c_2=B_2.
\]

Strong differentiation of `exp[-i(T-s)A] zeta_s` is therefore legitimate,
and its integral is bounded by `integral_0^T ||P^2 zeta_s||/(2m) ds`.
This proves d_K on the prepared carrier subspace, uniformly in internal
inputs and spectators. It is not an operator-norm approximation of A by B
on all carrier states. Neither H^3 regularity nor an implicit momentum
cutoff is needed.

## 4. Traversal, Laboratory Phase And Half-Diamond

At the declared T, every initial coordinate in `[-2r sigma_x,0]` traverses
both supports. Each *velocity-normalized* profile integral is pi/2, so
`S(x,x-vT)=U_r U_w` there. The complementary Gaussian mass is 2q. Bounding
a difference of unitaries by 2 gives the vector error `2 sqrt(2q)`.

Restoring the boost yields precisely the packet at
[README.md:140](README.md):

\[
 \eta_T(x)=e^{-ip_0^2T/(2m)}e^{ip_0x}\phi_0(x-vT).
\]

Together with the minus sign in U_*, this fixes a consistent vector phase.
The comparison internal vector is `exp(-iTH_I) U_* |psi,0,0>`: it does not
silently shift the target gate time to an encounter time. The drift bound
charges the entire preparation-to-end interval T.

Let E_t and E_{*,t} be actual and ideal blank-input isometries, retaining the
carrier and both registers. A uniform bound `||E_t-E_{*,t}|| <= e` implies,
also with any spectator and trace-class X,

\[
 \|E_tXE_t^\dagger-E_{*,t}XE_{*,t}^\dagger\|_1
 \le 2e\|X\|_1.
\]

This follows by splitting the difference into two terms with one
`E_t-E_{*,t}` factor each. Common carrier tracing and terminal readout are
CPTP contractions. Hence the labelled-channel **half**-diamond error is
at most e, not 2e or sqrt(e), with retained FDR backaction. The proof does
not postselect transmission or successful recording.

## 5. Finite Holding And Conditional Mismatch

Use `Psi_T` for the actual vector and `Psi_*` for the comparison at T.
For `U_f(u)=exp[-iu(H_I+K)]`, the ordered identity is

\[
 U(u)\Psi_T-U_f(u)\Psi_*
 =U(u)(\Psi_T-\Psi_*)+[U(u)-U_f(u)]\Psi_*.
\]

The first term stays bounded by e_w. Duhamel for the second samples only
the freely evolving ideal product. For its right-edge distance,

\[
 R(s)=\frac{r\sigma_x+vs}{\sqrt{\sigma_x^2+(\sigma_p s/m)^2}},\quad
 R(s)\ge r
 \iff 2r\sigma_xvs+(v^2-r^2\sigma_p^2/m^2)s^2\ge0.
\]

The stated momentum condition ensures this for s>=0. Both supports are
to the left of b, so their *union*, without a factor of two, has free
probability at most q. Thus the extra norm error is at most
`lambda u sqrt(q)`, giving the advertised e for 0<=u<=h. There is no
`lambda h e_w` penalty. The free spreading time here is u, not T+u;
dispersion before T has already been charged to d_K.

Each blank projector and the mismatch projector annihilates the ideal
output, also after free H_I evolution. Projection of the vector difference
therefore gives probability at most e^2. For an actual p_j>0,

\[
 \Pr(L=j,M\ne j)\le e^2,\qquad
 \Pr(M\ne j\mid L=j)\le\min(1,e^2/p_j).
\]

Purification gives the same statements for mixed or spectator-entangled
inputs. The denominator must be the actual read probability; it cannot be
removed for rare outcomes. General label TV error is only bounded by e.
These are endpoint statistics for each chosen time, not a monitored path,
first-passage assertion, conditional quantum-state fidelity, or a permanent
record theorem. Unlike the previous assumed isolated copy, L dephasing
cannot generally be moved to an earlier time through the remaining J
interaction. The candidate correctly inserts no such intermediate channel.

## 6. Energy Conservation And The Concrete Probe

The Gaussian lies in D(H)=H^2, preserved by the autonomous evolution.
Because `K=H-H_I-V` with the latter two operators bounded, its evolved
mean remains finite. Total-energy conservation therefore gives the balance
in [README.md:182](README.md)
without continuity assumptions for an unbounded observable.

The initial interaction mean is zero because G maps blank M to orthogonal
labels and J annihilates it. This is not exact interaction-free preparation.
For the spatial union projection Pi, `V=Pi V Pi` and `||V||<=lambda`.
Joint-vector comparison gives

\[
 \|\Pi\Psi_t\|\le\sqrt q+e,\qquad
 |\langle V\rangle_t|\le\lambda(\sqrt q+e)^2.
\]

Consequently the endpoint interaction term is retained, not set to zero.
The same estimate applies separately to V_w and V_r using their support
projections.

For the stated F=0,D=0,chi_8 probe, only interior charge sectors occur.
The tetrahedral channel changes the detector's Z expectation from 1 to
1/3, leaves F unchanged at the gate, and preserves bare D+R energy. Hence

\[
 \Delta\langle H_0\rangle_*=-2gQ_{00}/3=-7/150.
\]

The ordered z coordinates are `(1,-1,-1,1)/sqrt(3)`. Thus
`p_j=(1+v_{j,z})/4`, `sum_j j v_{j,z}=0`, and the reader mean is
`sum_j j p_j=5/2` for Delta_L=1. The ideal total internal gain is 184/75.
Subsequent free H_I evolution preserves both H_0 and H_L expectations.

The spectral-diameter bound is
`diam(H_I) <= 2.2 + 9.6 + 0.91 + 4 = 16.71`. For a bounded self-adjoint
observable O, trace distance at most e bounds its expectation difference
by `diam(O) e`, by subtracting its spectral midpoint. Applying this to H_I
and H_L and then using exact actual energy conservation proves

\[
 |\Delta\langle K\rangle+184/75|
 \le16.71e+\lambda(\sqrt q+e)^2,\qquad
 |\langle H_L\rangle-5/2|\le4e.
\]

The sign describes carrier depletion, unlike the earlier writer-only
probe. There is no extra factor of two in the spectral-diameter estimate.
No subtraction of kinetic means near 5e15, and no trace-distance bound on
K itself, is involved. The result is for this probe and uninterrupted
evolution up to the endpoint, not an input-independent energy price.

## 7. Parent Diagnostics And Scalar Point

Read [check.py](check.py)
and [results.json](results.json)
without running them. At the fixed point the analytic derivative expression
reduces to `B_2=25 sqrt(3)+20 pi+6 pi^2 < 166`. The source's rational caps
`sqrt(q)<43/10^18`, `2 sqrt(2q)<12/10^17` and `pi<22/7` are consistent with
`q<1.8e-33`. Its positive Taylor lower bound for exp(72) and Mills estimate
provide a rational way to verify that tail cap.

The stored parent scalar upper bound is
`1107475000021/175000000000000000`, approximately `6.32842857155e-6`, below
6.33e-6. Its formula uses the same d_D, d_K, tail and holding terms proved
above. The stored energy interval is approximately
`[-2.466025912519,-2.440640754148]`; its exact rational endpoints, not those
rounded displays, define the enclosure. It is conditional on the analytic
bounds, not a continuum-propagation measurement. The interval is strictly
negative, so the bound establishes depletion for the probe.

The parent records eleven interior and two edge sectors with largest block
150, correct phase/order and commutators, the ideal energy probe, and four
spatial finite-difference diagnostics. Those finite checks corroborate the
algebra but cannot prove uniform endpoint derivative bounds, domain
invariance or strong Duhamel. The proofs above do not rely on their sampled
derivatives or diagnostic commutator norms. No numerical run was reproduced.

The updated source subtracts `Omega/2` times identity from the integer
charge Hamiltonian in both the sector model and energy probe. This matches
the literal `Omega Z/2` convention and cannot change commutators, spectral
diameters or energy differences. The recorded source hashes match the
current README, check and imported finite-model sources.

## 8. Proposed Terminal Dephasing Ledger

The parent's proposed additional statement is mathematically correct for
the ideal nonselective pinching channel with quantum L retained. Let
`D_L(rho)=sum_l P_l rho P_l`, with l=0,...,4 and P_l the L energy-basis
projectors. Its dual fixes K, H_0, H_L and V_w, while

\[
 \mathcal D_L^*(V_r)=0,\qquad
 \mathcal D_L^*(H)=H-V_r.
\]

Every term of J is off-diagonal in L; G acts identically on L. Hence, for
the pre-read endpoint state rho_t,

\[
 \langle H\rangle_{\mathcal D_L(\rho_t)}-\langle H\rangle_{\rho_t}
 =-\langle V_r\rangle_{\rho_t},\qquad
 |\langle V_r\rangle_{\rho_t}|\le E_{V,\max}.
\]

The L projectors commute with K and preserve its domain, so this mean-energy
identity also holds with the unbounded kinetic term. It concerns the
nonselective mean, not each selected outcome. It accounts for an ideal
channel's state-energy change, not the work, heat or total cost of a
physical amplifier. Uninterrupted conservation must not be extended across
that inserted operation without this jump. It is an endpoint operation;
no claim that it commutes with subsequent interacting evolution follows.

## Scope, Provenance And Verdict

The review independently checked the analytic argument and finite-matrix
definitions, and read parent diagnostics as source/evidence only. No Python
or diagnostic program, propagation solver, installation, new agent, release
edit or source-code edit was performed. External prior-art attributions and
originality were not re-audited. The review is bounded, not a guarantee that
every possible error has been excluded.

SHA-256 snapshots actually read:

- [reader/README.md](README.md):
  `579bc470185f73922f1713d2988f727ce0a9fb116150400da75fb5ea60def41f`
- [reader/check.py](check.py):
  `43d99c2938662dbb6e2214584b78b7b72507356c7476d3ad7a7ca8df169fd4e0`
- [reader/results.json](results.json):
  `451fa0ac7a7b2061ca28568029b6e5bc238ffc8c2e7782bb4ccfee593ea2c06f`
- [carrier/report.md](../carrier/report.md):
  `6d481fd01290092250dbf75f3e8a699966d6be398798790f3289c47c9142c092`
- [carrier/mathematical-review.md](../carrier/mathematical-review.md):
  `defa23e1fc54aff265fd6143e7976aa4c7e0ccf2763bcad7b8afe70bd67cc6c5`
- [carrier/check.py](../carrier/check.py):
  `b84f17c56af87fa38bae266c6cdc66fe4b55fcfeb4b7c13de3cae7751162fd0d`
- [reference/check.py](../../v030/reference/check.py):
  `45cb14037d1e48e9428a76930ae2a56ce04ccc16ef644d8603e33a86971d6de2`
- [v020/check.py](../../v020/check.py):
  `7866cabaa9473c75d1714190a23dd6e005998b3e1c999d7d59c2d32d113c921e`

**Verdict:** the conditional one-carrier writer-reader analytic estimate
survives this adversarial review, including finite-time full-instrument
accuracy and the probe's conservation-based energy bounds. The proposed
terminal-dephasing mean-energy ledger also survives with the scope above.
This is an AI mathematical assessment of these snapshots, not a formal
certificate, material-reader validation, or permission to transfer released
archive margins or enlarge the claim to two writes.

## Post-Integration Recheck, 4 November 2026

**No new mathematical finding. Integration accepted within the existing
conditional scope.** This bounded recheck covers the terminal-pointer
subsection at [README.md:227](README.md),
its scalar-table entry, the new diagnostic source/results, and the review
attribution at [README.md:352](README.md).
It is not a second complete proof audit or a numerical rerun.

The integrated statement matches Section 8 above: all five L projectors
are included; the dual fixes K, H_0, H_L and V_w and annihilates V_r.
The signed nonselective jump is therefore exactly `-<V_r>`, bounded in
absolute value by E_V,max. Domain preservation handles K. Its unchanged
nonselective K and H_L means preserve their pre-read bounds without an
extra energy penalty. The text correctly excludes outcome-conditioned
bounds, physical amplifier costs and moving the dephasing earlier through
the interacting evolution. The added table entry is an upper bound, not
a claim that the jump equals the bound or has a fixed sign.

At [check.py:126](check.py),
the modulo-five mask pinches the last tensor factor L, as intended.
The fixed-operator and annihilation checks match the stated dual identities.
For reader coefficient one, M=1 and L=(|0> +/- |1>)/sqrt(2) give <J>=+/-1,
so the checked jumps are -/+1. These are diagnostic vectors, not a claim
about the actual propagated endpoint state. The stored residuals are zero
for both dual tests and approximately 2.22e-16 for the signed-jump test.
These are parent-reported finite diagnostics, not a check of unbounded K
or of the continuum propagator.

The appended attribution accurately represents this mathematical review.
The physics review's terminal-dephasing account and verdict also support
its attribution; that file was consulted only for this consistency check.
The README retains the conditional, non-formal, AI-assessment qualifications
and does not promote the result to an irreversible latch, complete apparatus
or two-write result. No expanded endorsement follows from this addendum.

SHA-256 snapshots read for this addendum; the README/check hashes agree with
results.json:

- [reader/README.md](README.md):
  `70a9cf4023fc099ac747aa3c6445e5172fac2350cf544ce02a4b72e7e4050c89`
- [reader/check.py](check.py):
  `334637329c478956b4ed0166e66cb6fb58a16b5b4c19f3e42d6844f041eeac67`
- [reader/results.json](results.json):
  `3cc38fe83131c18ea05c6eb91e050f73045a2313533c2904907975ddb673e683`
- [reader/physics-review.md](physics-review.md):
  `838e3a12342ac715203807e79c425d430ebb228a09933cb3c48b6d8886990c24`

This closes the earlier "proposed" integration status, while retaining the
prior hashes as an audit trail. Only this review was amended; no diagnostic
program was run and no source or release artifact was edited. The verdict
remains an AI assessment, not formal certification or external peer review.

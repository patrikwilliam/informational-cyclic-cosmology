# One Carrier, A Writer And An Energy-Bearing Reader

4 November 2026. v0.3.1 research supplement, pending the parent's final package
review; not a release archive. Only publication context, run instructions and
navigation changed from the working source. Mathematical content and scope
are retained; see [copy provenance](../source-provenance.json). The copied
reviews are historical bounded AI source assessments, not approval of this
relocated package.
This extends the [audited single writer](../carrier/report.md). It adds no
second carrier, second write, Poisson schedule or ICC selector.

## Status And Target

The candidate replaces the instantaneous M-to-L copy assumption with a
second spatially activated Hamiltonian coupling. The same moving carrier
traverses both regions. The target is the full labelled instrument with
retained FDR output, not just agreement of label probabilities. A finite
reader Hamiltonian makes its energy uptake explicit.

The construction remains calibrated: its couplings, spatial ordering,
incoming packet and pure registers are supplied. It is a finite-register
measurement model on fixed external geometry, not a material engineering
design or a fully costed preparation/reset cycle. Reading the final pointer
statistics is still the terminal measurement interface; no irreversible
macroscopic amplification or continuous observer is modeled.

## 1. Fixed Hamiltonian And Resources

Keep F, D, all 12 R levels, the five-state writer M, and the finite-reference
Kraus operators K_j from the previous report. H_0=H_FDR acts trivially on M
and on a new five-state reader L. Both M and L start in basis state 0; the
other labels are j=1,...,4. M has zero bare Hamiltonian. Choose

\[
 H_L=\Delta_L\sum_{j=1}^4 j|j\rangle\langle j|_L,\qquad
 J=\sum_{j=1}^4 |j\rangle\langle j|_M\otimes
       (|j\rangle\langle0|+|0\rangle\langle j|)_L.
\]

Here Delta_L>0. J is Hermitian, ||J||=1, J^3=J. It commutes with every
writer-label projector and with H_0, but not with H_L:
||[H_L,J]||=4 Delta_L. Extend the old G=W+W^dagger by identity on L.
G and J do not commute. The desired ordered gate is

\[
 U_* = U_r U_w,\quad U_w=e^{-i\pi G/2},\quad U_r=e^{-i\pi J/2},
 \qquad
 U_*|\psi,0,0\rangle=-\sum_{j=1}^4 (I_F\otimes K_j)|\psi\rangle
                                     |j,j\rangle_{ML}.
\]

U_r leaves M=0 unchanged; for j>0 it takes |j,0> to -i|j,j>.
It copies orthogonal labels, not arbitrary quantum states. The common phase
minus sign in U_* is retained in vector comparisons.

For a>0 and gap d>0 set b=2a+d, define f(x)=lambda sin^2(pi x/a) on [0,a]
and zero elsewhere, with lambda=pi v/a and v>0. Use disjoint profiles
f_w(x)=f(x), f_r(x)=f(x-a-d). The physical Hamiltonian is

\[
 H=H_I+K+V(X),\quad H_I=H_0+H_L,\quad K=P^2/(2m),
 \qquad V(x)=f_w(x)G+f_r(x)J.
\]

Both profiles are present from preparation onwards; no timed switch or
intermediate copy channel is inserted. Their supports are [0,a] and
[a+d,2a+d]. Disjointness gives ||V(x)||<=lambda and
||V'(x)||<=lambda pi/a. The potential is C1 with bounded weak second
derivative; H is lower bounded and self-adjoint on H^2 by bounded
perturbation. The fixed supports are external geometry. They need not
conserve carrier momentum; their own recoil and preparation are not modeled.

Take the same independent minimum-uncertainty Gaussian carrier centered at
-r sigma_x, mean momentum p_0=mv, sigma_p=1/(2 sigma_x), with m,sigma_x>0
and r>=0. FDR may be arbitrarily entangled with spectators, but the carrier
and the two pure blanks are initially independent of them. No R reset or
fresh-reference assumption is needed for the bound. The released chi_8 is
used only for the concrete energy probe below.

Declare T=(b+2r sigma_x)/v and a finite holding interval 0<=u<=h.
The target at T+u is exp[-i(T+u)H_I] U_* on blank M,L: both ideal gates
are referenced to time zero. Preparation-to-interaction latency and actual
internal evolution during both encounters are charged to the error, not
removed by a change of clock origin.

## 2. Finite-Time Bound For The Noncommuting Sequence

### Internal Drift

Let H_c=K+V and C=max(0.91,4 Delta_L). The old bound is
||[H_0,G]||<=0.91; [H_L,G]=[H_0,J]=0. Since the supports are disjoint,

\[
 \|[H_I,V]\|\le\lambda C,\qquad
 \|e^{-iTH}-e^{-iTH_I}e^{-iTH_c}\|\le d_D=C\lambda T^2/2.
\]

Use strong vector Duhamel integrals on H^2 and then density, as in the
audited writer. In particular, ||[H_c,e^{-isH_I}]||<=s lambda C.
No operator-norm continuity of the kinetic propagator is assumed.

### Quadratic Versus Linear Transport

After the momentum boost and removal of scalar p_0^2/(2m), compare
A=vP+P^2/(2m)+V(X) with the auxiliary B=vP+V(X). Define the spatially
ordered internal propagator S(x,y) by

\[
 \partial_x S(x,y)=-iV(x)S(x,y)/v,\quad S(y,y)=I,
 \qquad e^{-itB}(\phi_0\otimes\psi)(x)
       =\phi_0(x-vt)S(x,x-vt)\psi.
\]

This uses path ordering; replacing V by a scalar phase is not valid for
noncommuting G,J. For S_t(x)=S(x,x-vt), endpoint differentiation gives

\[
 S_t'=(-i/v)V(x)S_t+(i/v)S_tV(x-vt),
 \quad \|S_t'\|\le c_1=2\lambda/v,
 \quad \|S_t''\|\le c_2=2\lambda\pi/(av)+4\lambda^2/v^2.
\]

The four quadratic terms are bounded by 4 lambda^2/v^2; this c_2 already
bounds the full second derivative of S_t, so no additional c_1^2 is added.
The derivatives are bounded uniformly in t. The explicit orbit is H^2
continuous, with continuous A-image, and strong Duhamel on it gives

\[
 B_2=\sqrt3\sigma_p^2+2c_1\sigma_p+c_2,\qquad d_K=TB_2/(2m).
\]

This is a state/isometry bound uniform in internal inputs and spectators,
not an operator-norm approximation of P^2 on the full carrier space.

### Tails, Phase Convention And Holding

At T every initial position y in [-2r sigma_x,0] has traversed both full
profiles in the specified order. Their areas are pi/2, giving S=U_r U_w.
The complementary Gaussian mass is 2q, q=Pr(N(0,1)>r). Thus

\[
 e_w=d_D+d_K+2\sqrt{2q}.
\]

The laboratory-frame ideal packet is
eta_T(x)=exp[-i p_0^2 T/(2m)] exp[i p_0 x] phi_0(x-vT).
Compare against eta_T tensor exp[-iT H_I] U_* psi, retaining all phases.
At later times compare to its free evolution under H_I+K, not to a second
undispersed packet. The free packet center is b+r sigma_x+vu and its width
is sqrt(sigma_x^2+(sigma_p u/m)^2). If p_0/sigma_p>=r, its probability in
the union of both supports is at most q. Propagating the existing error
unitarily and applying Duhamel only to this ideal packet gives

\[
 e= e_w+\lambda h\sqrt q.
\]

This bounds the joint isometry error and full labelled-channel half-diamond
error at each chosen read time in [T,T+h]. No physical copy or dephasing is
inserted at T. Carrier tracing and terminal L readout are common channels
in the comparison. FDR backaction and correlations are retained. Neither
transmission nor successful readout is postselected.

## 3. What Disturbance Means Here

The reader term itself commutes with each M-label projector and with H_0;
it does not flip the source label. But it deliberately correlates L with M.
Tracing L destroys coherences between distinct M labels: it is not a
nondisturbing copy of arbitrary quantum states. This is the intended
measurement disturbance. It leaves the ideal nonselective FDR marginal
and the intended conditional Kraus instrument unchanged.

The full physical H also contains the writer's residual coupling. It is
not globally nondemolition for M. The comparison above bounds the combined
writer-reader error including that residual term, even though G and J do
not commute. General label TV error is <=e, not e^2.

The ideal output has neither blank register nor a label mismatch. Therefore
each of the events M=0, L=0, and M!=L has actual probability <=e^2. Given
actual p_j=Pr(L=j)>0, Pr(M!=j | L=j)<=min(1,e^2/p_j). These are joint
endpoint statistics, not a trajectory assertion or a sequence of physical
observations. Free H_L preserves its energy-basis pointer projectors, while
residual spatial coupling is bounded only for the stated finite interval.

## 4. Energy Exchange, Including Interaction Energy

Let Delta denote final minus initial mean. For uninterrupted evolution,

\[
 \Delta\langle K\rangle+\Delta\langle H_0\rangle+
 \Delta\langle H_L\rangle+\Delta\langle V\rangle=0.
\]

Initially <V>=0: G takes the writer blank to orthogonal labels, and J
annihilates M=0. This is zero mean, not exact noninteraction on Gaussian
tails. At every chosen read time,

\[
 |\langle V\rangle|\le E_{V,\max}:=\lambda(\sqrt q+e)^2.
\]

This follows from the actual support-probability bound. V is not silently
discarded at finite endpoints. H_0 includes the always-on g Q tensor Z;
bare D+R energy conservation alone is insufficient. All H_0,H_L,V means
are bounded; K is unbounded. We infer its change from total conservation,
not from trace-distance continuity of an unbounded observable.

For Delta_L=1 and the additional probe |F=0,D=0,chi_8,0,0>, the target has

\[
 \Delta\langle H_0\rangle_*=-7/150,\quad
 \Delta\langle H_L\rangle_*=5/2,\quad
 \Delta\langle H_I\rangle_*=184/75.
\]

The lifted tetrahedral instrument has probabilities
p_j=(1+v_{j,z})/4 for this input; sum_j j v_{j,z}=0. The reader thus has
nonzero energy uptake even though the ideal source labels are preserved.
The ideal H_0 change is the previously audited -2g Q_00/3. Since the
spectral diameter of H_I is at most 12.71+4=16.71,

\[
 |\Delta\langle K\rangle+184/75|\le16.71e+E_{V,\max},\quad
 |\langle H_L\rangle-5/2|\le4e.
\]

This is a test preparation, not a released archive witness. It bounds actual
mean carrier depletion, rather than subtracting huge nearly equal floating
point kinetic means. Energy deposited in a generally mixed, correlated
register is not automatically extractable work or dissipated heat.

### Terminal Pointer Interface

For an ideal nonselective terminal read with quantum L retained, write
`D_L(rho)=sum_l P_l rho P_l`, where P_l are all five L energy-basis
projectors, including the blank. Its dual fixes K,H_0,H_L and V_w=f_w G,
but kills V_r=f_r J, which is off-diagonal in L. Thus

\[
 \langle H\rangle_{\mathcal D_L(\rho_t)}-\langle H\rangle_{\rho_t}
 =-\langle V_r\rangle_{\rho_t},\qquad
 |\Delta_{\rm terminal}\langle H\rangle|\le E_{V,\max}.
\]

This signed ensemble-mean jump must be included if that terminal channel
is inserted. It need not be zero or positive. It leaves the nonselective
K and H_L means unchanged, so their pre-read bounds survive that operation.
It is not an outcome-conditioned energy bound or a microscopic derivation
of amplifier work, heat, purity or reset cost. The projectors preserve the
kinetic domain because they act only on L. Terminal dephasing cannot in
general be moved earlier through the remaining J interaction; there is no
intermediate read in the proved evolution.

## 5. One Fixed Resource Point

Choose a=d=m=Delta_L=1, v=10^8, sigma_x=0.1, r=12, h=1. The writer profile,
incoming carrier, reference and writer parameters are unchanged; the reader
adds the region [2,3] and its five energy levels. Then b=3, T=5.4e-8,
sigma_p=5, lambda=pi*10^8, C=4. The longer path and reader energy introduce
additional error terms: the old below-2e-6 claim is not reused unchanged.

Mills' bound gives q<1.8e-33. With pi<22/7 and sqrt3<7/4, B_2<166. The
[exact rational scalar check](check.py) gives

\[
 e\le\frac{1107475000021}{175000000000000000}<6.33\times10^{-6}.
\]

| Conservative bound | Rounded display only |
| --- | ---: |
| Internal drift | 1.832915e-6 |
| Quadratic transport correction | 4.482000e-6 |
| Incomplete traversal | 1.2e-16 |
| Additional holding error | 1.351429e-8 |
| Total isometry / half-diamond bound | 6.328429e-6 |
| Blank or mismatch probability bound | 4.004901e-11 |
| Endpoint absolute interaction energy | 0.01258684 |
| Absolute mean jump from ideal terminal L pinching | 0.01258684 |

The actual probe reader mean energy lies within 4e of 2.5, approximately
[2.4999746863,2.5000253137]. Conservation bounds the carrier's actual mean
kinetic-energy change between approximately -2.4660259125 and -2.4406407541.
The [results](results.json) store exact rational endpoints for the latter;
rounded decimals here are not new certified outward enclosures. The reader
gain is partly offset by the target's small H_0 decrease. No parameter sweep
or selection of a successful input is used to establish the uniform bound;
this one input only illustrates energy accounting.
Kinetic mean remains 5e15+12.5 and its standard deviation approximately
5e8 in model units. These are not SI values or hardware-feasibility claims.

## 6. Resource And Interpretation Boundaries

- **Activation:** one prepared carrier and two fixed supports implement the
  order. There is no extra carrier, timed pulse or intermediate ideal copy.
- **Energy:** H_L is nondegenerate; reader uptake, internal change and residual
  interaction energy are charged to the carrier through conservation.
  The chosen level spacing is an explicit apparatus parameter, not a
  universal minimum measurement cost. A degenerate register has different
  bare-energy bookkeeping and would not invalidate this construction.
- **Purity and coherence:** pure M,L blanks and the incoming localized coherent
  packet are supplied. Their preparation is not a free operation inferred
  from this dynamics. R retains its finite coherence resource.
- **Geometry and calibration:** the target remains encoded in G, and the
  label-copy rule and energy basis in J,H_L. The spatial order is chosen by
  design. Finite-mass support dynamics and microscopic coupling synthesis
  remain unmodeled. Localizing the carrier couplings does not establish
  relativistic locality of all internal degrees of freedom.
- **Measurement boundary:** an orthogonal energy-basis record replaces the
  earlier assumed copy channel. Ultimate classical access is still expressed
  by terminal pointer statistics, not a modeled human or irreversible
  amplifier. Holding is finite, not a permanent record theorem.
- **Reuse:** no reblanking, bath, reset cost or second write is supplied. No
  universal Landauer price follows without specifying those operations,
  thermal conditions and accessible correlations.
- **ICC:** implementing a prescribed instrument does not independently select
  an observable algebra. No released two-record separation margin transfers
  to this one-write experiment without a separate protocol comparison.

## 7. Prior Art And Verification Boundary

[Jacob et al., Quantum scattering as a work source](https://arxiv.org/html/2108.13369v3)
provides the relevant moving-particle energy-exchange setting. Its asymptotic
approximations do not establish this finite-window, two-profile instrument
bound. The noncommuting transport calculation above is the local argument,
not a theorem attributed to that paper.

[Miyadera, Energy-Time Uncertainty Relations in Quantum Measurements](https://arxiv.org/html/1505.03707v2)
motivates including the timing apparatus in a measurement model. Its exact
past-half-line noninteraction condition is not met by these Gaussian tails;
its perfect-sharp-measurement tradeoff is not automatically a bound for this
approximate full writer-reader instrument. Approximate activation does not
contradict the exact-switch obstruction.

No originality claim is made for controlled label copying or spatially
ordered scattering gates. The bounded contribution sought here is an
explicit combined-channel and energy account for this prescribed instrument.

The [check program](check.py) and [stored results](results.json) cover exact
scalar inequalities, all eleven interior and both edge charge sectors,
the complete ideal labelled isometry, the energy probe, and four spatial
characteristic derivative checks. The 1800-dimensional internal problem is
handled in blocks of at most 150, not by discarding R edge sectors. Negative
controls confirm that reversing the interaction order fails, G and J do
not commute, and an instantaneous reader alone does not conserve bare
internal energy. Finite matrix and derivative checks use floating point.

Run from the repository root:

```sh
python3 -B research/v031/reader/check.py
```

The operator argument and physics assumptions require the separate reviews;
this program does not certify them. No continuum propagation, new archive
comparison, formal Lean proof, PDF rebuild or release update is claimed here.

## 8. Review Status And Next Boundary

The separate [mathematical review](mathematical-review.md) and
[physics review](physics-review.md) found no blocking defect within the
stated conditional construction. They also checked the terminal-dephasing
ledger, whose finite dual identities are covered by the diagnostic. These
are bounded AI-assisted assessments, not external peer review or formal
certification. Exact scalar arithmetic does not formalize the continuum
operator proof; sampled spatial derivatives do not replace it.

The implemented step is one prepared carrier, one write and one coherent
reader stage, with full-instrument error, finite retention and ensemble-mean
energy bounds. The reader interaction is reversible, not a latch. No second
carrier or write was added. Material synthesis/support, preparation/reset,
terminal amplification and the original ICC selector remain separate open
questions. Treat this as a v0.3.1 supplement pending final package review,
not a new two-write archive or a revision of the v0.3.0 archive results.

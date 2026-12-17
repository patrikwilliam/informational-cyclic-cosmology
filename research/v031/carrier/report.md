# Carrier: A Finite-Window Bound Without a Scattering Solver

4 November 2026. v0.3.1 research supplement; one write only, under the
[scoped comparison contract](../README.md#historical-integration-context).
Packaged from the reviewed working source, pending the parent's final package
review. Only publication context, run instructions and navigation changed;
the mathematical content and conditional scope are retained. The accompanying
reviews are historical bounded AI source assessments, not approval of this
relocated package. See [copy provenance](../source-provenance.json).

## Verdict

**Established:** the estimates below give a uniform finite-time isometry bound for the stated nonrelativistic Hamiltonian, hence a full labelled-channel half-diamond bound, not just label probabilities. A conservative explicit point gives error below `2e-6` throughout a read interval of length `1` in model units.
**Conditional:** this is an engineered construction assuming the exact target-encoded coupling, a prepared Gaussian, stationary interaction support, and an ideal read channel. It does not supply a physical reader or select the instrument.
**Unresolved:** physical realization/resource limits, a complete reader energy budget, two-write operation with the same R, and arrival/stopping statistics. No released archive margin is transferred here; no ICC evidence or whole-model no-go follows.

## 1. Fixed Model and Comparison

Use the released three-level F surrogate, D, all 12 R levels (`L=8`, including both edge completions), and one five-state register with `H_M=0`. Write `H_0=H_FDR tensor I_M`, keeping `g Q tensor Z` on. Set `W=sum_j (I_F tensor K_j) tensor |j><b|`, `G=W+W^dagger`; completeness gives `||G||=1`, `G^3=G`, and `U_G=exp(-i pi G/2)` writes the prescribed labelled isometry on blank M. This is a declared calibration.
In units `hbar=1`, take

\[
H=H_0+P^2/(2m)+f(X)G,\qquad
f(x)=\lambda\sin^2(\pi x/a)\,1_{[0,a]}(x),\quad \lambda=\pi v/a,\quad p_0=mv.
\]

The profile is nonnegative, compactly supported and globally C1 with bounded weak second derivative. It is time independent; no external pulse switching occurs. The anchored support does not conserve carrier momentum; mechanical support/recoil is not modeled.
Take `m,a,v,sigma_x>0`, `r,h>=0`. Prepare `phi(x) proportional to exp[-(x+r sigma_x)^2/(4 sigma_x^2)+i p_0 x]`, `sigma_p=1/(2 sigma_x)`, M blank, with this carrier initially uncorrelated with FDR and spectators. R initially has the unchanged released `chi_8` (mean energy `4.4`), but the bound is uniform over **all FDR inputs and spectator correlations**, not a fresh-reference assumption or a bound for arbitrary carrier preparations.
Define `T_w=(a+2r sigma_x)/v`, read times `t=T_w+u`, `0<=u<=h`, and `q=Pr(N(0,1)>r)`. The target is an instantaneous write at preparation time zero followed by the same free `H_0` evolution: `e^(-it H_0) U_G`. Thus preparation-to-collision latency is counted as error, not silently retimed.
Trace the carrier and read/dephase M in alphabet `{b,1,2,3,4}`; ideal blank probability is zero. Retain FDR output. No transmission/label postselection is allowed. Negative momentum is a separate audit, not an additional simultaneous sharp position-momentum readout.

## 2. Proof Order: Drift, Kinetic Curvature, Packet Tails

Let `H_c=P^2/(2m)+f(X)G` and `C=||[H_0,G]||`. Bare DR energy and `H_F` commute with G, so `C<=2g||Q||<=0.91`, using the exact row-sum bound `||Q||<=1.3`; the diagnostic value is `0.3346700646`. The total internal bandwidth obeys `Delta<=2.2+9.6+0.91=12.71`.
**First**, bounded-commutator Duhamel/product comparison gives, on the full Hilbert space,

\[
\|e^{-iT_wH}-e^{-iT_wH_0}e^{-iT_wH_c}\|
\le d_D:=C\lambda T_w^2/2.
\]

This is valid despite unbounded kinetic energy: `H_0` is bounded, commutes with kinetic energy, and `[H_0,H_c]=f[H_0,G]` is bounded. On the common invariant Sobolev `H^2` domain, strongly differentiate `e^{-i(T-s)H}e^{-isH_0}e^{-isH_c}`. Its derivative has vector norm at most `||[H_c,e^{-isH_0}]|| ||psi|| <= lambda s C ||psi||`. Integrating strongly on each vector and extending the uniform estimate by density gives the stated operator-norm bound. Operator-norm convergence of the outer integral is not assumed.
**Second**, conjugate by `exp(i p_0 X)` and remove the common scalar `p_0^2/(2m)`. With `q_op=-i partial_x`, the quadratic and linear comparison generators are `A=v q_op+q_op^2/(2m)+fG` and `B=v q_op+fG`. Only A is the physical carrier generator.
For Gaussian envelope `phi_0` and any normalized internal-plus-ancilla vector `psi`, the exact linear solution is

\[
e^{-itB}(\phi_0\otimes\psi)(x)=\phi_0(x-vt)e^{-i\Phi_t(x)G}\psi,
\quad \Phi_t(x)=v^{-1}\!\int_{x-vt}^{x}f(y)\,dy.
\]

Here `||Phi_t'||_infty<=b_1=lambda/v` (nonnegative f) and `||Phi_t''||_infty<=b_2=2lambda pi/(av)`. Since `||phi_0'||=sigma_p`, `||phi_0''||=sqrt(3) sigma_p^2`, differentiation gives, uniformly in t and psi,

\[
\|q_{op}^2e^{-itB}(\phi_0\otimes\psi)\|
\le B_2:=\sqrt3\sigma_p^2+2b_1\sigma_p+b_1^2+b_2,\qquad
d_K:=T_w B_2/(2m).
\]

Domain justification: A is self-adjoint on Sobolev `H^2(R)` and B on `H^1(R)` by bounded perturbation; the displayed linear solution preserves `H^2` because its phase has bounded first and second weak derivatives. The Gaussian is in `H^2`. Strong Duhamel on this orbit integrates `(A-B)e^{-isB}=q_op^2 e^{-isB}/(2m)` and bounds the quadratic-versus-linear **state** error by `d_K`. No bounded norm for `q_op^2` is assumed; the auxiliary B need not be lower bounded.
**Third**, at `T_w` every initial position `y in [-2r sigma_x,0]` has traversed all of `[0,a]`, so `Phi=integral f/v=pi/2`. The complementary Gaussian weight is `2q`; a difference of two unitaries has norm at most 2. Replacing the transport output by the translated Gaussian envelope times `U_G psi` therefore costs `d_tail<=2sqrt(2q)`. Restoring the momentum boost and scalar phase fixes the comparison packet as `phi_out(x)=exp[-i p_0^2 T_w/(2m)] exp[i p_0 x] phi_0(x-vT_w)` and the full comparison as `phi_out tensor e^{-iT_w H_0} U_G psi`. Keep `U_G psi=-i W psi` on blank M; these common phases matter for the vector-norm comparison even though they cancel from channels.
The resulting blank-input isometry error is `epsilon_w=d_D+d_K+2sqrt(2q)`, uniform on FDR plus ancillas. This directly bounds half-diamond error after the fixed label channel. Reflection, dispersion, carrier momentum/energy exchange and unsuccessful writes have not been removed: the physical quadratic propagator was compared before any carrier trace. Mechanical support recoil and support-induced decoherence are not modeled.

## 3. A Read Interval, Without Amplifying Existing Error

Let `U(u)=exp(-iuH)`, `U_f(u)=exp[-iu(H_0+P^2/(2m))]`, and let `Psi_*` be the ideal product output at `T_w`. For the actual output `Psi_w`, use the **ordered** decomposition

\[
U(u)\Psi_w-U_f(u)\Psi_*=
U(u)(\Psi_w-\Psi_*)+[U(u)-U_f(u)]\Psi_*.
\]

The first term stays at most `epsilon_w` by unitarity, not `lambda h epsilon_w`. Duhamel for the second term samples only the freely evolving ideal product: `||V U_f(s)Psi_*||<=lambda sqrt(Pr_free(X in [0,a]))`.
Its carrier center is `a+r sigma_x+vs` and width `sqrt(sigma_x^2+(sigma_p s/m)^2)`. If `p_0/sigma_p>=r`, its distance from the right edge in standard deviations stays at least r for every `s>=0`: squaring reduces this to a sum of nonnegative terms. Hence

\[
\sup_{0\le u\le h}\epsilon(u)\le\epsilon_w+\lambda h\sqrt q=: \epsilon.
\]

This bounds the joint isometry and labelled-channel half-diamond error at **any chosen read time in the interval**; it is not a continuum of nondisturbing physical observations. General label-distribution TV error is linear, `<=epsilon`, not `epsilon^2`.
For a projector P with zero probability on the comparison state, `||P Psi_actual||<=epsilon`, hence its probability is `<=epsilon^2`. This applies to blank M. It does not apply to a general nonzero-probability label or arbitrary distributional error.
**Conditional retention semantics:** assume at `T_w` an ideal copy isometry `C_read: |j>_M|b>_L -> |j>_M|j>_L`, `j=b,1,...,4`, with isolated register L. Defer dephasing L until the final read (equivalently dephase immediately, since subsequent H acts trivially on L). Apply the same decomposition after `C_read`, whose norm is one. The projector `P_change=sum_{j=1}^4 |j><j|_L tensor (I_M-|j><j|_M)` has zero ideal probability, so the **joint** record-change probability is `<=epsilon^2`. Given actual first-read probability `p_j>0`, `Pr(later M!=j | L=j)<=min(1,epsilon^2/p_j)`. Rare outcomes require this denominator; there is no input-independent conditional claim without a lower bound on `p_j`.
`C_read` and final label readout are assumed channels, not supplied autonomous devices. Their purity, coupling, disturbance and energy are not included in the writer certificate.

## 4. One Explicit Finite Point and Energy Endpoints

Take `(m,a,v,sigma_x,r,h)=(1,1,10^8,0.1,12,1)`. These are **nonrelativistic model units**, not SI values or a physical-speed claim. Then `sigma_p=5`, `lambda=pi*10^8`, `T_w=3.4e-8`.

| Contribution | Conservative-bound evaluation |
| --- | ---: |
| Drift, using C<=0.91 | 1.652415e-7 |
| Quadratic kinetic correction | 1.773542e-6 |
| Incomplete-transport tails | 1.192135e-16 |
| Additional hold error, h=1 | 1.324129e-8 |
| Uniform isometry / half-diamond upper bound | 1.952025e-6 |

This is not merely an asymptotic inference: Mills' inequality gives `q<exp(-72)/(12sqrt(2pi))<1.8e-33`. With `B_2<105`, `pi<22/7`, `C<=0.91`, the displayed finite bound is **strictly below 2e-6** without trusting numerical scattering or the diagnostic matrix norm. The original `check.py` is floating-point corroboration. The separate [audit_check.py](audit_check.py) verifies conservative scalar inequalities with exact rational arithmetic, giving `epsilon <= 343668900021/175000000000000000 < 2e-6` (approximately `1.963823e-6`). This scalar certificate assumes the analytic operator bounds; it is not a formal proof of them or a propagation simulation.
Carrier mean kinetic energy and standard deviation are exactly `(p_0^2+sigma_p^2)/(2m)` and `sqrt(p_0^2 sigma_p^2+sigma_p^4/2)/m`: here `5e15+12.5` and approximately `5e8`. Initial position/phase preparation and a pure blank are additional resources. The JSON mean rounds at this scale.
For uninterrupted autonomous evolution, conservation is exactly `Delta<H_0>+Delta<P^2/(2m)>+Delta<fG>=0`, including the always-on QZ inside `H_0`. Initially `<fG>=0` because M is blank, but `||fG Psi_in||<=lambda sqrt(q)` is nonzero: zero mean does not imply decoupling.
Throughout the read interval the actual probability in the coupling support is at most `(sqrt(q)+epsilon)^2`, by projecting the joint state comparison. Therefore `|<fG>|<=lambda(sqrt(q)+epsilon)^2<1.26e-3` (evaluated bound `1.1971e-3`). This term cannot be discarded as exactly zero; state-norm proximity also does not bound the unbounded kinetic-energy expectation by itself. An inserted read channel may exchange interaction energy; the preceding isolated balance does not price that reader.

## 5. Compatible Requirements, Not a Hidden Fixed-Resource Limit

[Jacob et al., v3, Section 2.3 and Sections 3.1.1-3.1.2](https://arxiv.org/html/2108.13369v3) require passage fast compared with internal evolution, kinetic energy well above the potential, semiclassical spatial variation, and for a pure Gaussian `p_0 >> sigma_p >> Delta/v`. Their scattering operator is asymptotic; these regime statements alone provide no finite-window diamond certificate. The direct estimate above supplies a different, conservative finite-window comparison.
Here pulse area is exactly `lambda a/(2v)=pi/2`; increasing v at fixed coupling would fail. At the explicit point `Delta a/v<=1.271e-7`, `lambda/E_0=6.284e-8`, and `p_0(a/pi)=3.18e7`, where `a/pi` is a profile-variation scale. Relative momentum width is `5e-8`; maximum pair-recoil scale relative to width is conservatively `2Delta/(v sigma_p)<=5.084e-8`. On the 12-sigma momentum band, the straight-flight pulse-area deviation is below `9.425e-7`. These diagnostics are not additional independent error terms; the quadratic comparison already covers them.
For a separate reflection audit at a finite read time, `Pr(P<0)<=(sqrt(q_p)+epsilon)^2`, with `q_p=Pr(N(0,1)<-p_0/sigma_p)`. This is a backward-momentum bound, not an evaluated asymptotic reflection coefficient; reflected outcomes are never discarded.
An explicit consistent family fixes `m=a=1`, `sigma_x=0.1`, `h=1`, lets `v=s -> infinity`, and takes `r=sqrt(12 log s)`. Then `epsilon=O(log(s)/s)`, kinetic mean `O(s^2)`, kinetic spread `O(s)`, coupling `O(s)`, and the endpoint interaction-energy bound is `O(log(s)^2/s)`. All listed scattering regime ratios improve. Thus no resource-scaling conflict appears **within this model**; accuracy is not free.
Large velocity is not essential algebraically: `(v,a,m,sigma_x)=(1,1/s,s^2,0.1/s)` gives the same time/error/energy scaling at fixed model velocity, instead requiring increasing mass and spatial precision. Neither family establishes material feasibility or a relativistic implementation.
[Miyadera v2, Section III, Conditions 1-2 and Theorem 1](https://arxiv.org/html/1505.03707v2) excludes exact interaction-free evolution for every input on an entire past half-line followed by nontrivial interaction under a lower-bounded total H. **Excluded under stated assumptions:** that exact-switch idealization. Our bounded localized V and finite initial Gaussian tails do not satisfy it, and no such switch is claimed.

## 6. Bounded Test, Remaining Assumption, Next Gate

[check.py](check.py) verifies the finite ladder identities (largest matrix 120), evaluates the commutator in one representative 30-dimensional interior block, and evaluates exactly one scalar resource point. [results.json](results.json) records hashes and output; no propagation, scattering solver, sweep, installation, release edit or two-write simulation was performed.
Run from the repository root: `python3 -B research/v031/carrier/check.py`.
**Strongest result:** a finite-window analytic one-write certificate for the declared calibrated model, with an explicit assumed-reader retention test and retained interaction-energy endpoints. It is stronger than compatible asymptotic inequalities, but narrower than a resource-accounted apparatus.
**Missing assumption:** realizability of the exact localized G coupling and Gaussian resources, plus a physically accounted reader; old-memory isolation and fresh-carrier scheduling remain needed for two writes. R itself must remain unreset, and a new schedule cannot inherit the random-event archive.
**Dedicated review:** the separate [mathematical review](mathematical-review.md) and [physics review](physics-review.md) found no fatal defect in the conditional one-write claim. Their corrections above concern strong-integral justification, explicit comparison phases, support-recoil scope and the source's timescale wording. These are bounded AI reviews, not external peer review or Lean certification. The [audit results](audit-results.json) add exact scalar checks and floating-point checks of all eleven interior charge sectors and both edges (largest matrix 360).
**Energy audit:** for the additional probe `|F=0,D=0,chi_8,blank>`, not a released witness preparation, the target changes internal energy by `-2g Q_00/3=-7/150`. Bounded internal bandwidth and the endpoint interaction bound give `|Delta<K>-7/150| <= 12.71 epsilon + lambda(sqrt(q)+epsilon)^2` under uninterrupted evolution. The exact scalar audit encloses the carrier's mean gain between approximately `0.0454296` and `0.0479037`, without subtracting floating-point kinetic means near `5e15`. This uses energy conservation, not continuity of an unbounded observable under trace-distance error, and does not include an inserted reader's costs.
**Next gate, not performed:** specify one resource/holding budget and a physical reader with its own coupling, disturbance and energy balance before adding a second carrier. A two-write protocol must retain the same R, both records and all residual couplings; its schedule and archive comparison require their own proof. A later propagation calculation could test tightness, but is not needed to substitute for the present analytic audit.

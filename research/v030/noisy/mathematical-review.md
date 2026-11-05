# Mathematical review: bounded noisy-clock inspection

Date: 3 November 2026. Internal AI-assisted mathematical and code review.
This is not independent human peer review, formal verification, interval
certification, a hardware validation, or a literature/novelty certification.

## Verdict and findings

**Conditional pass for the stated finite-inspection model.** No blocking
error was found in the trajectory weights, complete POVM, input-independent
failure probabilities, coupling bound, or fixed-pair witness argument.
The current check passes and reproduces the recorded results. The noisy
experiment tests clock occupancy at a fixed inspection time; it is not a
first-passage stopping protocol when the terminal state can reopen.

No outstanding findings remain.

- **Resolved [P3]: independent dense-generator construction.**
  `clock_exponential_check` now assembles each downward, upward and killing
  entry directly from the declared rates, without `Clock.apply`. Inspection
  confirms the column convention, suppressed top-boundary upward rate and
  terminal leakage rate. The rerun passes with independently assembled
  dense scaled-Taylor propagation agreeing with uniformization.

The earlier upward-rounded strict hazard cutoff has been corrected in the
current note: `1.4273e-5` is below the computed `1.4273765583270563e-5`.
The explicit `sqrt(lambda)` leakage-jump amplitude is also correct. Neither
is an outstanding finding.

## Reviewed inputs and execution

Read the integrated note and current `check.py`, the autonomous stopping
note and code, and the reference-instrument note and relevant code. The
earlier generated-algebra diagnostic was inspected, not rerun.

The final section 2 preparation paragraph matches the reviewed physical
product-state and initialized-register assumptions. Code and result hashes
are unchanged from the passing rerun; no additional rerun was needed.

Reviewed snapshot SHA-256 values:

```text
check.py:
61569d895421ea93a2866556c057b13c7a2baaa22b289e2f3746b86aa02a7ddc
INTEGRATED-NOTE.md:
d5a11aff1d2948f663c64de6c7a92061186418aff3cd0934b31b737ad047e7af
results.json:
4a417672192968ca162708df74e55a507dcc1696d07b9cd44c10cfd6a5ba80f2
```

Executed from the repository root:

```sh
/Users/pwp/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 -B working-notes/v030-bounded-readiness-2026-11-03/check.py
```

Exit code 0; status `passed`; final review run about 2.28 seconds. No output
file was requested and bytecode writing was disabled. Its parsed result
matches `results.json` exactly after excluding `elapsed_seconds`.
The default system `python3` lacks NumPy; the bundled interpreter was used.
Only this review file was written by the reviewer.

## Trajectory weights and normalization

With column convention, the off-diagonal generator entries are
`Q_C[n-1,n]=kappa` for `n>0` and `Q_C[n+1,n]=u` for `n<N`.
The diagonal is minus the actual exit rate. Reflection here means
suppression of upward transitions at the top, not an extra downward jump.
`Clock.apply` implements these entries and their transpose correctly.

The joint clock/count populations obey

\[
\dot x_0=(Q_C-B)x_0,\qquad
\dot x_1=(Q_C-B)x_1+Bx_0,\qquad
\dot x_2=Q_Cx_2+Bx_1,
\]

with initial data `(e_N,0,0)`. Their sum obeys `dot x=Q_C x`.
Variation of constants therefore gives exactly the proposed `w0`, `w1`,
and ordered `w2` integrals, including `Q_C` after the second event.
Using `Q_C-B` there would incorrectly penalize a forbidden third event.
The two insertions of `B` already contain both event-rate factors.

For each fixed time or ordered time pair, summing the labelled quantum
trajectory effects gives the identity, by unitarity and
`sum_j M_j^dagger M_j=I`. The omitted final unitary after the last write
cancels in `K^dagger K`; the quantum state itself need not stop evolving.
The partial-trace expression for the field effect is positive: partial
trace cyclicity on the detector equates it to the expression with
`sqrt(rho_D)` on both sides of `K^dagger K`.

Consequently, with `p_ready=e_0^T exp(Q_C D)e_N`,

\[
w_0+\int_0^D w_1(t)\,dt+
\int_{0<t_1<t_2<D}w_2(t_1,t_2)\,dt_1dt_2=p_{\rm ready},
\qquad \sum_{a=1}^{21}E_a=p_{\rm ready}I.
\]

Adding `(1-p_ready)I` gives a normalized 22-outcome POVM. Multiplication
by `exp(-eta D)` and addition of the erased effect gives a normalized
23-outcome POVM. Both seven-outcome marginal maps retain the two failure
outcomes. Erasure taking precedence over unfinished is explicitly modeled.

Input independence follows from quantum instrument completeness and
clock-only transitions, not from independence of the clock and archive
at the final time. Correlations between clock history and labels are
allowed. No division by readiness or survival probabilities occurs.
Partial archives are coarsened, not statistically postselected away.

The shared-reference identity remains applicable trajectory by trajectory:
the same reference is used for at most two writes, its shifts telescope,
and the clock only changes scalar trajectory weights. Reopening the gate
does not require a reference reset or replacement of `c_L` by `c_L^2`.
This is an identity of record statistics, not final joint quantum states.

## Coupling, units, and witnesses

Use common downward transitions, active detector events and conditional
labels until a fault. Independent dominating Poisson clocks for upward
attempts, terminal leakage and erasure have combined rate
`a=u+gamma*lambda+eta`. Suppression at the top or outside the leaky terminal
sector can only reduce the probability of an actual fault. Before the
first fault, normalized quantum trajectories agree as well as clock paths.
Thus the finite-inspection archive TV error is at most `1-exp(-aD)`,
uniformly over field input states for the declared initial apparatus state.

The ideal finite-inspection archive differs from the ideal eventual archive
by exactly `s_N(D)` in TV for every field state: successful label masses
are submasses of the eventual distribution, and the complementary mass
is assigned to the new unfinished label. This proves the stated clipped
union bound. A tighter optional bound from the same independent dominating
clocks is

\[
\epsilon\le 1-(1-s_N(D))e^{-aD}.
\]

The weaker bound used in the code is valid. Its becoming large does not
prove a large actual error or failure of separation.

`r` and `lambda` are dimensionless ratios. `kappa`, `u`, `gamma` and `eta`
have units of inverse model time, so `aD` is dimensionless. The leakage
jump multiplier must be `sqrt(lambda)`, as now stated. Setting the joint
sweep's numerical values equal does not make `eta` a dimensionless noise
percentage. The draft correctly disclaims laboratory calibration and an
unjustified temperature interpretation of `r`.

For a fixed pair, the witness is
`Delta=max(0,(TV(target_pair)-TV(source_pair))/2)`. If each state incurs
archive TV error at most `epsilon`, each pairwise marginal TV changes by
at most `2*epsilon`; hence `Delta` drops by at most `2*epsilon`. The raw
unhalved TV difference can drop by `4*epsilon`. There is no factor-of-two
error in the draft or implementation.

The witness pairs are obtained from the original co-rotating benchmark
before the fault loop and are not optimized again for noisy cases.
Their union is one common four-state preparation set. Positive pair bounds
are lower bounds on the directed deficiencies on that set, not evaluations
of optimal deficiencies over all states. Source-pair distinguishability is
subtracted rather than assumed to remain zero. An inconclusive old witness
is neither a simulation construction nor a no-go result.

Independent recognized erasure multiplies all pairwise distinguishability
by `exp(-eta D)`, giving the stated exact scaling of these witnesses. This
does not establish the same equality for arbitrary noise channels or for
optimized multi-state deficiencies.

## Numerical evidence and limitations

The fresh run gives:

| Quantity | Result |
| --- | --- |
| Ideal finite-inspection directed bounds | `8.147001426159922e-5`, `6.809565624212567e-4` |
| Joint `1e-3` direct bounds | `6.19861540193334e-5`, `6.467171922321527e-4` |
| Joint `1e-2` direct bounds | `0`, `3.534327575275373e-4` |
| Joint `1e-7` conservative bounds | `6.05382505779065e-5`, `6.600056004898477e-4` |
| Largest grid normalization residual | `6.074852294585713e-15` |
| Ideal unfinished-probability residual | `3.246595548146323e-15` |
| Quadrature `56x32` versus `72x44`, joint `1e-3` | `3.6667509108272685e-16` |
| Fully leaky gate factorization residual | `5.6743241049158044e-15` |
| Recognized erasure witness-scaling residual | `6.098637220230962e-19` |
| Uniformization versus dense scaled Taylor | `1.3331809375313547e-14` |

All grid positivity and witness-bound assertions passed, including the new
joint `1e-3` regression bounds `Delta_BA>5e-5` and `Delta_AB>5e-4`. These
checks support, but do not formally certify, the positive margins.

The uniformization rate dominates each actual exit-plus-killing rate.
Therefore `I+(Q_C-B)/nu` is nonnegative and column-substochastic; its
Poisson series preserves positivity without renormalizing killed mass.
The returned exponential Chernoff expression bounds the omitted Poisson
tail in exact arithmetic. Standard uniformization is described in
[Ward Whitt, Continuous-Time Markov Chains, Section 3.4](https://www.columbia.edu/~ww2040/Whitt_CTMCnotes121312.pdf);
the sub-Markov case follows by adding a cemetery state for killing.

That tail is not an end-to-end quadrature or floating-point error bound.
Quadrature refinement is checked at one joint-noise point, not every grid
point. The dense comparison covers one killed-generator parameter choice
and selected forward/backward vectors, not all matrices and parameters.
Numerical TV comparisons cover the four witnesses; uniformity over all
field states comes from the analytic coupling, not that finite sample.

The recurrence starts with `exp(-nu*t)` and is appropriate for this bounded
grid. It is not a general large-time solver: sufficiently large `nu*t`
can underflow that starting weight and invalidate the recurrence. No
infinite-delay or arbitrarily large-noise numerical claim should use this
implementation without a suitably scaled Poisson evaluation.

## Asymptotic counterexamples and scope

The following analytical checks support the note's finite-window limits;
they are not additional numerical sweeps:

- With `r>0`, the finite clock is irreducible and has stationary weights
  `pi_n=r^n/sum_{j=0}^N r^j`. Long-delay readiness tends to `pi_0<1`, not
  certainty of completion. Without erasure the resulting unfinished mass
  alone gives archive TV at least `1-pi_0` relative to an eventual ideal
  archive having no failure label.
- With `gamma>0`, either `r>0` or terminal leakage `lambda>0` permits two
  events eventually almost surely. The noisy no-event and one-event
  masses then vanish as the delay grows, unlike the ideal stopped archive.
  This rules out identifying unlimited delayed readout with ideal stopping;
  it does not rule out positive finite-window statistical witnesses.
- If `eta>0`, erased probability tends to one, so both fixed-pair witnesses
  vanish and archive TV to the unerased eventual ideal tends to one.
- At fixed `0<r<1`, the reflected clock's mean first-hit time from `N` is
  `N/[kappa*(1-r)] - r*(1-r^N)/[kappa*(1-r)^2]`. With `kappa=N/T`, its
  large-`N` limit is `T/(1-r)`, not `T`. This is consistent with the note's
  warning that `T` is a calibration parameter under reverse transitions.
- At `D=2T`, the proposed union-bound exponent is
  `2*N*r + 2*T*(gamma*lambda+eta)`. Making that certificate vanish requires
  corresponding rate scaling; `N*r -> 0` is sufficient in conjunction
  with vanishing leakage and erasure. It is not a necessary-condition
  theorem for convergence of the actual archive.

Both measurements are classical marginals of one complete archive and
therefore jointly measurable. Mutual non-simulability by postprocessing
does not imply incompatibility or different generated algebras. The earlier
commutant results concern the original fixed-phase and deterministic-horizon
shared-reference examples; they are numerical evidence, not new algebra
certificates for every noisy-clock case.

The draft appropriately avoids a universal noise threshold, a microscopic
writer or reservoir derivation, a continuum extension, a gravitational
clock construction, and an ICC entropy or algebra-selection conclusion.
Those are separate questions not answered by this conditional finite model.

# Can a local reader use the sign before it can learn the count?

10 December 2026. Finite follow-up to the [registered-click reader](registered-click-reader.md).
The question is about the information available **by the local action event**,
not the time at which an archive is read afterward.

**Decision.** Delaying the counter output alone does not protect a continuously
readable last-sign pointer. One local bit, "have both signs appeared?", can
already restore the full generated input qubit algebra. This bit misses every
same-sign double registration. A receiver that encounters the slot only once,
after both probes, is a different architecture; it can avoid this leak under
an explicit channel condition below. We have not established that condition
in hardware.

## One local record, no clock or count wire

Keep the exchange source, fixed analyzer and at-most-two-probe supply from the
preceding note. Fix the hardware before the run. The signed pointer starts
blank and holds its last registered sign on loss. Two initially clear local
latches remember whether the positive or negative level has ever been present.
The reader uses only the last sign $m$ and the AND of the two latch outputs,
$f$. Neither timestamps nor a registration strobe nor a counter are inputs.
A blank sets neither latch. The reader need not see transitions between two
equal signs. No run is rejected; latches are reset between, never within, runs.

This is a fixed classical reader of resolved levels, not an extra measurement
on the quantum source. For a hardware analogue two sections of the
[TI SN74LS279A set/reset latch](https://www.ti.com/product/SN74LS279A)
can retain the two assertions on distinct active-low sign lines. This requires
clean mutually exclusive sign levels, sufficient pulse width, noninvasive
fanout, and enough settling time to use both outputs. A component data sheet
does not establish the end-to-end delay, error rate or availability of those
lines in any particular detector. If the reader arrives only at the end, or
the first level cannot set a latch in time, this implementation does not apply.

## What that bit measures

As before let $A,B,C$ denote the unconditional probabilities of recording only
the first, only the second, or both probes. $L=1-A-B-C$ includes no probes
and all missed registrations. Use the same state- and sign-independent omission
model, without false signs. Write $G_{ab}$ for the ideal joint effect of
successive signs $a,b\in\{-1,1\}$, and $Q_{j,b}=(I+bD_j)/2$ for the
corresponding single-probe marginals; the second includes the nonselective
first collision. The complete local POVM is:

| Output | Effect |
|---|---|
| $(0,\mathrm{blank})$ | $LI$ |
| $(0,b)$ | $A Q_{1,b}+B Q_{2,b}+C G_{bb}$ |
| $(1,b)$ | $C G_{-b,b}$ |

These effects sum to $I$. Unlike a noisy copy of the exact count, this bit
depends on the signs themselves. No independence assumption on the two ideal
signs is needed: the identity $b\,1_{a\ne b}=(b-a)/2$ gives the signed
effect for $f=1$ directly from the two marginals. If $v_j$ is the Bloch
vector of $D_j$, the vectors of the total signed effect and its $f=1$ part are

$$
u=A v_1+(B+C)v_2,\qquad w_1=C(v_2-v_1)/2.
$$

With $w_0=u-w_1$, their two-dimensional determinant is

$$
\det(w_0,w_1)=\tfrac12 C(A+B+C)\det(v_1,v_2).
$$

Thus whenever $C>0$ and the two exchange axes are nonparallel, the signed
effects do not commute. The generated algebra is $M_2$, even though this
fixed reader does not implement every qubit measurement. This is a sufficient
test; a zero value of this particular minor is not a general exclusion theorem.
If the reported flag has false- and true-positive probabilities $a_0,a_1$
conditional only on $f$, the minor is multiplied by $a_1-a_0$. An arbitrarily
weak reliable correlation can matter to an *exact* algebra; the useful finite
sample signal need not be large. This noise result does not cover arbitrary
timing-, duration- or sign-dependent faults.

Two controls make the distinction operational:

- With exactly two probes and perfect registration the count is constant, yet
  the last sign and the both-signs flag recover the first sign: it was the
  last sign if $f=0$, and its opposite if $f=1$. The leak is about retained
  history, not just predicting a variable count.
- With two probes, $\eta=1/2$ and $\theta=\pi/4$, $A=B=C=1/4$. The input
  pair pointing along $\pm n$, $n=(1,-3,0)/\sqrt{10}$, has identical final
  sign laws. With $f$ retained the total variation distance is **at least**
  $|w_0\cdot n|+|w_1\cdot n|=3/(8\sqrt{10})$ (about 0.119). In each flag
  bin the signed score is bounded by one; the triangle inequality gives
  this lower bound without assuming that the flag itself is uninformative.

## What causality does and does not buy

Let $R$ be the event at which the receiver has *acted*, not merely the
nominal trigger time. For a specified remote counter, a sufficient way to
exclude a message originating there by $R$ in a common laboratory frame is
$t_R^{\max}<t_{\rm emit}^{\min}+d_{\min}/c$, using hard bounds on the
earliest information-bearing emission and distance. An exact exclusion does
not follow from a mean delay, a long cable, or an unverified timing percentile.
The inequality says nothing about an earlier copy at the source, sign edges,
pulse arrival time or the reader's own latches. If either probe can change
the correct final sign with everything else fixed, a single output event
guaranteed correct on those alternatives must be causally reachable from
both relevant interventions. That permits, but does not force, history leakage.
See the [earlier causal-support check](../../research/v031/access/causal/README.md).

**Conditional positive control.** Fix a receiver that cannot see the earlier
update, and send a single symbol (including an explicit blank) in one fixed
frame after the batch. Let $s$ be a complete history and $R$ now denote the
receiver's complete accessible transcript through its action. A sufficient
condition for sign-only access is a fixed channel
$P(R\mid s,\rho)=K(R\mid m(s))$ for every allowed history and input.
An ideal noiseless framed symbol satisfies it; taking $R=m$ permits an
immediate fixed sign-dependent action. It need not make $m$ statistically
independent of the count. It means there is no *additional* history available
at fixed $m$. For a quantum receiver the analogous sufficient condition is
the same accessible output state for each history with the same $m$. Equal
statistics on a chosen wire are insufficient if other local modes or earlier
records are readable. The independence here is an interface assumption, not
a consequence of remote-counter separation. With the sign preserved and a
nonzero signed axis the finite model then has one abelian sign algebra, not
an autonomous selection of a subsystem.

**Bench decision before another simulation.** Drive the proposed actual
interface with matched histories yielding the same last sign: e.g. one
positive registration, two positives, and negative then positive. Include
the sign-reversed cases and blank controls. Fix the action deadline, monitor
from before the first update, and compare the actual local output, timing,
and any retained state by that deadline. Injecting known histories is an
interface calibration, not filtering the quantum trials. Reproducible
history dependence rules out the stated sign-only channel; to establish
algebra growth use the nonzero minor on calibrated source inputs as in the
preceding note. Finite null data bound sensitivity, not exact equality.
Do not treat this architecture as causal protection without an independent
account of the frame, other signal paths and worst-case timing.

The [one-late-sample calculation](late-sample.md) applies the matched-history
test to a settling output capacitor and a separately initialized sampler.

Run the amplitude and truth-table checks with
`python3 -B working-notes/exchange-memory-2026-11-29/test_sign_history.py -v`.
No hardware measurement, Lean certificate or cosmological consequence is claimed.

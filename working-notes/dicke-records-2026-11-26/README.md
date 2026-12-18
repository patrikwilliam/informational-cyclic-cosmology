# One counter, two records: the two-emitter Dicke cascade

26 November 2026. Working calculation for a possible v0.4.0, not a release or
an experimental result. The record comparison below is our deduction from a
standard model; no novelty claim is made for the cascade or counting law.

**Finding.** With ideal direct counting, the entire record up to the first
click is blind on a natural two-dimensional source space, but the complete
record measures its population observable. Ordinary independent photon loss
removes this exact change of algebra at every positive efficiency below one.
The full record still distinguishes the inputs strictly better. Dead time
after a faithfully recorded first click does not have the same effect as a
first photon silently lost in transit.

## 1. Fix the experiment before comparing records

Two identical emitters radiate collectively into one broadband counting
channel with $L=\sqrt{\gamma}(\sigma_1^-+\sigma_2^-)$, in the resonant
interaction picture, with no drive, Hamiltonian mixing, independent decay
channels, feedback, phase reference, frequency labels or dark counts. The
reader registers times, not field amplitudes. These are physical assumptions,
not consequences of ICC. The collective-decay and quantum-jump model is
described by [Holzinger et al.](https://arxiv.org/abs/2503.10463v3).
[Mlynek et al.](https://arxiv.org/abs/1412.2392) demonstrated two-emitter
superradiance using emitted power and field tomography, not this exact
comparison of registered records.

Let $E=|ee\rangle$, $S=(|eg\rangle+|ge\rangle)/\sqrt2$, and $G=|gg\rangle$.
Work on the input space $C=\operatorname{span}\{E,S\}$: the entire nonzero
rate eigenspace of $L^\dagger L$ for two ideal emitters. In units of
$\lambda=2\gamma$, the jump is $J=|S\rangle\langle E|+|G\rangle\langle S|$.
It has unit rate on $C$ and zero rate on $G$. The dark antisymmetric state
is not an allowed input. On the full atomic Hilbert space a first click is
already informative about whether the source was dark.

Fix the deadline $T>0$, and write $x=\lambda T$, $u=\lambda t_1$,
$v=\lambda t_2$. The apparatus records the *entire* run once. Compare:

- **First record:** the first registered timestamp, or the single null symbol
  if nothing was registered by $T$. It does not say whether there was another
  click after the first.
- **Full record:** null, exactly one registered timestamp $u$, or both
  registered timestamps $u<v$. No run is rejected. A count-only record strips
  the timestamps but retains zero, one and two.

This is event order, not an exactly blind open interval of laboratory time:
two emissions can occur before any positive deadline. No other protocols
(for example, homodyne detection) are ruled out by this fixed-readout test.

## 2. Ideal instrument for every state, not just two preparations

Write $K(s)=\exp(-sJ^\dagger J/2)$ for no emission over dimensionless
duration $s$. For the three exclusive histories the Kraus operators are
$K(x)$, $K(x-u)JK(u)$, and $K(x-v)JK(v-u)JK(u)$. Restrict their squared
norm operators to $C$. With $P=|E\rangle\langle E|$, $Q=I_C-P$, the
effects, as masses or densities in the dimensionless times, are:

| Entire record by $x$ | Effect on the initial state |
|---|---|
| Null | $e^{-x}I_C$ |
| Exactly one at $u$ | $e^{-x}P+e^{-u}Q$ |
| Exactly two at $u,v$ | $e^{-v}P$ |

For instance one jump sends $E$ to $S$ and $S$ to $G$, which are
orthogonal. This is why the off-diagonal element of *any* input density
matrix drops out; we did not dephase the input as an assumption. The
effects sum/integrate to $I_C$. Marginalizing the second timestamp adds
$(e^{-u}-e^{-x})P$ to the one-click density, giving $e^{-u}I_C$ for the
first timestamp. Its null effect is also scalar.

Set $F_1(x)=1-e^{-x}$, $F_2(x)=1-(1+x)e^{-x}$. The two-click effect is
$F_2(x)P$, nonzero for every $x>0$. Hence the generated **input effect
algebras** are exactly $\mathbb C I_C$ and $\operatorname{span}\{P,Q\}$.
Finite-time counting implements an unsharp measurement of $P$, not all
projectors in that algebra at will. No relative phase is measured. The
global algebra and the controls never change.

## 3. Independent unflagged loss

Independently register each emitted photon with probability $\eta$; put
$q=1-\eta$. Unregistered photons still change the atoms. This is the usual
Bernoulli photodetection model, not a claim that every detector follows it
([photocounting with finite efficiency](https://arxiv.org/abs/quant-ph/0607052)).
Thinning the ideal histories gives the table below. For any initial state
$\rho$ the law is $p$ times column $E$ plus $(1-p)$ times column $S$, where
$p=\operatorname{Tr}(\rho P)$, including for coherent or mixed inputs.

| Registered observation | Initially $E$ | Initially $S$ |
|---|---|---|
| Null by $x$ | $1-\eta F_1(x)-\eta q F_2(x)$ | $1-\eta F_1(x)$ |
| Exactly one at $u$ | $\eta^2e^{-x}+\eta q(1+u)e^{-u}$ | $\eta e^{-u}$ |
| Exactly two at $u<v$ | $\eta^2e^{-v}$ | $0$ |
| First timestamp at $u$, irrespective of later clicks | $\eta e^{-u}+\eta q\,u e^{-u}$ | $\eta e^{-u}$ |

The last row is a **marginal**, not a fourth exclusive outcome. Its extra
term is precisely the second photon registered after the first was missed.
At $0<\eta<1$ both record algebras are now the same diagonal algebra.
At $\eta=0$ both are scalar. This discontinuity in *exact* algebra at unit
efficiency need not correspond to an appreciable operational leak.

### How much information? An exact comparison including timestamps

Use total variation (TV) for the input pair $E,S$: the largest difference
in probability of any event in the specified record. For arbitrary input
pairs multiply the distances below by $|p-p'|$. Thus $E,S$ are also the
maximizing pair. For the first timestamp the entire positive difference is
in finite clicks and the negative mass in the null outcome. Integrating the
table gives

$$
D_{\rm first}=\eta q F_2(x),\qquad
D_{\rm counts}=\max(\eta q,\eta^2)F_2(x).
$$

For the full time-stamped record, the two-click density difference is
nonnegative. The exactly-one difference has the sign of
$h(u)=\eta(e^{u-x}-1)+qu$. For $0<\eta\le1$ this is strictly increasing;
let $r$ be its unique zero in $(0,x]$. Adding the negative part of the
one-click density to the null deficit gives

$$
D_{\rm full}=D_{\rm first}
 +\eta\int_0^r e^{-u}\,[\eta(1-e^{u-x})-qu]\,du .
$$

The added integral is strictly positive for $x>0,\ \eta>0$. Thus there is
no input-independent classical postprocessing of the first record that can
simulate the full one: TV cannot increase under such processing. Conversely
forgetting later clicks gives the first record. This strict statistical
ordering survives even where the two generated algebras coincide. Counting
alone misses some of the difference: for $\eta\le1/2$ its TV for this pair
equals first-record TV, but full-timestamp TV is still larger.

At one mean waiting time ($x=1$):

| Registration efficiency | First timestamp | Count only | All timestamps |
|---:|---:|---:|---:|
| 100% | 0 | 0.264241 | 0.264241 |
| 99% | 0.002616 | 0.258983 | 0.259001 |
| 90% | 0.023782 | 0.214035 | 0.215803 |
| 50% | 0.066060 | 0.066060 | 0.096444 |

These are model predictions, not measured efficiencies or error bars. At
infinite deadline the independent-loss first-record TV tends to $\eta q$,
not zero; at zero deadline all records are empty.

## 4. Which missed photons actually break first-record blindness?

Couple the two input cases to the *same* first emission time and the same
detector randomness. The $E$ case adds a second emission after another
independent exponential waiting time; the $S$ case does not. Assume a causal
reader that only silently deletes photons, emits no false clicks, and whose
pre-first-emission state and response do not depend on which source was
prepared. Accepted photons are registered at their emission times (a common
fixed delay is immaterial with a shifted deadline). Its only output is the
registered timestamps. Then:

- If the first emission is registered, both first records are identical.
- If the first emission is missed, the $S$ record is null. Only the $E$
  record can acquire a first timestamp from the second emission.

Thus the $E$ first-record law gains a **positive measure** on timestamps and
loses exactly that much null mass. Its TV from the $S$ law is **exactly the
probability, under $E$, of silently missing emission one and registering
emission two by the deadline**. There is no cancellation by changing timing
weights. Together with positive probability of recording both photons, zero
probability of this miss-then-register event suffices for exact scalar-first,
nonscalar-full access. This criterion concerns the specified deletion-only
reader; it does not cover arbitrary quantum receivers or failure flags.

As a simple check, if the binary decisions for potential emissions have a
joint law independent of emission times, the first TV is
$\Pr(0,1)F_2(x)$, and the probability of two clicks from $E$ is
$\Pr(1,1)F_2(x)$. Independent loss is the special case
$\Pr(0,1)=q\eta$. A random whole-run outage independent of the source
instead gives $\Pr(0,1)=0$; its silent runs are retained, not postselected.

**Physical example: recovery after a click.** Model a counter that starts
ready and detects with certainty while ready, but cannot register for a
duration $d/\lambda$ after a click. Detector recovery is independently
motivated by [Kerman et al.'s reset-time measurements](https://arxiv.org/abs/physics/0510238);
unit efficiency when live and a hard cutoff are *our idealizations*, not
their measurements. The first emitted photon is always registered, so the
first record remains exactly blind. Under $E$ the second registers if the
emission gap exceeds $d$ and it arrives before $x$:

$$
\Pr_E(2\text{ registered by }x)=e^{-d}F_2\bigl(\max(0,x-d)\bigr).
$$

Under $S$ it is zero. Thus for $x>d$ the later record is genuinely
informative despite possible missed photons. If $x\le d$ it is not.
This does **not** cure ordinary optical loss before the first click. A
real detector with both mechanisms is not covered by the exact protection.

## Verification and decision

Run from the repository root with Python 3 and NumPy:

~~~sh
python3 -B working-notes/dicke-records-2026-11-26/check.py -v
~~~

The independent quantum check builds the collective operator in the full
four-state atomic basis. Between observed clicks it propagates the density
operator including the *unobserved* recycling term $qJ\rho J^\dagger$;
an observed click applies $\eta J\rho J^\dagger$. It compares complete
record densities for coherent superpositions with both real and imaginary
coherences, mixtures and the two endpoints. Other checks test normalization,
first-record marginalization, TV by quadrature, loss patterns and dead time.
These tests use floating point. The all-state statements and strict
inequalities rest on the analytic arguments above, not a Lean certificate.

**Decision:** retain as a finite, event-ordered benchmark. The effect
algebra changes exactly in the ideal and restricted recovery cases; under
independent loss only a statistical advantage survives. Indeed a classical
three-state death process with the same rates and initial population $p$
reproduces all these record statistics. This is not evidence for a
noncommutative selector, an observer-chosen subsystem, or an aeonic
transition. A useful next test is whether a *different physical encoding*
can protect the first registered record against ordinary independent loss
while leaving information in later correlations. Varying the efficiency
or enlarging this same ladder simulation is not needed for either result.

Follow-up: the [single-dot microcavity screen](quantum-dot-screen.md) stops
at input preparation and output losses, before any comparison of timing laws.
The [finite trial-budget calculation](trial-budget.md) instead keeps the
existing Dicke model and quantifies how many repeat preparations each record
needs for a prespecified decision accuracy under independent loss.

The [fixed-slot exchange calculation](../exchange-memory-2026-11-29/README.md)
asks a different question: can one physical memory replace, rather than
accumulate, accessible input observables? It compares the slot with both an
archive and a reader that also knows whether the last reading is fresh.

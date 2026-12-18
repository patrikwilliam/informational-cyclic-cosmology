# Does a real reader expose enough information to tell that a reading is fresh?

30 November 2026. A bounded follow-up to the [one-slot exchange calculation](README.md).

**Decision.** A time-tagging photon detector can report something weaker than
"the second carrier arrived": it can report "I registered two clicks." In the
two-probe model, the last registered sign plus that bit already generates the
full input qubit algebra under the conditions below. Do not use this reader
as evidence for replacement of one algebra by an incomparable one.

## What is actually readable?

Consider just one local station in [Weihs et al., Phys. Rev. Lett. 81, 5039
(1998), Fig. 2](https://doi.org/10.1103/PhysRevLett.81.5039). The station
used two avalanche photodiodes after a polarizer and recorded the detector
channel and time of each accepted detection. The authors' [public data
description](https://zenodo.org/records/7185335) identifies the per-station
time and channel files. Thus for an acquisition interval fixed in advance,
the station's record determines the last registered channel and whether
there were at least two entries. Neither a coincidence with the remote
station nor a detector for missed photons is needed. The bit need not have
existed as a separate electronic line: it is readable from the stored data.
This establishes access for the station reader after acquisition, not that
a downstream observer received the bit at the instant of the second event.

This checks the **output interface only**. The historical experiment did not
implement our two exchange collisions. It used a photon-pair source and
reported dark counts, channel dead time and unequal detector efficiencies;
its archive is not calibration data for our input algebra. No raw-data fit
or reclassification of its measurement trials is used here.

## A count bit is not an independent passage flag

In the exchange model, supply at most two successive probes per run and
read at a common deadline. This cap is on the physical supply, not the
first two *registered* events of an unrestricted stream. The reader need
not see the supply count. Use a last-good-sign pointer: a missed probe
does not write a sign. Let $K$ be the number of registered probes. The
entire output used here is $(h,m)$ with $h=1$ for $K=2$ and $0$ otherwise;
$m$ is the last registered sign or blank. Every run contributes. In
particular, a single sign is *not* labeled by which probe produced it.

For this calculation assume no false clicks, order-preserving registration,
and omission probabilities independent of the source state and the latent
signs. The two omissions need not be independent of each other. Let
$A,B,C$ be the **unconditional** probabilities that only probe one is
registered, only probe two is registered, or both are registered. No
registration, including no passages, has the remaining probability $L$.
Absent probes and silent losses need not be distinguished. The bit is
correlated with registration by construction, so the independent
freshness-bit formula in the preceding note cannot simply be reused.

Write $Q_{j,\pm}=(I\pm D_j)/2$ for the ideal marginal sign effects from
the exchange calculation. The complete list of possible output effects is

| Output | Effect on the initial source |
|---|---|
| Zero clicks: $(0,\mathrm{blank})$ | $LI$ |
| One click: $(0,\pm)$ | $A Q_{1,\pm}+B Q_{2,\pm}$ |
| Two clicks, last sign only: $(1,\pm)$ | $C Q_{2,\pm}$ |

They sum to $I$. In the last row the first sign is summed over, not fixed;
the first collision still took place. Its nonselective update is already
included in $D_2$. The bit alone has effect $CI$ and learns nothing
about the input. **Its value lies in which sign it accompanies.**

If $v_j$ is the Bloch vector of $D_j$, the signed effects for $h=0,1$
have vectors $w_0=A v_1+B v_2$ and $w_1=C v_2$. Consequently

$$
\det(w_0,w_1)=AC\det(v_1,v_2)=-AC\cos\theta\,\sin^3\theta .
$$

A nonzero determinant gives two noncommuting Pauli directions and hence
the generated algebra $M_2$. Conversely a zero determinant in this model
leaves all these effects on one axis or scalar. Thus we need some runs
registering the first probe alone and some registering both; a perfect
freshness classifier is unnecessary. For deadline weights $p_0,p_1,p_2$
for zero, one and two probes, with independent equal efficiency $\eta$,
$A=\eta p_1+\eta(1-\eta)p_2$, $B=\eta(1-\eta)p_2$ and $C=\eta^2p_2$.
Even two guaranteed probes suffice if $0<\eta<1$. By contrast, with two
guaranteed probes and perfect detection, the bit is constant and the
last sign still generates just the second algebra. A *full archive* can
retain the first sign in that case; this minimal output does not.

**Size of the effect in one specified model.** With two probes,
$\eta=1/2$ and $\theta=\pi/4$, $A=B=C=1/4$. The last sign alone has
signed vector $(3,1)/8$. Input spins pointing along $\pm(1,-3,0)/\sqrt{10}$
therefore have identical last-sign distributions. With the bit retained
their total variation distance is $1/(4\sqrt{10})$, about 0.079. This
follows by adding $|w_0\cdot n|+|w_1\cdot n|$ for the indicated unit
vector $n$, including blanks. It is a model prediction, not a measured
distance. Generating $M_2$ does **not** make this single POVM
tomographically complete or implement arbitrary sharp spin measurements.

## What could be checked without trusting a loss model?

With an actual exchange source, fix the two-probe supply, deadline and
electronics first. Prepare the four calibration states $\pm X,\pm Y$.
For each trial score $+1$ or $-1$ for the last sign in the chosen count
bin $h$, and zero for every other outcome, including no detection. Half
the difference of the mean score between the two opposite preparations
estimates one Cartesian component of the signed effect for that bin.
The determinant of the resulting two-by-two matrix is an operational
test: if a *joint* confidence region excludes zero determinant, the two
effects cannot commute on the calibrated input qubit, even with offsets
or an unmeasured $Z$ component. No postselection on successful trials or
fit to equal detector efficiencies is required. An inconclusive determinant
does not certify blindness.

For this time-tagging architecture the record boundary question is closed:
ignoring the count is an analyst's restriction, not physical loss. A
positive test of replacement needs a different, physically justified
reader boundary. A quantitative test of *approximate* access can instead
keep the count and measure its discriminating power. Neither route is
evidence for a cosmological selector.

The [local sign-history check](sign-before-count.md) tests whether the
remote count output is even needed before the reader acts.

Reproduce the model cross-checks from the repository root with
`python3 -B working-notes/exchange-memory-2026-11-29/test_click_count.py -v`.

# Two-photon timing screen: the single-dot microcavity

26 November 2026. Bounded applicability check for the [Dicke record
benchmark](README.md); not a release change.

**Verdict: stop before the timing calculation.** Del Valle et al.'s source
is designed to produce a pair from one prepared state. It does not supply
a two-dimensional input space whose every state emits two photons into the
one monitored output. This does not dispute the paper's pair-source result.

## What was tested

Keep the post-preparation interaction and one broadband cavity-output counter
fixed. The proposed test needs two physically allowed input directions (and
their superpositions), each emitting exactly two photons into that output
over the complete decay, *before* applying independent counter inefficiency.
Neither an early deadline nor selecting only successful pairs is allowed to
supply this premise. Only then would we test if the two ordered emission-time
marginals are scalar on the input space but the joint timing effect is not.

## Source and preparation

Use the pulsed-preparation paper [del Valle et al., New Journal of Physics
13, 113014 (2011)](https://doi.org/10.1088/1367-2630/13/11/113014), Sec. 2,
Eqs. (1)-(3) and Fig. 2 ([authors' preprint](https://arxiv.org/abs/1107.0953)).
Equation (1) includes the preparation drive;
Eq. (2) describes emission after preparation with the drive off. In this
protocol the dot starts in the biexciton and the cavity in vacuum:
$|B,0\rangle$. With that cavity preparation the entire two-excitation input
sector is one-dimensional. The two polarizations of the single exciton
each carry only one excitation. The one-photon cascade and the enhanced
two-photon process are alternative decay paths of the *same* input, not two
independently preparable logical states.

## One monitored output versus all emissions

In Eq. (3), the monitored jump is $\sqrt{\kappa}\,a$. Separate unmonitored
jumps with rate $\gamma$ take the biexciton to either single exciton and
either single exciton to the ground state. Their summed rate operator is

$$
R_{\rm other}=\gamma\bigl(2|B\rangle\langle B|
 +|\uparrow\rangle\langle\uparrow|+|\downarrow\rangle\langle\downarrow|\bigr)
 \otimes I_{\rm cavity}.
$$

For $|B,0\rangle$ the probability of such a jump in the first $dt$ is
$2\gamma\,dt+O(dt^2)$. Eq. (2) conserves total excitation, and every jump
removes one excitation. With two initially and no drive, losing even one
through another channel makes two cavity clicks impossible on that run,
even with a perfect counter and an unlimited observation time.

**Could a different preparation rescue it at finite $\gamma>0$?** In the
full two-excitation basis $|B,0\rangle$, $|\uparrow,1\rangle$,
$|\downarrow,1\rangle$, $|G,2\rangle$, the rate matrix divided by $\gamma$
is diagonal with entries $(2,1,1,0)$. A code guaranteeing no off-port
emission must lie in the kernel already at preparation time. That kernel
has dimension one, so no two-dimensional code in this sector passes, even
if preloaded cavity states are allowed. This is a necessary condition; it
does not assert the one kernel vector stays dark under the interaction.

Setting $\gamma=0$ removes the rate obstruction, but does not give the
published vacuum-cavity preparation a second input. Joint dot-cavity state
preparation in that lossless limit would be a different proposal. Combining
emission channels, filtering the central peak, or retaining only double
clicks would likewise change the test.

**Scope.** No ordered marginals or joint correlations were simulated. Failing
the deterministic-pair premise rejects this candidate for this test, not
all quantum-dot encodings or all ways to keep a first record uninformative.

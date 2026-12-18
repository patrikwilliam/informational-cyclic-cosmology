# When does a trace survive for a specified reader?

11 December 2026. Working note, not a manuscript change. Compare prescribed
histories ending with the same sign. The task is to distinguish a *pair of
histories*, not to reconstruct a quantum state or infer a previous aeon.

## What changed in the literature?

Targeted arXiv screen of first submissions from 1 November to 11 December
2026 inclusive, using record/fragment distinguishability, process memory,
observable-algebra leakage and quantum memory during inflation, including
the December quant-ph listing and its cross-lists. Selected for applicability,
not an exhaustive bibliography. These are preprints, not laboratory
confirmations of this model.

- **19 Nov, Kanno and Soda**, [Entanglement, records, and quantum recovery in qubit chains](https://arxiv.org/html/2611.26368v1).
  Closest prior art. Sections 2.3 and 2.5 distinguish discrimination with
  all measurements on a fragment from discrimination with a restricted
  readout. In their sequential model a transverse measurement can detect a
  signal at a lower order in the coupling than a population measurement.
  Use the conditional output states and the actual measurement, not an
  entanglement diagnostic as a proxy for a readable record.
- **3 Dec, Fröb and Lechner**, [IRIS: State distinguishability on von Neumann algebras and axiomatic characterisations of relative entropy](https://arxiv.org/abs/2612.05431v1).
  Their comparison region collects the pairs of probabilities attainable
  by binary tests of two states on a given algebra. A point off the
  diagonal witnesses a trace. If physically available tests are a subset,
  use only that subset. The given algebra is not a derived detector or
  a cosmological entropy functional.
- **4 Dec, Zanardi and Lewis**, [Leakage between quantum observable algebras](https://arxiv.org/abs/2612.07803v1).
  They quantify how observables leave a specified algebra, with guessing
  bounds for complete orthogonal alphabets. This is relevant to the broader
  ICC embedding question but not a test of a particular history pair at a
  specified port. Do not equate their algebra leakage with electrical
  leakage conductance below.
- **3 Dec, Ikeda and Oz**, [Quantum Memory and Classicality during Inflation](https://arxiv.org/html/2612.06534v1).
  In a constant-turn de Sitter model, covariance convergence does not imply
  that all channel responses forget preparation time; a thermal probe can
  distinguish responses. Their finite-turn example also distinguishes loss
  of entanglement in one mode from loss in the joint system. This is about
  inflationary perturbations, not aeon boundaries. The acknowledgments
  disclose AI assistance, and the authors link a Lean development; neither
  an independent Lean rebuild nor a proof audit was performed here.

## Physical criterion

Fix the preparation pair, interactions, accessible ports, action deadline,
available tests and trial budget *before* evaluating history dependence.
Propagate the two histories through the same post-write dynamics and compare
the complete records that can reach the reader, including timing or flags
if available. For quantum output states $\rho_0,\rho_1$ and physically
implementable binary effects $E$, the operational distance is

$$
D_R=\sup_{E\text{ implementable}}|\mathrm{Tr}[E(\rho_0-\rho_1)]|.
$$

A history difference survives for this reader iff some test has nonzero
contrast. It is exactly inaccessible iff every such contrast vanishes.
For unrestricted measurements on a finite fragment this reduces to half
the trace norm of the reduced-state difference. For a fixed classical
record with arbitrary subsequent decisions it is the total variation
distance. Equal-prior optimal success is $(1+D_R)/2$ when the decision can
be relabelled. Equality at one instant does not imply equality later if
other modes can feed back. A measurement outside the reader's capabilities
cannot witness survival *for that reader*.

This criterion defines the test; to **predict** the answer we need a physical
coupling and a readout. Two explicitly calculable examples follow.

**Quantum check (not our result).** On the fanout path in Kanno and Soda's
Section 5, Eqs. (5.13)-(5.15), the two conditional states on the second
environment qubit are $|0\rangle$ and
$\cos(\chi/2)|0\rangle+\sin(\chi/2)|1\rangle$. A population measurement
has distance $\sin^2(\chi/2)$; allowing the best qubit measurement gives
$|\sin(\chi/2)|$. For small nonzero angle the population reader is *weak*,
not exactly blind. At zero angle even the best local measurement is blind.
This follows from the two states without assuming that entanglement itself
is readable.

**Our matched-history prediction.** Relax just the ideal isolation assumption
in the [late-sample comparison](late-sample.md). A sampler capacitance $C$
starts at zero. During the first write of duration $w$ it is connected to
the driver by off-conductance $G_{\rm off}\ge0$. The two earlier drives are
0 and $-V_s$. During the common final $+V_s$ drive the conductance is
$G_{\rm on}>0$; read once after $t$. From $C\dot v=G(d-v)$ the output gap
is

$$
|\Delta v(t)|=V_s(1-e^{-G_{\rm off}w/C}) e^{-G_{\rm on}t/C}.
$$

The first factor after $V_s$ is how much history was written; the second
is how much survives until sampling. With no other path, zero off-conductance
gives exact equality. With positive off-conductance, positive drive and
write duration, the gap is nonzero at every finite read time. A nonzero
voltage gap need not survive digitization. Parasitic capacitive feedthrough,
input-dependent switching noise, unequal resets and other reader ports are
not represented by this single-pole model.

**When would it actually be readable?** As an illustration only, take
$w=t=(C/G_{\rm on})\log2$, $V_s=1$ V and $G_{\rm off}/G_{\rm on}=0.01$.
The predicted gap is 3.454 mV. With an unquantized voltage read, calibrated
means, equal priors and independent additive Gaussian noise of 10 mV rms
per preparation, the optimal one-shot decision is 56.9% correct. For $N$
independent preparations of the *same unknown alternative*, the average
has noise $\sigma/\sqrt N$, giving success
$\Phi(\sqrt N|\Delta v|/(2\sigma))$. It first reaches 90% at 56 preparations.
This does not turn a single cosmological event into a repeatable trial.

**Next check.** Independently calibrate charge uptake in the nominally off
state, on-state settling time and noise. Then interleave matched histories
at several predeclared read delays and predict the amplitude and decay
without fitting the history-labeled gap. A nonzero gap with a demonstrably
different delay dependence challenges this one-path model; a null gives a
sensitivity bound, not proof of global erasure. No measured hardware
parameters, cosmological selection rule, or new entropy law are claimed.

The [independent calibration and prediction protocol](virtual-protocol.md)
implements that comparison entirely in simulation; it requires no equipment.

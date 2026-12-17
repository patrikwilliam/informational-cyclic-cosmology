# Conditional Semicausal Capture and Storage

> v0.3.2 packaging note: the dated text and AI reviews below retain their
> historical scope, including statements about the then-unchanged release.
> This notice, the reproduction path and the explicitly dated release
> clarifications below are packaging changes; the historical reviews are unchanged.
> Code and retained results are byte-identical to the source; fresh diagnostic
> records and provenance are described in the [supplement index](../README.md).

## Release Clarifications: 11 November 2026

These clarifications follow the release physics review and are not attributed
retroactively to the historical AI reviews.

- Upstream record independence compares the same initial reduced state rho_A
  and the same upstream protocol. Independence including correlations with an
  untouched upstream reference R requires the same initial joint state rho_AR,
  not merely the same rho_A.
- The specific capture probabilities and T=8 certificate assume vacuum Markov
  input, zero propagation delay and H_A=0 in the rotating frame, with the
  undriven receiver used in the archive calculation. One-way protection alone
  does not transfer these numerical values or the certificate to finite delay.
- The matrix-unit closure diagnostic hardcodes Delta=1.5, the q=+1 branch,
  including its downstream-drive control. It does not test both q branches.
  All-q closure follows from the analytic identity; the separate capture
  calculation evaluates both detunings 0.5 and 1.5.

## Historical Note

10 November 2026. Working notes only; v0.3.1 is unchanged. This is a bounded
application of established cascaded quantum-network machinery, not a novel
no-signalling theorem, a microscopic apparatus, or an ICC selector.

## Result and Boundary

A stronger protection principle exists than matching source energy shifts:
**a genuinely one-way source-to-detector channel can protect the entire
upstream process from downstream target information.** Under its stipulated
Markov dilation, this includes local upstream instruments and their records,
not merely a count probability or transition frequency.

We constructed an effective fixed-generator model with explicit capture jumps,
two finite registers, and flagged memory erasure. Its first register is exactly
target-independent, while its second is informative. All blank, written and
erased outcomes remain in the normalized archive.

The assumptions doing the work are exact directionality and local capture
channels. Neither was derived from a bounded microscopic source-waveguide-reader
Hamiltonian here. The comparison concerns two physically assigned marginal
record channels, not one observer whose access changes autonomously.

## Two Routes Tested

| Route | Finding |
| --- | --- |
| Couple the target to a conserved total charge | With a fixed-charge preparation of the full dilation, every output is target-independent: the desired late signal disappears too. |
| Exclude the downstream-to-upstream return path | Exact upstream protection holds in a causal one-way Markov network; downstream capture can still depend on the target. |

The first conclusion is a restricted lemma, not a no-go for all symmetries or
coherent reference resources. The second is supported by established network
theory and physically motivated directional interfaces, but ideal one-way
propagation is stronger than merely unequal left/right emission rates.

## Explicit Effective Model

- Upstream A: a three-level source u,a,g and a qutrit register M1.
- Downstream B: a QND target Q=Z, a two-level receiver, and qutrit register M2.
- The first local jump takes u to a and writes M1 unless that memory is already
  erased. Only then can the source feed the directional bus. Receiver capture
  attempts to write M2 through a separate local jump.
- Each register has states blank, written and erased. Erasure also acts on a
  blank register, and subsequent physical transitions continue when its flag
  is erased. This avoids suppressing source dynamics or selecting successful
  writes after a memory fault.
- Couplings are fixed. No clock acceptance band or postselected subset of runs
  defines the archives. Analysis time T is not a modeled physical stop command.

There are 54 apparatus states per target eigenvalue, or 108 including Q. The
Markov fields are not included in that finite dimension count. Capture is an
effective irreversible operation; its microscopic detector and energy exchange
remain an implementation obligation.

## Checks and Concrete Result

The adjoint generator leaves the entire upstream operator algebra invariant:

\[
\mathcal G^\dagger(X_A\otimes I_B)
 =\mathcal G_A^\dagger(X_A)\otimes I_B.
\]

The numerical check tests all 81 upstream matrix units on the 54-dimensional
apparatus at the hardcoded detuning Delta=1.5 (q=+1), including local erasures;
the all-q statement comes from the analytic identity, not this matrix test.
The residual was zero at reported machine
precision, also after adding a downstream drive. Breaking the prescribed
cascade relation by 0.1 percent produced a nonzero residual; this is a structural
diagnostic, not a hardware error estimate.

For vacuum Markov input, zero propagation delay, H_A=0 in the rotating frame,
the undriven receiver, r=gamma=kappa=eta=1, target detunings 0.5 and 1.5, and
register erasure rates mu1=mu2=0.02, the finite-time complete archive gives:

| Analysis time | First-register TV | Second-register TV |
| --- | --- | --- |
| 2 | 0 analytically | 0.0284791 |
| 4 | 0 analytically | 0.1571087 |
| 8 | 0 analytically | 0.2237553 |
| 20 | 0 analytically | 0.1787520 |

The displayed second-column numbers are floating evaluations in arbitrary model
units. Independently, a conservative written proof gives, at T=8,

\[
\operatorname{TV}(P_{M2}^+,P_{M2}^-)>7/125,
\qquad
\inf_K\max_q\operatorname{TV}(P_{M2}^q,KP_{M1}^q)>7/250.
\]

This certifies a conditional model margin, not a hardware margin. The proof
retains unfinished runs and erasures. Permanent storage is not claimed: the
information eventually vanishes when both memories erase. No numerical value
is used to infer exact zero leakage; the upstream identity supplies that result.

The first induced target algebra is C I, and the second is span{I,Q} at the
proved finite time. This is more than differing sensitivity within the same
algebra in this model, but the network partition and directional reservoir
remain physical inputs rather than outputs of an ICC selection principle.

## What Still Needs Derivation

1. A microscopic or spatially local one-way dilation that supplies the required
   protection for the actual reservoir bandwidth, propagation and backscatter.
2. Finite-response capture, a terminal physical reader, and source/bath/memory
   energy and preparation accounting. The jumps do not certify these resources.
3. A justified account of which ports one material observer can access. M1 is
   not a quantum copy of the shared field that later passes through B.

The protected output is a local upstream port/archive, never the shared bus
after it has interacted with B. Conditioning on a B outcome or sending B's
record back upstream changes the protocol and can destroy the protection claim.

No additional simulation or release bump is justified by this note alone. The
next useful calculation is a bounded microscopic implementation/error analysis
of directionality and capture, not an entropy calculation or a larger countdown.

## Files and Reproduction

- [Derivation and resource boundary](derivation.md)
- [Mathematical review](mathematical-review.md)
- [Physics and literature review](physics-review.md)
- [Checks](check.py) and [retained results](results.json)

```sh
python3 -B research/v032/semicausal/check.py
```

Requires NumPy. No new dependency was installed; analytic amplitudes and Gaussian
quadrature avoid a large Liouvillian propagation. The command writes nothing
unless `--output PATH` is supplied. The checks are not Lean or a proof of the
physical dilation. The two reviews are AI-assisted, not human peer review.

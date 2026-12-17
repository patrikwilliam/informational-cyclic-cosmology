# Reader: Dedicated Physics-Side Review

> Historical bounded AI review of the working-source snapshots identified
> below, including its dated integration recheck. Not external peer review,
> formal certification, or endorsement of the relocated/edited package.
> Only this notice and Markdown link destinations were changed in this copy.
> Links navigate to packaged counterparts; quoted line numbers refer to the
> historical source, not current line anchors. Original hashes and verdicts
> are preserved. See [publication context](../README.md#review-provenance)
> and [copy provenance](../source-provenance.json).

4 November 2026. Unreleased. Source-based AI review, not external peer review,
experimental validation, or a replacement for the separate operator-proof audit.
This reviewer writes only this file.

## Findings First

1. **No blocking physics inconsistency identified within the declared scope.**
   The conditional claim is a finite-window implementation of a prescribed
   labelled instrument, with one prepared carrier and two static interaction
   regions. Acceptance of the numerical error bound remains conditional on the
   separate mathematical review. The latest candidate correctly excludes a
   material mechanism, complete measurement apparatus, universal measurement
   cost, relativistic locality proof, and originality claim for controlled
   copying. See [candidate scope](README.md).

2. **This is meaningful bounded progress, not just renaming the old ideal copy.**
   The former inserted `C_read` is replaced by a specified `f_r(X) J` in the
   same time-independent Hamiltonian as the writer and quadratic carrier.
   There is no intermediate measurement, carrier replacement, external timed
   pulse, or classical outcome-conditioned control. Crucially, the claim is
   not justified merely by exponentiating J: the candidate supplies a joint
   finite-time comparison including H_L drift, noncommuting spatial order,
   quadratic transport, tails, and finite holding. That comparison is the
   substantive implementation step, subject to its mathematical audit. The
   target-encoded coupling remains a supplied calibration, not independently
   derived physics. See [Hamiltonian](README.md).

3. **Actual mean carrier loss follows for the specified probe, not just ideal
   reader excitation.** Conservation plus bounded H_I and residual interaction
   energy gives an outward six-decimal enclosure
   `Delta<K> in [-2.466026, -2.440640]`, conditional on the analytic bound.
   The reader mean is `2.5 +/- 2.54e-5` conservatively. Neither result is a
   universal cost of acquiring information or a per-run energy-loss assertion.
   See [energy account](README.md).

4. **The remaining interface is real and explicit.** The model produces an
   orthogonal quantum pointer record; observing L still uses a terminal pointer
   channel. No irreversible amplification, thermodynamic reset, or mechanically
   closed apparatus is supplied. Reader-label preservation is not preservation
   of arbitrary source coherence, nor global nondemolition under the full H.
   These are already stated limitations, not reasons to reject the narrower
   result. The proposed terminal-dephasing energy account below usefully
   sharpens this boundary without closing it.

## Same Carrier And Calibrated Reader

There is one X,P pair throughout `H = K + H_0 + H_L + f_w(X)G + f_r(X)J`.
The physical process is not a composition that traces out, resets, or replaces
the carrier between regions. Correlations made at the writer therefore remain
in the problem. The auxiliary straight-transport calculation orders the gates
as `U_r U_w`; it is not a claim that the physical carrier has an exactly known
trajectory. Reflected, incomplete, and failed outcomes are not postselected.

Each term `|j><j|_M` in J is a quantum control operator, not an instruction to
measure M and select a drive. The coefficients and spatial order are chosen
before preparation. Choosing `lambda = pi v/a` uses a calibrated incoming mean
speed; it does not introduce a hidden online speed measurement. It does mean
that increasing v at fixed coupling would lose the intended pulse area.

Nondegenerate H_L is not innocuous: `[H_L,J] != 0`, so exponentiating J alone
does not describe the exact physical encounter. The candidate keeps H_L on
and charges its effect through `C = max(0.91,4 Delta_L)`. This is a strong,
short encounter approximation, not an unmodeled resonant drive or a free
energy-conserving M-to-L swap. Four equally calibrated transition amplitudes
despite unequal level gaps are an engineered Hamiltonian assumption.

On the populated written-label subspace and blank L,
`U_r |j,0> = -i |j,j>` for j=1,...,4. This implements the former label-copy
isometry up to a common phase on that subspace. For M=0 its action is the
identity; it is not the same coherent extension on arbitrary superpositions
of blank and nonblank M. The ideal writer has no blank component, and the
joint error bound handles the actual failure component without dropping it.
The reader is also reversible: another encounter can swap `|j,j>` back to
`|j,0>`. It is not a latch or a repeatable arbitrary-input copying machine.

The stored wrong-order error is approximately sqrt(2), and the G,J commutator
norm is nonzero in every tested sector. These are useful negative controls
against silently treating the sequence as commuting. They do not establish
that the chosen spatial geometry or J arises naturally. Sources:
[gate checks](check.py)
and [stored results](results.json).

## Resource And Support Ledger

| Supplied resource | What is and is not accounted for |
| --- | --- |
| G and finite-reference K_j | Target instrument, labels, phases, and ladder-edge completion are encoded, not selected by motion. |
| J and H_L | Copy basis, energy assignment, equal transition amplitudes, and pulse area are calibrated. Nonzero label energy is chosen, not required by information theory. |
| Pure M blank with H_M=0 | A known empty memory is supplied. Degeneracy does not prepare it or supply reblanking. |
| Pure L blank with H_L nondegenerate | The blank is a ground energy eigenstate, not itself an energy-coherent phase reference. Its purity/preparation is still an assumption. |
| Localized pure Gaussian carrier | Coherence, direction, position relative to the supports, momentum distribution, and initial independence are resources, not consequences of its mean kinetic energy alone. |
| Finite R | Its coherent preparation remains a resource for the intended reference-assisted instrument. The uniform joint-FDR bound does not require a fresh/reset R; the energy example specifically uses chi_8. |
| Static supports | Geometry and anchoring are external. No support mass, localization state, recoil, or support-induced decoherence is modeled. |
| Terminal pointer access | A specified measurement interface, not a fabricated amplifier or a priced classical recording cycle. |

The proof is for the declared independent carrier and pure blanks; it does not
extend to arbitrary mixed or correlated replacements. Conversely, this review
does not infer a theorem that every implementation must use these exact pure
states. R coherence and carrier coherence have distinct roles; neither is
certified by quoting an average energy alone.

A static external profile can conserve the specified H without conserving
carrier momentum: `[H,P] = i(f_w'(X)G + f_r'(X)J)`. This is not a mechanically
closed energy-momentum account. Also, localization in X does not specify the
physical locations of M and L. A material interpretation would have to say
which memory travels with the carrier or how the two registers couple. This
is a declared realization boundary, not a new obstruction to the effective
Hamiltonian; no relativistic apparatus model is demanded here.

At the chosen point, the carrier mean kinetic energy is `5e15+12.5`, its
standard deviation is approximately `5e8`, and the coupling peak is
approximately `3.14e8`, all in model units. These are large resources relative
to the order-one internal gaps and transfer. They are not energy expenditure
per measurement, and the speed numeral is not an SI-speed claim. Physical
units and a controlled nonrelativistic regime would be needed for a material
feasibility statement. The almost unchanged comparison packet is not an
exactly reusable, undepleted energy catalyst.

## Disturbance And Finite Readability

For the reader-only Hamiltonian, every M-label projector commutes with the
dynamics. This is label nondemolition. Nevertheless,
`sum_j a_j |j,0> -> -i sum_j a_j |j,j>` correlates the registers rather than
cloning their superposition. Ignoring L dephases the distinct M-label blocks.
There is no contradiction between preserving the label statistics and
destroying their complementary coherence.

On the ideal writer output, this local M,L operation leaves the nonselective
FDR marginal unchanged. Selecting L=j retains the intended K_j conditional
FDR state, with the stipulated subsequent free evolution. Thus retaining FDR
in the labelled-channel comparison is essential; matching label probabilities
alone would not establish this. The carrier approximation must preserve these
correlations, not merely populate the correct L levels.

The full H still contains G and is not globally nondemolition for M. H_L
preserves the pointer projectors, but residual J does not preserve L labels
exactly. The endpoint certificate covers any one chosen time in `[T,T+h]`,
not continual observations, an earlier observed label history, or permanent
storage. In particular,

```text
Pr(M=0), Pr(L=0), Pr(M!=L) <= e^2 < 4.005e-11,
Pr(M!=j | L=j) <= min(1, e^2 / p_j),  p_j = actual Pr(L=j) > 0.
```

General label-distribution error is linear in e. Joint zero-target-probability
events justify squaring; rare conditional outcomes still need their actual
denominator. Nothing here proves a second write, reuse of the carrier or
blanks, or protection of the first record during a later encounter. See
[disturbance and holding scope](README.md).

## Energy: What Actually Follows

For the declared probe, the z-components of the four tetrahedral vectors have
signs `+,-,-,+`, so `sum_j j v_jz = 0` and
`sum_j j(1+v_jz)/4 = 5/2`. All populated DR sectors use the interior Kraus
blocks. Bare DR energy is conserved, while the nonselective detector Z mean
changes from 1 to 1/3. With `g=0.35` and `Q_00=0.2`, the always-on QZ term
therefore contributes `-2g Q_00/3 = -7/150`. This gives
`Delta<H_I>_* = 5/2 - 7/150 = 184/75`. These are input-specific target
identities, not a simulation of the moving carrier. Sources:
[tetrahedral ordering](../../v020/check.py),
[ladder construction](../../v030/reference/check.py),
and [energy probe](check.py).

Initially `<V>=0`, but V does not annihilate the Gaussian-tail input. For
uninterrupted evolution at a declared read time, the logical chain is

```text
Delta<K> = -Delta<H_I> - <V>_final,
|Delta<H_I> - 184/75| <= 16.71 e,
|<V>_final| <= lambda (sqrt(q)+e)^2 = E_V,max,
|Delta<K> + 184/75| <= 16.71 e + E_V,max.
```

The bounded-observable estimate uses spectral diameter times half trace
distance, and the interaction bound uses actual support probability. It never
uses trace-distance continuity for unbounded K. The prepared Gaussian has
finite energy; the stated Hamiltonian/domain argument supports conservation.

The parent scalar certificate gives
`e <= 1107475000021/175000000000000000 < 6.33e-6` and
`E_V,max < 0.01258684`. Its exact rational kinetic endpoints yield the negative
interval in finding 3. The endpoint interaction allowance is larger than the
`16.71 e` term and has correctly not been discarded. The carrier loss is
slightly smaller than reader uptake because H_0 also releases energy. This
does establish actual ensemble-mean depletion within the model, conditional
on the analytic estimate; it is not obtained by subtracting kinetic means
near `5e15`, nor directly measured by the finite-matrix diagnostics.

For this probe the ideal reader gain is `(5/2) Delta_L`; changing the chosen
gap changes it. A degenerate reader can encode the same orthogonal labels
with no bare reader-energy gain. No universal measurement-energy floor follows.
Neither the deposited mean energy nor conservation alone specifies extractable
work, dissipated heat, reset work, or preparation cost. The latest scope wording
correctly makes these distinctions.

### Terminal Dephasing Account

The parent's proposed addition is correct and useful. Let D_L be complete
nonselective pinching in all five L basis projectors, including the blank,
and write `V_w=f_w G`, `V_r=f_r J`. Its dual satisfies

```text
D_L^*(K)=K, D_L^*(H_0)=H_0, D_L^*(H_L)=H_L,
D_L^*(V_w)=V_w, D_L^*(V_r)=0,
Delta_terminal <H> = -<V_r>_before,
|Delta_terminal <H>| <= E_V,max.
```

K is unaffected on the finite-energy states at issue because the channel acts
only on L. The V_r bound follows from its reader-support probability, bounded
by the already controlled union of both supports. This describes a signed
mean-energy change of the stipulated terminal channel, not a positive minimum
cost and not necessarily zero. It prevents silently treating an ideal read as
energy-neutral while residual coupling remains.

The pre-read mean K and H_L bounds survive this nonselective channel. Outcome-
conditioned energy changes, a physical detector's resource budget, storage of
the classical result, and subsequent evolution need separate accounting.
No implementation of pinching, amplifier work, or reset cost follows from
these dual identities. At the reviewed source snapshot this is a recommended
clarification from the review conversation, not yet a claim verified in the
parent's check program.

## Primary-Paper Applicability

**Jacob et al., arXiv:2108.13369v3.** Sections 2.1-2.3 treat quadratic-kinetic
scattering from a fixed system. Their sufficient regime includes fast passage
relative to internal evolution, kinetic energy large compared with the
potential, semiclassical variation, and, for a pure Gaussian,
`p_0 >> sigma_p >> Delta_Y/v`. These are compatible diagnostics here, not a
finite-time error certificate. Their interaction has one fixed internal
operator times a spatial scalar; Section 3.2 and Appendix A.2 use that
factorization to remove leading unequal-position/time commutators. Here G
and J do not commute, so their single averaged exponential cannot replace
the ordered product. Nor can their asymptotic scattering energy balance
justify dropping finite-endpoint V. Mapping the combined internal system to
FDRML is a comparison of frameworks, not a direct import of their theorem.
Their work interpretation concerns unitary combined internal dynamics; it
does not price the reduced mixed pointer, its terminal observation, or reset.
The candidate's local ordered-transport and conservation arguments must do
that narrower work. [Primary v3, Sections 2-3 and Appendix A](https://arxiv.org/html/2108.13369v3).

**Miyadera, arXiv:1505.03707v2.** Section III Condition 1 requires
`[V,rho tensor sigma(t)]=0` for every system input throughout the past
half-line. Together with nontrivial later interaction, Theorem 1 forces a
two-sided-unbounded total Hamiltonian. This lower-bounded model does not
satisfy Condition 1: its Gaussian already overlaps the writer support, and
zero interaction mean is not decoupling. Example 2 explicitly considers
relaxed switching with quadratic kinetic energy and a Gaussian, so approximate
activation is not a counterexample to the exact-switch result. Theorem 3's
time-versus-apparatus-energy-fluctuation bound assumes Condition 1 and a
perfect sharp measurement. The full writer-reader instrument is approximate
and not such a sharp measurement. Even treating the isolated ideal M-label
reader as sharp does not restore exact switching or certify the physical
sequence. Section II also retains terminal meter observation in its quantum
apparatus model. Thus moving the interface is not by itself illegitimate,
but it does not account for the new interface's physical realization.
[Primary v2, Sections II-IV](https://arxiv.org/html/1505.03707v2).

Only these two requested primary papers were checked. No broader novelty or
literature-completeness claim is made.

## Verification And Source Snapshot

I read the latest candidate, parent check program and stored results, the
prior carrier report/review, the integration contract, and the underlying
tetrahedral/reference definitions. The four hashes stored in results.json
match independently computed SHA-256 values for the reviewed source snapshot.
The current parent check also includes the `-Omega/2` scalar offset required
to match the stated H_0 convention; it does not change the energy differences.

The stored diagnostics cover all eleven interior and both edge charge sectors
of the 1800-dimensional internal model, using blocks of at most 150. They
report the intended gate/unitarity/commutator identities and energy probe
within the stated floating-point tolerances. Their four characteristic tests
are not propagation of the physical quadratic Hamiltonian. I inspected their
source and stored output, but did not rerun them or independently certify the
operator/domain estimates. No simulation, installation, new agent, code edit,
release edit, or source edit was performed by this reviewer.

SHA-256 values below are for repository-relative paths, not for downloaded
paper bytes. The web sources are identified by their exact arXiv versions.

```text
579bc470185f73922f1713d2988f727ce0a9fb116150400da75fb5ea60def41f  working-notes/writer-directions-2026-11-04/reader/README.md
43d99c2938662dbb6e2214584b78b7b72507356c7476d3ad7a7ca8df169fd4e0  working-notes/writer-directions-2026-11-04/reader/check.py
451fa0ac7a7b2061ca28568029b6e5bc238ffc8c2e7782bb4ccfee593ea2c06f  working-notes/writer-directions-2026-11-04/reader/results.json
6d481fd01290092250dbf75f3e8a699966d6be398798790f3289c47c9142c092  working-notes/writer-directions-2026-11-04/carrier/report.md
70228bcc709f6c62c5a1b5611cd7bb0ebebc30c0bf82da55c2340b3d596b0919  working-notes/writer-directions-2026-11-04/carrier/physics-review.md
b3d82d3f0d0023e0b9af598ede1e781471be8a0afccd1e43cb82b3335e2ba1ee  working-notes/writer-directions-2026-11-04/README.md
45cb14037d1e48e9428a76930ae2a56ce04ccc16ef644d8603e33a86971d6de2  research/v030/reference/check.py
7866cabaa9473c75d1714190a23dd6e005998b3e1c999d7d59c2d32d113c921e  research/v020/check.py
```

## Gate Verdict

**Conditional physics-consistency pass for one calibrated coherent reader
stage following one write with the same carrier.** The combined-channel
estimate, nondegenerate reader, and conservation-based depletion bound advance
the previous assumed-copy model. This is not a claim of a new copying principle
or independently selected instrument. Terminal access remains declared, but
its existence does not erase the implemented dynamical step.

The complete-apparatus, preparation/reset, indefinite-retention, second-write,
archive-comparison, and ICC-selector gates remain outside what is established.
They are not imposed as prerequisites for accepting this explicitly bounded
result. No blocking physics correction is requested for the reviewed claim;
the terminal-dephasing clarification above would improve its resource ledger.

## Post-Snapshot Addendum: 4 November 2026

**No new blocking finding; the conditional physics verdict stands.** This is
a bounded integration recheck, not a fresh full review. It supersedes the
earlier statements that terminal-pinching integration/checks were pending;
the original review and hashes remain historical snapshots.

- [Section 4's terminal ledger](README.md)
  correctly retains all five projectors, `Delta_terminal<H>=-<V_r>`, its
  absolute bound, and unchanged nonselective K/H_L means. It distinguishes
  this signed jump from a positive cost, selective-outcome claim, or physical
  amplifier budget, and explicitly forbids moving dephasing earlier through J.
- The new [finite checks](check.py)
  use the correct last-factor L pinching mask. Stored residuals are zero for
  fixing H_0/H_L/G and killing J, and approximately `2.22e-16` for signed
  jumps. The latter test uses diagnostic coherent states with reader
  coefficient one; its +/-1 jumps are not propagated endpoint predictions.
  Preservation of unbounded K is an analytic tensor/domain statement, not a
  finite-matrix test. Source and stored output were inspected, not rerun.
- [Section 8](README.md)
  accurately attributes bounded AI assessments, including both reviews'
  terminal-ledger assessment, without external-peer-review or formal-proof
  claims. Reversible reader, not latch, is the correct limitation. The
  [parent-index follow-up](../README.md#historical-integration-context)
  confines closure of the assumed-copy gap to the declared Hamiltonian model.

All four source hashes recorded in the current results match independently
computed values. Rechecked SHA-256 snapshot:

```text
70a9cf4023fc099ac747aa3c6445e5172fac2350cf544ce02a4b72e7e4050c89  working-notes/writer-directions-2026-11-04/reader/README.md
334637329c478956b4ed0166e66cb6fb58a16b5b4c19f3e42d6844f041eeac67  working-notes/writer-directions-2026-11-04/reader/check.py
3cc38fe83131c18ea05c6eb91e050f73045a2313533c2904907975ddb673e683  working-notes/writer-directions-2026-11-04/reader/results.json
00ceef38af5ae26d344e857f734394a6154174cfd184778c474b188142337d83  working-notes/writer-directions-2026-11-04/reader/mathematical-review.md
655fbfee4b56fdd757a48bc350859ff3acc4b11f8e6365fda6c1c9c35f856c40  working-notes/writer-directions-2026-11-04/README.md
```

Only this addendum was written. No new operator/literature audit, simulation,
or release-artifact recheck was performed; no code or release file was edited.

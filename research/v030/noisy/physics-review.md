# Final physics review of the integrated bounded-readiness draft

Date: 3 November 2026. Internal AI review, not independent human peer review,
formal verification, experimental validation, or novelty certification.

## Verdict

**CONDITIONAL PASS: no outstanding required physics changes.** No model-level
physics blocker was identified within the expressly stipulated finite effective
model. The substantive provisional physics risks are addressed. The only
required numerical-claim correction identified in the initial snapshot (R1)
was independently integrated into the draft during this review and verified
on readback. C1 is also resolved by the explicit preparation paragraph. This supports an internal
conditional working note, not a release approval or a fully resource-accounted
material implementation.

## Resolved correction

### R1 [P3, resolved]: Do not round a strict sufficient cutoff upward

Initial location: `INTEGRATED-NOTE.md`, Section 7, reviewed lines 308-315;
`results.json`, line 22; `check.py`, line 234.

The initial displayed sufficient condition was `a < 1.42738e-5`, whereas the stored
calculation gives `a_star = 1.4273765583270563e-5`. The displayed decimal is
larger. Consequently a narrow interval satisfies the printed strict inequality
without satisfying the claimed positivity certificate. For example,
`a = 1.427378e-5` gives approximately `-7.4964e-11` for the smaller conservative
margin, using the stored baseline margin and ideal unfinished probability.
This is a presentation defect in the guarantee, not evidence that the actual
noisy measurement loses its separation.

Requested change: state the symbolic condition

\[
a<a_*=-\frac1D\log\!\left[1-
  \left(\frac{\min(\Delta_{BA},\Delta_{AB})}{2}-s_N(D)\right)\right],
\]

with the usual requirement that the budget inside parentheses is positive.
Give `a_star approximately 1.42737656e-5` only as an approximate evaluation.
If retaining a short strict decimal condition, round downward, for example
`a < 1.42737e-5`, relative to the current numerical baseline. Preserve the
existing qualification that the baseline numerical margins are not
interval-certified. A downward-rounded decimal does not itself supply that
missing certification. None of the listed example rows is affected by R1.

Resolution verified in Section 7 of the final-readback snapshot: the draft
now uses `a < 1.4273e-5` and explicitly describes it as rounded downward from
approximately `1.42737656e-5`. This is sufficient to resolve R1; adding the
symbolic expression is no longer required. This reviewer did not edit the
integrated note. The numerical non-certification qualification remains.

## Resolved clarification

### C1 [resolved]: State the unreduced initial preparation explicitly

Initial location: Section 2, reviewed lines 69-107, and Section 3, lines 139-145.

The initial draft specified the effective detector state `(I+c_L X)/2` and
linked to the reference note, but did not explicitly collect the unreduced
preparation resources. The requested clarification was nonblocking.

Resolution verified by re-reading Section 2, final-readback lines 86-92: the
physical detector starts in `|+><+|`, phase-aligned to `|chi_8>`, with the field,
detector and reference initially in product. The countdown starts at `|N>`,
the event counter has two writes available, both label registers are blank,
and the independent loss indicator is untriggered. Preparation and
re-preparation, including relative phase, are explicitly supplied resources.
The operational counter wording correctly avoids committing to a particular
zero-events-versus-two-writes-remaining numerical encoding. This resolves C1
without changing the physical formulas or claiming a preparation protocol.

## Checks against the provisional physics risks

1. **Changed benchmark and shared reference: addressed.** Sections 1-2 separate
   the original fixed-phase experiment from the co-rotating one. Removing
   `Omega` from the reduced propagator is not removal of the physical gap.
   The single coherence factor, retained reference correlations, and unresolved
   full interaction-energy commutator are stated. Clock faults affect rates,
   not the quantum reference or the between-event Hamiltonian. These are
   conditional record-probability identities, not fresh-reference channel
   identities or unrestricted catalytic reuse.

2. **Autonomy and external timing: addressed.** Ideal absorption internalizes
   the stop command, but Section 4 explicitly supplies inspection at `D=2T`.
   This is an externally specified endpoint POVM, not a dynamically implemented
   autonomous finite-window reader. Sections 4 and 7 deny arbitrary-delay
   readiness. Readout duration, timing jitter, and physical flag-reading errors
   remain outside the calculation; the draft does not claim to bound them.

3. **Occupancy is not a latch: addressed.** Acceptance is based on `C(D)=0`,
   not first passage. A previous visit to zero followed by a nonzero endpoint
   is unfinished; return to zero by inspection is accepted with whatever
   archive the specified dynamics produced. Zero- and one-event archives at
   zero remain valid. For `r>0`, the mean uninterrupted residence at zero is
   `1/u`, not permanent completion memory. No separate metastable latch,
   hysteresis, or protected first-hit bit is constructed.

4. **Thermal meaning: addressed as a limitation.** The draft correctly keeps
   `r` phenomenological and distinguishes calibration `T` from the perturbed
   mean first-passage time. Under additional single-equilibrium-bath,
   nondegenerate-ladder, and appropriate weak-coupling assumptions, detailed
   balance would require `r=exp(-beta*epsilon)`; that conditional interpretation
   does not derive `kappa`, a reservoir spectrum, a latch barrier, or total
   device dissipation. Upward clock events are not the time reverses of
   detector writing. The note does not claim thermal reversibility of the
   complete apparatus.

5. **Complete outcome accounting: addressed.** Section 4 retains 23 archive
   outcomes and seven outcomes in each marginal. Masking partial records in
   unfinished runs is a specified coarse-graining, not their physical
   destruction or postselection. No normalization by the successful-run
   probability occurs. Erasure takes priority over unfinished. The scalar
   unfinished effect follows from autonomous classical clock populations and
   complete writes, not independence of the final clock and archive.

6. **Exact erasure versus general corruption: addressed.** Sections 4-5 model
   a reliable, initially untriggered loss indicator active throughout `[0,D]`.
   All 22 pre-erasure effects are multiplied by `exp(-eta D)`; the new effect
   is `(1-exp(-eta D)) I`. Thus exposure begins at preparation, even before a
   label is written. This is a mathematically valid optimistic noise subclass,
   not a derived memory lifetime or damage-and-repair process. The failure
   indicator itself remains reliable. The exact exponential scaling concerns
   the displayed fixed-pair witness margins, not generic corruption or an
   asserted exact scaling of the optimized deficiencies.

7. **Trajectory weighting: consistent on inspection.** Section 5 uses killed
   clock propagation before the next allowed event and un-killed `Q_C` after
   event two. Quantum propagation uses actual jump times, including inactive
   waiting intervals; it is not replaced by accumulated active time. Section 4
   correctly implements leakage with amplitude `sqrt(lambda)`, not `lambda`.
   The classical initial clock state, unchanged quantum instrument, exact
   two-event cap, and state-independent total hazards are important premises.

8. **Conservative bound and its new extension: valid with the stated scope.**
   Before a first added fault the noisy and ideal processes admit identical
   clock and labelled quantum trajectories. A uniformly bounded first-fault
   intensity gives `P(fault by D) <= 1-exp(-aD)`. Ideal noncompletion adds
   `s_N(D)`; marginalization and triangle inequalities give the factor-two
   directed-margin penalty. The extension in lines 322-328 is justified for
   classical corruption with this pre-fault coupling and a uniform conditional
   hazard bound, including arbitrary record changes after the first fault.
   Replace or augment `eta` with that corruption-hazard bound as appropriate;
   the simulated erasure value is not automatically such a bound for other
   noise. The extension does not inherit the erasure scaling law or the direct
   numerical sweep. A merely average fault rate or a generic quantum jump
   rate does not establish these coupling premises. The draft's exclusions of
   no-click backaction, coherent errors, and bath memory are essential.

9. **Direct evidence and statistical interpretation: addressed.** The stored
   `x=1e-3` row gives `6.19861540193334e-5` and `6.467171922321527e-4` on the
   unchanged witnesses. This is model-specific floating-point evidence beyond
   the conservative sufficient region. The zero forward witness at `x=1e-2`
   is correctly inconclusive. The sweep equates numerical values of two
   dimensionless ratios and one rate in fixed units; it is not a universal
   noise percentage. Both POVMs remain compatible marginals of one archive.

10. **End-to-end claim scope: acceptable conditionally.** Sections 1 and 8 do
    not transfer the continuum result to noisy apparatus or infer distinct
    generated algebras, a gravitational entropy, or an aeonic transition.
    The terminal coupling, tetrahedral instrument, phase preparation,
    protected blank memories, reservoir assumptions, and instantaneous writes
    remain engineered inputs. "Finite feasibility" must continue to mean
    feasibility inside this effective model, not demonstrated material
    buildability. The phase reference and countdown are distinct resources;
    neither replaces the other or completes the clock-to-entropy bridge.

## Primary-source qualifications

Only selected relevant material was inspected, not entire source proofs.

- [Aberg, Catalytic Coherence](https://arxiv.org/html/1304.1060v3) supplies the
  energy-shift construction and explicitly qualifies time control for induced
  channels near equation (2). It does not establish this finite writer with
  the field interaction left on, or resource-free resetting and reuse.
- [Woods, Autonomous Ticking Clocks from Axiomatic Principles](https://arxiv.org/html/2005.04628v3)
  distinguishes internally triggered registration from external interrogation
  in Section 1. Its framework supports the effective-autonomy distinction,
  not a physical realization of this particular terminal gate or reader.
- [Erker et al., Autonomous quantum clocks](https://arxiv.org/html/1609.06704v3#S2)
  discusses self-contained operation, initialization, power and registers.
  Its thermal clock is a different apparatus; its resource discussion does
  not supply quantitative entropy-production or hardware-performance bounds
  for this prepared countdown and detector.
- [Maes, Local detailed balance](https://arxiv.org/html/2011.09200), equation
  (10) and Section III.1, supports the conditional rate-ratio interpretation
  and the need to identify reservoirs and energy/entropy exchanges. Detailed
  balance is not by itself a derivation of transition timescales or of this
  entire apparatus. No additional literature claim about gravitational
  entropy or ICC was independently audited here.

## Verification and limits

- Read the integrated note end to end and inspected the current `check.py`
  and relevant `results.json` entries. The three predecessor notes were read
  during the provisional review in this same exchange; the reference resource
  statement was rechecked for C1.
- Independently evaluated only the elementary cutoff expression and R1
  counterexample using Python standard-library arithmetic. This was not an
  independent reconstruction of the noisy archive.
- Re-read the complete integrated note after its hash changed during this
  review. Verified the downward-rounded cutoff and its new explanatory text;
  no other substantive change alters the physics verdict above.
- On the subsequent C1 update, re-read the added preparation paragraph and
  surrounding reference reduction. Verified the resource assumptions stated
  above and refreshed the integrated-note hash. The code and results hashes
  were unchanged in this follow-up; no new numerical execution was performed.
- **Did not rerun `check.py`**, the previous reference/clock calculations, or
  the commutant diagnostic. Reported numerical results and residuals are
  readbacks of existing output, not new reviewer executions.
- The initial dense-exponential cross-check shared `Clock.apply` when building
  its matrix. The final code now constructs the birth-death and killing entries
  independently in `clock_exponential_check`, lines 150-159. This reviewer
  inspected that correction; it addresses the shared-generator limitation.
  The revised check was not executed by this reviewer. It remains a finite
  classical propagation check, not a complete independent noisy quantum solver
  or a validation of microscopic dynamics. The separate mathematical
  re-review was pending at the time of this physics inspection; the completed
  [mathematical review](mathematical-review.md) now records a passing rerun of
  the independently constructed generator check and no outstanding findings.
  That execution belongs to the mathematical review, not this physics review.
- Did not perform interval arithmetic, high-precision certification, a Lean
  proof, an optimized-deficiency search, a full correlated-ladder noisy
  simulation, a preparation protocol, or a hardware experiment.
- Did not derive a bath, finite-duration writer, metastable latch, readout
  mechanism, reblanking cost, continuum error bound, or gravitational algebra.
- This reviewer created only `physics-review.md`. No other file was edited,
  no extra agents were used, and no release or publication action was taken.

Initial snapshot SHA-256 values (unless marked final-readback, line references
above refer to this snapshot):

```text
INTEGRATED-NOTE.md  3e9615e1f3b54f3256847eb7e9418a8d0ac2f342a5cd79f1dcbe5459b902ecdc
check.py            e140bf8ddd8a8935c6d7f5740cb94afc1be53b4a18a828bae5eb7e74cffd1eda
results.json        3861167e836915fa24cdfb0d2c86bee6ca0e0f4c03605bbea924a99b5196e797
```

Final-readback SHA-256 values:

```text
INTEGRATED-NOTE.md  d5a11aff1d2948f663c64de6c7a92061186418aff3cd0934b31b737ad047e7af
check.py            61569d895421ea93a2866556c057b13c7a2baaa22b289e2f3746b86aa02a7ddc
results.json        4a417672192968ca162708df74e55a507dcc1696d07b9cd44c10cfd6a5ba80f2
```

The final code/output revision concerns the independent dense-clock check,
not the physical formulas. The latest note revision resolves C1. No required
physics correction or requested nonblocking clarification remains in these
snapshots. Acceptance remains conditional on the stated effective-model
assumptions, not a claim that missing material or cosmological physics has
been established.

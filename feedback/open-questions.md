# Open Questions

This document accompanies version 0.4.0 (revised 16 December 2026). Its purpose is to
identify what remains unresolved.

The first selection-rule issue is isolated as a finite-dimensional
construction-or-no-go question in the
[main mathematical problem](./main-mathematical-problem.md). The tested
interaction-projection selector now has a preliminary negative answer in
[the general no-go analysis](./general-no-go-analysis.md). Independent checking
of that historical argument remains useful. The more decisive current question
is whether the block-rotation proof in Section 3 of [the manuscript](../PAPER.md)
forces the Hamiltonian to be scalar on each block of its local projection at
*every* unrestricted local minimum. A confirmed result would obstruct the stated
entanglement-contrast target on the same unrestricted domain.

The subsequent restricted EC/CAR calculation has now been tested at two,
three, and four cells. The three-cell boundary-independent robustness gate
and four-cell EC-specificity gate fail; the bounded onsite classification
identifies generic locality competition, not an EC-derived transition. See
the [three-cell report](../research/three-cell-finite-gate.md),
[four-cell matched control](../research/four-cell-matched-control-gate.md), and
[onsite closure](../research/four-cell-onsite-closure.md). No scalable,
continuum, or cosmological selector has been established.

The v0.1.5 [finite-time follow-up](../research/v015/finite-time-analysis.md)
has an entangled strict local minimum, but a product competitor has lower
cost and better recovery in the stated task. It does not select the entangled
branch physically. Separately, the [measurement example](../research/v015/operational-entropy.md)
now has a fixed POVM-relative entropy, a declared noise family and an exact
local measurement implementation. These finite tasks are closed. They do not
supply cosmological S_eff or explain a change in physical access.

The v0.1.6 [stability bound](../research/v016/entropy-stability.md) controls
restricted-state entropy at fixed finite factor dimension, conditional on an
independently justified operator-norm algebra-error bound. It does not control
an unspecified POVM or pass to the continuum without further assumptions.
The [transport review](../research/v016/transport-applicability.md) supplies
geometry along a prescribed path, not a physical path or selector. Neither
closes the main failure points below or reopens the closed selector searches.

The v0.1.7 [arithmetic reconstruction](../research/v017/arithmetic-reconstruction.md)
also does not supply a physical selector. For its exact simple-spectrum
logarithmic Hamiltonian, coherent multiplication families lie in one diagonal
symmetry orbit and preserve the restricted entropy of a fixed stationary state.
Free reference evolution also leaves the algebra unchanged. The
reference-phase-only route is closed as an ICC transition candidate under
these assumptions; its reconstruction and stability results are retained.
The broader selector question remains open, but improved reconstruction
stability alone cannot reopen this route.
Full operator-norm reconstruction is unstable under small reference errors.
The [fixed-access follow-up](../research/v017/operational-stability.md) now
provides a conditional local bound for compressed effect sets, but a common
mean-energy ceiling does not ensure uniform stability. Which independently
available reference/control resources justify the required amplitude floor,
and what remains under mixed noise, spectral errors or imperfect frequency
resolution? The finite-window result does not answer those questions.
Any different transition candidate must identify and physically justify the
assumptions it changes, its reference/coupling, its operational error metric,
and a distinction beyond state-preserving symmetries.
The result neither derives a continuum theory nor rules out other constraints.

The v0.1.8 [reference-resource study](../research/v018/README.md) distinguishes
genuine measurement-capability loss from a worse fixed readout. Its strict
inclusion requires a supplied access boundary and charge-symmetric processing;
both effect sets still span the same qubit algebra. Retaining the old input
with full symmetric joint control restores equality. Which independently
motivated physical or relational data would justify such an access boundary
in ICC, and could they select an algebra rather than merely measurement
strength within an already specified algebra? The finite example and partial
Lean verification do not answer these questions or reopen the closed selectors.

The v0.2.0 [outcome-tick study](../research/v020/README.md) gives distinct
marginal operator systems under a specified effective instrument, but retains
both in one cumulative archive. Can a fixed, resource-accounted microscopic
model reproduce the outcome-labelled instrument, including its backaction,
within stated errors? Which error class and finite-energy statistical
separation criterion should define success, given that small effect errors
alone need not preserve the exact scalar-only operator-system intersection?
Which phase reference, energy exchange, reservoir limits
and memory resources are required? The same-POVM reset counterexample prevents
substituting first-outcome agreement for instrument agreement. Neither the
analytic continuum argument nor selected Lean proofs establishes different
generated algebras, physical algebra selection or an ICC transition.

The v0.3.0 [finite-resource study](../research/v030/README.md) specifies a
shared reference and internal countdown, then retains both statistical
witnesses under small modelled faults over a finite window. Its co-rotating
readout differs from the original fixed-phase experiment. Can a fixed
microscopic writer and reader realize this labelled instrument and its
retention rule, with full interaction energy, preparation, phase, reservoirs
and memory costs accounted for? Can their errors be certified below the
required separation margins rather than inferred from numerical agreement?
An autonomous finite-window reader or retained completion latch is still
missing. The Lean statistical bounds do not derive these physical inputs.
Applying gravitational observer-entropy constructions additionally requires
the appropriate constraints, regions, clock representation and trace
calibration; the finite countdown does not supply them.

The v0.3.1 [carrier and reader](../research/v031/README.md) replaces the
inserted ideal copy within one calibrated one-write model, with finite-window
disturbance and mean-energy bounds. It does not supply a persistent latch,
second write or the preceding archive's statistical margins.
The separate [access branch](../research/v031/access/README.md) now gives a
conditional scalar-to-nonscalar readout-algebra change under hard timing
support, while the Weyl-pair label-noise example obstructs a different exact
algebra distinction. What physical clock and switching resources justify
the required support without postselection? If only small tail probabilities
are available, which finite-resource statistical access criterion should
replace exact algebra exclusion? Can the late signal be bounded usefully
with explicit preparation, energy, readout and sample costs? Neither example
derives a full regional algebra, autonomous selector or cosmological transition.

The v0.3.2 [one-way capture branch](../research/v032/README.md) gives a
conditional complete-record distinction, not a selected change of access.
The tested uncensored clock tails and common-mode finite-reservoir proposal
do not protect the first interface. A strictly one-way network does, under
its stated causal-dilation and local-port assumptions. Can those conditions
be derived from a physically justified model that includes capture latency,
storage, terminal inspection and reservoirs? Which reverse channels or
finite-band corrections preserve a useful operational bound, and which
destroy exact scalar access? Can an observer's access to the two ports be
derived without supplying the desired sequence? The analytic margin at
`T=8` does not generate that read time or close preparation and energy costs.

The v0.4.0 [single-slot comparison](../research/v040/README.md) fixes the
analyzer and derives non-nested input algebras for successive pointer
contents. A full archive reproduces the earlier slot exactly. A freshness
flag restores algebraic inclusion at the deadline, but the optimal
single-record simulation error at $\theta=\pi/4$ is still $\eta p_2/4$.
Which physical interactions determine whether the reader can access the
old sign, a timing signal, or only the flag? Can we bound the error when
an auxiliary record retains partial information about the overwritten sign?

The separate virtual sampler compares two prescribed histories, not qubit
measurements. Would a second storage mode change its predicted delay
dependence beyond the uncertainty fixed by independent calibration?
Relating a detectable voltage difference to qubit measurement recovery
would require an explicit joint model of the detector and reader.

## Main failure points

1. Can the placeholder relation $\mathcal{R}$ be replaced by an intrinsic and
   non-circular rule that selects a candidate pair $T_n$ of relevant
   local-algebra embeddings?
2. Which physically justified observational or subalgebra-relative entropy
   defines cosmological `S_eff`? The finite POVM entropy is now explicit, but
   its chosen measurements are not cosmologically derived.
   What common physical reference, trace normalization, renormalization and
   horizon accounting make entropies of different gravitational algebras
   comparable?
3. Can the selected clock/rest decomposition satisfy a suitable global
   constraint and recover conditional dynamics without arbitrary clock choice?
4. What observation would falsify the central hypothesis fastest?
5. Can a physically selected change of embedding yield the required lower
   effective entropy without confusing refactorization with mere restriction or
   coarse-graining, neither of which guarantees an entropy decrease?
6. What would connect the finite measurement-entropy comparison to physical
   algebra selection and thermodynamics, rather than merely to its stipulated
   laboratory measurements and records?
7. Can the mechanism survive extension from finite-dimensional type-I systems
   to the type-III local algebras of QFT or type-II gravitational algebras that
   arise after observer or clock dressing?
8. Is the proposed algebraic-readability transition physically distinct from
   exactly periodic finite-dimensional quantum cyclic models, or only a change
   of description?
9. What supplies the low-entropy boundary, record formation, and typical
   observational-entropy growth required for a thermodynamic arrow?
10. What justifies the assumed pure stationary global state, and can the
    proposal be generalized consistently if the global state is mixed or only
    approximately stationary?
11. Can an intrinsic selector generate a repeatable family of aeonic boundaries
    and compatible within-aeon histories, rather than only one boundary pair?
12. What relationally derived data can make the selector's input differ between
    aeonic regimes while $\rho$ and $H$ remain fixed, and can those data be
    defined without presupposing an external time or the desired algebra?

## Technical questions

1. Is the arbitrary-dimension no-go argument for the interaction-projection
   selector correct, including the reduced-state-purity proof that an entangled
   isolated eigenstate supplies arbitrarily nearby, non-equivalent
   degenerate-block directions in the quotient?
2. Can a genuinely different selector evade that obstruction without encoding
   the target entropy? On the finite bipartite factor-algebra domain, the
   Gaussian minimal-scrambling criterion is already proportional to the tested
   interaction cost (see the main mathematical problem), so it does not evade
   the obstruction under the same assumptions. The tested finite-time
   functional permits an entangled strict local minimum but does not prefer
   the displayed branch globally or in the specified recovery task. A new
   candidate would need independent physical inputs, not a favorable time
   window or a desired entropy chosen afterward.
3. What exactly is the observable algebra `A_n` in a cosmological setting?
4. Which intrinsic data define the admissible family of embeddings
   `E_lambda`: relational clock data, asymptotic observables, boundary
   conditions, a Hamiltonian, or a global constraint? How do those data vary
   between conditional regimes without being inserted by hand?
5. Can the entropy/readability distinction be grounded in existing algebraic
   quantum field theory or holographic entropy?
6. Does the hypothesis require de Sitter holography, or can it be stated
   independently of a specific asymptotic spacetime?
7. Can the finite-dimensional illustration be extended beyond established
   factorization relativity by adding a non-arbitrary, physically motivated
   family of accessible algebras?
8. What physical principle selects the new factorization: Hamiltonian locality,
   pointer-state robustness, boundary conditions, or something else?
9. Can the proposal identify an observable or mathematical result that is not
    already obtained by the exactly periodic model of Carroll, Diachenko, and
    Dulani?
10. Does a proposed selector return a unique or stable physical equivalence
    class, or only one representative among globally unitarily related
    descriptions?
11. Does the selected clock algebra satisfy a Page-Wootters-type global
    constraint, and how are alternative clocks excluded without selecting the
    desired history by hand?
12. Which observational entropy and coarse-graining define the thermodynamic
    arrow along the conditional history?
13. What operational criterion defines $\sim_{\mathrm{phys}}$ so that globally
    unitarily related embeddings can be classified as equivalent or physically
    distinct without circularity?
14. For a finite or imperfect clock, which normalized time POVM and clock
    instrument realize the intended Page-Wootters conditional states?
15. What intrinsic relational parameter defines the regimes labeled by
    $\infty$ and $0$? If they are genuine limits, in which topology do the
    states, algebras, or embeddings converge?

## Extension-specific questions

1. Can $T_{\mu\nu}^{\mathrm{info}}$ be derived covariantly from the global state
   and selected observable algebra rather than introduced as a label?
2. Can the informational dark sector reproduce CMB acoustic peaks, BAO,
   lensing, Bullet Cluster separation, halo phenomenology, and structure
   growth without a particle dark-matter degree of freedom?
3. Can correlations associated with another aeonic decomposition appear as
   gravitational memory without being treated as a signal travelling from a
   temporally previous universe?
4. Is loss of a rest-mass scale required only for a conformal version of the
   boundary relation, and if so, does it occur dynamically or through local
   inaccessibility? If local access is lost, what establishes that mass scales
   also become irrelevant to the effective equations and gravitational
   backreaction used in the identification?
5. Can dark energy provide intrinsic boundary data $\lambda$ or a genuine
   algebra-selection mechanism rather than only extreme dilution?

## Feedback requested

Strong objections are preferred over general encouragement. Please focus on
places where the formulation is wrong, underspecified, redundant with existing
work, or inconsistent with observations.

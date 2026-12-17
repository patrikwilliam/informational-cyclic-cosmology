# Carrier: Independent Physics-Side Review

> Historical bounded AI review of the working-source snapshots identified
> below, including its dated correction recheck. Not external peer review,
> formal certification, or endorsement of the relocated/edited package.
> Only this notice and Markdown link destinations were changed in this copy.
> Links navigate to packaged counterparts; quoted line numbers refer to the
> historical source, not current line anchors. Original hashes and verdicts
> are preserved. See [publication context](../README.md#review-provenance)
> and [copy provenance](../source-provenance.json).

4 November 2026. Unreleased. Source-based AI assessment, not external peer review. This pass does not adopt the preceding "Established" verdict or replace the separate operator-proof review. Only this review file was written; no release, report, code, or result file was changed by this reviewer.

## Findings, By Severity

1. **[P2: scope wording, not a fatal theorem error] Qualify "recoil" as carrier momentum/energy exchange.** [report.md:55](report.md) includes recoil among effects retained by the quadratic propagator. However, [report.md:21](report.md) expressly excludes mechanical support/recoil. The Hamiltonian has no support position, momentum, mass, or state. It can include carrier momentum changes associated with the prescribed potential and internal transitions, but not support recoil or support-induced decoherence. Qualifying that sentence would remove a consequential ambiguity without changing the stipulated theorem.

2. **[P3: attribution wording] "Fast internal drift" reverses the intended hierarchy.** [report.md:97](report.md) should say fast passage relative to internal evolution, or negligible internal drift during passage. Jacob et al.'s condition is `tau * Delta_Y / hbar << 1`, not rapid internal evolution during the encounter. The subsequent numerical ratio has the correct direction. [Primary source, v3, Section 2.3](https://arxiv.org/html/2108.13369v3#S2.SS3).

**No fatal physics contradiction in the expressly conditional one-write claim was identified.** That is not an independent certification of the infinite-dimensional inequalities. Missing material couplings, support mechanics, and a physical reader are already acknowledged at [report.md:8](report.md); they remain apparatus-level gates, not newly discovered counterexamples to this narrower claim.

## Checked Steps

### 1. Activation And Supplied Resources

The writer is internally activated in the limited dynamical sense: after the supplied preparation, carrier motion through a fixed spatial profile produces the encounter under one time-independent Hamiltonian. There is no prescribed time-dependent pulse envelope. Preparation of the incoming state, calibration, spatial anchoring, and choice of a read time remain supplied. It is neither a self-preparing apparatus nor an internally generated arrival/stop process. The finite Gaussian tails also mean approximate engagement/disengagement, not an exact switch. Sources: [report.md:13](report.md).

The resource ledger is substantive:

| Supplied item | Physical meaning and boundary |
| --- | --- |
| Exact `G = W + W^dagger` | The desired instrument, labels, phases, and edge completions are encoded in the coupling, not selected by motion. |
| Coherent `chi_8`, all 12 R levels | Mean reference energy is 4.4; phase coherence and preparation are resources, not just this mean energy. |
| Minimum-uncertainty incoming Gaussian | Position, momentum, purity, and synchronization are supplied. Finite energy moments do not mean compact position or energy support. |
| Pure five-state blank, `H_M = 0` | Degeneracy removes a bare label-energy splitting, not preparation, readout, capacity, or eventual reblanking costs. |
| Static `f(X)` and its spatial origin | Prescribed geometry and coupling profile; no microscopic construction or mechanical support state. |
| Ideal label channel and optional isolated L | Operational readout assumptions, not implemented reader dynamics. |

The exact finite target is traceable: tetrahedral matrices are set in [research/v020/check.py:13](../../v020/check.py), inserted into each charge sector with both edge completions in [reference/check.py:72](../../v030/reference/check.py), then used directly to construct the writer in [carrier/check.py:24](check.py). The reference's mean energy is not a substitute for these coherence and calibration inputs. This is an engineered feasibility construction, not independent physical selection.

### 2. Energy Conservation And Actual Transfer

For uninterrupted evolution the correct identity is

```text
Delta<H_0> + Delta<K> + Delta<V> = 0,
K = P^2/(2m),  V = f(X)G.
```

`H_0` includes the always-on `g Q tensor Z`; conserving bare D+R energy alone would miss it. Initially `<V> = 0` because the blank is orthogonal to the written labels, although `V Psi_in != 0`. The finite-endpoint bound on `<V>` therefore matters. These distinctions are correctly retained at [report.md:91](report.md). Small trace distance or state-norm error alone cannot control the expectation of unbounded K.

**Nevertheless, conservation plus bounded internal and interaction observables does give a conditional bound on actual mean kinetic-energy transfer.** For the parent's additional `|F=0,D=0,chi_8,blank>` probe, the instantaneous target write leaves `H_F` and total bare D+R energy unchanged and changes detector `<Z>` from 1 to 1/3. Thus

```text
Delta<H_0>_ideal = -(2/3) g Q_00 = -7/150.
|Delta<K> - 7/150| <= 12.71 e + v_end.
```

Here `e` bounds half trace distance on the retained internal output, the internal bandwidth is at most 12.71, and `v_end` bounds the final absolute interaction mean. The intermediate estimate `|<H_0>_actual - <H_0>_ideal| <= 12.71 e` follows by subtracting the bounded internal observable's spectral midpoint; it does not require continuity of the kinetic-energy expectation. Free evolution after the target write preserves `<H_0>`, and label dephasing also preserves it. The tetrahedral channel identity and the unchanged bare charge are visible in [research/v020/check.py:98](../../v020/check.py) and [reference/README.md:126](../../v030/reference/README.md).

I read the parent's exact-rational implementation at [audit_check.py:38](audit_check.py) and its stored result at [audit-results.json:15](audit-results.json). Conditional on the analytic channel estimate, it gives the positive carrier gain interval approximately `0.0454296` to `0.0479037`. This is an additional probe, not a released witness preparation. It avoids subtracting two floating-point kinetic means near `5e15`.

This establishes conditional mean-energy exchange within the declared writer, not its fabrication/preparation cost, work-extraction performance, or a reader energy budget. The balance applies to uninterrupted evolution only. Inserting the ideal copy/dephasing channel can exchange interaction energy; neither `H_M = 0` nor an isometry prices that intervention. The report explicitly excludes such pricing at [report.md:75](report.md).

### 3. Static Support And Nonrelativistic Units

Static external geometry can be conservative without being mechanically closed. In this model `[H,P] = i f'(X)G`, so carrier momentum is not conserved. A stationary potential can supply momentum exchange without explicit time-dependent power; the reacting support is outside the Hilbert space. Including a finite-mass support would require its kinetic energy, localization, and joint dynamics. That is an additional apparatus model, not a contradiction of the current fixed-background problem. Sources: [report.md:17](report.md).

The explicit `v = 10^8` is not a speed in metres per second. Restoring length and time units `ell_*`, `t_*` gives energy unit `hbar/t_*`, mass unit `hbar t_*/ell_*^2`, and physical mean velocity `10^8 ell_*/t_*`. A nonrelativistic implementation needs that velocity and the relevant momentum spread small relative to relativistic scales; the note specifies no conversion or error budget. Conversely, the bare numeral does not prove superluminal motion.

Changing units cannot remove the dimensionless resource hierarchy: the stated kinetic mean is approximately `1.1e15` times the reference mean energy. The coupling peak is a supplied Hamiltonian scale, not a measured energy expenditure. The fixed-mass `v -> infinity` family cannot remain nonrelativistic indefinitely at fixed physical units. The alternative fixed-speed family increases mass and spatial precision instead; its formal scaling does not establish available materials, coupling synthesis, support stability, or relativistic accuracy. These qualifications agree with [report.md:80](report.md).

### 4. Primary-Source Applicability

**Jacob et al., arXiv:2108.13369v3.** Sections 2.1, 2.3 and 3.1.1-3.1.2 treat fixed-system, one-dimensional quadratic-kinetic scattering. The comparison is `Y = FDRM`, `H_Y = H_0`, `nu = G`, and spatial potential `f`, retaining QZ inside the combined internal Hamiltonian. Their other regime conditions are high kinetic energy relative to the potential, semiclassical spatial variation, and, for a pure Gaussian, `p_0 >> sigma_p >> Delta_Y/v`. The reported ratios are compatible with these conditions; increasing v while holding the coupling fixed would not preserve the write angle. Their asymptotic scattering map and approximations do not supply this note's finite-read-window, arbitrary-input/ancilla certificate, endpoint interaction bound, or reader. Those must come from the note's own argument, not citation transfer. [Primary v3 text, Sections 2-3](https://arxiv.org/html/2108.13369v3#S2); local use: [report.md:97](report.md).

**Miyadera, arXiv:1505.03707v2.** Section III Condition 1 requires `[V,rho tensor sigma(t)] = 0` for every system input and all `t <= t_0`; Condition 2 requires a nontrivial later interaction. Theorem 1 concludes that the total Hamiltonian is unbounded both below and above. The carrier Hamiltonian is lower bounded because its kinetic term is nonnegative and the other terms are bounded. Its Gaussian already overlaps the support at preparation, with a nonzero action of V on the blank input, so Condition 1 fails. Zero initial interaction mean is insufficient. The theorem therefore does not exclude this approximate finite-time encounter or prove its accuracy. Example 2 explicitly discusses relaxed switching with quadratic kinetics and Gaussian states. The sharp-measurement tradeoff in Theorem 3 also cannot simply be imported: it assumes Condition 1 and a perfect sharp measurement, not this approximate labelled POVM construction. [Primary v2, Section III and Theorem 3](https://arxiv.org/html/1505.03707v2); local use: [report.md:102](report.md).

### 5. Finite Retention, Reader, And Reuse

The claim covers a chosen read time in a length-1 interval, not permanent records, continuous observation, or a pathwise assertion that no transient change ever occurs. In the ideal comparison, `H_0` acts trivially on M; in the actual model residual carrier coupling remains. The hold term grows with the selected duration, so this certificate does not establish an arbitrarily long record lifetime at fixed resources. Sources: [report.md:59](report.md).

The copy-reader test is explicitly a different intervention protocol. Under its assumed isolated L and the separately audited norm estimate, the zero-ideal-probability mismatch projector justifies a squared *joint* probability bound. Conditional on first label j, division by the actual `p_j` is indispensable. General label-distribution error remains linear. This is conditional retention semantics with an ideal reader, not a supplied autonomous physical reader.

Uniformity over all FDR inputs and spectator correlations is the right composability boundary: it does not require R to be reset or uncorrelated before a second use. It does not implement that use. A second carrier, fresh blank, timing, residual first-carrier coupling, and protection of the first record still require a joint model or justified channel composition. Applying the one-write number twice cannot silently disconnect the first carrier or replace its memory. Sources: [report.md:22](report.md), [report.md:109](report.md), and [reference/README.md:78](../../v030/reference/README.md).

No archive margin transfers: the released reference calculation uses a particular two-tick law, phase evolution, and retained-record protocol. The carrier replaces only a declared single write. It supplies neither that stochastic schedule nor an equivalent full archive. The distinction is explicit in [reference/README.md:182](../../v030/reference/README.md) and [report.md:9](report.md).

## Remaining Scope And Verification

- The unbounded-operator/domain, finite-hold, and copy-projector proofs remain the separate mathematical review's responsibility. This physics review is not an additional formal proof certificate.
- The parent reports exact scalar verification below `2e-6` and a full 360-dimensional/all-sector check. I inspected its source and stored outputs, but did not rerun them or perform propagation. The original `check.py` is a smaller diagnostic, not a device simulation.
- The original `check.py` and reference-source SHA-256 values were independently read and match [results.json:3](results.json). Reviewed report SHA-256: `462679b4bde642bb4528c9beac96d4f8185aa64beb9565784796af057f8b8f10`.
- Open apparatus requirements are justified coupling/preparation resources, support mechanics or a controlled fixed-support approximation, and a reader with explicit coupling, disturbance, and energy accounting. These are not defects of an expressly conditional one-write theorem.
- Two-write reuse, lifetime beyond the finite interval, arrival/stopping statistics, and archive comparison remain unproved here. No cosmology requirement is imposed as a defect of this deliberately narrower theorem. No installation, new agent, full simulation, or release change was performed by this reviewer.

## Gate Verdict

**Conditional physics-consistency pass for the specified engineered one-write model, contingent on the separate mathematical audit.** No fatal physical obstruction was found within those assumptions. The resource costs are large, the support is static external geometry, and a physical reader is absent; the result must not be called a mechanically closed or fully resource-accounted apparatus.

The parent energy probe strengthens the conditional accounting: actual mean carrier energy gain can be bounded using conservation and bounded internal/interaction observables. It does not establish preparation or reader costs. Correct the recoil and drift wording before promoting the note's conclusions. The full-apparatus, two-write/archive, and independent-selector gates remain **not passed**. No extension was undertaken or certified by this review.

## Correction Recheck: 4 November 2026

Re-read the complete amended report. Current source SHA-256: `6d481fd01290092250dbf75f3e8a699966d6be398798790f3289c47c9142c092`. This addendum supersedes the two outstanding wording findings above; the original review and source hash remain as the historical record.

- **P2 resolved:** [report.md:55](report.md) now distinguishes carrier momentum/energy exchange from unmodeled support recoil and support-induced decoherence.
- **P3 resolved:** [report.md:97](report.md) now states passage fast compared with internal evolution, consistent with the previously checked primary source.
- [report.md:22](report.md) explicitly requires the prepared carrier to be initially independent of FDR and spectators. The strong-integral and comparison-phase changes at [report.md:36](report.md) and [report.md:54](report.md) introduce no broader physical claim; their operator-proof validation remains with the mathematical review.
- [report.md:111](report.md) accurately summarizes the checked additional energy probe, its conservation-based bound, uninterrupted-evolution condition, and exclusion of inserted-reader costs. It does not infer kinetic-energy continuity from trace closeness or claim preparation costs are accounted for.

**No new physical overclaim identified.** The conditional one-write verdict stands: stationary support remains external geometry, the physical reader remains absent, and no permanent-record, two-write/archive, full-apparatus, or independent-selector claim is gained. The review attribution at [report.md:110](report.md) correctly labels these as bounded AI reviews, not external peer review. Audit-JSON regeneration is pending with the parent and was neither performed nor verified in this recheck. Only this addendum was written; no extension or release change was made.

# Event-Ordered Access: Common-Mode Cascade Gate

> v0.3.2 packaging note: the dated text and AI reviews below retain their
> historical scope, including statements about the then-unchanged release.
> Only this notice and the reproduction path were added or adjusted here.
> Code and retained results are byte-identical to the source; fresh diagnostic
> records and provenance are described in the [supplement index](../README.md).

10 November 2026. Working research only; v0.3.1 is unchanged. This is a new
finite analogue, not an implementation of Appendix G's scalar field experiment.
No novelty, independent human review, physical reader, or ICC-selector claim.

## Result

There is now a small explicit Hamiltonian problem, but not a successful physical
access mechanism. The calculation separates three statements:

1. In an ideal Markov cascade, a common-mode target shift of the two upper source
   levels can make the entire first marginal output target-independent while
   leaving the second informative. This concerns full output states, not just
   count rates, and includes unfinished sectors at finite analysis times.
2. That source-level symmetry alone does not guarantee the same property for a
   finite reservoir. An explicit three-dimensional reachable sector already
   gives an analytical counterexample. Both outputs then generate the same
   diagonal target algebra, despite different statistical sensitivity.
3. Small finite-band calculations reproduce this leakage in additional models.
   They do not prove a universal finite-reservoir obstruction or a continuum
   limit. They also do not turn emitted fields into durable measurement records.

The result is a constrained candidate and a falsified sufficiency condition,
not a new proof that ICC works or cannot work.

## Candidate and Physical Motivation

Use a target qubit Q=Z, a three-level source u,a,g, and two specified emission
channels. The source follows the cascade u -> a -> g in the ideal decay limit.
Compare an intermediate-only shift with

\[
H_{\rm int}=\chi Q\otimes N,
\qquad N=|u\rangle\langle u|+|a\rangle\langle a|.
\]

This common-mode choice gives first transition energy E_u-E_a, independent of
Q, and second transition energy E_a+chi Q. It could be motivated by coupling to
a conserved occupancy shared by u and a. This is a proposed physical input,
not a derived symmetry of an identified material. Equal charge alone is not
enough when the interaction or bath resolves the internal states differently.

The distinction is encoded in a proposed physical coupling, not inferred from
entropy. Whether nature supplies that coupling and the necessary reservoir
properties is precisely the question being tested. No time windows, successful
run selection, or numerical fitting of a target algebra is used here.

## Exact Finite Counterexample

For one mode in each reservoir, positive bare energies E_u=13, E_a=5,
omega_1=8, omega_2=6, chi=1/2, and both couplings equal to one, the reachable
sector for q=+/-1 has relative Hamiltonian

\[
H_q=\begin{pmatrix}0&1&0\\1&0&1\\0&1&1-q/2\end{pmatrix}.
\]

The removed scalar energy 13+q/2 affects no output probabilities. Start in
(1,0,0). Let p_1^q be the probability that the first field contains its quantum,
including both intermediate and completed source sectors, and p_2^q the
corresponding second-field probability. Without conditioning,

\[
p_1^+(t)-p_1^-(t)=-t^6/180+O(t^8),\qquad
p_2^+(t)-p_2^-(t)=t^6/36+O(t^8).
\]

The [derivation](derivation.md) bounds the remainders on 0<t<=1/200, proving
both differences are nonzero there. Both induced target algebras are therefore
span{I,Q}; the second channel is more sensitive, not a different exact algebra.
This disproves common-mode source symmetry as a sufficient condition for full
first-output blindness. It does not exclude stronger physical protection.

## Small Numerical Cross-Checks

We also used 4, 8, and 12 modes per reservoir, keeping the same bandwidth and
coupling prescription. The largest sector is 157-dimensional per target value.
All vacuum and source sectors are retained; nothing is normalized on emission.

At analysis time t=2, the full-output trace distances between the two target
inputs were:

| Modes per channel | First output | Second output |
| --- | --- | --- |
| 4 | 0.0191468 | 0.1163402 |
| 8 | 0.0189813 | 0.1146475 |
| 12 | 0.0189482 | 0.1143460 |

These are floating-point diagnostics in arbitrary model units, not certified
experimental margins. A material measurement attaining these distances is not
constructed. Increasing mode count at fixed bandwidth is not taking a Markov
limit. In this sweep even energy-mode populations reveal first-output leakage,
while total stage populations happen to agree between target inputs to roundoff.
Counting alone would miss that information.

Controls with no target coupling and with no second transition give zero output
distinction to numerical precision. Trace, positivity, two independent partial
trace implementations, eigenvector residuals, and total interacting energy
conservation passed. Maximum energy residual was below 4e-14. The numerical
execution took less than one second locally, excluding the analysis and review.

## Decision and Next Bounded Question

Do not promote the equal-rate Markov illustration into a physical algebra
selector. Do not enlarge the reservoir merely to seek a favorable example.

The next meaningful question is:

> Can an independently motivated symmetry or local causal isolation protect
> the complete first-output channel, including reservoir feedback, while
> retaining a nontrivial second-output channel and a finite material record?

A proposed answer must protect the whole channel, not just one transition
frequency or its count statistics. If it only makes leakage small, that is an
approximate operational claim; exact generated-algebra distinctions need a
separate justification. Ordered emissions also do not guarantee that a first
detector has finished writing before the second emission.

We stop here rather than adding an assumed perfect latch or an externally
switched source. No observer-derived algebra embedding, retained-record
instrument, spacetime support theorem, entropy functional, or cosmology follows.

## Reproduction and Reviews

Run from the repository root with Python and NumPy:

```sh
python3 -B research/v032/event-ordered/check.py
```

The script prints a report and writes nothing unless `--output PATH` is supplied.
[results.json](results.json) is the retained run, including the script hash,
all times and controls, and exact rational Taylor checks. The analytical
operator and field arguments are not machine-verified by these checks.

- [Derivation and scope](derivation.md)
- [Mathematical review](mathematical-review.md)
- [Physics and literature review](physics-review.md)

These are AI-assisted internal checks, not independent human peer review.
No Lean, PDF, archive, or release update was performed.

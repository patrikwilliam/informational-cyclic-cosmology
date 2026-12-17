# v0.3.1 Carrier, Reader And Access Supplements

Publication-context copies of the 4 November 2026 carrier/reader working
sources. This directory is a
research supplement, **not a release archive or release certification**.
It supplies one prepared carrier, one write and, in the reader extension,
one coherent energy-bearing reader stage. It does not inherit any v0.3.0
two-write archive, stopping-law comparison or separation margin.

The 6 November integration also includes a separate
[timing and causal-access supplement](access/README.md). It packages an
exact Weyl-pair label-noise obstruction and a conditional local-field example
with scalar early and nonscalar late generated readout algebras. Hard
timing-support bounds, probe preparation, compact switching and terminal
access remain supplied. The earlier Erlang clock does not satisfy those
support bounds. These results are not composed with the carrier model,
do not establish full regional access or an ICC selector, and have no Lean
coverage. Run their independent standard-library diagnostics with:

```sh
python3 -B research/v031/access/run_checks.py --timeout 30
```

The three-suite runner and Lean coverage below concern only the carrier
and reader branch. See the access index for its separate provenance and
review boundary. The retained [access run record](access-check-record.json)
is a separate diagnostic record with hashes relative to `access/`;
`check_release.py` validates it against those packaged sources.

## Contents And Evidence Levels

| Artifact | Scope |
| --- | --- |
| [Carrier derivation](carrier/report.md) | Analytic finite-window, full labelled-channel half-diamond bound below `2e-6`, with an assumed ideal copy reader |
| [Original carrier diagnostic](carrier/check.py), [result](carrier/results.json) | NumPy finite identities and floating-point evaluation of one resource point; largest matrix 120 |
| [Carrier audit](carrier/audit_check.py), [result](carrier/audit-results.json) | Exact `Fraction` scalar inequalities conditional on the analytic proof; separate NumPy full-sector checks, largest matrix 360 |
| [Reader derivation](reader/README.md), [diagnostic](reader/check.py), [result](reader/results.json) | Same carrier through two ordered profiles; analytic full-channel bound below `6.33e-6`, exact scalar inequalities, NumPy sector/gate/energy checks and four sampled spatial derivative checks |

The reader's 1800-dimensional internal model is decomposed into blocks of
at most 150, including all eleven interior sectors and both edges. These
are finite diagnostics, not physical quadratic-kinetic propagation. Exact
`Fraction` arithmetic certifies the conservative scalar substitutions, not
the infinite-dimensional operator/domain proof. The latter remains an
analytic argument under the stated Hamiltonian and preparation assumptions.
General label TV error is linear in the isometry error; squared bounds apply
only to zero-ideal-probability events, with the actual probability denominator
retained for conditional mismatch claims.

The carrier-only and reader energy probes are additional fixed preparations,
not released archive witnesses. Their kinetic-energy intervals follow from
conservation plus bounded internal/interaction energy, not continuity of an
unbounded observable under trace-distance error. Terminal reader pinching
has a signed mean-energy jump, not a derived amplifier/reset cost.

## Run The Three Diagnostics

Use an existing Python 3 environment with NumPy; nothing is installed by this
package. From the repository root:

```sh
python3 -B research/v031/run_checks.py --timeout 120
```

Or run the three programs individually (without the shared deadline wrapper):

```sh
python3 -B research/v031/carrier/check.py
python3 -B research/v031/carrier/audit_check.py
python3 -B research/v031/reader/check.py
```

The unchanged imports are `carrier/reader ->`
[v0.3.0 reference/check.py](../v030/reference/check.py) `->`
[v0.2.0 check.py](../v020/check.py). Keep those published source files at their
repository paths. There is **no working-note runtime dependency**, no package
installation, no network operation, and no Lean execution. Code scope strings
such as "unreleased research" are deliberately retained byte-for-byte; this
index supplies the new publication context without modifying reviewed code.

The runner uses subprocesses with assertions enabled and **one shared total
timeout**, including comparison and hashing work. Timed-out process groups
are killed and reaped; process cleanup/report writing may add a small amount
of wall time after the deadline. Each run gets a fresh ignored directory
under `carrier/verification-output/`, containing all available result JSON,
stdout/stderr logs and `checks-results.json`, including failure records.
The record includes interpreter/NumPy versions, source and result hashes,
commands, timings, comparisons and explicit exclusions. Baseline JSON is
never overwritten by the runner. Numerical comparisons use relative
tolerance `1e-10` and absolute tolerance `1e-12`; exact fraction strings,
keys, hashes and nonnumeric fields must match exactly. No result fields are
silently excluded from ordinary rerun comparisons.

To retain the compact numerical record used by integration checks:

```sh
python3 -B research/v031/run_checks.py --timeout 120 --record release-check-record.json
```

The record is saved at `research/v031/release-check-record.json`, with
`source_sha256` paths relative to `research/v031` and three `suites` entries.
Add `--replace-record` to explicitly refresh this canonical record after
source changes. Alternatively choose a new `.json` path inside `carrier/`
or `reader/`, relative to this supplement; existing alternatives and all
source/result files are protected from replacement. This is a diagnostic
run record, not a paper/PDF/Lean/release check. Focused runner tests can be
run with `python3 -B research/v031/carrier/test_run_checks.py`.

## Review Provenance

The [carrier mathematical](carrier/mathematical-review.md),
[carrier physics](carrier/physics-review.md),
[reader mathematical](reader/mathematical-review.md) and
[reader physics](reader/physics-review.md) reviews are **historical bounded
AI source assessments**, including their dated correction/integration
addenda. They are not external peer review or endorsement of modified source,
the relocated package, the paper or any release artifact. The separate
[mathematical](../../feedback/v0.3.1-pdf-mathematical-review.md) and
[physics](../../feedback/v0.3.1-pdf-physics-review.md) publication reviews
identify the manuscript and PDF they assess.

Only a historical-copy notice and parsed Markdown link destinations changed
in each review. Original findings, verdicts, SHA-256 strings, quoted line
numbers and source-snapshot paths remain intact. Links point to accessible
packaged counterparts; line references are historical labels, not promised
current line anchors. Links formerly targeting the working parent index now
lead to the context below, not an asserted identical historical document.
Original result bytes are retained under
[carrier/source-snapshot/](carrier/source-snapshot/) and
[reader/source-snapshot/](reader/source-snapshot/).

[source-provenance.json](source-provenance.json) records original and packaged
hashes, source-to-destination mappings, parsed link transformations, explicit
publication-text changes and the relocation run. All three Python files are
byte-identical copies at the same folder depth. Result JSON was rerun at the
new paths; report/README hashes and path keys therefore legitimately differ.
The packaging comparison checks all other fields against the retained
historical results, without replacing their old hash trail. Working-note
files were not overwritten. The manifest is provenance, not a new review.

## Historical Integration Context

The source index was `working-notes/writer-directions-2026-11-04/README.md`.
It coordinated other directions that are not imported into this package.
Historical review links to that index are navigation replacements to this
section; its old hashes continue to identify that older document, not this
summary. The scoped comparison contract is retained here:

- Keep F,D,R and the always-on QZ Hamiltonian; compare the finite-reference
  labelled instrument, including quantum backaction and correlations.
- Declare the prepared carrier, reference, pure registers, geometry and
  target-encoded couplings. Fix the comparison picture and outcome alphabet
  in advance; do not postselect failed, incomplete or reflected writes.
- Retain finite-endpoint interaction energy. Conservation does not price
  preparation, coherence, support mechanics or physical terminal readout.
- Retain conditional-probability denominators and finite holding scope.
  One-write control, a coherent reader stage, two-write composition,
  arrival/stopping laws and an archive comparison are distinct questions.
- The reader closes the assumed-copy gap only within the declared calibrated
  Hamiltonian. It is reversible, not a latch or a complete apparatus.
- No reference reset, second write, new archive margin, independent algebra
  selector, material realization or ICC evidence is established here.

The numerical runner does not execute, inventory or certify the `lean/`
tree. The [Lean supplement](lean/README.md) documents 33 checked declarations,
including helpers and exact counterexamples, and six rejected false controls.
It covers selected norm, finite-matrix and conditional scalar statements,
not the continuum propagation or full labelled-channel estimate. These
proofs are separate from the numerical diagnostics.

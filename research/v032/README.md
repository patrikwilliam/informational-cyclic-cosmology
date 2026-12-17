# v0.3.2 Semicausal And Event-Ordered Supplements

Prepared 11 November 2026 for local ICC v0.3.2: publication-context copies of
three 10 November 2026 research notes. This index supplies the current release
supplement context and supersedes their historical "working notes only",
"not a release amendment" and "no release update" status labels, not their
dated scientific findings or review/execution limitations. The original
packaging supplied no new proof verification or microscopic apparatus.
The 11 November [Lean addition](lean/README.md) now checks selected finite
generator and conditional statistical statements only. Its coverage map
supersedes the copied notes' blanket lack-of-Lean statement for those
components, not their other historical limitations. No human review or
microscopic apparatus is supplied. Paper/PDF construction is separate.

## Contents And Boundaries

- [Clock-tail obstruction](clock-tail/README.md): the unchanged field POVM
  acquires a nonscalar early effect under an independent uncensored Erlang
  clock. This does not exclude a physically derived abort/enable mechanism.
- [Event-ordered access](event-ordered/README.md): common-mode source shifts
  protect the first output only under the stipulated ideal Markov assumptions.
  The exact finite-bath counterexample disproves that source symmetry alone is
  sufficient; it is not a universal finite-reservoir no-go theorem.
- [Semicausal capture](semicausal/README.md): exact one-way Markov closure and
  effective capture/erasure channels give a conditional analytic certificate,
  including `TV_M2 > 7/125` and simulation error `> 7/250` at `T=8`.
  The conserved-total-charge obstruction is retained: a fixed-charge or
  charge-diagonal full dilation removes the desired late signal as well.

The semicausal certificate is within the stipulated Markov model, not a proof
of microscopic directionality, finite-response capture, physical terminal
readout, a complete energy ledger, or an ICC selector. Its exact scalar
arithmetic supports the written argument; floating diagnostics are not an
operator proof or hardware error budget. All unfinished and erased outcomes
remain in the models' archives.

The [11 November semicausal clarifications](semicausal/README.md) explicitly
fix the initial joint reference state when reference correlations are claimed,
state the vacuum input, zero-delay and H_A=0 capture assumptions, and distinguish
the q=+1 matrix diagnostic from the all-q analytic identity. They do not amend
or retroactively extend the historical reviews.

## Reproduction

Use Python 3.10+ with NumPy already available. From the repository root:

```sh
python3 -B research/v032/run_checks.py --timeout 120
```

The runner executes both unchanged programs with assertions enabled, one
numerical thread, and a **shared total deadline**, including validation and
comparison. It reads only packaged files; no working notes, installation,
network access, Lean, paper/PDF build or historical-release writes are needed.
Timed-out process groups are killed and reaped. Cleanup and failure-record
writing can add a small amount of time after the deadline.

Fresh results and a compact record go into a new `verification-output/run-*`
directory. Historical `semicausal/results.json` and `event-ordered/results.json`
are never overwritten. All JSON fields are compared: exact strings (including
fraction strings), structure, integers and metadata must match, while floating
values allow relative tolerance `1e-10` and absolute tolerance `1e-12`.
Original and rerun result hashes and any tolerated numerical differences are
recorded explicitly. Different NumPy-version metadata therefore fails strict
baseline comparison rather than being silently ignored.

To retain the compact integration record as well:

```sh
python3 -B research/v032/run_checks.py --timeout 120 --record release-check-record.json
python3 -B research/v032/test_run_checks.py
```

The first command refuses to overwrite an existing canonical record unless
`--replace-record` is explicitly supplied. No other record destination is
accepted. The retained [run record](release-check-record.json) identifies the
fresh outputs and source hashes. The clock-tail note has no new diagnostic;
its mention of a v0.3.1 scalar check is historical, not part of this run.

## Provenance

[source-provenance.json](source-provenance.json) maps every copied file to its
original relative path and records original/copied SHA-256 hashes, README
context changes, dated semicausal clarifications and the single repaired
pre-existing Markdown link. Code, historical reviews and results, and the
event-ordered derivation are byte-identical copies. The semicausal derivation
has only the explicitly recorded 11 November prose clarifications.
Working-note path strings in that manifest are provenance only, never runtime
dependencies. The clock-tail model link targets existing published
[v0.3.1 causal research](../v031/access/causal/README.md).

The mathematical and physics reviews are dated, bounded **AI-assisted source
assessments**, not human peer review or endorsements of the relocated package
or release. Their original execution limitations remain intact. Statements
such as "working notes only", "v0.3.1 is unchanged" and "no release update"
describe their historical context; this index and the README notices supply
the current v0.3.2 packaging context without rewriting that history.
External literature links and review
access claims are retained, not rechecked by this packaging.

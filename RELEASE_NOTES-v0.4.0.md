# v0.4.0: What survives in a detector record?

Prepared 11 December 2026. Revised 16 December 2026 without a version bump.
This preparation does not publish a
Zenodo deposit, assign a version-specific DOI or tag the repository.

Appendix I compares an overwritten slot with an archive under the same spin
exchange. A freshness flag can restore algebra inclusion even without saving
the earlier sign. A separate classical calculation predicts when a previous
write leaves a readable analog trace. The four-delay holdout is entirely
synthetic. Neither result explains how the universe selects an observer.
Core postulates and the scope of previous Lean proofs are unchanged.

The revision adds an analytic distinction between algebraic inclusion and
statistical recovery. At $\theta=\pi/4$, the optimal worst-case total
variation error for simulating the earlier bare slot from one flagged later
record is $\eta p_2/4$ (efficiency times probability of at least two passages,
divided by four). Ignoring the flag attains that bound. The complete archive,
by contrast, gives zero error. The supplement checks the two bounds from
spin amplitudes; this is not a new Lean proof. Section 8, the open questions
and AI-assistance disclosure now cover Appendix I.

- [Manuscript](PAPER.md) and [A4 PDF](Informational-Cyclic-Cosmology-v0.4.0.pdf).
- [Supplement, derivations, data and test commands](research/v040/README.md).

From the repository root, use the existing version-aware print renderer:

```sh
node research/v032/build_pdf.cjs
```

It reads the version from the manuscript and writes the A4 PDF and its
source/build hashes to `output/pdf/`. It requires marked, Playwright,
Chrome and MathJax 3.2.2 (CDN by default). After inspecting the print copy,
place the matching PDF at the repository root. Before public distribution,
include both working-note directories linked by the supplement, with their
code and frozen results; local validation does not make GitHub URLs live.
The DOI printed in the manuscript is the all-versions DOI.

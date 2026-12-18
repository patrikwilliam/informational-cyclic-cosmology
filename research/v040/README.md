# Appendix I: detector records and residual memory

Supplement to v0.4.0, prepared 11 December and revised 16 December 2026.
These are three separate
models, not successive stages of one apparatus.

| Question | Derivation and checks |
|---|---|
| Does a contrast in generated algebras survive ordinary photon loss? | [Dicke cascade and independent loss](../../working-notes/dicke-records-2026-11-26/README.md); [finite discrimination budgets](../../working-notes/dicke-records-2026-11-26/trial-budget.md) |
| Does the same overwritten slot expose different observables? | [Exchange model, archive and deadline control](../../working-notes/exchange-memory-2026-11-29/README.md); [registered-count metadata](../../working-notes/exchange-memory-2026-11-29/registered-click-reader.md); [sign-history control](../../working-notes/exchange-memory-2026-11-29/sign-before-count.md) |
| Can two writes with the same final sign leave distinguishable voltage records? | [Late-sample control](../../working-notes/exchange-memory-2026-11-29/late-sample.md); [one-pole prediction and assumptions](../../working-notes/exchange-memory-2026-11-29/trace-survival.md); [virtual calibration and holdout protocol](../../working-notes/exchange-memory-2026-11-29/virtual-protocol.md) |

The [deadline calculation](../../working-notes/exchange-memory-2026-11-29/README.md#4-what-the-flag-cannot-recover)
proves the exact flagged-later to bare-earlier simulation error for one
record at $\theta=\pi/4$. The numerical checks compare the lower bound from
opposite inputs with the error of the explicit simulator. They do not
replace the all-input proof.

The virtual protocol links the calibration data, frozen predictions and
holdout results and gives the commands to regenerate them in a fresh
directory. The predictions were frozen before the holdout was generated;
both use the same model family. No measured device data, new Lean proofs,
or cosmological calibration are included.

Run the numerical diagnostics and unit tests from the repository root
with Python 3 (NumPy is needed for the Dicke checks):

```sh
python3 -B -m unittest discover -s working-notes/dicke-records-2026-11-26 -p '*.py'
python3 -B -m unittest discover -s working-notes/exchange-memory-2026-11-29 -p '*.py'
```

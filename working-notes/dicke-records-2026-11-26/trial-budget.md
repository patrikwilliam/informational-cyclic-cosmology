# Trial budget for a fixed binary decision

29 November 2026. Working calculation for possible v0.4.0; no release change.

## Fixed protocol

Before evaluating the operating points: choose equal prior odds for the
single unknown label E or S, one mean waiting time per trial (lambda*T = 1),
90% average correct decisions, and efficiencies 50%, 75%, 90%, 95%, 99%, and
100%. Include 0% as a null control. Assume one known, constant efficiency
per experiment and independent, unflagged per-photon loss. Prepare the same
unknown state afresh each trial; do not draw a new label. Compare a fixed
number of trials, not an adaptive stopping time.

Use exactly the two timestamp records in the [single-trial derivation](README.md).
Each trial retains its deadline and its null symbol. No postselection, dark
counts, timing jitter, re-preparation cost, prior uncertainty about the rates,
or lab efficiency calibration is modeled. The accuracy target is Bayes average
success, not a guarantee under each label or a confidence interval.

## Results

E denotes the doubly excited state; S is the symmetric one-excitation state.
The apparatus is always the same. Only the data passed to the decision rule
differ: the first registered timestamp (or null) versus every registered
timestamp (including null and exactly-one runs). These are numerical minima
for optimal decisions in this model, not experimental sample-size guarantees.

| Efficiency | First record: trials | Full record: trials |
|---:|---:|---:|
| 0% | Unattainable | Unattainable |
| 50% | 275 | 24 |
| 75% | 555 | 11 |
| 90% | 2,392 | 7 |
| 95% | 8,471 | 6 |
| 99% | 192,114 | 6 |
| 100% | Unattainable | 6 |

At 90% efficiency the first record passes from about 0.899957 to 0.900004
accuracy between trials 2,391 and 2,392. The full record passes from about
0.882135 to 0.907362 between six and seven. At 99% the first-record
boundary is particularly close: about 0.899999550 and 0.900000135.
Do not round to whole percentages before finding the crossing.

**A decision rule that actually attains the full-record budget:** guess E if
any trial has two registered photons, S otherwise. Write $F_2=1-2/e$. One
trial produces such a pair with probability $b=\eta^2 F_2$ under E and zero
under S. The rule's average accuracy is $1-(1-b)^n/2$. It reaches 90% in
the full-record trial counts in every row of the specified grid with $\eta>0$.
This is an independent analytic sufficiency check: it does not establish the
minimum on its own, or make this simple rule the optimal classifier at all
efficiencies and budgets. In particular, it is always right under S in the
model, but can be wrong under E. A requirement of 90% *under each label* would
be a different problem. Dark counts would also invalidate the claim that a
registered pair is conclusive evidence for E.

**Interpretation.** Better detection removes the one way a first registered
timestamp carries information here: missing the first emitted photon and then
registering the second. Hence in the high-efficiency regime evidence in the
first record gets *harder* to extract, while a pair becomes easier to register.
At unit efficiency both inputs have identical first-record laws, for any
trial count. At nonunit positive efficiency on the grid, the first record is
informative but can cost orders of magnitude more trials. The ratio is not a
new algebra, an entropy law, or a selector. Counts for the same label
presuppose reproducible preparations; one nonrepeatable cosmological event
does not furnish such an ensemble.

## Repeated-trial likelihood

The single-trial laws were derived from the collective-decay model
([Holzinger et al.](https://arxiv.org/abs/2503.10463v3)); the decision
budgets here are our calculation. Under S, null has probability
$z_S=1-\eta(1-e^{-1})$, and a single timestamp $0<u<1$ has density
$s(u)=\eta e^{-u}$ in dimensionless time. Under E, null has probability
$z_E=z_S-\eta(1-\eta)F_2$. With $q=1-\eta$, the E/S likelihood ratios on
common support are:

| Outcome | First record | Full record |
|---|---|---|
| Null | $z_E/z_S$ | $z_E/z_S$ |
| Timestamp $u$ | $1+qu$ | $\eta e^{u-1}+q(1+u)$ (exactly one) |

Any double click in a full record fixes E without error in this model.
Otherwise multiply the null and timestamp ratios over the independent
trials; guess E for products above 1 and S below 1. Ties can be broken
either way for the equal-prior average. With $\ell$ the log of the
per-trial ratio under S, the optimal error is

$$
e_n=\tfrac12\,\mathbb E_S\min\{1,\exp(\ell_1+\cdots+\ell_n)\}.
$$

This integrates the overlap of the full laws; the E-only outcomes contribute
zero error, **not** a renormalization of the remaining runs. Since one can
ignore an additional trial, optimal accuracy is nondecreasing in $n$.
Checking $n-1$ below the target and $n$ above it therefore suffices.

## Numerical method and checks

To avoid Monte Carlo uncertainty at a one-trial boundary, tilt the finite
log-ratio law under S by $\exp(\ell/2)$ without renormalizing. Its Fourier
transform is

$$
Z(t)=a e^{it\log(z_E/z_S)}+\int_0^1 s(u)R(u)^{1/2+it}\,du,\qquad
a=\sqrt{z_E z_S}.
$$

Here $R$ is the relevant timestamp ratio in the table. The transform of the
sum is $Z(t)^n$. The remaining error integrand is $\exp(-|\sum\ell_i|/2)/2$.
Expand the even kernel on $[-B,B]$ periodically; its complex Fourier
coefficients at $t_k=\pi k/B$ are
$c_k=[1-(-1)^k e^{-B/2}]/[2B(1/4+t_k^2)]$. Sum half the zeroth term and
the real parts of the positive harmonics. Subtract the all-null transform
before summation and add its exact risk $\min(z_E,z_S)^n/2$.

Two analytic error controls apply **in exact arithmetic**:

- Periodization contributes at most $e^{-B/2}$ to risk: outside the interval,
  the tilted mass is at most $2e^{-B/2}$ by its two exponential moments at
  $\pm1/2$, each at most one. There is no alias error if the support fits.
- For nondegenerate grid points $R$ is increasing. Integration by parts in
  the continuous part of $Z$ gives modulus at most $C/|t|$. Indeed
  $H=s R^{3/2}/R'$ obeys $|H'|\le3.5\sup H$ from $R'/R\le1$ and
  $R''/R'\le1$. Endpoint terms add at most $2\sup H$, giving
  $C=5.5\eta(2-\eta)^{3/2}/\min R'$. At harmonics beyond $K$, put
  $b_K=C/t_K$. After the null atom is subtracted, use the bound 2, tightened
  to $n b_K(a+b_K)^{n-1}$ when smaller and $a+b_K<1$. Multiply by
  $B(1+e^{-B/2})/(2\pi^2 K)$ to bound the omitted risk series.

The implementation grows $K$ until the analytic tail and alias bounds
separate the estimate from 0.90, with a small numerical guard. Single-shot
integrals use panelled Gauss-Legendre quadrature. Every nontrivial minimum
was rechecked with $B=64$ and 48 nodes per panel instead of $B=52$ and 32.
The numerical tests also compare with the existing one-shot total variations,
direct two-trial overlap integration without Fourier transforms, the
zero-information controls, and the exact ideal pair rule. Quadrature and
floating-point roundoff are cross-checked, **not interval-certified**; the
reported integer minima are not machine-verified theorems.

From this directory with Python 3 and NumPy:

~~~sh
python3 -B trial_budget.py
python3 -B -m unittest -v check test_trial_budget
~~~

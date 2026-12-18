# One late sample: a lone plus versus minus then plus

10 December 2026. Interface check following [sign before count](sign-before-count.md).
This is a circuit calculation, not detector data.

**Question.** The reader was absent during the writes, has no count or
timestamp, and gets one sample at a fixed time. Can that sample tell apart
two histories ending in the same sign?

## What is connected to the reader?

Use two scheduled write opportunities. A sign sets a latch to that sign;
a missed write (denoted 0) holds its last value, initially blank. The latch
drives $-V_s,0,+V_s$ according to its contents. Take the second write at
time zero, the first at $-w$, and the sample at $t>0$. The slot schedule,
final write command, sample time and initial conditions are matched when
comparing $0,+$ with $-,+$. A receiver does not see the earlier signal,
trigger edge or drive current in either interface below.

1. **Previously driven output.** A series resistor and shunt capacitor on
   the pointer's output follow the driver continuously, starting at zero.
   The reader obtains one ideal buffered voltage sample; the capacitor is
   on the *pointer* side and need not be reset by the reader's arrival.
2. **Fresh output control.** The sampled capacitor starts at zero,
   isolated from both writes. At a fixed handoff just after the second
   write it is connected through the same resistance to the settled latch
   driver, **not** to the old capacitor. The reader samples it after the
   same delay $t$. Separate identical fixed runs are compared; there is no
   per-outcome choice of interface. Ideal isolation, equal initial voltage
   and a driver level independent of history at handoff are assumptions.

For constant drive $d$ the solution of $\tau\dot v=d-v$, $\tau=RC$,
is $v(t)=d+(v(0)-d)e^{-t/\tau}$. This is the ordinary
[RC step response (MIT, lecture 13)](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/93f7f25de3c5baf4c514b8add531fa3f_6002_l13.pdf).
Residual charge from a previous input is also a documented
[data-acquisition settling effect (Analog Devices)](https://www.analog.com/en/resources/analog-dialogue/articles/2018/03/07/20/38/performance-optimization-of-multichannel-data-acquisition-daq-systems.html).
Neither source reports this matched-history experiment.

## One numerical example and its controls

Take $V_s=1$ V and $w=t=\tau\log 2$: each interval closes half the
gap to its drive level. All entries are exact model voltages.

| First, second write | Final latch | Previously driven output | Fresh output |
|---|---|---:|---:|
| 0, + | + | 0.50 V | 0.50 V |
| -, + | + | 0.25 V | 0.50 V |
| +, + | + | 0.75 V | 0.50 V |
| +, 0 | + | 0.75 V | 0.50 V |
| 0, 0 | blank | 0 V | 0 V |

Reversing all signs negates both voltages. All nine possible write pairs
are accounted for; no successful-click conditioning is involved. On the
previously driven node one fixed decision at 0.375 V separates $0,+$ from
$-,+$; bounded additive error strictly below 0.125 V per sample preserves
that decision at the specified timing. A reader given **only the sign**
would call both positive. Also, $+,+$ and $+,0$ are indistinguishable
even in voltage: reading some history does not mean recovering the count.

At general positive $w,t$, the previous-node gap for $0,+$ versus $-,+$
is $V_s(1-e^{-w/\tau})e^{-t/\tau}$. It decreases with waiting time but
is nonzero at every finite $t$ in this noiseless model. With $w=\tau\log 2$
it is at most 1% of $V_s$ after $t\ge\tau\log 50$. That is a voltage
tolerance, not a hard limit on statistical distinguishability. On the fresh
node the gap is exactly zero in the specified interface: its initial
condition **and** its entire driving waveform are identical. A fresh reader
attached to a still-settling old node does not satisfy this control.

**Bench check, not yet performed.** Measure the output time constant first.
Predeclare the two slot times, one sample time, threshold and uncertainty
budget. Randomly interleave histories from the same reset condition; keep
the labels hidden from the reader, include blank and reversed controls, and
score every scheduled trial. Compare the old output node with the isolated
sampler driven by the regenerated latch level. A difference on either path
rejects sign-only access for that path. A null result gives a sensitivity
bound, not proof that all physical traces are absent. This test concerns
the classical interface; no input-qubit algebra or cosmological consequence
is inferred from it.

Checks: `python3 -B working-notes/exchange-memory-2026-11-29/test_late_sample.py -v`.

The [trace-survival follow-up](trace-survival.md) compares recent arXiv work
with a prediction for imperfect sampler isolation and finite measurement noise.

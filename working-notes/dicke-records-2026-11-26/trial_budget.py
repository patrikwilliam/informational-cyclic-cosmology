"""Bayes-optimal repeat budgets for x=lambda*T=1; see trial-budget.md."""

import math

import numpy as np


TARGET = .90
GRID = (0., .5, .75, .9, .95, .99, 1.)
F1 = -math.expm1(-1)
F2 = 1 - 2 / math.e


def pair_only_minimum(eta):
    if eta == 0:
        return None
    return math.ceil(math.log(2*(1-TARGET)) / math.log1p(-eta**2*F2))


class Record:
    def __init__(self, eta, kind, B=52., order=32):
        if not 0 <= eta <= 1 or kind not in ("first", "full"):
            raise ValueError("invalid record")
        self.eta, self.kind, self.B = eta, kind, B
        self.zs = 1-eta*F1
        self.ze = self.zs-eta*(1-eta)*F2
        self.l0 = math.log(self.ze/self.zs)
        self.a = math.sqrt(self.ze*self.zs)
        self.nodes, self.weights = np.polynomial.legendre.leggauss(order)
        self.z = np.empty(0, complex)
        self.za = np.empty(0, complex)
        self.c = np.empty(0)

    def ratio(self, u):
        q = 1-self.eta
        if self.kind == "first":
            return 1+q*u
        return self.eta*np.exp(u-1) + q*(1+u)

    def extend(self, k):
        """Cache transforms for harmonics 0..k; only the single-shot law is integrated."""
        start = self.z.size
        if start > k:
            return
        ks = np.arange(start, k+1)
        omega = ks*math.pi/self.B
        a0 = self.a*np.exp(1j*omega*self.l0)
        values = a0.copy()
        slope = 1-self.eta if self.kind == "first" else 1.
        for begin in range(0, ks.size, 128):
            w = omega[begin:begin+128]
            # Bound phase variation per panel; also run a different quadrature in tests.
            panels = max(1, math.ceil(w[-1]*slope/24))
            u = ((np.arange(panels)[:, None]+(self.nodes+1)/2)/panels).ravel()
            measure = np.tile(self.weights/(2*panels), panels)
            ratio = self.ratio(u)
            amp = self.eta*np.exp(-u)*np.sqrt(ratio)*measure
            values[begin:begin+w.size] += np.exp(1j*w[:, None]*np.log(ratio)) @ amp
        coeff = (1-(-1.)**ks*math.exp(-self.B/2))/(2*self.B*(.25+omega**2))
        coeff[ks == 0] *= .5
        self.c = np.concatenate((self.c, coeff))
        self.z = np.concatenate((self.z, values))
        self.za = np.concatenate((self.za, a0))

    def approximate(self, n, k):
        """Return accuracy and analytic truncation/periodization bound (not roundoff)."""
        self.extend(k)
        s = slice(0, k+1)
        # Null-only sequence is an atom; integrate it exactly, not as a Fourier tail.
        risk = .5*min(self.zs, self.ze)**n
        risk += np.dot(self.c[s], (self.z[s]**n-self.za[s]**n).real)
        omega = math.pi*k/self.B
        eta = self.eta
        dmin = 1-eta if self.kind == "first" else 1-eta+eta/math.e
        C = 5.5*eta*(2-eta)**1.5/dmin
        b = C/omega
        bound = 2.  # |z^n - a^n| <= 2 for a subprobability tilt.
        if self.a+b < 1:
            bound = min(bound, n*b*(self.a+b)**(n-1))
        tail = self.B*(1+math.exp(-self.B/2))/(2*math.pi**2*k)*bound
        support = n*max(abs(self.l0), abs(math.log(self.ratio(0.))),
                        abs(math.log(self.ratio(1.))))
        alias = 0. if support <= self.B else math.exp(-self.B/2)
        return 1-risk, tail+alias

    def accuracy(self, n, tolerance=None):
        if not n or self.eta == 0 or (self.kind == "first" and self.eta == 1):
            return .5, 0.
        if self.kind == "full" and self.eta == 1:
            return 1-.5*(1-F2)**n, 0.
        k = 32
        while k <= 262144:
            acc, err = self.approximate(n, k)
            limit = abs(acc-TARGET)
            if tolerance is not None:
                limit = min(limit, tolerance)
            if err+1e-10 < limit:
                return acc, err
            k *= 2
        raise ArithmeticError("unresolved Fourier bound")

    def minimum(self):
        if self.eta == 0 or (self.kind == "first" and self.eta == 1):
            return None
        lo, hi = 0, 1
        while self.accuracy(hi)[0] < TARGET:
            lo, hi = hi, 2*hi
        while hi-lo > 1:
            mid = (lo+hi)//2
            if self.accuracy(mid)[0] < TARGET:
                lo = mid
            else:
                hi = mid
        return hi


if __name__ == "__main__":
    for eta in GRID:
        for kind in ("first", "full"):
            record = Record(eta, kind)
            n = record.minimum()
            if n is None:
                print(f"{eta:.2f} {kind}: unattainable (accuracy 0.5)")
                continue
            a0, a1 = [record.accuracy(i, 5e-7)[0] for i in (n-1, n)]
            print(f"{eta:.2f} {kind}: n={n}; accuracy {a0:.9f} -> {a1:.9f}", flush=True)

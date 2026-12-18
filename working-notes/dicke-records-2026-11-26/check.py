"""Bounded numerical cross-checks of the event-record formulas in README.md."""

import math
import unittest

import numpy as np


def f2(x):
    return -math.expm1(-x) - x * math.exp(-x)


def laws(p, eta, x, u, v):
    """Zero mass, exclusive one/two densities, first-click density; lambda=1."""
    q = 1 - eta
    z = math.exp(-x)
    a = math.exp(-u)
    zero = 1 + eta * math.expm1(-x) - p * eta * q * f2(x)
    one = (1-p) * eta * a + p * (eta**2*z + eta*q*(1+u)*a)
    two = p * eta**2 * math.exp(-v)
    first = eta * a * (1 + p*q*u)
    return zero, one, two, first


def crossing(eta, x):
    lo, hi = 0., x
    for _ in range(64):
        mid = (lo + hi) / 2
        if eta * math.expm1(mid - x) + (1-eta)*mid < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def distances(eta, x):
    first = eta*(1-eta)*f2(x)
    counts = max(eta*(1-eta), eta**2)*f2(x)
    r = crossing(eta, x)
    gain = eta*(eta*(-math.expm1(-r)-r*math.exp(-x)) - (1-eta)*f2(r))
    return first, counts, first + gain


# Independent calculation in the original two-emitter basis, not the rate ladder.
sm = np.array([[0., 1.], [0., 0.]])
J = (np.kron(sm, np.eye(2)) + np.kron(np.eye(2), sm)) / math.sqrt(2)
R = J.T @ J
E = np.array([0, 0, 0, 1.])
S = np.array([0, 1., 1., 0]) / math.sqrt(2)


def emission(rho):
    return J @ rho @ J.T


def no_registration(rho, eta, dt):
    # Exponentiate the unnormalized no-observed-jump generator on the density.
    term = rho.copy()
    total = rho.copy()
    for k in range(1, 120):
        term = dt/k * ((1-eta)*emission(term) - (R@term + term@R)/2)
        total = total + term
        if np.max(np.abs(term)) < 1e-18:
            return total
    raise ArithmeticError("Taylor series did not converge")


nodes, weights = np.polynomial.legendre.leggauss(32)


def integrate(fn, a, b):
    return (b-a)/2 * sum(w*fn(a+(b-a)*(1+n)/2) for n, w in zip(nodes, weights))


class Check(unittest.TestCase):
    def test_quantum_instrument(self):
        states = (E, S, (E+S)/math.sqrt(2), (E+2j*S)/math.sqrt(5))
        inputs = [(np.outer(psi, psi.conj()), abs(E@psi)**2) for psi in states]
        inputs.append((.23*np.outer(E, E)+.77*np.outer(S, S), .23))
        for rho, p in inputs:
            for eta in (0, .2, .9, 1):
                for x, u, v in ((.1, .03, .07), (1., .2, .8), (3., .8, 1.9)):
                    click1 = eta*emission(no_registration(rho, eta, u))
                    click2 = eta*emission(no_registration(click1, eta, v-u))
                    matrices = (no_registration(rho, eta, x),
                                no_registration(click1, eta, x-u),
                                no_registration(click2, eta, x-v), click1)
                    np.testing.assert_allclose([np.trace(m) for m in matrices],
                                               laws(p, eta, x, u, v), atol=3e-14, rtol=0)

    def test_normalization_and_marginal(self):
        for p in (0, .37, 1):
            for eta in (0, .3, .9, 1):
                x = 1.7
                empty = laws(p, eta, x, 0, 0)[0]
                one = lambda u: laws(p, eta, x, u, u)[1]
                both = lambda u: integrate(lambda v: laws(p, eta, x, u, v)[2], u, x)
                self.assertAlmostEqual(empty + integrate(lambda u: one(u)+both(u), 0, x), 1)
                for u in (.01, .8, 1.69):
                    self.assertAlmostEqual(one(u)+both(u), laws(p, eta, x, u, u)[3])

    def test_total_variations(self):
        for x in (.1, 1., 3.):
            for eta in (0., .1, .5, .9, 1.):
                # Integrate the unsigned density differences, including no-click mass.
                def delta(u):
                    return np.subtract(laws(1, eta, x, u, u), laws(0, eta, x, u, u))
                z = abs(delta(0)[0])
                r = crossing(eta, x)
                one = integrate(lambda u: abs(delta(u)[1]), 0, r)
                one += integrate(lambda u: abs(delta(u)[1]), r, x)
                two = integrate(lambda v: v*abs(delta(v)[2]), 0, x)
                full = (z+one+two)/2
                count = (z+abs(integrate(lambda u: delta(u)[1], 0, x))+two)/2
                early = (z+integrate(lambda u: abs(delta(u)[3]), 0, x))/2
                np.testing.assert_allclose((early, count, full), distances(eta, x), atol=1e-13)
                if eta > 0:
                    self.assertGreater(full, early)

    def test_loss_patterns(self):
        # Enumerate ideal histories and silently delete according to each mask.
        x = 2.
        for w in ((.25, .25, .25, .25), (.3, 0, .5, .2), (0, 1, 0, 0)):
            count_laws = []
            for input_E in (False, True):
                ideal = (math.exp(-x),
                         x*math.exp(-x) if input_E else -math.expm1(-x),
                         f2(x) if input_E else 0.)
                counts = [0., 0., 0.]
                for mask, weight in zip(((0,0),(0,1),(1,0),(1,1)), w):
                    for n, prob in enumerate(ideal):
                        counts[sum(mask[:n])] += weight*prob
                self.assertAlmostEqual(sum(counts), 1.)
                count_laws.append(counts)
            s, e = count_laws
            self.assertAlmostEqual(s[0]-e[0], w[1]*f2(x))
            self.assertAlmostEqual(e[2]-s[2], w[3]*f2(x))

    def test_dead_time(self):
        for x, d in ((1., 0.), (1., .25), (1., 1.), (1., 1.5), (3., 2.5)):
            prob = integrate(lambda u: integrate(lambda v: math.exp(-v), u+d, x),
                             0, max(0., x-d))
            self.assertAlmostEqual(prob, math.exp(-d)*f2(max(0., x-d)))


if __name__ == "__main__":
    print("lambda*T=1; TV for E vs S", flush=True)
    for eta in (0, .1, .5, .9, .99, 1):
        print("eta={:.2f}  first={:.8f}  counts={:.8f}  timestamps={:.8f}".format(
            eta, *distances(eta, 1)), flush=True)
    unittest.main()

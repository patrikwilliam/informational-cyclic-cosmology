import math
import unittest

import numpy as np

from check import distances, laws
from trial_budget import F2, GRID, TARGET, Record, pair_only_minimum


def two_shot_direct(eta, kind):
    """Direct integration of min(P_E, P_S) for n=2, without log-space transforms."""
    index = 3 if kind == "first" else 1
    def density(p, u):
        return laws(p, eta, 1., u, u)[index]

    ze, zs = [laws(p, eta, 1., 0., 0.)[0] for p in (1, 0)]
    nodes, weights = np.polynomial.legendre.leggauss(24)
    def integral(f, a, b):
        return (b-a)/2*sum(w*f(a+(b-a)*(1+n)/2) for n, w in zip(nodes, weights))

    def ratio(u):
        return density(1, u)/density(0, u)

    def split(level):
        lo, hi = 0., 1.
        for _ in range(52):
            m = (lo+hi)/2
            if ratio(m) < level:
                lo = m
            else:
                hi = m
        return (lo+hi)/2

    def last(e, s):
        r = split(s/e)
        return (min(e*ze, s*zs) + integral(lambda v: e*density(1, v), 0., r)
                + integral(lambda v: s*density(0, v), r, 1.))

    edges = sorted((0., 1., split(zs/ze), split(1/ratio(0.)), split(1/ratio(1.))))
    risk = last(ze, zs)
    risk += sum(integral(lambda u: last(density(1, u), density(0, u)), a, b)
                for a, b in zip(edges, edges[1:]))
    return 1-risk/2


class BudgetTest(unittest.TestCase):
    def test_one_shot_matches_existing_laws(self):
        for eta in (.5, .75, .9, .95, .99):
            for kind, tv in zip(("first", "full"), distances(eta, 1)[::2]):
                # The common-support log ratio for one or two shots fits inside [-4,4].
                got, bound = Record(eta, kind, B=4).approximate(1, 2048)
                expected = (1+tv)/2
                self.assertLessEqual(abs(expected-got), min(bound, 2e-5))

    def test_two_shot_direct_integration(self):
        for eta in (.5, .9):
            for kind in ("first", "full"):
                expected = two_shot_direct(eta, kind)
                got, bound = Record(eta, kind, B=4).approximate(2, 2048)
                self.assertLessEqual(abs(expected-got), min(bound, 1e-6))

    def test_controls(self):
        for kind in ("first", "full"):
            self.assertIsNone(Record(0., kind).minimum())
            self.assertEqual(Record(.9, kind).accuracy(0), (.5, 0.))
        self.assertIsNone(Record(1., "first").minimum())
        self.assertEqual(Record(1., "full").minimum(), 6)
        for n in (1, 5, 6, 200):
            a, _ = Record(1., "full").accuracy(n)
            self.assertAlmostEqual(a, 1-.5*math.exp(n*math.log1p(-F2)))

    def test_minima_and_refinement(self):
        expected = ((275,24), (555,11), (2392,7), (8471,6), (192114,6))
        for eta, row in zip(GRID[1:-1], expected):
            for kind, n in zip(("first", "full"), row):
                regular = Record(eta, kind)
                refined = Record(eta, kind, B=64., order=48)
                self.assertEqual(regular.minimum(), n)
                self.assertEqual(refined.minimum(), n)
                for i in (n-1, n):
                    a, b = regular.accuracy(i, 5e-7)
                    a2, b2 = refined.accuracy(i, 5e-7)
                    self.assertLessEqual(abs(a-a2), b+b2+1e-10)
                    self.assertTrue(a+b < TARGET if i < n else a-b >= TARGET)
            self.assertEqual(pair_only_minimum(eta), row[1])


if __name__ == "__main__":
    unittest.main()

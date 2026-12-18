"""One RC sample; time is in RC units and voltage in drive-amplitude units."""

import itertools
import math
import unittest
from statistics import NormalDist


def step(v, drive, duration):
    return v + (drive-v) * -math.expm1(-duration)


def sample(first, second, w, t, *, fresh=False):
    v = 0 if fresh else step(0, first, w)
    return step(v, second or first, t)


def integrate(v, drive, duration):
    # Midpoint integration of the capacitor current; no exponential used.
    h = duration/1000
    for _ in range(1000):
        halfway = v + 0.5*h*(drive-v)
        v += h*(drive-halfway)
    return v


class LateSample(unittest.TestCase):
    def test_exact_half_steps_all_histories(self):
        half = math.log(2)
        expected = {(-1, -1): -0.75, (-1, 0): -0.75, (-1, 1): 0.25,
                    (0, -1): -0.50, (0, 0): 0.0, (0, 1): 0.50,
                    (1, -1): -0.25, (1, 0): 0.75, (1, 1): 0.75}
        for (a, b), voltage in expected.items():
            self.assertAlmostEqual(sample(a, b, half, half), voltage)
            self.assertAlmostEqual(sample(a, b, half, half, fresh=True), (b or a)/2)

    def test_independent_current_integration(self):
        for w, t in ((0.1, 0.3), (0.7, 0.7), (1.3, 2.0)):
            for a, b in itertools.product((-1, 0, 1), repeat=2):
                last = b if b != 0 else a
                old = integrate(integrate(0, a, w), last, t)
                self.assertAlmostEqual(old, sample(a, b, w, t), delta=5e-7)
                self.assertAlmostEqual(integrate(0, last, t),
                                       sample(a, b, w, t, fresh=True), delta=5e-7)

    def test_gap_threshold_and_late_limit(self):
        w = math.log(2)
        def gap(t):
            return sample(0, 1, w, t)-sample(-1, 1, w, t)
        for t in (0.2, w, 2, math.log(50)):
            self.assertAlmostEqual(gap(t), 0.5*math.exp(-t))
            self.assertEqual(sample(0, 1, w, t, fresh=True),
                             sample(-1, 1, w, t, fresh=True))
        self.assertAlmostEqual(gap(math.log(50)), 0.01)
        self.assertLess(sample(-1, 1, w, w)+0.124, 0.375)
        self.assertGreater(sample(0, 1, w, w)-0.124, 0.375)

    def test_partial_isolation(self):
        for ratio, w, t in itertools.product((0, 0.01, 0.5, 1), (0, 0.8), (0, 0.7, 2)):
            lone = integrate(0, 1, t)
            after_minus = integrate(integrate(0, -1, ratio*w), 1, t)
            expected_gap = -math.expm1(-ratio*w)*math.exp(-t)
            self.assertAlmostEqual(lone-after_minus, expected_gap, delta=3e-7)

    def test_gaussian_read_budget(self):
        half = math.log(2)
        first = integrate(0, -1, half*0.01)
        gap = integrate(0, 1, half)-integrate(first, 1, half)
        midpoint = gap/2  # shift the smaller output mean to zero
        def success(n):
            return NormalDist(0, 0.01/math.sqrt(n)).cdf(midpoint)
        self.assertAlmostEqual(gap, 0.0034537523, delta=1e-8)
        self.assertAlmostEqual(success(1), 0.56855, places=5)
        self.assertLess(success(55), 0.9)
        self.assertGreaterEqual(success(56), 0.9)


if __name__ == "__main__":
    unittest.main()

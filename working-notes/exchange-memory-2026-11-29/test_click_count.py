"""Verify count-plus-sign probabilities against the two-spin amplitude history."""

import math
import unittest
from collections import defaultdict

from check import history, spin, transverse, tv


def register(psi, theta, patterns):
    """Apply omissions to actual joint signs; a missing probe is not a blank tag."""
    law = defaultdict(float)
    for mask, weight in patterns.items():
        for path, prob in history(psi, theta, 1, len(mask)).items():
            if not prob:
                continue
            signs = [sign for keep, sign in zip(mask, path[1:]) if keep]
            law[len(signs) == 2, signs[-1] if signs else 0] += weight * prob
    return law


def signed(law, bit):
    return law.get((bit, 1), 0) - law.get((bit, -1), 0)


def deadline_patterns(p, eta):
    q = 1 - eta
    return {(): p[0], (False,): p[1]*q, (True,): p[1]*eta,
            (False, False): p[2]*q*q, (True, False): p[2]*eta*q,
            (False, True): p[2]*q*eta, (True, True): p[2]*eta*eta}


def reconstructed_minor(theta, patterns):
    rows = [[], []]
    for phi in (0, math.pi/2):
        pos = register(transverse(phi), theta, patterns)
        neg = register(transverse(phi+math.pi), theta, patterns)
        for bit, row in enumerate(rows):
            row.append((signed(pos, bit)-signed(neg, bit))/2)
    x, y = rows
    return x[0]*y[1] - x[1]*y[0]


class ClickCount(unittest.TestCase):
    def test_complete_table_including_correlated_omissions(self):
        patterns = {(): 0.1, (True,): 0.05, (False, False): 0.05,
                    (True, False): 0.2, (False, True): 0.1, (True, True): 0.5}
        a, b, both = 0.25, 0.1, 0.5
        for theta in (0.23, math.pi/4, 1.1):
            c, s = math.cos(theta), math.sin(theta)
            for polar, phi in ((0, 0), (math.pi, 0), (2.12, -0.75), (1.3, 0.82)):
                law = register(spin(polar, phi), theta, patterns)
                self.assertAlmostEqual(sum(law.values()), 1)
                self.assertAlmostEqual(law[False, 0], 1-a-b-both)
                self.assertAlmostEqual(law.get((True, 0), 0), 0)
                x, y = math.sin(polar)*math.cos(phi), math.sin(polar)*math.sin(phi)
                d1 = s*s*x+c*s*y
                d2 = 2*c*c*s*s*x+c*s*(c*c-s*s)*y
                for sign in (-1, 1):
                    self.assertAlmostEqual(law[False, sign],
                                           (a*(1+sign*d1)+b*(1+sign*d2))/2)
                    self.assertAlmostEqual(law[True, sign], both*(1+sign*d2)/2)

    def test_minor_and_degenerate_cases(self):
        for theta in (0, 0.42, math.pi/4, math.pi/2):
            for p in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0.2, 0.3, 0.5)):
                for eta in (0, 0.37, 1):
                    a = eta*(p[1]+(1-eta)*p[2])
                    both = eta**2*p[2]
                    expected = -a*both*math.cos(theta)*math.sin(theta)**3
                    self.assertAlmostEqual(reconstructed_minor(theta, deadline_patterns(p, eta)),
                                           expected)
        self.assertAlmostEqual(reconstructed_minor(0.7, {(False, True): 0.3,
                                                          (True, True): 0.7}), 0)

    def test_single_bit_witness_with_all_runs(self):
        patterns = deadline_patterns((0, 0, 1), 0.5)
        phi = math.atan2(-3, 1)
        joint = [register(transverse(phi+t), math.pi/4, patterns) for t in (0, math.pi)]
        for index in (0, 1):  # neither the count bit nor last sign alone separates the pair
            marginals = []
            for law in joint:
                reduced = defaultdict(float)
                for outcome, prob in law.items():
                    reduced[outcome[index]] += prob
                marginals.append(reduced)
            self.assertAlmostEqual(tv(*marginals), 0)
        self.assertAlmostEqual(tv(*joint), 1/(4*math.sqrt(10)))


if __name__ == "__main__":
    unittest.main()

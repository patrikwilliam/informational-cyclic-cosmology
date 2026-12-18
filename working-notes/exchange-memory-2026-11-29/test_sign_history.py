"""Resolve the reader's local levels on amplitude histories; no count input."""

import itertools
import math
import unittest
from collections import defaultdict

from check import history, spin, transverse, tv
from test_click_count import deadline_patterns


def read_levels(symbols, framed=False):
    seen = set()
    last = 0
    for symbol in symbols:
        if symbol:
            last = symbol
            if not framed:
                seen.add(symbol)
    if framed and last:
        seen.add(last)  # Only the single terminal frame reaches this receiver.
    return len(seen) == 2, last


def output(psi, theta, patterns, framed=False, flag_response=(0, 1)):
    law = defaultdict(float)
    for mask, weight in patterns.items():
        for path, mass in history(psi, theta, 1, len(mask)).items():
            if not mass:
                continue
            flag, last = read_levels((s if ok else 0 for s, ok in zip(path[1:], mask)),
                                     framed)
            rate = flag_response[flag]
            law[True, last] += weight*mass*rate
            law[False, last] += weight*mass*(1-rate)
    return law


def signed_rows(theta, patterns, **options):
    rows = [[], []]
    for phi in (0, math.pi/2):
        pos, neg = (output(transverse(phi+t), theta, patterns, **options)
                    for t in (0, math.pi))
        for flag, row in enumerate(rows):
            row.append(sum(b*(pos[flag, b]-neg[flag, b])/2 for b in (-1, 1)))
    return rows


def minor(rows):
    (x, y), (z, w) = rows
    return x*w-y*z


class SignHistory(unittest.TestCase):
    def test_histories_with_same_last_symbol(self):
        self.assertEqual(read_levels([-1, 1]), (True, 1))
        for symbols in ([0, 1], [1, 0], [1, 1]):
            self.assertEqual(read_levels(symbols), (False, 1))
        for seq in itertools.product((-1, 0, 1), repeat=2):
            flag, last = read_levels(seq)
            self.assertEqual(read_levels(seq, framed=True), (False, last))
            if all(seq):  # in the perfect two-write control the first is recoverable
                self.assertEqual(-last if flag else last, seq[0])

    def test_complete_probabilities_and_amplitude_minor(self):
        # A mixture with correlated omissions and varying passage counts.
        patterns = {(): 0.1, (True,): 0.1, (False, False): 0.1,
                    (True, False): 0.2, (False, True): 0.1, (True, True): 0.4}
        a, b, c = 0.3, 0.1, 0.4
        for theta in (0, 0.2, math.pi/4, 1.2, math.pi/2):
            rows = signed_rows(theta, patterns)
            expected = -c*(a+b+c)*math.cos(theta)*math.sin(theta)**3/2
            self.assertAlmostEqual(minor(rows), expected)
            for psi in (spin(0, 0), spin(math.pi, 0), spin(2.1, -0.5)):
                law = output(psi, theta, patterns)
                self.assertAlmostEqual(sum(law.values()), 1)
                self.assertAlmostEqual(law[False, 0], 1-a-b-c)
                self.assertAlmostEqual(law[True, 0], 0)

    def test_noisy_and_degenerate_controls(self):
        for p, eta in (((0, 0, 1), 1), ((0, 0, 1), 0.5), ((0, 1, 0), 0.8),
                       ((1, 0, 0), 1), ((0.1, 0.2, 0.7), 0)):
            patterns = deadline_patterns(p, eta)
            c = p[2]*eta**2
            hits = p[1]*eta + p[2]*(2*eta-eta**2)
            for alpha, beta in ((0, 1), (0.25, 0.25), (0.3, 0.65), (1, 0)):
                rows = signed_rows(math.pi/4, patterns, flag_response=(alpha, beta))
                self.assertAlmostEqual(minor(rows), -(beta-alpha)*c*hits/8)

    def test_local_vs_framed_witness(self):
        patterns = deadline_patterns((0, 0, 1), 0.5)
        states = [transverse(math.atan2(-3, 1)+t) for t in (0, math.pi)]
        for framed in (False, True):
            laws = [output(psi, math.pi/4, patterns, framed=framed) for psi in states]
            if framed:
                self.assertAlmostEqual(tv(*laws), 0)
            else:
                self.assertGreaterEqual(tv(*laws)+1e-14, 3/(8*math.sqrt(10)))


if __name__ == "__main__":
    unittest.main()

"""Cross-check the two passage POVMs from exchange amplitudes; no dependencies."""

import cmath
import math
import unittest
from collections import defaultdict


def history(psi, angle, efficiency, passages):
    # Keep expelled symbols in the verifier so that slot and archive are distinct.
    paths = [(psi, 0, (), 1.0)]
    c, s = math.cos(angle), math.sin(angle)
    for _ in range(passages):
        new = []
        for state, slot, dump, weight in paths:
            incoming = [state[0], 0j, state[1], 0j]  # source first, probe |0>
            outgoing = [c * incoming[i] - 1j * s * incoming[j]
                        for i, j in enumerate((0, 2, 1, 3))]
            for sign in (-1, 1):
                projected = tuple((outgoing[k] + sign * outgoing[k + 1])
                                  / math.sqrt(2) for k in (0, 2))
                for symbol, chance in ((sign, efficiency), (0, 1 - efficiency)):
                    new.append((projected, symbol, dump + (slot,), weight * chance))
        paths = new
    law = defaultdict(float)
    for state, slot, dump, weight in paths:
        law[dump + (slot,)] += weight * sum(abs(a) ** 2 for a in state)
    return law


def snapshots(psi, angle, efficiency, j, weights):
    # Keys are (reached the requested passage, symbol). Merge flags only
    # when comparing predictions for the bare slot.
    result = defaultdict(float)
    for n, w in enumerate(weights):  # 0, 1, 2 or more
        for path, p in history(psi, angle, efficiency, min(n, j)).items():
            result[n >= j, path[-1]] += w * p
    return result


def slot(law):
    return {b: sum(v for (_, symbol), v in law.items() if b == symbol)
            for b in (-1, 0, 1)}


def weights(mean):
    p = math.exp(-mean)
    return p, mean * p, 1 - (1 + mean) * p


def spin(polar, azimuth):
    return math.cos(polar / 2), cmath.exp(1j * azimuth) * math.sin(polar / 2)


def transverse(phi):
    return spin(math.pi / 2, phi)


def tv(p, q):
    return sum(abs(p.get(k, 0) - q.get(k, 0)) for k in p.keys() | q.keys()) / 2


class ExchangeMemory(unittest.TestCase):
    def test_complete_povms_from_amplitudes(self):
        for angle in (0, 0.17, math.pi / 4, 1.2, math.pi / 2):
            c, s = math.cos(angle), math.sin(angle)
            axes = [(s*s, c*s), (2*c*c*s*s, c*s*(c*c - s*s))]
            for polar, phi in ((0, 0), (math.pi, 0), (math.pi/2, 0),
                               (math.pi/2, math.pi/2), (2.2, -0.62)):
                psi = spin(polar, phi)
                x, y = math.sin(polar)*math.cos(phi), math.sin(polar)*math.sin(phi)
                for eta in (0, 0.41, 1):
                    for j, (a, b) in enumerate(axes, start=1):
                        law = slot(snapshots(psi, angle, eta, j, (0, 0, 1)))
                        self.assertAlmostEqual(law[0], 1 - eta)
                        for sign in (-1, 1):
                            self.assertAlmostEqual(law[sign], eta*(1+sign*(a*x+b*y))/2)

    def test_opposite_operational_witnesses(self):
        eta = 0.7
        for phi, expected in ((math.pi/2, (eta/2, 0)),
                              (-math.pi/4, (0, eta/(2*math.sqrt(2))))):
            for j, distance in enumerate(expected, start=1):
                laws = [slot(snapshots(transverse(p), math.pi/4, eta, j, (0, 0, 1)))
                        for p in (phi, phi + math.pi)]
                self.assertAlmostEqual(tv(*laws), distance)

    def test_archive_recovers_first_slot_and_blank_overwrites(self):
        psi, angle, eta = transverse(0.7), 0.65, 0.8
        full = history(psi, angle, eta, 2)
        first = history(psi, angle, eta, 1)
        for b in (-1, 0, 1):
            self.assertAlmostEqual(sum(p for (_, old, _), p in full.items() if old == b),
                                   first[0, b])
            self.assertAlmostEqual(full[0, b, 0], first[0, b] * (1 - eta))
        self.assertGreater(full[0, 1, 0], 0)

    def test_deadline_axes_and_freshness_flag(self):
        angle, eta = 0.72, 0.83
        c, s = math.cos(angle), math.sin(angle)
        for mean in (0, 0.1, 1.3, 7):
            w = weights(mean)
            axes = []
            flags = {False: [], True: []}
            for j in (1, 2):
                axis = []
                for phi in (0, math.pi/2):
                    law = snapshots(transverse(phi), angle, eta, j, w)
                    self.assertAlmostEqual(sum(law.values()), 1)
                    marginal = slot(law)
                    axis.append(marginal[1] - marginal[-1])
                    if j == 2:
                        for flag in flags:
                            flags[flag].append(law[flag, 1] - law[flag, -1])
                axes.append(axis)
            def det(a, b):
                return a[0]*b[1] - a[1]*b[0]
            base = -eta**2*c*s**3
            self.assertAlmostEqual(det(*axes), (1-w[0])*w[2]*base)
            self.assertAlmostEqual(det(flags[False], flags[True]), w[1]*w[2]*base)

    def test_hold_last_good_alternative(self):
        eta = 0.63
        for phi in (0, math.pi/2, 1.1):
            full = history(transverse(phi), math.pi/4, eta, 2)
            signed = sum((last or old)*p for (_, old, last), p in full.items())
            first = (math.cos(phi) + math.sin(phi))/2
            second = math.cos(phi)/2
            self.assertAlmostEqual(signed, eta*second + eta*(1-eta)*first)
            self.assertAlmostEqual(full[0, 0, 0], (1-eta)**2)

    def test_flagged_late_to_bare_early_minimax_error(self):
        angle = math.pi / 4
        y_pair = [transverse(phi) for phi in (math.pi/2, -math.pi/2)]
        for w in (weights(0), weights(0.3), weights(2), (0, 0, 1)):
            for eta in (0, 0.61, 1):
                with self.subTest(weights=w, efficiency=eta):
                    early = [slot(snapshots(psi, angle, eta, 1, w)) for psi in y_pair]
                    late = [snapshots(psi, angle, eta, 2, w) for psi in y_pair]
                    # The lower bound uses the whole flagged law, before any processing.
                    bound = (tv(*early) - tv(*late)) / 2
                    self.assertAlmostEqual(bound, eta * w[2] / 4)
                    for target, flagged in zip(early, late):
                        self.assertAlmostEqual(tv(target, slot(flagged)), bound)

                    for polar, phi in ((0, 0), (math.pi/2, 0), (1.1, -0.7), (2.4, 1.2)):
                        psi = spin(polar, phi)
                        target = slot(snapshots(psi, angle, eta, 1, w))
                        simulator = slot(snapshots(psi, angle, eta, 2, w))
                        y = math.sin(polar) * math.sin(phi)
                        self.assertAlmostEqual(tv(target, simulator), bound * abs(y))

    def test_noisy_freshness_bit(self):
        angle, eta, w = math.pi/4, 0.71, weights(1.2)
        for a, b in ((0, 1), (0.2, 0.8), (0.5, 0.5001), (0.5, 0.5), (1, 0)):
            axes = {False: [], True: []}
            for phi in (0, math.pi/2):
                law = snapshots(transverse(phi), angle, eta, 2, w)
                for label in axes:
                    signed = 0
                    for (arrived, sym), mass in law.items():
                        bit_one = b if arrived else a
                        signed += sym * mass * (bit_one if label else 1-bit_one)
                    axes[label].append(signed)
            old, new = axes.values()
            self.assertAlmostEqual(old[0]*new[1] - old[1]*new[0],
                                   -eta**2*w[1]*w[2]*(b-a)/4)


if __name__ == "__main__":
    unittest.main()

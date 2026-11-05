"""Fixed finite noise tests for the reference and stopping-clock construction.

Clock transitions are propagated by positive uniformization. Quantum record
effects use separate jump-time quadrature. No failed run is postselected away.
"""

import argparse
import importlib.util
import json
import math
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "stopping_clock", ROOT / "clock/check.py"
)
STOP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STOP)
REF = STOP.REF
N, D = 32, 2 * REF.T
KAPPA = N / REF.T
COHERENCE = math.cos(math.pi / 9)


class Clock:
    def __init__(self, upward_ratio, gate_leakage):
        assert upward_ratio >= 0 and 0 <= gate_leakage <= 1
        self.down = np.full(N + 1, KAPPA)
        self.down[0] = 0
        self.up = np.full(N + 1, KAPPA * upward_ratio)
        self.up[-1] = 0
        self.hazard = np.full(N + 1, REF.GAMMA)
        self.hazard[0] *= gate_leakage
        self.rate = KAPPA * (1 + upward_ratio) + REF.GAMMA

    def apply(self, values, killed, transpose):
        killing = self.hazard if killed else 0
        diagonal = 1 - (self.down + self.up + killing) / self.rate
        result = diagonal * values
        if transpose:
            result[:, 1:] += self.down[1:] * values[:, :-1] / self.rate
            result[:, :-1] += self.up[:-1] * values[:, 1:] / self.rate
        else:
            result[:, :-1] += self.down[1:] * values[:, 1:] / self.rate
            result[:, 1:] += self.up[:-1] * values[:, :-1] / self.rate
        return result

    def propagate(self, times, initial, killed=False, transpose=False):
        times = np.asarray(times, float).reshape(-1)
        assert np.all(times >= -1e-14)
        times = np.maximum(times, 0)
        initial = np.broadcast_to(initial, (len(times), N + 1)).copy()
        mu = self.rate * times
        maximum = float(mu.max(initial=0))
        degree = int(math.ceil(maximum + 16 * math.sqrt(maximum + 1) + 80))
        power = initial
        weight = np.exp(-mu)
        result = weight[:, None] * power
        for k in range(1, degree + 1):
            power = self.apply(power, killed, transpose)
            weight *= mu / k
            result += weight[:, None] * power
        m = degree + 1
        tail = 0 if maximum == 0 else math.exp(-maximum + m * (1 + math.log(maximum / m)))
        return result, tail


class Kernels:
    def __init__(self, outer=56, inner=32):
        self.t2, self.w2 = REF.quadrature(D, outer)
        unit_nodes, unit_weights = REF.quadrature(1, inner)
        self.t1 = self.t2[:, None] * unit_nodes
        self.w1 = self.t2[:, None] * unit_weights
        self.dt = self.t2[:, None] - self.t1
        energies, vectors = np.linalg.eigh(REF.hamiltonian(0))

        def u(times):
            return (vectors * np.exp(-1j * np.asarray(times)[..., None] * energies)[..., None, :]) @ vectors.conj().T

        detector = (REF.I2 + COHERENCE * REF.X) / 2

        def field_effect(amplitude):
            effect = amplitude.conj().swapaxes(-1, -2) @ amplitude
            return np.einsum("ab,...ibja->...ij", detector, effect.reshape(*effect.shape[:-2], 3, 2, 3, 2))

        m = np.array([np.kron(np.eye(3), item) for item in REF.M])
        at2, at1, between = u(self.t2), u(self.t1), u(self.dt)
        self.single = np.array([field_effect(item @ at2) for item in m]).transpose(1, 0, 2, 3)
        self.double = np.empty((outer, inner, 16, 3, 3), complex)
        for j in range(4):
            first = between @ m[j] @ at1
            for k in range(4):
                self.double[:, :, 4 * j + k] = field_effect(m[k] @ first)

    def effects(self, upward_ratio=0.0, gate_leakage=0.0, erasure_rate=0.0):
        assert erasure_rate >= 0
        clock = Clock(upward_ratio, gate_leakage)
        initial, terminal = np.eye(N + 1)[N], np.eye(N + 1)[0]
        tails = []

        def evolve(times, state, killed=False, transpose=False):
            result, tail = clock.propagate(times, state, killed, transpose)
            tails.append(tail)
            return result

        p0 = evolve([D], initial, killed=True)[0, 0]
        finished = evolve([D], initial)[0, 0]
        forward2 = evolve(self.t2, initial, killed=True)
        backward0 = evolve(D - self.t2, terminal, killed=True, transpose=True)
        backward_free = evolve(D - self.t2, terminal, transpose=True)
        single_weights = np.sum(backward0 * clock.hazard * forward2, axis=-1)
        forward1 = evolve(self.t1.ravel(), initial, killed=True)
        between = evolve(self.dt.ravel(), clock.hazard * forward1, killed=True)
        between = between.reshape(*self.t1.shape, N + 1)
        double_weights = np.einsum("oc,c,oic->oi", backward_free, clock.hazard, between)
        records = np.zeros((23, 3, 3), complex)
        records[0] = p0 * np.eye(3)
        records[1:5] = np.einsum("o,o,okab->kab", self.w2, single_weights, self.single)
        records[5:21] = np.einsum("o,oi,oi,oikab->kab", self.w2, self.w1, double_weights, self.double)
        records[21] = (1 - finished) * np.eye(3)
        survival = math.exp(-erasure_rate * D)
        records[:22] *= survival
        records[22] = (1 - survival) * np.eye(3)
        return records, {
            "clock_at_zero_probability": float(finished),
            "unfinished_probability_before_erasure": float(1 - finished),
            "flagged_erasure_probability": 1 - survival,
            "largest_uniformization_tail_bound": max(tails),
        }


def marginals(records):
    first, second = REF.marginals(records[:21])
    return np.concatenate([first, records[21:]]), np.concatenate([second, records[21:]])


def pair_margins(records, pair_ab, pair_ba):
    a, b = marginals(records)
    return (
        REF.pair_metrics(a, b, pair_ab)["deficiency_lower_bound"],
        REF.pair_metrics(b, a, pair_ba)["deficiency_lower_bound"],
    )


def clock_exponential_check():
    clock = Clock(1e-3, 2e-2)
    # Construct the birth-death generator independently of Clock.apply.
    matrix = np.zeros((N + 1, N + 1))
    for n in range(N + 1):
        if n > 0:
            matrix[n - 1, n] += KAPPA
            matrix[n, n] -= KAPPA
        if n < N:
            matrix[n + 1, n] += KAPPA * 1e-3
            matrix[n, n] -= KAPPA * 1e-3
        matrix[n, n] -= REF.GAMMA * (2e-2 if n == 0 else 1)
    step = np.eye(N + 1)
    term = step.copy()
    for k in range(1, 49):
        term = (D / 32 / k) * matrix @ term
        step += term
    full = np.linalg.matrix_power(step, 32)
    forward, _ = clock.propagate([D], np.eye(N + 1)[N], killed=True)
    backward, _ = clock.propagate([D], np.eye(N + 1)[0], killed=True, transpose=True)
    return max(float(np.linalg.norm(forward[0] - full[:, N])),
               float(np.linalg.norm(backward[0] - full[0])))


def run():
    started = time.perf_counter()
    ideal_a, ideal_b = REF.marginals(REF.benchmark(omega=0))
    pair_ab, _ = REF.witness(ideal_a, ideal_b)
    pair_ba, _ = REF.witness(ideal_b, ideal_a)
    states = (*pair_ab, *pair_ba)
    baseline = np.zeros((23, 3, 3), complex)
    baseline[:21] = STOP.Archive(COHERENCE).stopped(N)
    baseline_ab, baseline_ba = pair_margins(baseline, pair_ab, pair_ba)
    kernels = Kernels()
    ideal_finite, finite_meta = kernels.effects()
    late = STOP.poisson_survival(N, D, KAPPA)
    # The grid is declared before evaluation; witness states and apparatus stay fixed.
    cases = [
        ("ideal_finite_inspection", 0, 0, 0),
        ("backward_only_1e-6", 1e-6, 0, 0),
        ("gate_only_1e-6", 0, 1e-6, 0),
        ("erasure_only_1e-6", 0, 0, 1e-6),
        ("joint_1e-8", 1e-8, 1e-8, 1e-8),
        ("joint_1e-7", 1e-7, 1e-7, 1e-7),
        ("joint_1e-6", 1e-6, 1e-6, 1e-6),
        ("joint_1e-5", 1e-5, 1e-5, 1e-5),
        ("joint_1e-4", 1e-4, 1e-4, 1e-4),
        ("joint_1e-3", 1e-3, 1e-3, 1e-3),
        ("joint_1e-2", 1e-2, 1e-2, 1e-2),
    ]
    rows, checks = [], {}
    for label, ratio, leakage, eta in cases:
        records, meta = kernels.effects(ratio, leakage, eta)
        ab, ba = pair_margins(records, pair_ab, pair_ba)
        noise_bound = -math.expm1(-D * (KAPPA * ratio + REF.GAMMA * leakage + eta))
        error_bound = min(1.0, late + noise_bound)
        observed_error = max(float(np.linalg.norm(REF.probabilities(records - baseline, rho), 1) / 2) for rho in states)
        checks[label + "_normalization"] = float(np.linalg.norm(records.sum(axis=0) - np.eye(3)))
        checks[label + "_hermiticity"] = float(np.linalg.norm(records - records.conj().swapaxes(-1, -2)))
        minimum = float(np.linalg.eigvalsh(records).min())
        assert minimum > -1e-11
        assert observed_error <= error_bound + 1e-11
        assert ab >= baseline_ab - 2 * error_bound - 1e-11
        assert ba >= baseline_ba - 2 * error_bound - 1e-11
        rows.append({
            "case": label, "upward_to_downward_rate_ratio": ratio,
            "terminal_gate_hazard_fraction": leakage, "archive_erasure_rate": eta,
            "upward_rate": KAPPA * ratio,
            "B_given_A_direct_fixed_pair_lower_bound": ab,
            "A_given_B_direct_fixed_pair_lower_bound": ba,
            "uniform_archive_TV_bound_to_eventual_baseline": error_bound,
            "B_given_A_conservative_lower_bound": max(0, baseline_ab - 2 * error_bound),
            "A_given_B_conservative_lower_bound": max(0, baseline_ba - 2 * error_bound),
            "archive_TV_on_old_four_states": observed_error,
            "minimum_effect_eigenvalue": minimum,
            **meta,
        })
    checks["ideal_unfinished_formula"] = abs(finite_meta["unfinished_probability_before_erasure"] - late)
    fine = Kernels(72, 44)
    refined, _ = fine.effects(1e-3, 1e-3, 1e-3)
    comparison, _ = kernels.effects(1e-3, 1e-3, 1e-3)
    checks["quadrature_56x32_vs_72x44"] = float(np.linalg.norm(refined - comparison))
    no_gate, _ = kernels.effects(gate_leakage=1)
    expected_no_gate = np.zeros_like(no_gate)
    expected_no_gate[:21] = (1 - late) * STOP.Archive(COHERENCE).fixed(D)
    expected_no_gate[21] = late * np.eye(3)
    checks["fully_leaky_gate_factorization"] = float(np.linalg.norm(no_gate - expected_no_gate))
    erasure, _ = kernels.effects(erasure_rate=0.1)
    ideal_margins = pair_margins(ideal_finite, pair_ab, pair_ba)
    erasure_margins = pair_margins(erasure, pair_ab, pair_ba)
    checks["exact_flagged_erasure_scaling"] = max(abs(x - math.exp(-0.1 * D) * y) for x, y in zip(erasure_margins, ideal_margins))
    checks["clock_uniformization_vs_dense_scaled_taylor"] = clock_exponential_check()
    assert max(checks.values()) < 1e-9, checks
    safe = next(row for row in rows if row["case"] == "joint_1e-7")
    assert min(safe["B_given_A_conservative_lower_bound"], safe["A_given_B_conservative_lower_bound"]) > 0
    direct = next(row for row in rows if row["case"] == "joint_1e-3")
    assert direct["B_given_A_direct_fixed_pair_lower_bound"] > 5e-5
    assert direct["A_given_B_direct_fixed_pair_lower_bound"] > 5e-4
    hazard_budget = -math.log1p(-(min(baseline_ab, baseline_ba) / 2 - late)) / D
    return {
        "status": "passed", "elapsed_seconds": time.perf_counter() - started,
        "scope": "Finite effective-GKSL diagnostics, not interval-certified, microscopic or continuum validation.",
        "parameters": {"N": N, "T": REF.T, "inspection_D": D, "gamma": REF.GAMMA,
                       "kappa": KAPPA, "coherence": COHERENCE, "reference_L": 8},
        "eventual_baseline_margins": {"B_given_A": baseline_ab, "A_given_B": baseline_ba},
        "ideal_finite_inspection_margins": {"B_given_A": ideal_margins[0], "A_given_B": ideal_margins[1]},
        "sufficient_combined_fault_hazard_strict_upper_bound": hazard_budget,
        "checks": checks, "cases": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run()
    payload = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    print(payload)

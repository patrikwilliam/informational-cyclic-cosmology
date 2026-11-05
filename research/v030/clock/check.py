"""Finite autonomous stopping-clock diagnostics, without time sampling.

An N-stage exponential countdown replaces the deterministic archive horizon.
All 21 outcomes and the old four witness states are retained. This is an
effective GKSL calculation, not a microscopic reservoir or continuum proof.
"""

import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "reference_instrument", ROOT / "reference/check.py"
)
REF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REF)


class Archive:
    def __init__(self, coherence, coupling=REF.G):
        self.h = np.kron(REF.HF, REF.I2) + coupling * np.kron(REF.Q, REF.Z)
        self.energies, self.v = np.linalg.eigh(self.h)
        self.gaps = self.energies[:, None] - self.energies[None, :]
        self.m = np.array([
            self.v.conj().T @ np.kron(np.eye(3), item) @ self.v for item in REF.M
        ])
        basis = np.eye(9).reshape(9, 3, 3)
        detector = (REF.I2 + coherence * REF.X) / 2
        initial = np.array([np.kron(item, detector) for item in basis])
        self.initial = np.zeros((9, 21, 6, 6), complex)
        self.initial[:, 0] = self.v.conj().T @ initial @ self.v

    def generator(self, blocks):
        result = -1j * self.gaps * blocks
        result[:, :5] -= REF.GAMMA * blocks[:, :5]
        for j in range(4):
            result[:, 1 + j] += REF.GAMMA * (
                self.m[j] @ blocks[:, 0] @ self.m[j].conj().T
            )
            for k in range(4):
                result[:, 5 + 4 * j + k] += REF.GAMMA * (
                    self.m[k] @ blocks[:, 1 + j] @ self.m[k].conj().T
                )
        return result

    def exponential_step(self, blocks, rate):
        # Solve (rate I - L)Y = rate X in the triangular archive blocks.
        result = np.empty_like(blocks)
        active = rate + REF.GAMMA + 1j * self.gaps
        complete = rate + 1j * self.gaps
        result[:, 0] = rate * blocks[:, 0] / active
        for j in range(4):
            result[:, 1 + j] = (
                rate * blocks[:, 1 + j]
                + REF.GAMMA * self.m[j] @ result[:, 0] @ self.m[j].conj().T
            ) / active
            for k in range(4):
                index = 5 + 4 * j + k
                result[:, index] = (
                    rate * blocks[:, index]
                    + REF.GAMMA * self.m[k] @ result[:, 1 + j] @ self.m[k].conj().T
                ) / complete
        return result

    @staticmethod
    def effects(blocks):
        probabilities = np.trace(blocks, axis1=-2, axis2=-1)
        return probabilities.reshape(3, 3, 21).transpose(2, 1, 0)

    def stopped(self, stages, horizon=REF.T):
        result = self.initial.copy()
        for _ in range(stages):
            result = self.exponential_step(result, stages / horizon)
        return self.effects(result)

    def fixed(self, time=REF.T, degree=100):
        result = self.initial.copy()
        term = self.initial.copy()
        for n in range(1, degree + 1):
            term = time / n * self.generator(term)
            result += term
        return self.effects(result)


def operator_tv_bound(effects):
    return float(sum(np.linalg.norm(item, ord=2) for item in effects) / 2)


def pair_gap(source, target, states):
    return REF.pair_metrics(source, target, states)


def poisson_survival(stages, time, rate):
    # P(Gamma(stages, rate) > time), in log-sum-exp form.
    x = rate * time
    terms = np.array([-x + k * math.log(x) - math.lgamma(k + 1) for k in range(stages)])
    high = float(terms.max())
    return float(math.exp(high) * np.exp(terms - high).sum())


def jump_time_quadrature(stages, coherence, outer_order=96, inner_order=32):
    """Independent trajectory integrals, truncated at six mean clock times."""
    rate = stages / REF.T
    cutoff = 6 * REF.T
    rho = (REF.I2 + coherence * REF.X) / 2
    u = REF.propagator(REF.hamiltonian(0))
    m = np.array([np.kron(np.eye(3), item) for item in REF.M])
    p0 = (rate / (rate + REF.GAMMA))**stages
    records = np.zeros((21, 3, 3), complex)
    records[0] = p0 * np.eye(3)
    nodes, weights = REF.quadrature(cutoff, outer_order)
    for t2, weight in zip(nodes, weights):
        single_weight = weight * REF.GAMMA * p0 * poisson_survival(
            stages, t2, rate + REF.GAMMA
        )
        amplitudes = m @ u(t2)
        for j in range(4):
            effect = amplitudes[j].conj().T @ amplitudes[j]
            records[1 + j] += single_weight * REF.expectation_detector(effect, rho)
        double_weight = (
            weight * REF.GAMMA**2 * math.exp(-REF.GAMMA * t2)
            * poisson_survival(stages, t2, rate)
        )
        inner_nodes, inner_weights = REF.quadrature(t2, inner_order)
        for t1, inner_weight in zip(inner_nodes, inner_weights):
            first = m @ u(t1)
            second_input = u(t2 - t1) @ first
            for j in range(4):
                final = m @ second_input[j]
                for k in range(4):
                    effect = final[k].conj().T @ final[k]
                    records[5 + 4 * j + k] += (
                        double_weight * inner_weight * REF.expectation_detector(effect, rho)
                    )
    return records, poisson_survival(stages, cutoff, rate)


def run():
    coherence = math.cos(math.pi / 9)
    archive = Archive(coherence)
    fixed = REF.benchmark(omega=0, coherence=coherence)
    ideal_a, ideal_b = REF.marginals(REF.benchmark(omega=0))
    states_ab, _ = REF.witness(ideal_a, ideal_b)
    states_ba, _ = REF.witness(ideal_b, ideal_a)
    states = (*states_ab, *states_ba)
    fixed_a, fixed_b = REF.marginals(fixed)
    checks = {"fixed_generator_vs_quadrature": float(np.linalg.norm(archive.fixed() - fixed))}
    sample = archive.exponential_step(archive.initial, 3.7)
    checks["resolvent_equation_residual"] = float(np.linalg.norm(
        3.7 * sample - archive.generator(sample) - 3.7 * archive.initial
    ))
    rows = []
    for n in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512):
        effects = archive.stopped(n)
        a, b = REF.marginals(effects)
        rate = n / REF.T
        p0 = (rate / (rate + REF.GAMMA))**n
        p1 = REF.GAMMA * n / (rate + REF.GAMMA) * p0
        checks[f"N{n}_normalization"] = float(np.linalg.norm(effects.sum(axis=0) - np.eye(3)))
        checks[f"N{n}_hermiticity"] = float(np.linalg.norm(effects - effects.conj().transpose(0, 2, 1)))
        checks[f"N{n}_no_tick_formula"] = float(np.linalg.norm(effects[0] - p0 * np.eye(3)))
        checks[f"N{n}_one_tick_formula"] = float(np.linalg.norm(effects[1:5].sum(axis=0) - p1 * np.eye(3)))
        minimum = float(np.linalg.eigvalsh(effects).min())
        assert minimum > -1e-12
        ab = pair_gap(a, b, states_ab)
        ba = pair_gap(b, a, states_ba)
        late = poisson_survival(n, 2 * REF.T, rate)
        rows.append({
            "countdown_stages": n,
            "clock_dimension": n + 1,
            "rate": rate,
            "mean_stopping_time": REF.T,
            "relative_time_standard_deviation": 1 / math.sqrt(n),
            "no_detector_tick_probability": p0,
            "one_detector_tick_probability": p1,
            "two_detector_ticks_probability": 1 - p0 - p1,
            "minimum_effect_eigenvalue": minimum,
            "B_not_postprocessing_A_fixed_pair": ab,
            "A_not_postprocessing_B_fixed_pair": ba,
            "archive_TV_error_bound_all_field_states": operator_tv_bound(effects - fixed),
            "archive_TV_error_on_old_four_states": max(
                float(np.linalg.norm(REF.probabilities(effects - fixed, rho), ord=1) / 2)
                for rho in states
            ),
            "not_finished_by_twice_mean_probability": late,
            "finite_readout_B_given_A_margin_lower_bound": max(0, ab["deficiency_lower_bound"] - 2 * late),
            "finite_readout_A_given_B_margin_lower_bound": max(0, ba["deficiency_lower_bound"] - 2 * late),
            "sufficient_additional_archive_TV_error_budget": min(
                ab["deficiency_lower_bound"], ba["deficiency_lower_bound"]
            ) / 2,
        })
    trajectory, truncation_tail = jump_time_quadrature(32, coherence)
    coarse_trajectory, _ = jump_time_quadrature(32, coherence, 72, 24)
    checks["N32_resolvent_vs_trajectory_quadrature"] = float(np.linalg.norm(
        archive.stopped(32) - trajectory
    ))
    checks["N32_quadrature_orders_agreement"] = float(np.linalg.norm(trajectory - coarse_trajectory))
    checks["zero_coherence_scalar_first"] = max(
        float(np.linalg.norm(e - np.trace(e) / 3 * np.eye(3)))
        for e in REF.marginals(Archive(0).stopped(16))[0]
    )
    checks["zero_coherence_scalar_second"] = max(
        float(np.linalg.norm(e - np.trace(e) / 3 * np.eye(3)))
        for e in REF.marginals(Archive(0).stopped(16))[1]
    )
    zero_g = Archive(coherence, coupling=0).stopped(16)
    checks["zero_coupling_scalar_archive"] = max(
        float(np.linalg.norm(e - np.trace(e) / 3 * np.eye(3))) for e in zero_g
    )
    assert max(checks.values()) < 1e-10, checks
    selected = next(row for row in rows if row["countdown_stages"] == 32)
    assert selected["B_not_postprocessing_A_fixed_pair"]["deficiency_lower_bound"] > 5e-5
    assert selected["A_not_postprocessing_B_fixed_pair"]["deficiency_lower_bound"] > 5e-4
    assert selected["finite_readout_B_given_A_margin_lower_bound"] > 0
    assert selected["finite_readout_A_given_B_margin_lower_bound"] > 0
    return {
        "status": "passed",
        "scope": "Floating-point finite diagnostics; not interval-certified or a microscopic autonomous hardware model.",
        "parameters": {"T": REF.T, "gamma": REF.GAMMA, "physical_omega": REF.OMEGA,
                       "coupling": REF.G, "reference_L": 8, "reference_coherence": coherence},
        "fixed_time_margins": {
            "B_not_postprocessing_A": pair_gap(fixed_a, fixed_b, states_ab),
            "A_not_postprocessing_B": pair_gap(fixed_b, fixed_a, states_ba),
        },
        "checks": checks,
        "independent_quadrature_omitted_probability_bound": truncation_tail,
        "clock_results": rows,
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

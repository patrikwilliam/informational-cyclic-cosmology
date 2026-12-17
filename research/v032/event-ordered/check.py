"""Small finite-reservoir diagnostic, not a continuum or reader proof."""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import factorial
from pathlib import Path

import numpy as np


def build_hamiltonian(m, q, chi=0.4, upper_shift=1.0, second_rate=0.7):
    eu, ea, bandwidth, first_rate = 13.0, 5.0, 6.0, 1.0
    spacing = bandwidth / m
    offsets = (np.arange(m) + 0.5) * spacing - bandwidth / 2
    frequencies_1 = eu - ea + offsets
    frequencies_2 = ea + offsets
    assert min(frequencies_1.min(), frequencies_2.min()) > 0
    g1 = np.sqrt(first_rate * spacing / (2 * np.pi))
    g2 = np.sqrt(second_rate * spacing / (2 * np.pi))
    h = np.zeros((1 + m + m * m, 1 + m + m * m), dtype=complex)
    h[0, 0] = eu + chi * q * upper_shift
    for j in range(m):
        aj = 1 + j
        h[aj, aj] = ea + chi * q + frequencies_1[j]
        h[0, aj] = h[aj, 0] = g1
        for k in range(m):
            gjk = 1 + m + j * m + k
            h[gjk, gjk] = frequencies_1[j] + frequencies_2[k]
            h[aj, gjk] = h[gjk, aj] = g2
    return h


def outputs(psi, m):
    u, a = psi[0], psi[1:1 + m]
    b = psi[1 + m:].reshape(m, m)
    rho1 = np.zeros((m + 1, m + 1), dtype=complex)
    rho2 = np.zeros_like(rho1)
    rho1[0, 0] = abs(u) ** 2
    rho1[1:, 1:] = np.outer(a, a.conj()) + b @ b.conj().T
    rho2[0, 0] = abs(u) ** 2 + np.vdot(a, a).real
    rho2[1:, 1:] = b.T @ b.conj()

    # Independent tensor-index partial traces catch conjugation/order errors.
    tensor = np.zeros((3, m + 1, m + 1), dtype=complex)
    tensor[0, 0, 0] = u
    tensor[1, 1:, 0] = a
    tensor[2, 1:, 1:] = b
    direct1 = np.einsum("ajk,alk->jl", tensor, tensor.conj())
    direct2 = np.einsum("ajk,ajl->kl", tensor, tensor.conj())
    assert np.allclose(rho1, direct1, atol=2e-13, rtol=0)
    assert np.allclose(rho2, direct2, atol=2e-13, rtol=0)
    for rho in (rho1, rho2):
        assert abs(np.trace(rho) - 1) < 2e-12
        assert np.max(abs(rho - rho.conj().T)) < 2e-13
        assert np.linalg.eigvalsh(rho).min() > -2e-12
    populations = [float(abs(u) ** 2), float(np.vdot(a, a).real),
                   float(np.vdot(b, b).real)]
    return rho1, rho2, populations


def trace_distance(a, b):
    return float(np.abs(np.linalg.eigvalsh(a - b)).sum() / 2)


def run_case(m, times, **kwargs):
    branches = {}
    max_energy_error, max_norm_error = 0.0, 0.0
    for q in (-1, 1):
        h = build_hamiltonian(m, q, **kwargs)
        assert np.allclose(h, h.conj().T, atol=0, rtol=0)
        eigenvalues, eigenvectors = np.linalg.eigh(h)
        assert np.max(abs(h @ eigenvectors - eigenvectors * eigenvalues)) < 2e-11
        branches[q] = []
        for time in times:
            psi = eigenvectors @ (np.exp(-1j * eigenvalues * time)
                                  * eigenvectors[0, :].conj())
            max_norm_error = max(max_norm_error, abs(np.vdot(psi, psi) - 1))
            max_energy_error = max(max_energy_error,
                                   abs(np.vdot(psi, h @ psi) - h[0, 0]))
            branches[q].append(outputs(psi, m))
    assert max_norm_error < 2e-12
    assert max_energy_error < 2e-11
    rows = []
    for index, time in enumerate(times):
        left, right = branches[-1][index], branches[1][index]
        rows.append({
            "time": time,
            "first_output_trace_distance": trace_distance(left[0], right[0]),
            "second_output_trace_distance": trace_distance(left[1], right[1]),
            "first_energy_mode_population_TV": float(
                np.abs(np.diag(left[0] - right[0])).sum() / 2),
            "second_energy_mode_population_TV": float(
                np.abs(np.diag(left[1] - right[1])).sum() / 2),
            "stage_populations_q_minus": left[2],
            "stage_populations_q_plus": right[2],
        })
    return {"modes_per_channel": m, "sector_dimension_per_q": 1 + m + m * m,
            "parameters_changed": kwargs, "rows": rows,
            "max_energy_error": float(max_energy_error),
            "max_norm_error": float(max_norm_error)}


def markov_scalar_checks():
    kappa, gamma, chi = 1.0, 0.7, 0.4
    purity = kappa / (kappa + gamma)
    second_overlap = purity * gamma**2 / (gamma**2 + (2 * chi)**2)
    gamma_plus, gamma_minus = 0.75, 0.65
    linewidth_hs2 = (kappa * (gamma_plus - gamma_minus)**2
                     / ((kappa + gamma_plus) * (kappa + gamma_minus)
                        * (2 * kappa + gamma_plus + gamma_minus)))
    direct_hs2 = (kappa / (kappa + gamma_plus) + kappa / (kappa + gamma_minus)
                  - 4 * kappa / (2 * kappa + gamma_plus + gamma_minus))
    assert abs(linewidth_hs2 - direct_hs2) < 1e-14
    assert 0 < second_overlap < purity < 1
    for time in (0.0, 0.5, 1.0, 2.0, 4.0):
        pu = np.exp(-kappa * time)
        pa = kappa * (np.exp(-kappa * time) - np.exp(-gamma * time)) / (gamma - kappa)
        pg = 1 - pu - pa
        assert min(pu, pa, pg) >= -1e-14
        assert abs(pu + pa + pg - 1) < 1e-14
    return {"kappa": kappa, "gamma": gamma, "chi": chi,
            "common_mode_first_HS_squared_distance": 0.0,
            "common_mode_second_HS_squared_distance": 2 * (purity - second_overlap),
            "unequal_linewidth_first_HS_squared_distance": linewidth_hs2,
            "scope": "Floating evaluation of analytic formulas, not their proof."}


def exact_short_time_counterexample():
    def output_coefficients(q):
        h = [[Q(0), Q(1), Q(0)], [Q(1), Q(0), Q(1)],
             [Q(0), Q(1), Q(1) - Q(q, 2)]]
        vector = [Q(1), Q(0), Q(0)]
        moments, ground_moments = [], []
        for _ in range(9):
            moments.append(vector[0])
            ground_moments.append(vector[2])
            vector = [sum(h[i][j] * vector[j] for j in range(3)) for i in range(3)]
        first, second = [], []
        for degree in range(9):
            if degree % 2:
                first.append(Q(0))
                second.append(Q(0))
                continue
            def probability(ms):
                return sum(Q((-1) ** (degree // 2 + n),
                             factorial(n) * factorial(degree - n))
                           * ms[n] * ms[degree - n] for n in range(degree + 1))
            first.append(Q(degree == 0) - probability(moments))
            second.append(probability(ground_moments))
        return first, second

    plus, minus = output_coefficients(1), output_coefficients(-1)
    difference = [a - b for a, b in zip(plus[0], minus[0])]
    second_difference = [a - b for a, b in zip(plus[1], minus[1])]
    assert difference[:6] == [Q(0)] * 6
    assert difference[6] == -Q(1, 180)
    assert difference[7] == 0
    assert second_difference[:6] == [Q(0)] * 6
    assert second_difference[6] == Q(1, 36)
    assert second_difference[7] == 0
    time_bound = Q(1, 200)
    remainder_per_t6 = (2 * 5**8 * time_bound**2
                        / (factorial(8) * (1 - 5 * time_bound)))
    assert remainder_per_t6 < Q(1, 360)
    return {"arithmetic": "exact Fraction Taylor coefficients, not numerical fitting",
            "H_relative": "[[0,1,0],[1,0,1],[0,1,1-q/2]]",
            "first_probability_q_plus_minus_q_minus_coefficients_t0_to_t8":
                [str(value) for value in difference],
            "second_probability_q_plus_minus_q_minus_coefficients_t0_to_t8":
                [str(value) for value in second_difference],
            "analytic_interval_upper_time": str(time_bound),
            "difference_remainder_bound_per_t6": str(remainder_per_t6),
            "conservative_remainder_bound_per_t6": "1/360",
            "scope": "Finite specified Hamiltonian counterexample; "
                     "exact coefficients and scalar remainder arithmetic checked; "
                     "the note supplies the operator-norm/Taylor argument, not Lean."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    times = [0.5, 1.0, 2.0, 4.0]
    results = [run_case(m, times) for m in (4, 8, 12)]
    controls = {
        "zero_target_coupling": run_case(4, [1.0, 2.0], chi=0.0),
        "no_second_transition": run_case(4, [1.0, 2.0], second_rate=0.0),
        "intermediate_only_shift": run_case(8, [1.0, 2.0], upper_shift=0.0),
    }
    for name in ("zero_target_coupling", "no_second_transition"):
        for row in controls[name]["rows"]:
            assert row["first_output_trace_distance"] < 2e-12
            assert row["second_output_trace_distance"] < 2e-12
    report = {
        "status": "passed",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "numpy_version": np.__version__,
        "default_parameters": {"E_u": 13.0, "E_a": 5.0, "chi": 0.4,
                               "bandwidth": 6.0, "kappa_scale": 1.0,
                               "gamma_scale": 0.7, "upper_shift": 1.0},
        "markov_formula_checks": markov_scalar_checks(),
        "exact_short_time_counterexample": exact_short_time_counterexample(),
        "finite_reservoir_sweep": results,
        "controls": controls,
        "scope": "Unconditioned finite output states, including vacuum and every stage. "
                 "Floating diagnostics, not certified bounds or irreversible record histories. "
                 "No reader, spacetime locality, continuum limit, or ICC selector derived.",
    }
    serialized = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()

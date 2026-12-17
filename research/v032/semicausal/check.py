"""Conditional cascaded-network and complete-memory checks; not a hardware model."""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import factorial
from pathlib import Path

import numpy as np


def ketbra(size, row, column):
    result = np.zeros((size, size), dtype=complex)
    result[row, column] = 1
    return result


def dissipator_adjoint(jump, effect):
    norm = jump.conj().T @ jump
    return jump.conj().T @ effect @ jump - (norm @ effect + effect @ norm) / 2


def closure_check(cascade_scale=1.0, extra_downstream_drive=0.0):
    # A=(three-level source, qutrit M1); B=(two-level receiver, qutrit M2).
    write = ketbra(3, 1, 0) + ketbra(3, 2, 2)
    erasures = [np.sqrt(0.02) * ketbra(3, 2, j) for j in (0, 1)]
    a = np.kron(ketbra(3, 2, 1), np.eye(3))
    b = np.kron(ketbra(2, 0, 1), np.eye(3))
    local_a = [np.kron(ketbra(3, 1, 0), write)]
    local_a += [np.kron(np.eye(3), jump) for jump in erasures]
    local_b = [np.kron(ketbra(2, 0, 1), write)]
    local_b += [np.kron(np.eye(2), jump) for jump in erasures]
    aa, bb = np.kron(a, np.eye(6)), np.kron(np.eye(9), b)
    h_cas = (bb.conj().T @ aa - aa.conj().T @ bb) / (2j)
    receiver_h = 1.5 * ketbra(2, 1, 1)
    receiver_h += extra_downstream_drive * (ketbra(2, 0, 1) + ketbra(2, 1, 0))
    h = cascade_scale * h_cas + np.kron(np.eye(9), np.kron(receiver_h, np.eye(3)))
    jumps = [aa + bb]
    jumps += [np.kron(jump, np.eye(6)) for jump in local_a]
    jumps += [np.kron(np.eye(9), jump) for jump in local_b]
    residual = 0.0
    for row in range(9):
        for column in range(9):
            effect_a = ketbra(9, row, column)
            effect = np.kron(effect_a, np.eye(6))
            actual = 1j * (h @ effect - effect @ h)
            for jump in jumps:
                actual += dissipator_adjoint(jump, effect)
            expected_a = dissipator_adjoint(a, effect_a)
            for jump in local_a:
                expected_a += dissipator_adjoint(jump, effect_a)
            residual = max(residual, float(np.abs(actual - np.kron(expected_a, np.eye(6))).max()))
    return residual


def quadrature(function, end, order):
    if end == 0:
        return 0.0
    nodes, weights = np.polynomial.legendre.leggauss(order)
    times = (nodes + 1) * end / 2
    return float(np.dot(weights, function(times)) * end / 2)


def capture_probability(time, detuning):
    # Fixed gamma=kappa=eta=1, hence K=2, S=3, and d=1/2+i*detuning.
    time = np.asarray(time)
    c = 1.5 + 1j * detuning
    integral = (-np.expm1(-time) - np.expm1(-2 * time) / 2
                + 2 * np.real(np.expm1(-c * time) / c))
    value = integral / (0.25 + detuning**2)
    assert np.min(value) >= -2e-13
    return value


def amplitude_capture(time, detuning):
    d = 0.5 + 1j * detuning
    amplitude = -(np.exp(-time / 2) - np.exp(-(1 + 1j * detuning) * time)) / d
    return np.abs(amplitude) ** 2


def ideal_archive(time, detuning, order=96):
    first_unfinished = np.exp(-time)
    both_written = quadrature(lambda tau: np.exp(-tau)
                              * capture_probability(time - tau, detuning), time, order)
    record = np.array([[first_unfinished, 0.0],
                       [1 - first_unfinished - both_written, both_written]])
    assert record.min() >= -2e-12
    assert abs(record.sum() - 1) < 2e-12
    return record


def erasure_channel(time, rate):
    survival = np.exp(-rate * time)
    return np.array([[survival, 0], [0, survival], [1 - survival, 1 - survival]])


def tv(p, q):
    return float(np.abs(p - q).sum() / 2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    baseline = closure_check()
    driven = closure_check(extra_downstream_drive=0.37)
    mismatched = closure_check(cascade_scale=1.001)
    removed = closure_check(cascade_scale=0.0)
    assert max(baseline, driven) < 2e-12
    assert mismatched > 1e-5 and removed > 0.1

    rows = []
    for time in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0, 20.0):
        distributions = []
        capture_checks = []
        for detuning in (0.5, 1.5):
            direct = quadrature(lambda t: amplitude_capture(t, detuning), time, 96)
            closed = float(capture_probability(time, detuning))
            assert abs(direct - closed) < 2e-11
            ideal = ideal_archive(time, detuning)
            refined = ideal_archive(time, detuning, order=128)
            assert np.max(np.abs(ideal - refined)) < 2e-11
            e = erasure_channel(time, 0.02)
            complete = e @ ideal @ e.T
            assert complete.min() >= -2e-12
            assert abs(complete.sum() - 1) < 2e-12
            distributions.append(complete)
            capture_checks.append(float(ideal[1, 1]))
        first_tv = tv(distributions[0].sum(axis=1), distributions[1].sum(axis=1))
        second_tv = tv(distributions[0].sum(axis=0), distributions[1].sum(axis=0))
        joint_tv = tv(*distributions)
        expected_second = np.exp(-0.02 * time) * abs(capture_checks[0] - capture_checks[1])
        assert first_tv < 2e-12
        assert abs(second_tv - expected_second) < 2e-12
        assert abs(joint_tv - second_tv) < 2e-12
        rows.append({"time": time,
                     "ideal_joint_capture_q_minus_q_plus": capture_checks,
                     "complete_archives_q_minus_q_plus": [p.tolist() for p in distributions],
                     "first_register_TV": first_tv, "second_register_TV": second_tv,
                     "joint_archive_TV": joint_tv,
                     "paired_input_simulation_lower_bound": second_tv / 2})
    equal_detuning_a = ideal_archive(4.0, -0.5)
    equal_detuning_b = ideal_archive(4.0, 0.5)
    assert np.max(np.abs(equal_detuning_a - equal_detuning_b)) < 2e-12
    exp4_lower = sum(Q(4)**n / factorial(n) for n in range(8))
    assert exp4_lower > 50
    capture_gap_lower = Q(3, 5) - Q(1, 3) - Q(10, 50)
    survival_lower = 1 - Q(8, 50)
    assert capture_gap_lower * survival_lower == Q(7, 125)

    report = {
        "status": "passed",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "numpy_version": np.__version__,
        "apparatus_dimension_per_target_q": 54,
        "parameters": {"r": 1.0, "gamma": 1.0, "kappa": 1.0, "eta": 1.0,
                       "delta_0": 1.0, "chi": 0.5, "memory_erasure_rates": [0.02, 0.02]},
        "adjoint_closure_max_entry_residual": baseline,
        "closure_with_downstream_drive_residual": driven,
        "mismatched_cascade_coefficient_residual": mismatched,
        "removed_cascade_hamiltonian_residual": removed,
        "eventual_capture_without_erasure_q_minus_q_plus": [0.6, 1 / 3],
        "conditional_analytic_T8_certificate": {
            "exp4_Taylor_lower": str(exp4_lower),
            "capture_gap_strict_lower": str(capture_gap_lower),
            "memory_survival_lower": str(survival_lower),
            "second_register_TV_strict_lower": "7/125",
            "simulation_error_strict_lower": "7/250",
            "scope": "Exact scalar arithmetic; the note supplies the probabilistic tail proof."},
        "memory_labels": ["blank", "written", "erased"],
        "rows": rows,
        "scope": "Checks a stipulated Markov one-way network and effective record jumps. "
                 "Numerical values are not certified hardware margins. "
                 "No finite-band microscopic directionality, physical terminal reader, "
                 "or closed total-energy accounting was derived.",
    }
    serialized = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()

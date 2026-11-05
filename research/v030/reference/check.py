"""Bounded finite diagnostics for a shared energy-ladder reference.

No continuum approximation, microscopic reservoir derivation, or Lean proof.
The released three-level surrogate parameters are kept fixed.
"""

import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location(
    "icc_v020_check", ROOT / "research/v020/check.py"
)
released = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(released)

I2, X, Z, F, M = released.I2, released.X, released.Z, released.F, released.M
HF = np.diag([0.0, 0.9, 2.2])
Q = np.array([[0.2, 0.6, 0.1j], [0.6, -0.3, 0.4], [-0.1j, 0.4, 0.1]])
G, OMEGA, GAMMA, T = 0.35, 0.8, 0.7, 1.3


def quadrature(end, order):
    x, w = leggauss(order)
    return (x + 1) * end / 2, w * end / 2


def propagator(h):
    e, v = np.linalg.eigh(h)
    return lambda t: (v * np.exp(-1j * e * t)) @ v.conj().T


def hamiltonian(omega):
    return np.kron(HF, I2) + np.kron(np.eye(3), omega * Z / 2) + G * np.kron(Q, Z)


def expectation_detector(effect, rho):
    return np.einsum("ab,ibja->ij", rho, effect.reshape(3, 2, 3, 2))


def benchmark(order=16, omega=OMEGA, coherence=1.0):
    u = propagator(hamiltonian(omega))
    lifts = np.array([np.kron(np.eye(3), m) for m in M])
    rho = (I2 + coherence * X) / 2
    records = np.zeros((21, 3, 3), complex)
    records[0] = np.exp(-GAMMA * T) * np.eye(3)
    nodes, weights = quadrature(T, order)
    for t2, w2 in zip(nodes, weights):
        amplitudes = lifts @ u(t2)
        for j in range(4):
            effect = amplitudes[j].conj().T @ amplitudes[j]
            records[1 + j] += w2 * GAMMA * np.exp(-GAMMA * T) * expectation_detector(effect, rho)
        inner_nodes, inner_weights = quadrature(t2, order)
        for t1, w1 in zip(inner_nodes, inner_weights):
            first = lifts @ u(t1)
            second_input = u(t2 - t1) @ first
            factor = w1 * w2 * GAMMA**2 * np.exp(-GAMMA * t2)
            for j in range(4):
                final = lifts @ second_input[j]
                for k in range(4):
                    effect = final[k].conj().T @ final[k]
                    records[5 + 4 * j + k] += factor * expectation_detector(effect, rho)
    return records


def ladder(length):
    size = length + 4
    chi = np.zeros(size)
    chi[2:length + 2] = np.sqrt(2 / (length + 1)) * np.sin(
        np.pi * np.arange(1, length + 1) / (length + 1)
    )
    energy = np.diag(np.arange(size))
    detector_energy = np.diag([1.0, 0.0])
    total = np.kron(detector_energy, np.eye(size)) + np.kron(I2, energy)
    kraus = np.zeros((4, 2 * size, 2 * size), complex)
    for charge in range(1, size):
        indices = [charge - 1, size + charge]
        for j in range(4):
            kraus[j][np.ix_(indices, indices)] = M[j]
    # The two one-dimensional edge sectors never occur in the two-tick run.
    kraus[0, size, size] = 1
    kraus[0, size - 1, size - 1] = 1
    return chi, total, kraus


def explicit_ladder(length, order=12, dephase=False, omega=OMEGA):
    chi, _, k = ladder(length)
    size = len(chi)
    nf = 3
    ufd = propagator(hamiltonian(omega))
    kr = np.array([np.kron(np.eye(nf), item) for item in k])
    if dephase:
        references = np.diag(chi)
    else:
        references = chi[:, None]
    columns = references.shape[1]
    initial = np.einsum(
        "fi,d,rk->fdrik", np.eye(nf), np.ones(2) / np.sqrt(2), references
    ).reshape(nf * 2 * size, nf * columns)

    def evolve(time, amplitude):
        value = amplitude.reshape(nf * 2, size, nf * columns)
        value = np.einsum("ab,brc->arc", ufd(time), value)
        value *= np.exp(-1j * omega * np.arange(size) * time)[None, :, None]
        return value.reshape(nf * 2 * size, nf * columns)

    def effect(amplitude):
        value = (amplitude.conj().T @ amplitude).reshape(nf, columns, nf, columns)
        return np.einsum("ikjk->ij", value)

    records = np.zeros((21, nf, nf), complex)
    records[0] = np.exp(-GAMMA * T) * np.eye(nf)
    nodes, weights = quadrature(T, order)
    for t2, w2 in zip(nodes, weights):
        at2 = evolve(t2, initial)
        for j in range(4):
            records[1 + j] += w2 * GAMMA * np.exp(-GAMMA * T) * effect(kr[j] @ at2)
        inner_nodes, inner_weights = quadrature(t2, order)
        for t1, w1 in zip(inner_nodes, inner_weights):
            at1 = evolve(t1, initial)
            factor = w1 * w2 * GAMMA**2 * np.exp(-GAMMA * t2)
            for j in range(4):
                after_first = evolve(t2 - t1, kr[j] @ at1)
                for index in range(4):
                    records[5 + 4 * j + index] += factor * effect(kr[index] @ after_first)
    return records


def marginals(records):
    pairs = records[5:].reshape(4, 4, 3, 3)
    first = np.concatenate([[records[0]], records[1:5] + pairs.sum(axis=1)])
    second = np.concatenate([[records[:5].sum(axis=0)], pairs.sum(axis=0)])
    return first, second


def probabilities(povm, rho):
    return np.real(np.einsum("kij,ji->k", povm, rho))


def real_vector(matrix):
    return np.concatenate([matrix.real.ravel(), matrix.imag.ravel()])


def pair_metrics(source, target, states):
    rho_plus, rho_minus = states
    source_tv = np.linalg.norm(probabilities(source, rho_plus - rho_minus), ord=1) / 2
    target_tv = np.linalg.norm(probabilities(target, rho_plus - rho_minus), ord=1) / 2
    return {
        "source_pair_total_variation": float(source_tv),
        "target_pair_total_variation": float(target_tv),
        "deficiency_lower_bound": float(max(0, (target_tv - source_tv) / 2)),
        "maximum_mean_free_energy": float(max(np.trace(HF @ r).real for r in states)),
        "free_energy_spectral_cap": 2.2,
    }


def witness(source, target):
    # Fix outcome 1, as in the released check; do not maximize over parameters.
    design = np.column_stack([real_vector(np.eye(3)), *[real_vector(a) for a in source]])
    coefficients = np.linalg.lstsq(design, real_vector(target[1]), rcond=None)[0]
    d = target[1] - coefficients[0] * np.eye(3) - sum(
        c * a for c, a in zip(coefficients[1:], source)
    )
    d = (d + d.conj().T) / 2
    rho_plus = np.eye(3) / 3 + d / (6 * np.linalg.norm(d, ord=2))
    rho_minus = np.eye(3) / 3 - d / (6 * np.linalg.norm(d, ord=2))
    assert min(np.linalg.eigvalsh(rho_plus).min(), np.linalg.eigvalsh(rho_minus).min()) > 0
    assert max(abs(np.trace(r) - 1) for r in (rho_plus, rho_minus)) < 1e-11
    states = rho_plus, rho_minus
    return states, pair_metrics(source, target, states)


def pair_constant_postprocessor(source, target, states):
    # This one stochastic map achieves the lower bound when the source pair agrees.
    a = np.array([probabilities(source, r) for r in states])
    b = np.array([probabilities(target, r) for r in states])
    matrix = np.repeat(b.mean(axis=0)[:, None], len(source), axis=1)
    assert np.linalg.norm(matrix.sum(axis=0) - 1) < 1e-12
    return float(max(np.linalg.norm(matrix @ p - q, ord=1) / 2 for p, q in zip(a, b)))


def instrument_bound(length):
    # Difference of labelled Stinespring isometries on the prepared reference.
    # Sum_j |(M_j)_{01}|^2 = sum_j |(M_j)_{10}|^2 = 1/3.
    return math.sqrt(4 / 3) * math.sin(math.pi / (2 * (length + 1)))


def run():
    legacy = benchmark()
    _, released_records = released.evaluate(16, G)
    ideal = benchmark(omega=0)
    zero_reference = benchmark(omega=0, coherence=0)
    first, second = marginals(ideal)
    pairs_ab, ab = witness(first, second)
    pairs_ba, ba = witness(second, first)
    ab["constant_postprocessor_upper_bound_on_pair"] = pair_constant_postprocessor(first, second, pairs_ab)
    ba["constant_postprocessor_upper_bound_on_pair"] = pair_constant_postprocessor(second, first, pairs_ba)
    for record in (ab, ba):
        assert abs(record["deficiency_lower_bound"] - record["constant_postprocessor_upper_bound_on_pair"]) < 1e-9

    checks = {"released_benchmark_agreement": float(np.linalg.norm(legacy - released_records))}
    rows = []
    for length in (2, 4, 8, 16, 32, 64):
        c = math.cos(math.pi / (length + 1))
        records = c * ideal + (1 - c) * zero_reference
        a, b = marginals(records)
        wab = pair_metrics(a, b, pairs_ab)
        wba = pair_metrics(b, a, pairs_ba)
        chi, total, k = ladder(length)
        checks[f"L{length}_kraus_complete"] = float(np.linalg.norm(
            sum(x.conj().T @ x for x in k) - np.eye(len(total))))
        checks[f"L{length}_bare_energy_commutator"] = float(max(
            np.linalg.norm(x @ total - total @ x) for x in k))
        checks[f"L{length}_shift_overlap"] = abs(float(chi[1:] @ chi[:-1]) - c)
        prepared = np.kron(I2, chi[:, None])
        lifted_isometry = np.concatenate([item @ prepared for item in k])
        ideal_isometry = np.concatenate([np.kron(item, chi[:, None]) for item in M])
        checks[f"L{length}_prepared_isometry_bound"] = abs(
            float(np.linalg.norm(lifted_isometry - ideal_isometry, ord=2)) - instrument_bound(length)
        )
        if length in (2, 4, 8):
            explicit = explicit_ladder(length)
            checks[f"L{length}_shared_reference_archive"] = float(np.linalg.norm(explicit - records))
        assert abs(wab["deficiency_lower_bound"] - c * ab["deficiency_lower_bound"]) < 1e-10
        assert abs(wba["deficiency_lower_bound"] - c * ba["deficiency_lower_bound"]) < 1e-10
        rows.append({
            "coherent_support_length": length,
            "reference_dimension": length + 4,
            "initial_reference_mean_energy_over_detector_gap": (length + 3) / 2,
            "coherence": c,
            "B_not_postprocessing_A_lower_bound": wab["deficiency_lower_bound"],
            "A_not_postprocessing_B_lower_bound": wba["deficiency_lower_bound"],
            "initial_phase_half_diamond_upper_bound": instrument_bound(length),
        })
    dephased = explicit_ladder(2, dephase=True)
    checks["dephased_reference_archive"] = float(np.linalg.norm(dephased - zero_reference))
    for label, povm in zip(("first", "second"), marginals(dephased)):
        checks[f"dephased_reference_{label}_scalar"] = float(max(
            np.linalg.norm(e - np.trace(e) / 3 * np.eye(3)) for e in povm))
    checks["quadrature_12_vs_16"] = float(np.linalg.norm(benchmark(order=12, omega=0) - ideal))
    checks["archive_normalization"] = float(np.linalg.norm(ideal.sum(axis=0) - np.eye(3)))
    assert max(checks.values()) < 1e-10, checks
    minimum_archive_eigenvalue = float(min(np.linalg.eigvalsh(e).min() for e in ideal))
    assert minimum_archive_eigenvalue > -1e-12

    # A concrete phase-drift witness; it cannot be removed by increasing L.
    input_state = np.diag([1.0, 0.0, 0.0])
    drift_tv = np.linalg.norm(
        probabilities(legacy, input_state) - probabilities(ideal, input_state), ord=1
    ) / 2
    assert drift_tv > 1e-4
    return {
        "status": "passed",
        "scope": "Finite numerical diagnostics, analytic conditional construction; no certified roundoff or microscopic reservoir model.",
        "parameters_fixed_from_v020": {"coupling": G, "omega": OMEGA, "gamma": GAMMA, "T": T},
        "checks": checks,
        "minimum_co_rotating_archive_effect_eigenvalue": minimum_archive_eigenvalue,
        "co_rotating_ideal_B_given_A": ab,
        "co_rotating_ideal_A_given_B": ba,
        "finite_reference_cases": rows,
        "fixed_phase_vs_co_rotating_archive_TV_for_free_ground_input": float(drift_tv),
        "no_postselection": True,
        "same_reference_reused_without_reset": True,
        "phase_rotation_included": True,
        "full_field_interaction_energy_conservation_established": False,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run()
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)

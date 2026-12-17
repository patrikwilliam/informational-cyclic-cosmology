"""Bounded one-carrier writer-reader checks; no continuum propagation.

Fraction inequalities check scalar bounds conditional on the analytic proof.
Finite sector matrices check the prescribed gates, energy probe and spatial
ordering. These are not a device simulation, Lean proof or archive calculation.
"""

import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REFERENCE = ROOT / "research/v030/reference/check.py"
SPEC = importlib.util.spec_from_file_location("reader_reference", REFERENCE)
REF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REF)


def scalar_certificate():
    term = partial = F(1)
    for k in range(1, 181):
        term *= F(72, k)
        partial += term
    # Mills, pi>25/8, and a positive Taylor lower bound for exp(72).
    mills_upper = 1 / (30 * partial)
    q_cap = F(9, 5 * 10**33)
    assert mills_upper < q_cap
    pi_cap = F(22, 7)
    b2_cap = F(7, 4) * 25 + 20 * pi_cap + 6 * pi_cap**2
    assert b2_cap < 166
    duration = F(27, 500000000)
    strength = pi_cap * 10**8
    sqrt_q = F(43, 10**18)
    tail = F(12, 10**17)
    assert sqrt_q**2 > q_cap and tail**2 >= 8 * q_cap
    drift = 4 * strength * duration**2 / 2
    curvature = duration * 166 / 2
    holding = strength * sqrt_q
    error = drift + curvature + tail + holding
    assert error < F(633, 10**8) < F(7, 10**6)
    interaction = strength * (sqrt_q + error)**2
    energy_radius = F(1671, 100) * error + interaction
    kinetic_center = -F(184, 75)
    kinetic_lower, kinetic_upper = kinetic_center - energy_radius, kinetic_center + energy_radius
    assert kinetic_upper < 0
    return {
        "method": "Exact rational inequalities; displayed decimals are not the certificate.",
        "assumptions": "Analytic operator, channel and conservation bounds in README.md; fixed resource point only.",
        "point": {"mass": 1, "profile_width": 1, "gap": 1, "reader_gap": 1,
                  "velocity": 10**8, "position_sd": "1/10", "tail_sigmas": 12, "hold": 1},
        "write_and_read_end_exact": str(duration),
        "kinetic_derivative_upper_display": float(b2_cap),
        "error_terms_display": {"drift": float(drift), "curvature": float(curvature),
                                "tails": float(tail), "holding": float(holding)},
        "total_error_upper_exact": str(error),
        "total_error_upper_display": float(error),
        "below_6_33_per_million": error < F(633, 10**8),
        "zero_ideal_event_probability_upper_exact": str(error**2),
        "zero_ideal_event_probability_upper_display": float(error**2),
        "interaction_energy_upper_exact": str(interaction),
        "interaction_energy_upper_display": float(interaction),
        "probe_reader_energy_interval_display": [float(F(5, 2) - 4 * error), float(F(5, 2) + 4 * error)],
        "probe_carrier_energy_change_interval_exact": [str(kinetic_lower), str(kinetic_upper)],
        "probe_carrier_energy_change_interval_display": [float(kinetic_lower), float(kinetic_upper)],
        "initial_kinetic_mean_exact": str(F(10**16 + 25, 2)),
        "initial_reader_energy": 0,
        "resource_scope": "No preparation, reset, support mechanics or terminal amplification cost is derived.",
    }


def sector_model(indices, charge, kraus):
    nd = len(indices)
    ns = 3 * nd
    e = np.eye(5)
    projected = [k[np.ix_(indices, indices)] for k in kraus]
    write = sum(np.kron(np.kron(np.eye(3), k), np.outer(e[j + 1], e[0]))
                for j, k in enumerate(projected))
    generator = np.kron(write + write.conj().T, e)
    reader_ml = sum(np.kron(np.outer(e[j], e[j]),
                            np.outer(e[j], e[0]) + np.outer(e[0], e[j]))
                    for j in range(1, 5))
    reader = np.kron(np.eye(ns), reader_ml)
    zl = np.kron(REF.Z, np.eye(len(charge) // 2))[np.ix_(indices, indices)]
    # The integer charge uses |D=0><D=0|; subtract 1/2 to match Omega*Z/2.
    bare = REF.OMEGA * (charge[np.ix_(indices, indices)] - np.eye(nd) / 2)
    internal = np.kron(REF.HF, np.eye(nd)) + np.kron(np.eye(3), bare)
    internal += REF.G * np.kron(REF.Q, zl)
    h0 = np.kron(internal, np.eye(25))
    hl = np.kron(np.eye(ns * 5), np.diag(np.arange(5)))
    injection = np.kron(np.eye(ns), np.kron(e[0], e[0])[:, None])
    target = -sum(np.kron(np.kron(np.eye(3), k), np.kron(e[j + 1], e[j + 1])[:, None])
                  for j, k in enumerate(projected))
    return generator, reader, h0, hl, injection, target


def cubic_gate(generator, angle=np.pi / 2):
    return np.eye(len(generator)) + (np.cos(angle) - 1) * (generator @ generator) - 1j * np.sin(angle) * generator


def matrix_checks():
    chi, charge, kraus = REF.ladder(8)
    nr = len(chi)
    sectors = [(q - 1, nr + q) for q in range(1, nr)] + [(nr,), (nr - 1,)]
    residuals = {key: 0.0 for key in ("writer_cubic", "reader_cubic", "composite_unitarity",
                 "labelled_isometry", "reader_preserves_source_labels", "reader_commutes_H0",
                 "writer_commutes_HL", "writer_commutator_norm_agrees", "reader_commutator_norm_agrees",
                 "terminal_pinching_fixes_H0_HL_G", "terminal_pinching_kills_J",
                 "signed_terminal_energy_jump")}
    wrong_order_min = float("inf")
    noncommuting_min = float("inf")
    reader_bare_energy_nonconservation_min = float("inf")
    for indices in sectors:
        g, j, h0, hl, injection, target = sector_model(indices, charge, kraus)
        uw, ur = cubic_gate(g), cubic_gate(j)
        gate = ur @ uw
        source_label = np.kron(np.eye(3 * len(indices)), np.kron(np.diag(np.arange(5)), np.eye(5)))
        writer_commutator = float(np.linalg.norm(h0 @ g - g @ h0, 2))
        reader_commutator = float(np.linalg.norm(hl @ j - j @ hl, 2))
        labels = np.arange(len(j)) % 5
        pinching_mask = labels[:, None] == labels[None, :]
        pinching_fixed_error = max(np.linalg.norm(pinching_mask * matrix - matrix) for matrix in (h0, hl, g))
        pinching_j_error = np.linalg.norm(pinching_mask * j)
        # At reader coefficient one, coherent L=(|0> +/- |1>)/sqrt(2)
        # gives signed mean-energy jumps -/+1 under terminal pinching.
        terminal_jump_error = 0.0
        for sign in (1, -1):
            e = np.eye(5)
            state = np.kron(np.eye(3 * len(indices))[0], np.kron(e[1], (e[0] + sign * e[1]) / np.sqrt(2)))
            total_internal = h0 + hl + j
            jump = float(np.vdot(state, (pinching_mask * total_internal - total_internal) @ state).real)
            terminal_jump_error = max(terminal_jump_error, abs(jump + sign))
        values = {
            "writer_cubic": np.linalg.norm(g @ g @ g - g),
            "reader_cubic": np.linalg.norm(j @ j @ j - j),
            "composite_unitarity": np.linalg.norm(gate.conj().T @ gate - np.eye(len(gate))),
            "labelled_isometry": np.linalg.norm(gate @ injection - target),
            "reader_preserves_source_labels": np.linalg.norm(source_label @ j - j @ source_label),
            "reader_commutes_H0": np.linalg.norm(h0 @ j - j @ h0),
            "writer_commutes_HL": np.linalg.norm(hl @ g - g @ hl),
            "writer_commutator_norm_agrees": abs(writer_commutator - (0.3346700646044018 if len(indices) == 2 else 0)),
            "reader_commutator_norm_agrees": abs(reader_commutator - 4),
            "terminal_pinching_fixes_H0_HL_G": pinching_fixed_error,
            "terminal_pinching_kills_J": pinching_j_error,
            "signed_terminal_energy_jump": terminal_jump_error,
        }
        for key, value in values.items():
            residuals[key] = max(residuals[key], float(value))
        assert writer_commutator < 0.91
        wrong_order_min = min(wrong_order_min, float(np.linalg.norm((uw @ ur) @ injection - target, 2)))
        noncommuting_min = min(noncommuting_min, float(np.linalg.norm(g @ j - j @ g, 2)))
        reader_bare_energy_nonconservation_min = min(reader_bare_energy_nonconservation_min,
                                                     float(np.linalg.norm(hl @ ur - ur @ hl, 2)))
    assert max(residuals.values()) < 1e-11
    assert wrong_order_min > 1 and noncommuting_min > 0.9
    assert reader_bare_energy_nonconservation_min > 3.9
    return {
        "interior_sectors": nr - 1, "edge_sectors": 2,
        "largest_block": 150, "full_internal_dimension_decomposed": 3 * 2 * nr * 25,
        "residuals": residuals,
        "negative_controls": {
            "wrong_spatial_order_isometry_error_min": wrong_order_min,
            "writer_reader_noncommutation_norm_min": noncommuting_min,
            "instant_reader_not_bare_energy_conserving_norm_min": reader_bare_energy_nonconservation_min,
        },
    }


def energy_probe():
    chi, charge, kraus = REF.ladder(8)
    nr = len(chi)
    ns = 3 * 2 * nr
    psi = np.kron(np.array([1, 0, 0]), np.kron(np.array([1, 0]), chi))
    h0 = (np.kron(REF.HF, np.eye(2 * nr)) + np.kron(np.eye(3), REF.OMEGA * (charge - np.eye(2 * nr) / 2))
          + REF.G * np.kron(REF.Q, np.kron(REF.Z, np.eye(nr))))
    output = np.zeros((ns, 5, 5), complex)
    for index, k in enumerate(kraus, start=1):
        output[:, index, index] = -np.kron(np.eye(3), k) @ psi
    norm = float(np.vdot(output, output).real)
    label_p = np.sum(abs(output)**2, axis=(0, 1))
    expected_p = np.r_[0, (1 + REF.released.VECTORS[:, 2]) / 4]
    initial_h0 = float(np.vdot(psi, h0 @ psi).real)
    final_h0 = float(np.vdot(output, np.einsum("ab,bjk->ajk", h0, output)).real)
    final_hl = float(label_p @ np.arange(5))
    delta_h0 = final_h0 - initial_h0
    assert abs(norm - 1) < 1e-13
    assert np.max(abs(label_p - expected_p)) < 1e-13
    assert abs(delta_h0 + 7 / 150) < 1e-13
    assert abs(final_hl - 2.5) < 1e-13
    assert abs(delta_h0 + final_hl - 184 / 75) < 1e-13
    return {
        "preparation": "Additional F=0,D=0,chi_8,blank M,L probe; not released witness.",
        "ideal_label_probabilities": label_p.tolist(),
        "ideal_internal_H0_change": delta_h0,
        "ideal_reader_energy_gain": final_hl,
        "ideal_total_internal_energy_gain": delta_h0 + final_hl,
        "scope": "Target gate check, not subtraction of physical propagated kinetic means.",
    }


def spatial_order_check():
    _, charge, kraus = REF.ladder(8)
    g, j, _, _, _, _ = sector_model((0, 13), charge, kraus)
    # Set v=1, lambda=pi for the same dimensionless spatial propagator.
    def primitive(x):
        z = np.clip(x, 0, 1)
        return np.pi * z / 2 - np.sin(2 * np.pi * z) / 4

    def potential(x, derivative=False):
        value = np.zeros_like(g)
        for left, generator in ((0, g), (2, j)):
            z = x - left
            if 0 < z < 1:
                profile = np.pi**2 * np.sin(2 * np.pi * z) if derivative else np.pi * np.sin(np.pi * z)**2
                value += profile * generator
        return value

    def spatial(x, distance):
        y = x - distance
        return cubic_gate(j, primitive(x - 2) - primitive(y - 2)) @ cubic_gate(g, primitive(x) - primitive(y))

    checks = []
    step = 1e-4
    for x, distance in ((-0.2, 0.2), (0.5, 0.8), (2.37, 2.0), (3.4, 4.0)):
        y = x - distance
        s = spatial(x, distance)
        vx, vy = potential(x), potential(y)
        first = -1j * vx @ s + 1j * s @ vy
        second = (-1j * potential(x, True) @ s + 1j * s @ potential(y, True)
                  - vx @ vx @ s + 2 * vx @ s @ vy - s @ vy @ vy)
        left, right = spatial(x - step, distance), spatial(x + step, distance)
        first_residual = float(np.linalg.norm((right - left) / (2 * step) - first, 2))
        second_residual = float(np.linalg.norm((right - 2 * s + left) / step**2 - second, 2))
        assert first_residual < 1e-5 and second_residual < 1e-4
        assert np.linalg.norm(first, 2) <= 2 * np.pi + 1e-12
        assert np.linalg.norm(second, 2) <= 6 * np.pi**2 + 1e-12
        checks.append({"x": x, "distance": distance, "first_derivative_residual": first_residual,
                       "second_derivative_residual": second_residual})
    return {"scope": "Four spatial characteristic checks, not physical quadratic propagation.", "checks": checks}


def run():
    return {
        "scope": "Single carrier, one write, finite energy-bearing reader; unreleased research.",
        "hashes": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in (REFERENCE, Path(REF.released.__file__), HERE / "README.md", Path(__file__))},
        "scalar_certificate": scalar_certificate(),
        "matrix_checks": matrix_checks(),
        "energy_probe": energy_probe(),
        "spatial_order_check": spatial_order_check(),
        "not_established": ["Continuum operator proof by code", "Material coupling or support mechanics",
                            "Preparation and reset costs", "Irreversible final amplification", "Two-write archive",
                            "ICC selector", "Lean proof"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="ascii")
    print(output, end="")

"""Independent scalar and full-sector audit of the carrier certificate.

Exact Fraction arithmetic verifies conservative scalar inequalities, assuming
the analytic estimates in report.md. Finite matrix checks use floating point.
This does not formalize the infinite-dimensional operator proof or simulate
a physical reader. It does not write files unless --output is specified.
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
SPEC = importlib.util.spec_from_file_location("audit_reference", REFERENCE)
REF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REF)


def exact_scalar_audit():
    # pi > 25/8 implies sqrt(2*pi) > 5/2. A positive Taylor
    # partial sum is strictly below exp(72), so Mills' bound is rationally bounded.
    term = partial = F(1)
    for k in range(1, 181):
        term *= F(72, k)
        partial += term
    mills_upper = 1 / (30 * partial)
    q_cap = F(9, 5 * 10**33)
    assert mills_upper < q_cap

    pi_upper = F(22, 7)
    curvature_upper = F(7, 4) * 25 + 10 * pi_upper + 3 * pi_upper**2
    assert curvature_upper < 105  # sqrt(3) < 7/4
    duration = F(17, 500000000)
    strength_upper = pi_upper * 10**8
    sqrt_q_cap = F(43, 10**18)
    tail_cap = F(12, 10**17)
    assert sqrt_q_cap**2 > q_cap
    assert tail_cap**2 >= 8 * q_cap
    drift = F(91, 100) * strength_upper * duration**2 / 2
    curvature = duration * 105 / 2
    hold = strength_upper * sqrt_q_cap
    total = drift + curvature + tail_cap + hold
    assert total < F(2, 10**6)
    endpoint_energy = strength_upper * (sqrt_q_cap + total)**2
    assert endpoint_energy < F(126, 10**5)
    # On the additional |F=0,D=0,chi_8,blank> probe, the target
    # internal energy change is -2*g*Q00/3 = -7/150 exactly.
    # Total conservation and bounded H0,V, not trace closeness to unbounded K,
    # then bound actual carrier energy uptake during uninterrupted evolution.
    transfer_center = F(7, 150)
    transfer_radius = F(1271, 100) * total + endpoint_energy
    transfer_lower, transfer_upper = transfer_center - transfer_radius, transfer_center + transfer_radius
    assert transfer_lower > 0
    return {
        "method": "Exact rational inequalities using pi < 22/7, pi > 25/8, sqrt(3) < 7/4 and Mills' inequality.",
        "positive_exp72_taylor_terms": 181,
        "mills_upper_float_display_only": float(mills_upper),
        "curvature_upper_float_display_only": float(curvature_upper),
        "total_upper_exact_fraction": str(total),
        "total_upper_float_display_only": float(total),
        "below_two_per_million_exact": total < F(2, 10**6),
        "endpoint_interaction_energy_upper_float_display_only": float(endpoint_energy),
        "carrier_mean_kinetic_energy_exact": str(F(10**16 + 25, 2)),
        "conditional_energy_transfer_probe": {
            "preparation": "Field basis zero, detector zero, chi_8, blank memory; not a released witness preparation.",
            "target_internal_energy_change_exact": str(-transfer_center),
            "carrier_energy_gain_lower_exact": str(transfer_lower),
            "carrier_energy_gain_upper_exact": str(transfer_upper),
            "carrier_energy_gain_lower_float_display_only": float(transfer_lower),
            "carrier_energy_gain_upper_float_display_only": float(transfer_upper),
            "assumptions": "Uninterrupted autonomous H evolution, the analytic channel estimate and bounded interaction energy; no inserted physical reader.",
        },
        "scope": "Scalar certificate only; the analytic operator inequalities remain separately audited assumptions.",
    }


def matrix_and_scope_audit():
    chi, charge, kraus = REF.ladder(8)
    nr, nm = len(chi), 5
    memory = np.eye(nm)
    injection = np.kron(np.eye(2 * nr), memory[0, :, None])
    write = sum(np.kron(k, np.outer(memory[j + 1], memory[0]))
                for j, k in enumerate(kraus))
    generator = write + write.conj().T
    gate = np.eye(len(generator)) - generator @ generator - 1j * generator
    residuals = {
        "gate_unitarity": float(np.linalg.norm(gate.conj().T @ gate - np.eye(len(gate)))),
        "gate_equals_labelled_isometry_on_blank": float(np.linalg.norm((gate + 1j * write) @ injection)),
    }
    z = np.kron(REF.Z, np.eye(nr))
    h0 = np.kron(np.kron(REF.HF, np.eye(2 * nr))
                 + np.kron(np.eye(3), REF.OMEGA * charge)
                 + REF.G * np.kron(REF.Q, z), memory)
    full_g = np.kron(np.eye(3), generator)
    commutator = h0 @ full_g - full_g @ h0
    full_norm = float(np.linalg.norm(commutator, 2))
    block_norms = []
    for q in range(1, nr):
        dr = (q - 1, nr + q)
        indices = [((f * 2 * nr + d) * nm + label)
                   for f in range(3) for d in dr for label in range(nm)]
        block_norms.append(float(np.linalg.norm(commutator[np.ix_(indices, indices)], 2)))
    edge_norms = []
    for d in (nr, nr - 1):
        indices = [((f * 2 * nr + d) * nm + label)
                   for f in range(3) for label in range(nm)]
        edge_norms.append(float(np.linalg.norm(commutator[np.ix_(indices, indices)], 2)))
    residuals["all_interior_norms_equal_full_norm"] = max(abs(x - full_norm) for x in block_norms)
    residuals["edge_commutators_zero"] = max(edge_norms)
    assert max(residuals.values()) < 1e-12
    assert full_norm < 0.91

    # A nonzero-probability label changes to first order, not squared norm order.
    theta = 0.001
    state = np.ones(2) / np.sqrt(2)
    changed = np.cos(theta) * state + np.sin(theta) * np.array([1, -1]) / np.sqrt(2)
    distance = float(np.linalg.norm(changed - state))
    tv = float(np.sum(np.abs(changed**2 - state**2)) / 2)
    assert tv <= distance and tv > 100 * distance**2
    zero_event_probability = float(np.sin(theta)**2)
    zero_event_distance = float(2 * np.sin(theta / 2))
    assert zero_event_probability <= zero_event_distance**2

    # The far-field Gaussian tail estimate really needs p0/sigma_p >= r.
    valid_ratio = (1.2 + 1e8) / np.sqrt(0.1**2 + 5**2)
    invalid_ratio = (1.2 + 1) / np.sqrt(0.1**2 + 5**2)
    assert valid_ratio >= 12 and invalid_ratio < 12
    return {
        "largest_matrix_dimension": len(h0),
        "interior_sectors_checked": len(block_norms),
        "edge_sectors_checked": len(edge_norms),
        "residuals": residuals,
        "full_commutator_norm": full_norm,
        "general_label_TV_counterexample": {"isometry_distance": distance, "label_TV": tv, "squared_distance": distance**2},
        "zero_ideal_probability_control": {"event_probability": zero_event_probability, "distance_squared": zero_event_distance**2},
        "holding_tail_condition_control": {"valid_example_ratio_at_one": float(valid_ratio), "invalid_velocity_ratio_at_one": float(invalid_ratio)},
        "scope": "Floating-point matrix and counterexample diagnostics, not a propagation or interval calculation.",
    }


def run():
    return {
        "scope": "Dedicated carrier audit; no extension of the mechanism or release.",
        "hashes": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in (REFERENCE, Path(REF.released.__file__), HERE / "report.md", HERE / "check.py", Path(__file__))},
        "exact_scalar_audit": exact_scalar_audit(),
        "matrix_and_scope_audit": matrix_and_scope_audit(),
        "not_checked_by_this_program": ["Infinite-dimensional operator theorem", "Physical coupling/reader", "Full two-write archive", "Lean proof"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="ascii")
    print(output, end="")

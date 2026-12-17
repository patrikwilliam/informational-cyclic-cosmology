"""One fixed finite-window bound; no propagation, sweep, or file writes.

Largest matrix is 120 x 120. The channel certificate uses analytic C <= 0.91,
not the floating-point commutator norm. See report.md for the proof.
"""

import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[3]
REFERENCE = ROOT / "research/v030/reference/check.py"
SPEC = importlib.util.spec_from_file_location("carrier_reference", REFERENCE)
REF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REF)


def run():
    chi, charge, kraus = REF.ladder(8)
    memory = np.eye(5)
    write = sum(np.kron(k, np.outer(memory[j + 1], memory[0]))
                for j, k in enumerate(kraus))
    generator = write + write.conj().T
    bare = np.kron(REF.OMEGA * charge, memory)
    identities = {
        "kraus_completeness": float(np.linalg.norm(
            sum(k.conj().T @ k for k in kraus) - np.eye(24))),
        "generator_cubic": float(np.linalg.norm(
            generator @ generator @ generator - generator)),
        "bare_commutation": float(np.linalg.norm(
            bare @ generator - generator @ bare)),
    }
    assert max(identities.values()) < 1e-12

    # All eleven interior charge sectors share this 30-dimensional block.
    # The two edge sectors have detector-diagonal K1 = I, hence zero commutator.
    inside = np.concatenate([np.arange(5 * i, 5 * i + 5) for i in (0, 13)])
    gblock = np.kron(np.eye(3), generator[np.ix_(inside, inside)])
    hblock = np.kron(np.kron(REF.HF, np.eye(2))
                     + REF.G * np.kron(REF.Q, REF.Z), memory)
    commutator = float(np.linalg.norm(hblock @ gblock - gblock @ hblock, 2))
    c_upper, delta_upper = 0.91, 12.71
    assert commutator < c_upper

    m, a, v, sx, r, hold = 1.0, 1.0, 1e8, 0.1, 12.0, 1.0
    sp, p0 = 1 / (2 * sx), m * v
    area = math.pi / 2
    strength = math.pi * v / a
    duration = (a + 2 * r * sx) / v
    q = math.erfc(r / math.sqrt(2)) / 2
    mills = math.exp(-r * r / 2) / (r * math.sqrt(2 * math.pi))
    b1 = strength / v
    b2 = 2 * strength * math.pi / (a * v)
    curvature_constant = math.sqrt(3) * sp**2 + 2 * b1 * sp + b1**2 + b2
    drift_error = c_upper * strength * duration**2 / 2
    curvature_error = duration * curvature_constant / (2 * m)
    tail_error = 2 * math.sqrt(2 * q)
    write_error = drift_error + curvature_error + tail_error
    retention_error = strength * hold * math.sqrt(q)
    error = write_error + retention_error
    kinetic_mean = (p0**2 + sp**2) / (2 * m)
    kinetic_sd = math.sqrt(p0**2 * sp**2 + sp**4 / 2) / m
    assert p0 / sp >= r
    assert q < mills < 1.8e-33
    assert curvature_constant < 105
    assert error < 2e-6

    return {
        "scope": "One analytic finite-window norm bound; not a scattering simulation or two-write/archive result.",
        "reference_sha256": hashlib.sha256(REFERENCE.read_bytes()).hexdigest(),
        "check_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "largest_matrix_dimension": len(generator),
        "identity_residuals": identities,
        "commutator_diagnostic": commutator,
        "analytic_commutator_upper_bound": c_upper,
        "analytic_internal_bandwidth_upper_bound": delta_upper,
        "parameters": {"mass": m, "support_length": a, "velocity": v,
                       "position_sd": sx, "momentum_sd": sp, "mean_momentum": p0,
                       "tail_sigmas": r, "initial_mean_position": -r * sx,
                       "coupling_peak": strength, "pulse_area": strength * a / (2 * v),
                       "write_end": duration, "read_hold_duration": hold},
        "resources": {"kinetic_mean": kinetic_mean, "kinetic_sd": kinetic_sd,
                      "reference_mean_energy": float(REF.OMEGA * np.dot(chi**2, np.arange(12))),
                      "relative_momentum_sd": sp / p0,
                      "fast_drift_ratio": delta_upper * a / v,
                      "potential_to_central_kinetic_ratio": strength / (p0**2 / (2 * m)),
                      "semiclassical_momentum_length": p0 * a / math.pi,
                      "pair_recoil_to_momentum_sd": 2 * delta_upper / (v * sp),
                      "pulse_area_deviation_on_12sigma_momentum_band": area * r * sp / (p0 - r * sp)},
        "bounds": {"gaussian_one_sided_tail": q, "mills_upper_bound": mills,
                   "curvature_constant": curvature_constant, "drift": drift_error,
                   "quadratic_kinetic_correction": curvature_error,
                   "incomplete_transport_tail": tail_error,
                   "write_isometry_error": write_error,
                   "additional_retention_isometry_error": retention_error,
                   "uniform_half_diamond_error": error,
                   "rounded_analytic_certificate": 2e-6,
                   "blank_probability_upper_bound": error**2,
                   "assumed_copy_reader_record_change_joint_probability": error**2,
                   "writer_interaction_abs_energy_during_read_window": strength * (math.sqrt(q) + error)**2,
                   "initial_interaction_mean_energy": 0.0,
                   "initial_interaction_state_norm_upper_bound": strength * math.sqrt(q)},
        "probability_scope": "General label TV error is <= isometry error, not its square. The squared change bound assumes the explicit M-to-L copy channel in report.md and concerns the zero-ideal-probability mismatch projector; conditional bound divides by actual first-label probability. Reader device and its energy are not supplied.",
        "validation": "Floating-point evaluation only; report supplies a looser analytic inequality independent of matrix roundoff. No SciPy or time-grid solver used.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

"""Finite generated-algebra diagnostic; not a continuum or interval proof."""

import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reference/check.py"
SPEC = importlib.util.spec_from_file_location("reference_instrument", SOURCE)
MODEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODEL)


def commutant(povm):
    dimension = povm.shape[-1]
    eye = np.eye(dimension)
    equations = np.concatenate([
        np.kron(eye, effect) - np.kron(effect.T, eye) for effect in povm
    ])
    singular = np.linalg.svd(equations, compute_uv=False)
    tolerance = 1e-10 * max(1.0, singular[0])
    return {
        "singular_values": singular.tolist(),
        "numerical_nullity": int(np.sum(singular <= tolerance)),
        "rank_threshold": tolerance,
        "identity_residual": float(np.linalg.norm(equations @ eye.ravel(order="F"))),
    }


def run():
    cases = {}
    for name, omega, coherence in (
        ("original_fixed_phase", MODEL.OMEGA, 1.0),
        ("shared_reference_L8", 0.0, float(np.cos(np.pi / 9))),
        ("dephased_reference_control", 0.0, 0.0),
    ):
        records = MODEL.benchmark(order=16, omega=omega, coherence=coherence)
        coarse = MODEL.benchmark(order=12, omega=omega, coherence=coherence)
        first, second = MODEL.marginals(records)
        result = {
            "omega_effective": omega,
            "coherence": coherence,
            "quadrature_difference": float(np.linalg.norm(records - coarse)),
            "normalization_error": float(np.linalg.norm(records.sum(axis=0) - np.eye(3))),
            "first_commutant": commutant(first),
            "second_commutant": commutant(second),
        }
        expected = 9 if coherence == 0 else 1
        assert result["quadrature_difference"] < 1e-12
        assert result["normalization_error"] < 1e-12
        for label in ("first_commutant", "second_commutant"):
            assert result[label]["numerical_nullity"] == expected
            assert result[label]["identity_residual"] < 1e-12
        cases[name] = result
    return {
        "status": "passed",
        "cases": cases,
        "interpretation": "Scalar commutant implies generated algebra M3 in exact finite algebra; ranks here are numerical diagnostics only.",
        "limits": "No interval-certified rank, continuum closure, physical ability to measure products, or gravitational entropy result.",
    }


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so diagnostic assertions remain enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered)

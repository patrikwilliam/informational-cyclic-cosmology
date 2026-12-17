"""Exact scalar bounds and a tail counterexample, not a QFT simulation."""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")

    r, jitter, distance = Q(1, 100), Q(1, 100), Q(1)
    early, late, coupling = Q(1, 2), Q(2), Q(1, 2)
    dx_min, dx_max = distance - 2 * r, distance + 2 * r
    early_dt_max = early + jitter + 2 * r
    late_dt_min, late_dt_max = late - jitter - 2 * r, late + jitter + 2 * r
    assert early_dt_max < dx_min
    assert late_dt_min > dx_max
    proper_sq_min = late_dt_min**2 - dx_max**2
    proper_sq_max = late_dt_max**2 - dx_min**2
    assert 0 < proper_sq_min <= proper_sq_max < 4

    # Alternating Bessel series: J0(sqrt(z)) >= 1-z/4 for 0 <= z < 4.
    green_lower = (1 - proper_sq_max / 4) / 2
    area = 4 * r**2
    operator_bound = area / 2
    epsilon = coupling**2 * operator_bound**2
    correction = epsilon / (2 * (1 - epsilon))
    response_lower_per_integral = green_lower - correction
    assert epsilon == Q(1, 10**8)
    assert response_lower_per_integral > 0
    cosine_lower = 1 - r**2 / 2
    pairing_lower_per_integrals = coupling * cosine_lower * response_lower_per_integral
    pairing_upper = coupling * area**2 / (2 * (1 - epsilon))
    assert pairing_lower_per_integrals > 0
    assert 0 < pairing_upper < Q(1, 10**6) < 1

    # Diagonal two-state effects: arbitrarily rare leakage gives the same algebra.
    contrast = Q(1, 2)
    late_effect = [(1 + contrast) / 2, (1 - contrast) / 2]
    early_effect = [Q(1, 2), Q(1, 2)]
    tail_checks = []
    for p in (Q(1, 10), Q(1, 1000), Q(1, 10**9)):
        mixed = [(1 - p) * a + p * b for a, b in zip(early_effect, late_effect)]
        recovered_z = [(2 * x - 1) / (p * contrast) for x in mixed]
        assert recovered_z == [1, -1]
        assert all(0 <= x <= 1 for x in mixed)
        assert abs(mixed[0] - mixed[1]) == p * contrast
        tail_checks.append({"p": str(p), "same_nonscalar_algebra": True,
                            "paired_input_TV": str(p * contrast)})

    here = Path(__file__).resolve().parent
    report = {
        "status": "passed",
        "arithmetic": "exact rational scalar inequalities",
        "early_spacelike_gap": str(dx_min - early_dt_max),
        "late_timelike_gap": str(late_dt_min - dx_max),
        "proper_time_squared_interval": [str(proper_sq_min), str(proper_sq_max)],
        "advanced_kernel_lower_bound": str(green_lower),
        "neumann_ratio": str(epsilon),
        "response_lower_per_probe_integral": str(response_lower_per_integral),
        "pairing_lower_per_smearing_integrals": str(pairing_lower_per_integrals),
        "pairing_upper_bound": str(pairing_upper),
        "tail_checks": tail_checks,
        "source_sha256": {name: hashlib.sha256((here / name).read_bytes()).hexdigest()
                          for name in ("README.md", "check.py")},
        "scope": "Checks scalar bounds and a matrix counterexample only; not a machine proof of QFT, Green kernels, Weyl operators, clock support or implementation.",
    }
    serialized = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()

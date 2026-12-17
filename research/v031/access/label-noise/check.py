"""Exact finite checks for the conditional clock-label mixing obstruction.

Uses rational realifications of complex matrices, not a discretization of QFT.
The continuum statement and operational interpretation need analytic arguments.
"""

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time


def identity(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x + y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scale(c, a):
    return [[Q(c) * x for x in row] for row in a]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in a]


def adjoint(a):
    return [list(col) for col in zip(*a)]


def power(a, n):
    result = identity(len(a))
    for _ in range(n):
        result = mul(result, a)
    return result


def unit(a, b, d):
    result = [[Q(0) for _ in range(2 * d)] for _ in range(2 * d)]
    result[2 * a][2 * b] = result[2 * a + 1][2 * b + 1] = Q(1)
    return result


def complex_structure(d):
    result = [[Q(0) for _ in range(2 * d)] for _ in range(2 * d)]
    for j in range(d):
        result[2 * j][2 * j + 1] = Q(-1)
        result[2 * j + 1][2 * j] = Q(1)
    return result


def clock_shift():
    eye, imaginary = identity(8), complex_structure(4)
    zero = scale(0, eye)
    u, v = zero, zero
    for j in range(4):
        u = add(u, mul(power(imaginary, j), unit(j, j, 4)))
        v = add(v, unit((j + 1) % 4, j, 4))
    return eye, imaginary, u, v


def recover(t, a, b, eye, imaginary):
    if not a or not b:
        raise ValueError("Recovery divides by both nonzero mixture weights")
    scalar = scale(a * a + b * b, eye)
    x = scale(1 / (a * b), sub(mul(adjoint(t), t), scalar))
    y = scale(1 / (a * b), sub(mul(t, adjoint(t)), scalar))
    r = scale(Q(1, 2), sub(x, mul(imaginary, y)))
    # Here q=i and R^4=-I, giving an exact polynomial inverse.
    assert power(r, 4) == scale(-1, eye)
    numerator = sub(add(scale(a**3, eye), scale(a * b**2, power(r, 2))),
                    add(scale(a * a * b, r), scale(b**3, power(r, 3))))
    inverse = scale(1 / (a**4 + b**4), numerator)
    assert mul(add(scale(a, eye), scale(b, r)), inverse) == eye
    u = mul(t, inverse)
    return u, mul(u, r), r


def tv(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


def mix(p, x, y):
    return [(1 - p) * a + p * b for a, b in zip(x, y)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    start = time.monotonic()
    eye, imaginary, u, v = clock_shift()
    zero = scale(0, eye)
    assert mul(adjoint(u), u) == mul(adjoint(v), v) == eye
    assert mul(u, v) == mul(imaginary, mul(v, u))
    assert mul(u, v) != mul(v, u)
    r = mul(adjoint(u), v)
    assert mul(mul(u, r), adjoint(u)) == mul(imaginary, r)

    # Distinct diagonal eigenvalues of U give P0; V then gives every matrix unit.
    p0 = scale(Q(1, 4), add(add(eye, u), add(power(u, 2), power(u, 3))))
    assert p0 == unit(0, 0, 4)
    for a in range(4):
        for b in range(4):
            assert mul(mul(power(v, a), p0), power(adjoint(v), b)) == unit(a, b, 4)

    weights = [Q(1, 10), Q(1, 1000), Q(1, 10**9)]
    results = []
    for p in weights:
        for a, b in ((1 - p, p), (p, 1 - p)):
            t = add(scale(a, u), scale(b, v))
            recovered_u, recovered_v, recovered_r = recover(t, a, b, eye, imaginary)
            assert (recovered_u, recovered_v, recovered_r) == (u, v, r)
            assert sub(mul(t, adjoint(t)), mul(adjoint(t), t)) != zero
        results.append({"label_error": str(p), "both_recover_same_U_V": True,
                        "generated_complex_matrix_algebra_dimension": 16})

    try:
        recover(u, Q(1), Q(0), eye, imaginary)
    except ValueError:
        zero_weight_rejected = True
    else:
        raise AssertionError("Zero-weight recovery must be rejected")

    # q=-1 is a real-phase exception: each mixture below is self-adjoint.
    eye2 = identity(4)
    x = add(unit(0, 1, 2), unit(1, 0, 2))
    z = sub(unit(0, 0, 2), unit(1, 1, 2))
    assert mul(x, z) == scale(-1, mul(z, x))
    t = add(scale(Q(9, 10), x), scale(Q(1, 10), z))
    assert t == adjoint(t)
    assert mul(t, t) == scale(Q(82, 100), eye2)
    assert t != scale(t[0][0], eye2)
    assert mul(t, x) != mul(x, t)

    # At p=1/2 the two labelled responses agree; no inverse-weight theorem claimed.
    assert add(scale(Q(1, 2), u), scale(Q(1, 2), v)) == scale(Q(1, 2), add(u, v))

    # Exact probability identities, not a discretized coherent-state calculation.
    a_plus = a_minus = [Q(1, 2), Q(1, 2)]
    b_plus, b_minus = [Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]
    delta = tv(b_plus, b_minus)
    assert delta == Q(1, 2)
    for p in weights:
        old = tv(mix(p, a_plus, b_plus), mix(p, a_minus, b_minus))
        new = tv(mix(p, b_plus, a_plus), mix(p, b_minus, a_minus))
        assert old == p * delta and new == (1 - p) * delta
        assert (new - old) / 2 == (1 - 2 * p) * delta / 2 > 0
        for a, b in ((a_plus, b_plus), (a_minus, b_minus)):
            ideal = [x / 2 for x in a + b]
            noisy = [x / 2 for x in mix(p, a, b) + mix(p, b, a)]
            assert sum(noisy) == sum(ideal) == 1 and min(noisy) >= 0
            assert tv(noisy, ideal) <= p

    here = Path(__file__).resolve().parent
    report = {
        "status": "passed", "arithmetic": "exact Fraction realification of Q(i) matrices",
        "finite_dimension": 4, "weyl_phase": "i", "mixture_checks": results,
        "matrix_units_checked": 16, "zero_weight_rejected": zero_weight_rejected,
        "real_phase_exception_checked": True, "equal_weight_identity_checked": True,
        "statistical_scaling_and_full_record_bound_checked": True,
        "source_sha256": {name: hashlib.sha256((here / name).read_bytes()).hexdigest()
                          for name in ("check.py", "README.md")},
        "elapsed_seconds": round(time.monotonic() - start, 6),
        "scope": "Finite exact diagnostics only; continuum and physical assumptions are not machine-proved.",
    }
    serialized = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()

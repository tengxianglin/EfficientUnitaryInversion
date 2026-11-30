#!/usr/bin/env python3
"""Exact N=4 cycle-family realization over Q(sqrt(2)); no floating point."""
from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, permutations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n4_uniform_cycle_exact_ensemble.json"


@dataclass(frozen=True)
class Qsqrt2:
    """a + b*sqrt(2), with a,b in exact rational arithmetic."""
    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)

    def __add__(self, other):
        other = as_qsqrt2(other)
        return Qsqrt2(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Qsqrt2(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-as_qsqrt2(other))

    def __mul__(self, other):
        other = as_qsqrt2(other)
        return Qsqrt2(
            self.a * other.a + 2 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )

    __rmul__ = __mul__


def as_qsqrt2(value) -> Qsqrt2:
    if isinstance(value, Qsqrt2):
        return value
    if isinstance(value, Fraction):
        return Qsqrt2(value, Fraction(0))
    return Qsqrt2(Fraction(value), Fraction(0))


def matrix_multiply(left, right):
    rows, inner, cols = len(left), len(right), len(right[0])
    return [
        [
            sum(
                (as_qsqrt2(left[i][k]) * as_qsqrt2(right[k][j])
                 for k in range(inner)),
                Qsqrt2(),
            )
            for j in range(cols)
        ]
        for i in range(rows)
    ]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matrix_equal(left, right) -> bool:
    return all(
        as_qsqrt2(left[i][j]) == as_qsqrt2(right[i][j])
        for i in range(len(left))
        for j in range(len(left[0]))
    )


def determinant(matrix) -> Qsqrt2:
    n = len(matrix)
    if n == 0:
        return Qsqrt2(Fraction(1), Fraction(0))
    total = Qsqrt2()
    for permutation in permutations(range(n)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(n)
            for j in range(i + 1, n)
        )
        term = Qsqrt2(Fraction(-1 if inversions % 2 else 1), Fraction(0))
        for row, column in enumerate(permutation):
            term = term * as_qsqrt2(matrix[row][column])
        total = total + term
    return total


def qtext(value: Qsqrt2) -> str:
    if value.b == 0:
        return str(value.a)
    return f"{value.a} + ({value.b})*sqrt(2)"


def main() -> None:
    n = 4
    identity = [
        [Fraction(int(i == j)) for j in range(n)]
        for i in range(n)
    ]
    # K is the oriented nearest-neighbour four-cycle generator without 2t.
    k = [
        [0, 1, 0, -1],
        [-1, 0, 1, 0],
        [0, -1, 0, 1],
        [1, 0, -1, 0],
    ]
    projector = [
        [
            Fraction(1, 2) if (i - j) % 2 == 0 else Fraction(0)
            for j in range(n)
        ]
        for i in range(n)
    ]
    complement = [
        [identity[i][j] - projector[i][j] for j in range(n)]
        for i in range(n)
    ]

    zero = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    if not matrix_equal(matrix_multiply(projector, projector), projector):
        raise AssertionError("F^2 != F")
    if not matrix_equal(matrix_multiply(k, projector), zero):
        raise AssertionError("K F != 0")
    if not matrix_equal(matrix_multiply(projector, k), zero):
        raise AssertionError("F K != 0")
    k_squared = matrix_multiply(k, k)
    expected_k_squared = [
        [-4 * complement[i][j] for j in range(n)]
        for i in range(n)
    ]
    if not matrix_equal(k_squared, expected_k_squared):
        raise AssertionError("K^2 != -4(I-F)")

    # theta=4t=arccos(-1/3), so cos(theta)=-1/3 and
    # sin(theta)/2=sqrt(2)/3. This is e^(2tK) by the proved
    # projector/power-series identity in the theory note.
    rotation = [
        [
            as_qsqrt2(projector[i][j])
            - as_qsqrt2(complement[i][j]) * Fraction(1, 3)
            + Qsqrt2(Fraction(0), Fraction(1, 3)) * as_qsqrt2(k[i][j])
            for j in range(n)
        ]
        for i in range(n)
    ]

    if not matrix_equal(matrix_multiply(transpose(rotation), rotation),
                        [[Fraction(int(i == j)) for j in range(n)]
                         for i in range(n)]):
        raise AssertionError("R^T R != I")
    det_r = determinant(rotation)
    if det_r != Qsqrt2(Fraction(1), Fraction(0)):
        raise AssertionError(f"det(R) != 1: {qtext(det_r)}")

    checks = []
    for order in (0, 2, 4):
        for subset in combinations(range(n), order):
            block = [
                [rotation[i][j] for j in subset]
                for i in subset
            ]
            actual = determinant(block)
            r = order // 2
            target = Fraction(
                (-1) ** (sum(subset) + r) * comb(2, r),
                comb(4, order),
            )
            expected = Qsqrt2(target, Fraction(0))
            if actual != expected:
                raise AssertionError(
                    f"minor mismatch for {subset}: "
                    f"{qtext(actual)} != {target}"
                )
            checks.append({
                "subset": list(subset),
                "order": order,
                "minor_exact": qtext(actual),
                "target_exact": str(target),
                "match": True,
            })

    # Since -1 < -1/3 < 1, arccos(-1/3) lies strictly in (0, pi).
    # Hence t=arccos(-1/3)/4 is strictly positive, exactly as required.
    arccos_argument = Fraction(-1, 3)
    if not (Fraction(-1) < arccos_argument < Fraction(1)):
        raise AssertionError("arccos argument is not in the open unit interval")

    result = {
        "schema": "eui-n4-uniform-cycle-exact-ensemble-v1",
        "site_count": 4,
        "coupling_expression": "c_0=c_1=c_2=c_3=arccos(-1/3)/4",
        "couplings_strictly_positive": True,
        "cos_4t": "-1/3",
        "sin_4t": "2*sqrt(2)/3",
        "rotation_matrix_rows": [
            ["1/3", "sqrt(2)/3", "2/3", "-sqrt(2)/3"],
            ["-sqrt(2)/3", "1/3", "sqrt(2)/3", "2/3"],
            ["2/3", "-sqrt(2)/3", "1/3", "sqrt(2)/3"],
            ["sqrt(2)/3", "2/3", "-sqrt(2)/3", "1/3"],
        ],
        "projector_generator_identities_exact": True,
        "orthogonality_exact": True,
        "determinant_exact": qtext(det_r),
        "even_principal_minor_count": len(checks),
        "all_even_principal_minors_match": True,
        "principal_minor_checks": checks,
        "support_size": 1,
        "arithmetic": "exact Fractions in Q(sqrt(2)); no floating-point operations",
        "scope": "N=4 only; no inference for larger cycles or channel distance",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\\n")
    print(json.dumps({
        "status": "n4_exact_positive_cycle_ensemble_verified",
        "even_principal_minor_count": len(checks),
        "determinant": qtext(det_r),
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()

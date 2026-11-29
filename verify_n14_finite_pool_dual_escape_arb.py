#!/usr/bin/env python3
"""512-bit Arb check that a frozen N14 finite-pool dual has a physical escape.

The finite-pool LP is discovery only.  This verifier certifies only the exact
rational target value and one exact rational physical cycle atom violating the
candidate functional; it does not certify a global separator or hull membership.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n14_finite_pool_dual_escape_input.json"
OUTPUT = ROOT / "evidence/n14_finite_pool_dual_escape_arb.json"
N = 14
QUARTIC_PIVOTS = [0, 1, 2, 3, 4, 5, 7, 8, 9, 13, 14, 15, 22, 23, 25, 34]
SIXTH_PIVOTS = list(range(61)) + [62] + list(range(70, 83)) + [86, 94, 96, 114]


def rational(value: Fraction | int | str) -> arb:
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def mask(items: tuple[int, ...]) -> int:
    return sum(1 << i for i in items)


def items(m: int) -> tuple[int, ...]:
    return tuple(i for i in range(N) if (m >> i) & 1)


def orbit(m: int) -> tuple[int, ...]:
    full = (1 << N) - 1
    out = set()
    for shift in range(N):
        rot = ((m << shift) | (m >> (N - shift))) & full if shift else m
        ref = sum(1 << ((shift - i) % N) for i in range(N) if (m >> i) & 1)
        out.update((rot, ref))
    return tuple(sorted(out))


def layer(k: int):
    groups = {}
    for subset in combinations(range(N), k):
        group = orbit(mask(subset))
        groups.setdefault(group[0], group)
    reps = sorted(groups)
    return reps, [groups[rep] for rep in reps]


def check_zero(value: arb, label: str) -> None:
    if not value.contains(0):
        raise AssertionError(f"{label} interval excludes zero: {value}")


def principal_minor(q: arb_mat, subset: tuple[int, ...]) -> arb:
    return arb_mat([[q[i, j] for j in subset] for i in subset]).det()


def orbit_average(q: arb_mat, group: tuple[int, ...]) -> arb:
    subsets = [items(m) for m in group]
    return sum((principal_minor(q, subset) for subset in subsets), arb(0)) / len(subsets)


def main() -> None:
    ctx.prec = 512
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    if data.get("schema") != "eui-n14-finite-pool-dual-escape-input-v1":
        raise AssertionError("unexpected N14 input schema")
    couplings = tuple(Fraction(x) for x in data["couplings"])
    dual = tuple(Fraction(x) for x in data["dual_coefficients"])
    if len(couplings) != N or len(dual) != 84 or not all(x > 0 for x in couplings):
        raise AssertionError("expected 14 positive rational couplings and 84 dual coefficients")
    if data["coordinate_layout"]["quartic_pivot_columns"] != QUARTIC_PIVOTS:
        raise AssertionError("quartic pivot list mismatch")
    if data["coordinate_layout"]["sixth_pivot_columns"] != SIXTH_PIVOTS:
        raise AssertionError("sixth pivot list mismatch")

    pair_reps, pair_groups = layer(2)
    quartic_reps, quartic_groups = layer(4)
    sixth_reps, sixth_groups = layer(6)
    if (len(pair_reps), len(quartic_reps), len(sixth_reps)) != (7, 47, 126):
        raise AssertionError("unexpected D14 orbit counts")
    selected_groups = (
        pair_groups[:6]
        + [g for i, g in enumerate(quartic_groups) if i not in set(QUARTIC_PIVOTS)]
        + [g for i, g in enumerate(sixth_groups) if i not in set(SIXTH_PIVOTS)]
    )
    if len(selected_groups) != 84:
        raise AssertionError("the selected coordinate list must have 84 entries")

    generator = arb_mat(N, N)
    for j, coupling in enumerate(couplings):
        edge = 2 * rational(coupling)
        generator[j, (j + 1) % N] = edge
        generator[(j + 1) % N, j] = -edge
    rotation = generator.exp()
    q = arb_mat(N, N)
    for i in range(N):
        for j in range(N):
            q[i, j] = rotation[i, j] * ((-1) ** j)

    orthogonality = rotation.transpose() * rotation
    involution = q * q
    for i in range(N):
        for j in range(N):
            check_zero(orthogonality[i, j] - (1 if i == j else 0), f"R^T R-I[{i},{j}]")
            check_zero(q[i, j] - q[j, i], f"Q symmetry[{i},{j}]")
            check_zero(involution[i, j] - (1 if i == j else 0), f"Q^2-I[{i},{j}]")
    det_r = rotation.det()
    if not det_r.contains(1):
        raise AssertionError(f"det(R) does not enclose one: {det_r}")

    features = [orbit_average(q, group) for group in selected_groups]
    target = (
        [Fraction(-1, 13)] * 6
        + [Fraction(3, 143)] * 31
        + [Fraction(-5, 429)] * 47
    )
    dual_arb = [rational(x) for x in dual]
    target_value = sum((dual_arb[i] * rational(target[i]) for i in range(84)), arb(0))
    escape_value = sum((dual_arb[i] * features[i] for i in range(84)), arb(0))
    if not target_value < 0:
        raise AssertionError(f"frozen dual does not separate target from zero: {target_value}")
    if not escape_value < 0:
        raise AssertionError(f"physical atom does not violate candidate inequality: {escape_value}")

    non_monomial_entries = [rotation[0, 0], rotation[0, 1]]
    if any(value.contains(0) for value in non_monomial_entries):
        raise AssertionError("the selected row-0 entries do not certify non-monomiality")

    result = {
        "schema": "eui-n14-finite-pool-dual-escape-arb-v1",
        "status": "arb_certified_physical_escape_from_candidate_dual_n14",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "feature_count": 84,
        "exact_rational_couplings": [str(x) for x in couplings],
        "dual_target_value_interval": str(target_value),
        "physical_escape_value_interval": str(escape_value),
        "det_R_interval": str(det_r),
        "non_monomial_witness": {
            "row": 0,
            "columns": [0, 1],
            "entry_intervals": [str(x) for x in non_monomial_entries]
        },
        "scope": (
            "Certifies that the frozen rational functional is negative on the target "
            "and on one exact rational physical cycle exponential. Therefore it is not "
            "a global physical-family separator. Does not prove N14 convex-hull membership "
            "or non-membership; the finite-pool LP remains discovery only."
        )
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": result["precision_bits"],
        "target_value": result["dual_target_value_interval"],
        "physical_escape_value": result["physical_escape_value_interval"],
        "det_R": result["det_R_interval"],
        "non_monomial_entries": result["non_monomial_witness"]["entry_intervals"]
    }, indent=2))


if __name__ == "__main__":
    main()

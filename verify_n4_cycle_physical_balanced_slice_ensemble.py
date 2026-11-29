#!/usr/bin/env python3
"""Exact N=4 physical cycle-ensemble certificate.

Uses Fraction arithmetic only. The analytic atom is a single-edge rotation
with cos(theta)=-1/3; no floating-point matrix exponential is used.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n4_cycle_physical_balanced_slice_ensemble.json"
N = 4
WEIGHT = Fraction(1, 4)
COS_THETA = Fraction(-1, 3)


def atom_minor(subset: tuple[int, ...], edge: int) -> Fraction:
    """Principal minor for a rotation supported on edge {edge, edge+1}."""
    endpoints = {edge, (edge + 1) % N}
    selected = len(endpoints.intersection(subset))
    return COS_THETA if selected == 1 else Fraction(1, 1)


def target_minor(subset: tuple[int, ...]) -> Fraction:
    m = len(subset)
    if m % 2:
        raise ValueError("the target is defined here only for even subsets")
    r = m // 2
    sign = -1 if (sum(subset) + r) % 2 else 1
    return Fraction(sign * comb(N // 2, r), comb(N, m))


def verify() -> dict:
    rows = []
    checked = 0
    for m in (0, 2, 4):
        for subset in combinations(range(N), m):
            atom_values = [atom_minor(subset, edge) for edge in range(N)]
            average = sum((WEIGHT * value for value in atom_values), Fraction(0))
            target = target_minor(subset)
            crossing_count = sum(
                len({edge, (edge + 1) % N}.intersection(subset)) == 1
                for edge in range(N)
            )
            if average != target:
                raise AssertionError(
                    f"subset={subset}: ensemble={average}, target={target}"
                )
            rows.append({
                "subset": list(subset),
                "size": m,
                "crossing_edge_count": crossing_count,
                "atom_minor_values": [str(value) for value in atom_values],
                "ensemble_average": str(average),
                "target": str(target),
            })
            checked += 1

    if checked != 8:
        raise AssertionError(f"expected 8 even subsets, checked {checked}")
    if WEIGHT <= 0 or N * WEIGHT != 1:
        raise AssertionError("weights are not a strictly positive probability vector")

    result = {
        "schema": "eui_n4_exact_physical_balanced_slice_ensemble_v1",
        "status": "exact_all_even_principal_minor_match",
        "N": N,
        "physical_family": "A(c)[j,j+1]=2*c[j], A(c)[j+1,j]=-2*c[j] (mod 4)",
        "theta": "acos(-1/3)",
        "nonzero_coupling_per_atom": "theta/2",
        "rotation_cos_exact": str(COS_THETA),
        "rotation_sin_exact": "2*sqrt(2)/3",
        "atoms": [
            {
                "edge": edge,
                "weight_exact": str(WEIGHT),
                "couplings": [
                    "acos(-1/3)/2" if k == edge else "0"
                    for k in range(N)
                ],
            }
            for edge in range(N)
        ],
        "weights_strictly_positive": True,
        "weight_sum_exact": "1",
        "even_subsets_checked": checked,
        "matched_orders": [0, 2, 4],
        "subset_checks": rows,
        "proof_rule": (
            "For edge E_j, the principal minor is -1/3 iff the subset "
            "contains exactly one endpoint of E_j, and is 1 otherwise."
        ),
        "scope": (
            "Exact physical convex-hull membership for N=4 only; "
            "no N=42 or Choi/diamond conclusion."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "N": N,
        "even_subsets_checked": checked,
        "matched_orders": result["matched_orders"],
        "weights": [str(WEIGHT)] * N,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)
    return result


if __name__ == "__main__":
    verify()

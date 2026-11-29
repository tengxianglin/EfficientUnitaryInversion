#!/usr/bin/env python3
"""Exact integer checks for positive-cone D_N gauge covariance on even cycles.

No floating-point arithmetic or third-party dependencies are used. The
matrix-exponential step is handled in the accompanying algebraic proof:
conjugation commutes with exp by its power series.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/even_cycle_positive_gauge_symmetrization.json"


def site_permutation(n: int, kind: str, shift: int) -> tuple[int, ...]:
    if kind == "rot":
        return tuple((i + shift) % n for i in range(n))
    return tuple((shift - i) % n for i in range(n))


def edge_permutation(n: int, kind: str, shift: int) -> tuple[int, ...]:
    if kind == "rot":
        return tuple((j + shift) % n for j in range(n))
    return tuple((shift - j - 1) % n for j in range(n))


def edge_basis(n: int, edge: int) -> list[list[int]]:
    matrix = [[0] * n for _ in range(n)]
    matrix[edge][(edge + 1) % n] = 1
    matrix[(edge + 1) % n][edge] = -1
    return matrix


def conjugate_by_permutation(
    matrix: list[list[int]], permutation: tuple[int, ...]
) -> list[list[int]]:
    n = len(matrix)
    result = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            result[permutation[i]][permutation[j]] = matrix[i][j]
    return result


def conjugate_by_bipartition_gauge(
    matrix: list[list[int]], n: int
) -> list[list[int]]:
    signs = [(-1) ** i for i in range(n)]
    return [
        [signs[i] * matrix[i][j] * signs[j] for j in range(n)]
        for i in range(n)
    ]


def equals_signed(
    left: list[list[int]], right: list[list[int]], sign: int
) -> bool:
    return all(
        left[i][j] == sign * right[i][j]
        for i in range(len(left))
        for j in range(len(left))
    )


def verify_size(n: int) -> dict[str, int]:
    if n < 4 or n % 2:
        raise ValueError("N must be an even cycle size >= 4")

    elements = [
        (kind, shift)
        for kind in ("rot", "ref")
        for shift in range(n)
    ]
    by_site_permutation = {
        site_permutation(n, kind, shift): (kind, shift)
        for kind, shift in elements
    }
    if len(by_site_permutation) != 2 * n:
        raise AssertionError(f"D_{n} does not have 2N distinct actions")

    basis_conjugations = 0
    gauge_checks = 0
    edge_maps = {}

    for kind, shift in elements:
        sites = site_permutation(n, kind, shift)
        edges = edge_permutation(n, kind, shift)
        if sorted(edges) != list(range(n)):
            raise AssertionError("gauge-corrected edge action is not a permutation")
        edge_maps[(kind, shift)] = edges
        raw_sign = 1 if kind == "rot" else -1

        for edge in range(n):
            transformed = conjugate_by_permutation(
                edge_basis(n, edge), sites
            )
            expected = edge_basis(n, edges[edge])
            if not equals_signed(transformed, expected, raw_sign):
                raise AssertionError(
                    f"generator covariance failed: N={n}, "
                    f"g={(kind, shift)}, edge={edge}"
                )
            basis_conjugations += 1

            gauged = conjugate_by_bipartition_gauge(
                edge_basis(n, edge), n
            )
            if not equals_signed(gauged, edge_basis(n, edge), -1):
                raise AssertionError(
                    f"bipartite sign gauge failed: N={n}, edge={edge}"
                )
            gauge_checks += 1

    composition_checks = 0
    for g in elements:
        pg = site_permutation(n, *g)
        eg = edge_maps[g]
        for h in elements:
            ph = site_permutation(n, *h)
            eh = edge_maps[h]
            composed_sites = tuple(pg[ph[i]] for i in range(n))
            composed_element = by_site_permutation.get(composed_sites)
            if composed_element is None:
                raise AssertionError("dihedral site permutations are not closed")
            expected_edges = edge_maps[composed_element]
            for edge in range(n):
                if eg[eh[edge]] != expected_edges[edge]:
                    raise AssertionError(
                        f"edge action composition failed: N={n}, g={g}, h={h}"
                    )
                composition_checks += 1

    return {
        "N": n,
        "dihedral_group_order": 2 * n,
        "basis_conjugation_checks": basis_conjugations,
        "bipartite_gauge_checks": gauge_checks,
        "edge_group_composition_checks": composition_checks,
    }


def main() -> None:
    sizes = [verify_size(n) for n in range(4, 44, 2)]
    result = {
        "schema": "eui-even-cycle-positive-gauge-symmetrization-v1",
        "status": "exact_integer_checks_passed",
        "tested_even_cycle_sizes": [item["N"] for item in sizes],
        "per_size": sizes,
        "total_basis_conjugation_checks": sum(
            item["basis_conjugation_checks"] for item in sizes
        ),
        "total_bipartite_gauge_checks": sum(
            item["bipartite_gauge_checks"] for item in sizes
        ),
        "total_edge_group_composition_checks": sum(
            item["edge_group_composition_checks"] for item in sizes
        ),
        "arithmetic": "Python integers only; exact",
        "scope": (
            "Checks generator conjugation signs, D_N A_j D_N = -A_j on "
            "every edge basis, and the positive edge-permutation group law "
            "for all even N=4,...,42. The matrix-exponential and principal-"
            "minor conclusions follow from the exact algebraic proof in "
            "THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

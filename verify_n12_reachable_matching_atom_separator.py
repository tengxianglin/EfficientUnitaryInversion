#!/usr/bin/env python3
"""Exact N=12 separator for structurally reachable perfect-matching atoms."""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n12_reachable_matching_atom_separator.json"
N = 12


def compositions(total: int):
    if total == 0:
        yield ()
        return
    for first in range(1, total + 1):
        for rest in compositions(total - first):
            yield (first,) + rest


def matching_from_composition(parts: tuple[int, ...]) -> dict[int, int]:
    mate: dict[int, int] = {}
    start = 0
    for half_length in parts:
        block_length = 2 * half_length
        for offset in range(half_length):
            left = start + offset
            right = start + block_length - 1 - offset
            mate[left] = right
            mate[right] = left
        start += block_length
    if start != N or len(mate) != N or any(mate[mate[i]] != i for i in range(N)):
        raise AssertionError(f"invalid perfect matching from composition {parts}")
    return mate


def matching_statistics(mate: dict[int, int]):
    matched_cycle_edges = sum(mate[j] == (j + 1) % N for j in range(N))
    closed_classes = []
    for residue in range(3):
        subset = {i for i in range(N) if i % 3 == residue}
        closed_classes.append(all(mate[i] in subset for i in subset))
    closed_mod3_classes = sum(closed_classes)

    pair_average = Fraction(-matched_cycle_edges, 12)
    quartic_average = Fraction(closed_mod3_classes, 3)
    separator = -4 * pair_average + quartic_average - 1
    if separator != Fraction(matched_cycle_edges + closed_mod3_classes - 3, 3):
        raise AssertionError("combinatorial separator identity failed")
    return {
        "matched_cycle_edges": matched_cycle_edges,
        "closed_mod3_classes": closed_mod3_classes,
        "pair_average": pair_average,
        "quartic_average": quartic_average,
        "separator": separator,
    }


def verify():
    parts_list = list(compositions(6))
    if len(parts_list) != 32:
        raise AssertionError(f"expected 32 ordered compositions, got {len(parts_list)}")

    rows = []
    histogram = Counter()
    for parts in parts_list:
        stats = matching_statistics(matching_from_composition(parts))
        if stats["separator"] < 0:
            raise AssertionError(f"separator failed on composition {parts}: {stats}")
        histogram[stats["separator"]] += 1
        rows.append({
            "composition_half_lengths": list(parts),
            "path_component_sizes": [2 * value for value in parts],
            "block_count": len(parts),
            "matched_cycle_edges": stats["matched_cycle_edges"],
            "closed_mod3_classes": stats["closed_mod3_classes"],
            "pair_orbit_average": str(stats["pair_average"]),
            "quartic_orbit_average": str(stats["quartic_average"]),
            "separator_value": str(stats["separator"]),
        })

    half_turn = {i: (i + N // 2) % N for i in range(N)}
    half_stats = matching_statistics(half_turn)
    if half_stats["separator"] != 0:
        raise AssertionError(f"full-support half-turn failed: {half_stats}")

    edge_reflection = matching_statistics(matching_from_composition((6,)))
    if edge_reflection["separator"] != 0:
        raise AssertionError("edge-axis reflection check failed")

    target_pair = Fraction(-1, 11)
    target_quartic = Fraction(1, 33)
    target_separator = -4 * target_pair + target_quartic - 1
    if target_separator != Fraction(-20, 33) or target_separator >= 0:
        raise AssertionError("balanced-slice target must strictly violate the separator")

    expected_histogram = {"0": 16, "1/3": 8, "2/3": 7, "1": 1}
    actual_histogram = {str(value): count for value, count in sorted(histogram.items())}
    if actual_histogram != expected_histogram:
        raise AssertionError(f"unexpected exact score histogram: {actual_histogram}")

    result = {
        "schema": "eui_n12_reachable_matching_atom_separator_v1",
        "status": "exact_separator_for_all_structurally_reachable_perfect_matching_atoms",
        "site_count": N,
        "features": {
            "pair_coordinate": {
                "representative": [0, 1],
                "orbit": "all 12 cycle edges",
                "target": str(target_pair),
            },
            "quartic_coordinate": {
                "representative": [0, 3, 6, 9],
                "orbit": "the three residue classes modulo 3",
                "target": str(target_quartic),
            },
        },
        "separator": {
            "formula": "-4*p_{01}+q_{0369}-1",
            "target_value": str(target_separator),
            "strict_target_violation": True,
            "atom_lower_bound": "0",
        },
        "proper_support": {
            "ordered_composition_count": len(parts_list),
            "score_histogram": expected_histogram,
            "all_scores_nonnegative": True,
            "minimum_score": "0",
            "maximum_score": "1",
            "rows": rows,
        },
        "full_support": {
            "edge_axis_reflection_score": str(edge_reflection["separator"]),
            "half_turn_score": str(half_stats["separator"]),
            "half_turn_matched_cycle_edges": half_stats["matched_cycle_edges"],
            "half_turn_closed_mod3_classes": half_stats["closed_mod3_classes"],
        },
        "scope": (
            "The target is outside the convex hull of all perfect-matching atoms "
            "that can individually be cycle exponentials. This is not a separator "
            "for general non-monomial cycle exponentials."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "ordered_compositions": len(parts_list),
        "score_histogram": expected_histogram,
        "target_separator": str(target_separator),
        "half_turn_score": str(half_stats["separator"]),
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2))
    return result


if __name__ == "__main__":
    verify()

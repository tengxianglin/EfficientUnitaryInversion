#!/usr/bin/env python3
"""Dependency-free exact cut-set enumeration for N=4m+2 cycle matchings."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence/cycle_matching_exact_reachability_even_n_odd.json"
SMALL_N = (3, 5, 7, 9, 11)


def matching_from_cuts(size: int, cuts: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    cuts = tuple(sorted(cuts))
    if not cuts or len(set(cuts)) != len(cuts):
        raise ValueError("cuts must be a nonempty set")
    partner: list[int | None] = [None] * size
    for index, cut in enumerate(cuts):
        next_cut = cuts[(index + 1) % len(cuts)]
        length = (next_cut - cut) % size
        if length == 0:
            length = size
        if length % 2:
            raise AssertionError("same-parity cuts must create even path blocks")
        for offset in range(length):
            left = (cut + 1 + offset) % size
            right = (cut + length - offset) % size
            if partner[left] is not None:
                raise AssertionError("overlapping path blocks")
            partner[left] = right
    if any(value is None for value in partner):
        raise AssertionError("path blocks do not cover the cycle")
    p = [int(value) for value in partner]
    if any(p[p[i]] != i or p[i] == i for i in range(size)):
        raise AssertionError("not a fixed-point-free involution")
    return tuple(
        sorted(tuple(sorted((i, p[i]))) for i in range(size) if i < p[i])
    )


def enumerate_cut_sets(n: int, k: int) -> Counter:
    size = 2 * n
    counts: Counter = Counter()
    for parity in (0, 1):
        for cuts in combinations(range(parity, size, 2), k):
            counts[matching_from_cuts(size, cuts)] += 1
    return counts


def verify_size(n: int) -> dict:
    if n < 3 or n % 2 != 1:
        raise ValueError("n must be odd and at least 3")
    by_k = {k: enumerate_cut_sets(n, k) for k in range(1, n + 1)}
    one_cut, two_cuts = set(by_k[1]), set(by_k[2])
    assert len(one_cut) == n and one_cut == two_cuts
    seen = set(one_cut)
    per_k = {}
    for k in range(3, n + 1):
        matchings = set(by_k[k])
        expected = 2 * math.comb(n, k)
        assert len(matchings) == expected
        assert all(multiplicity == 1 for multiplicity in by_k[k].values())
        assert not (matchings & seen)
        assert all(
            (left - right) % 2 == 1
            for matching in matchings
            for left, right in matching
        )
        seen.update(matchings)
        per_k[str(k)] = {
            "cut_sets": expected,
            "distinct_matchings": len(matchings),
            "cut_set_to_matching_injective": True,
            "all_pairs_odd_even": True,
        }
    assert all(
        (left - right) % 2 == 1
        for matching in one_cut
        for left, right in matching
    )
    exact_count = 2 ** (n + 1) - n * n - 2
    assert len(seen) == exact_count
    return {
        "N": 2 * n,
        "n": n,
        "one_and_two_cut_sets_each_generate_same_n_reflections": True,
        "low_k_distinct_matchings": len(one_cut),
        "per_k": per_k,
        "enumerated_distinct": len(seen),
        "closed_form": exact_count,
        "matches_formula": True,
        "all_reachable_matchings_bipartite": True,
    }


def build_evidence() -> dict:
    small_checks = [verify_size(n) for n in SMALL_N]
    n = 21
    reachable = 2 ** (n + 1) - n * n - 2
    total = math.prod(range(1, 2 * n, 2))
    fraction = Fraction(reachable, total)
    with localcontext() as context:
        context.prec = 50
        decimal_fraction = str(
            Decimal(fraction.numerator) / Decimal(fraction.denominator)
        )
    return {
        "schema": "eui-cycle-matching-exact-reachability-even-n-odd-v1",
        "scope": (
            "N=4m+2 cycles; exact classification of signed perfect-matching "
            "atoms R_M=P_M D that are individually cycle exponentials"
        ),
        "small_n_exhaustive_checks": small_checks,
        "N42": {
            "n": n,
            "reachable_matching_atoms": reachable,
            "all_perfect_matchings": str(total),
            "reachable_fraction": str(fraction),
            "reachable_fraction_decimal": decimal_fraction,
            "matching_only_same_parity_pair_moment_gap": "1/41",
            "matching_only_total_variation_lower_bound": "1/82",
        },
        "analytic_claims": {
            "exact_reachability_iff_cyclic_block_reflection": True,
            "half_turn_excluded_by_trace_obstruction_n_over_4_not_integer": True,
            "block_reversal_sufficiency_from_krawtchouk_perfect_state_transfer": True,
        },
        "limitations": [
            "Does not decide whether the balanced-slice target belongs to the convex hull or closed convex hull of all non-permutation cycle exponentials.",
            "Does not establish Choi trace-distance or channel diamond-distance bounds.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-evidence", action="store_true")
    args = parser.parse_args()
    actual = build_evidence()
    serialized = json.dumps(actual, indent=2, sort_keys=True) + "\n"
    if args.write_evidence:
        EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
        EVIDENCE.write_text(serialized, encoding="utf-8")
        print(f"WROTE {EVIDENCE.relative_to(ROOT)}")
    else:
        expected = json.loads(EVIDENCE.read_text(encoding="utf-8"))
        if expected != actual:
            raise SystemExit("committed evidence differs from recomputed exact checks")
        print("PASS: committed evidence exactly matches dependency-free recomputation")
    print(
        "N=42: "
        f"{actual['N42']['reachable_matching_atoms']:,} reachable matching atoms; "
        f"fraction={actual['N42']['reachable_fraction']}"
    )


if __name__ == "__main__":
    main()

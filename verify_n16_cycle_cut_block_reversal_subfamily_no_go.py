#!/usr/bin/env python3
"""Exact N=16 separator for all cycle-cut spin-reversal block atoms.

Standard library only. Enumerates all 2^16-1 nonempty cut patterns and
checks a sparse rational D16-invariant functional using exact Fractions.
"""
from __future__ import annotations

import json
from fractions import Fraction
from math import comb
from pathlib import Path

N = 16
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n16_cycle_cut_block_reversal_subfamily_no_go.json"

# (orbit representative bit mask, numerator over 2403, expected orbit size)
TERMS = [
    (0, -114, 1),
    (21845, -41, 2),
    (5, -288, 16),
    (255, 280, 16),
    (1799, -8, 8),
    (387, 288, 16),
    (11565, 16, 8),
    (1045, -8, 16),
    (1023, -64, 16),
    (33, 32, 16),
    (99, 272, 16),
    (10239, 360, 16),
    (15, 592, 16),
    (10965, 16, 16),
    (119, -24, 16),
]


def dihedral_maps():
    return [
        tuple((shift + sign * i) % N for i in range(N))
        for sign in (1, -1)
        for shift in range(N)
    ]


def transform_mask(mask: int, permutation: tuple[int, ...]) -> int:
    out = 0
    x = mask
    while x:
        bit = x & -x
        i = bit.bit_length() - 1
        x -= bit
        out |= 1 << permutation[i]
    return out


def orbit(mask: int, maps: list[tuple[int, ...]]) -> tuple[int, ...]:
    return tuple(sorted({transform_mask(mask, p) for p in maps}))


def cut_blocks(cut_mask: int):
    """Return (start, length) for components after deleting cut edges."""
    cuts = [j for j in range(N) if (cut_mask >> j) & 1]
    if not cuts:
        raise ValueError("the all-un-cut cycle is not a path-block atom")
    blocks = []
    for j in cuts:
        next_cut = next((k for k in cuts if k > j), cuts[0] + N)
        blocks.append(((j + 1) % N, next_cut - j))
    if sum(length for _, length in blocks) != N:
        raise AssertionError("cut blocks do not partition the cycle")
    return blocks


def atom_permutation(cut_mask: int):
    """Underlying Q=R D permutation and its column-sign parity."""
    permutation = [None] * N
    block_sign_parity = [None] * N
    fixed = [False] * N
    for start, length in cut_blocks(cut_mask):
        for r in range(length):
            vertex = (start + r) % N
            permutation[vertex] = (start + length - 1 - r) % N
            # For A_{j,j+1}=+2c_j, exp(A_block) has reversal sign
            # (-1)^(length-1-r). Multiplication by D makes the column
            # sign constant on a block, with parity start+length-1.
            block_sign_parity[vertex] = (start + length - 1) & 1
            fixed[vertex] = (2 * r == length - 1)
    if any(x is None for x in permutation + block_sign_parity):
        raise AssertionError("a vertex was omitted from the cut partition")
    return permutation, block_sign_parity, fixed


def principal_minor(mask: int, permutation, block_sign_parity, fixed) -> int:
    """Exact determinant of the signed-permutation principal submatrix."""
    mapped = 0
    sign_parity = 0
    fixed_count = 0
    x = mask
    while x:
        bit = x & -x
        vertex = bit.bit_length() - 1
        x -= bit
        mapped |= 1 << permutation[vertex]
        sign_parity ^= block_sign_parity[vertex]
        fixed_count += int(fixed[vertex])
    if mapped != mask:
        return 0
    selected_pairs = (mask.bit_count() - fixed_count) // 2
    if 2 * selected_pairs + fixed_count != mask.bit_count():
        raise AssertionError("an invariant subset has inconsistent block parity")
    sign_parity ^= selected_pairs & 1
    return -1 if sign_parity else 1


def target_coordinate(mask: int) -> Fraction:
    order = mask.bit_count()
    r = order // 2
    return Fraction((-1) ** r * comb(N // 2, r), comb(N, order))


def main():
    maps = dihedral_maps()
    term_orbits = []
    for representative, numerator, expected_size in TERMS:
        members = orbit(representative, maps)
        if len(members) != expected_size:
            raise AssertionError(
                f"wrong D16 orbit size for mask {representative}: "
                f"{len(members)} != {expected_size}"
            )
        if representative.bit_count() % 2:
            raise AssertionError("dual support must contain only even subsets")
        term_orbits.append((representative, numerator, members))

    coefficient_l1 = Fraction(sum(abs(n) for _, n, _ in TERMS), 2403)
    if coefficient_l1 != 1:
        raise AssertionError(f"dual L1 norm is {coefficient_l1}, not one")

    target_score = sum(
        (Fraction(numerator, 2403) * target_coordinate(representative)
         for representative, numerator, _ in TERMS),
        Fraction(0),
    )
    expected_target = Fraction(-8383, 281151)
    if target_score != expected_target:
        raise AssertionError(f"target score mismatch: {target_score}")

    scores = []
    for cut_mask in range(1, 1 << N):
        permutation, signs, fixed = atom_permutation(cut_mask)
        score = Fraction(0)
        for _, numerator, members in term_orbits:
            orbit_sum = sum(
                principal_minor(mask, permutation, signs, fixed)
                for mask in members
            )
            score += Fraction(numerator * orbit_sum, 2403 * len(members))
        if score < 0:
            raise AssertionError(
                f"negative atom score {score} for cut mask {cut_mask}"
            )
        scores.append(score)

    cut_orbit_representatives = {
        min(transform_mask(mask, p) for p in maps)
        for mask in range(1, 1 << N)
    }
    minimum = min(scores)
    positive_scores = [score for score in scores if score > 0]
    maximum = max(scores)
    zero_count = sum(score == 0 for score in scores)
    distinct_count = len(set(scores))
    if len(scores) != 65535 or len(cut_orbit_representatives) != 2249:
        raise AssertionError("cut-pattern enumeration count changed")
    if (
        minimum != Fraction(0)
        or min(positive_scores) != Fraction(1, 2403)
        or maximum != Fraction(1373, 2403)
        or zero_count != 440
        or distinct_count != 900
    ):
        raise AssertionError("exact atom-score summary changed")

    expected = {
        "schema": "eui-n16-cycle-cut-block-reversal-separator-v1",
        "status": "certified_exact_restricted_subfamily_no_go",
        "N": N,
        "subfamily": (
            "All nonempty cut sets on the 16-cycle; each connected path block "
            "uses c_(s+r)=pi/4*sqrt((r+1)*(L-r-1)) and each cut edge has c=0."
        ),
        "cut_patterns_checked": (1 << N) - 1,
        "dihedral_cut_orbits": len(cut_orbit_representatives),
        "dual_denominator": 2403,
        "dual_terms": [
            {
                "representative": [
                    i for i in range(N) if (representative >> i) & 1
                ],
                "orbit_size": len(members),
                "coefficient_numerator": numerator,
                "coefficient": str(Fraction(numerator, 2403)),
            }
            for representative, numerator, members in term_orbits
        ],
        "dual_l1_norm_exact": str(coefficient_l1),
        "target_dual_score_exact": str(target_score),
        "target_linf_separation_lower_bound_exact": str(-target_score),
        "atom_score_min_exact": str(minimum),
        "atom_score_min_positive_exact": str(min(positive_scores)),
        "atom_score_max_exact": str(maximum),
        "zero_score_cut_patterns": zero_count,
        "distinct_atom_score_count": distinct_count,
        "all_atom_scores_nonnegative": True,
        "arithmetic": "Python integers and fractions.Fraction only",
        "scope": (
            "Excludes mixtures supported entirely on cycle-cut spin-reversal "
            "block atoms only; does not exclude the full real 16-cycle "
            "exponential family."
        ),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(expected, indent=2, sort_keys=True) + "\n"
    if OUTPUT.exists():
        existing = json.loads(OUTPUT.read_text())
        if existing != expected:
            raise AssertionError("committed evidence differs from exact recomputation")
    else:
        OUTPUT.write_text(serialized)

    print(json.dumps({
        "status": expected["status"],
        "cut_patterns_checked": expected["cut_patterns_checked"],
        "dihedral_cut_orbits": expected["dihedral_cut_orbits"],
        "dual_l1_norm": expected["dual_l1_norm_exact"],
        "target_score": expected["target_dual_score_exact"],
        "atom_score_min": expected["atom_score_min_exact"],
        "atom_score_min_positive": expected["atom_score_min_positive_exact"],
        "atom_score_max": expected["atom_score_max_exact"],
        "zero_score_cut_patterns": zero_count,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

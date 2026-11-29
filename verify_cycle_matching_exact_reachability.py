#!/usr/bin/env python3
"""Regression checks for exact N=42 signed-matching reachability.

The analytic necessity/sufficiency and half-turn obstruction are proved in
THEORY_CYCLE_MATCHING_EXACT_REACHABILITY_N42.md. This script checks:
  * the closed-form count against exhaustive small-N set enumeration;
  * the Krawtchouk block-exponential formula with independent matrix exponentials;
  * the exact N=42 rational count and half-turn trace contradiction.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/cycle_matching_exact_reachability_n42.json"
N42 = 42


def compositions(total: int):
    if total < 1:
        raise ValueError("total must be positive")
    for mask in range(1 << (total - 1)):
        parts = []
        run = 1
        for gap in range(total - 1):
            if mask & (1 << gap):
                parts.append(run)
                run = 1
            else:
                run += 1
        parts.append(run)
        yield tuple(parts)


def block_reflection_matchings(N: int):
    """Return all distinct cyclic even-block reversal matchings for small N."""
    if N < 4 or N % 2:
        raise ValueError("N must be even and at least four")
    n = N // 2
    out = set()
    for cut in range(N):
        order = [(cut + 1 + offset) % N for offset in range(N)]
        for half_lengths in compositions(n):
            pairs = []
            start = 0
            for half_length in half_lengths:
                length = 2 * half_length
                block = order[start : start + length]
                for j in range(half_length):
                    pairs.append(tuple(sorted((block[j], block[length - 1 - j]))))
                start += length
            if start != N or len(pairs) != n:
                raise AssertionError("invalid block composition")
            out.add(tuple(sorted(pairs)))
    return out


def exact_reachable_count(n: int) -> int:
    """Number of distinct cyclic block-reflection matchings."""
    return (1 << (n + 1)) - n * n - 2


def build_krawtchouk_block(length: int, start_parity: int):
    """Build the local skew generator for one even path block."""
    if length < 2 or length % 2:
        raise ValueError("block length must be positive and even")
    A = np.zeros((length, length), dtype=np.float64)
    for r in range(1, length):
        coupling = ((-1) ** (start_parity + 1)) * math.pi / 4 * math.sqrt(r * (length - r))
        A[r - 1, r] = 2 * coupling
        A[r, r - 1] = -2 * coupling
    return A


def signed_reversal(length: int, start_parity: int):
    R = np.zeros((length, length), dtype=np.float64)
    for r in range(length):
        R[length - 1 - r, r] = (-1) ** (start_parity + r)
    return R


def build_block_diagonal_generator(blocks):
    N = sum(blocks)
    A = np.zeros((N, N), dtype=np.float64)
    R = np.zeros((N, N), dtype=np.float64)
    start = 0
    for length in blocks:
        local_A = build_krawtchouk_block(length, start % 2)
        local_R = signed_reversal(length, start % 2)
        A[start : start + length, start : start + length] = local_A
        R[start : start + length, start : start + length] = local_R
        start += length
    return A, R


def odd_double_factorial(n: int) -> int:
    if n < 1 or n % 2 == 0:
        raise ValueError("argument must be positive and odd")
    return math.prod(range(1, n + 1, 2))


def verify():
    small_counts = []
    for n in range(2, 11):
        observed = len(block_reflection_matchings(2 * n))
        expected = exact_reachable_count(n)
        if observed != expected:
            raise AssertionError(f"n={n}: enumerated {observed}, formula {expected}")
        for matching in block_reflection_matchings(2 * n):
            if any((left - right) % 2 == 0 for left, right in matching):
                raise AssertionError(f"same-parity pair in a block-reflection matching at N={2*n}")
        small_counts.append({"n": n, "N": 2 * n, "enumerated": observed, "formula": expected})

    block_cases = []
    max_block_error = 0.0
    for length in range(2, 22, 2):
        for parity in (0, 1):
            A = build_krawtchouk_block(length, parity)
            target = signed_reversal(length, parity)
            error = float(np.max(np.abs(expm(A) - target)))
            max_block_error = max(max_block_error, error)
            if error > 2e-11:
                raise AssertionError(f"Krawtchouk block failed: L={length}, parity={parity}, error={error}")
            block_cases.append({"length": length, "start_parity": parity, "passed_tolerance": "2e-11"})

    multi_cases = [
        [2] * 21,
        [4, 6, 32],
        [6, 8, 28],
        [2, 40],
        [20, 22],
        [14, 28],
        [42],
    ]
    max_multi_error = 0.0
    multi_results = []
    for blocks in multi_cases:
        A, R = build_block_diagonal_generator(blocks)
        error = float(np.max(np.abs(expm(A) - R)))
        max_multi_error = max(max_multi_error, error)
        if error > 3e-10:
            raise AssertionError(f"multi-block construction failed: {blocks}, error={error}")
        multi_results.append({"blocks": blocks, "passed_tolerance": "3e-10"})

    n = N42 // 2
    count = exact_reachable_count(n)
    total = odd_double_factorial(N42 - 1)
    fraction = Fraction(count, total)
    parity_only = math.factorial(n)
    old_run87_upper = N42 * (1 << (n - 1)) + 1
    if count != 4_193_861:
        raise AssertionError("unexpected exact N=42 count")
    if total != 13_113_070_457_687_988_603_440_625:
        raise AssertionError("unexpected 41!!")
    if fraction != Fraction(12_227, 38_230_526_115_708_421_584_375):
        raise AssertionError("unexpected reduced reachable fraction")
    if old_run87_upper != 44_040_193 or old_run87_upper <= count:
        raise AssertionError("Run-87 comparison bound mismatch")

    # For the N=42 half-turn, the full-support logarithm would force
    # sum_{j=1}^{21} k_j = 21/4, impossible for integers k_j.
    trace_obstruction = Fraction(n, 4)
    if trace_obstruction.denominator == 1:
        raise AssertionError("half-turn trace obstruction unexpectedly vanished")

    same_parity_pair_target = Fraction(-1, 41)
    reachable_matching_pair_expectation = Fraction(0, 1)
    pair_coordinate_gap = abs(same_parity_pair_target - reachable_matching_pair_expectation)
    matching_measure_tv_lower_bound = pair_coordinate_gap / 2
    if pair_coordinate_gap != Fraction(1, 41) or matching_measure_tv_lower_bound != Fraction(1, 82):
        raise AssertionError("same-parity pair-moment obstruction mismatch")

    result = {
        "schema": "eui_cycle_matching_exact_reachability_n42_v1",
        "status": "exact_signed_matching_reachability_classified",
        "N": N42,
        "assumption": "all 42 cycle couplings are allowed to be arbitrary real numbers, including zero and either sign",
        "classification": "R_M=e^{A(c)} iff M is a cyclic even-block reversal matching; the full-cycle half-turn is excluded",
        "exact_reachable_matching_count": count,
        "exact_count_formula": "2^(n+1)-n^2-2 for n=N/2, here n=21",
        "total_perfect_matchings": str(total),
        "reachable_fraction_exact": str(fraction),
        "reachable_fraction_decimal": float(fraction),
        "previous_run87_upper_bound": old_run87_upper,
        "tightening_factor_over_run87_upper_bound": float(Fraction(old_run87_upper, count)),
        "improvement_factor_over_21_factorial_bound": float(Fraction(parity_only, count)),
        "half_turn_trace_contradiction": {
            "required_integer_sum": str(trace_obstruction),
            "is_integer": False,
        },
        "matching_only_pair_moment_obstruction": {
            "same_parity_pair_reachable_expectation_exact": str(reachable_matching_pair_expectation),
            "same_parity_pair_target_exact": str(same_parity_pair_target),
            "absolute_coordinate_gap_exact": str(pair_coordinate_gap),
            "matching_measure_tv_lower_bound_exact": str(matching_measure_tv_lower_bound),
        },
        "small_n_exhaustive_counts": small_counts,
        "krawtchouk_block_tests": block_cases,
        "krawtchouk_block_numerical_tolerance": "2e-11",
        "multi_block_tests": multi_results,
        "multi_block_numerical_tolerance": "3e-10",
        "raw_cut_composition_encodings_n42": N42 * (1 << (n - 1)),
        "scope": "This classifies individual signed perfect-matching atoms only. It does not decide the closed convex hull of all non-permutation cycle exponentials or provide a Choi/diamond-distance bound.",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "exact_reachable_matching_count": count,
        "total_perfect_matchings": str(total),
        "reachable_fraction_exact": str(fraction),
        "krawtchouk_block_max_abs_error": max_block_error,
        "multi_block_max_abs_error": max_multi_error,
        "small_n": small_counts,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)
    return result


if __name__ == "__main__":
    verify()

#!/usr/bin/env python3
"""256-bit Arb certificate for a N=42 period-two degree-eight partial ensemble.

The 39 base atoms are each averaged with their one-site translate.  Thirty
independent pair equations, six quartic orbit equations, one degree-eight
harmonic equation, and normalization determine the 38 free weights after the
last atom is fixed to the exact positive mass 1/10000.
"""
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, fmpq, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as base_audit

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_six_quartic_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_six_quartic_degree8_ensemble_arb.json"
N = 42
n = 21
PROBE = (0, 5, 10, 15, 20, 25, 30, 35)
BETA = {
    0: Fraction(1, 9889),
    2: Fraction(5, 9889),
    4: Fraction(3, 899),
    6: Fraction(1, 29),
    8: Fraction(1),
}
TARGET_MOMENTS = {
    0: Fraction(1),
    2: Fraction(-1, 41),
    4: Fraction(1, 533),
    6: Fraction(-5, 19721),
    8: Fraction(1, 19721),
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def rational(value):
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def qminor(indices, atom_index, atom, cache):
    key = (atom_index, tuple(indices))
    if key not in cache:
        cache[key] = base_audit.principal_minor(indices, atom, n)
    return cache[key]


def local_witness(indices, atom_index, atom, cache):
    """The 128-term degree-eight harmonic coordinate on one eight-set."""
    value = rational(BETA[0])
    for order in (2, 4, 6, 8):
        coefficient = rational(BETA[order])
        for subset in combinations(indices, order):
            value += coefficient * qminor(subset, atom_index, atom, cache)
    return value


def sym_minor(indices, j, base, shifted, cache):
    return (
        qminor(indices, j, base[j], cache)
        + qminor(indices, 39 + j, shifted[j], cache)
    ) / 2


def exact_theory_checks():
    target_mean = sum(
        BETA[order] * comb(8, order) * TARGET_MOMENTS[order]
        for order in BETA
    )
    if target_mean != 0:
        raise AssertionError(f"degree-eight harmonic witness is not centered: {target_mean}")
    quartic_target = Fraction(comb(21, 2), comb(42, 4))
    if quartic_target != Fraction(1, 533):
        raise AssertionError("quartic target mismatch")
    return target_mean, quartic_target


def verify():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    ctx.prec = data["precision_bits"]
    if (data["N"], data["n"]) != (N, n):
        raise AssertionError("unexpected ring size")
    atoms = data["atoms"]
    free_count = data["free_atom_count"]
    fixed_index = data["fixed_atom_index"]
    if len(atoms) != 39 or free_count != 38 or fixed_index != 38:
        raise AssertionError("expected 38 free atoms plus one fixed-mass escape atom")

    exact_pairs = [
        (Fraction(atom["a"]), Fraction(atom["b"]))
        for atom in atoms
    ]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all period-two couplings must be strictly positive")
    orbit_keys = [tuple(sorted(pair)) for pair in exact_pairs]
    if len(set(orbit_keys)) != len(atoms):
        raise AssertionError("duplicate period-two atoms modulo one-site translation")

    fixed_weight = rational(data["fixed_atom_weight"])
    free_floor = rational(data["free_weight_floor"])
    if fixed_weight != rational("1/10000") or free_floor != rational("1/1000"):
        raise AssertionError("unexpected fixed mass or free-weight floor")

    cosine, sine = base_audit.build_tables(n)
    base = [base_audit.build_atom(atom, n, cosine, sine) for atom in atoms]
    shifted_atoms = [{"a": atom["b"], "b": atom["a"]} for atom in atoms]
    shifted = [
        base_audit.build_atom(atom, n, cosine, sine)
        for atom in shifted_atoms
    ]

    matched = [tuple(map(int, I)) for I in data["matched_quartic_witnesses"]]
    if len(matched) != 6:
        raise AssertionError("expected six quartic translation-orbit constraints")
    probe = tuple(map(int, data["degree8_harmonic_witness"]))
    if probe != PROBE:
        raise AssertionError("degree-eight probe changed")

    cache = {}
    pair_rows = [
        [base[j]["features"][i] for j in range(len(atoms))]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (
                qminor(I, j, base[j], cache)
                + qminor(I, 39 + j, shifted[j], cache)
            ) / 2
            for j in range(len(atoms))
        ]
        for I in matched
    ]
    degree8_row = [
        (
            local_witness(probe, j, base[j], cache)
            + local_witness(probe, 39 + j, shifted[j], cache)
        ) / 2
        for j in range(len(atoms))
    ]
    rows = pair_rows + quartic_rows + [degree8_row] + [
        [arb(1) for _ in atoms]
    ]
    if len(rows) != 38 or any(len(row) != 39 for row in rows):
        raise AssertionError("moment system must be 38 by 39")

    free_matrix = arb_mat([
        [rows[i][j] for j in range(free_count)]
        for i in range(38)
    ])
    fixed_column = arb_mat([[rows[i][fixed_index]] for i in range(38)])
    determinant = free_matrix.det()
    if determinant.contains(0):
        raise AssertionError("38x38 free moment matrix is not certified invertible")

    pair_target = rational("-1/41")
    quartic_target = rational("1/533")
    rhs = arb_mat(
        [[pair_target] for _ in range(30)]
        + [[quartic_target] for _ in range(6)]
        + [[arb(0)]]
        + [[arb(1)]]
    )
    adjusted_rhs = rhs - fixed_column * fixed_weight
    free_weights = free_matrix.solve(adjusted_rhs)
    weights = [free_weights[j, 0] for j in range(free_count)] + [fixed_weight]

    if not all(weight > free_floor for weight in weights[:free_count]):
        raise AssertionError("a free exact-real weight is not above 1/1000")
    if not all(weight > 0 for weight in weights):
        raise AssertionError("a physical ensemble weight is not strictly positive")
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("exact-real weights do not sum to one")

    system_residual = free_matrix * free_weights - adjusted_rhs
    if not all(system_residual[i, 0].contains(0) for i in range(38)):
        raise AssertionError("one of the 38 defining equations failed")

    # Verify every unordered pair coordinate in the 78-atom translated ensemble.
    pair_count = 0
    max_pair_radius = arb(0)
    for i, j in combinations(range(N), 2):
        value = sum(
            weights[k] * sym_minor([i, j], k, base, shifted, cache)
            for k in range(len(atoms))
        )
        interval = value - pair_target
        if not interval.contains(0):
            raise AssertionError(f"pair ({i},{j}) misses -1/41: {value}")
        if interval.rad() > max_pair_radius:
            max_pair_radius = interval.rad()
        pair_count += 1
    if pair_count != comb(N, 2):
        raise AssertionError("did not verify all 861 pair coordinates")

    # Verify every distinct translate of all six quartic representatives.
    all_quartets = set()
    quartic_count = 0
    orbit_records = []
    for I in matched:
        orbit = {
            tuple(sorted((i + shift) % N for i in I))
            for shift in range(N)
        }
        values = []
        for J in sorted(orbit):
            value = sum(
                weights[k] * sym_minor(list(J), k, base, shifted, cache)
                for k in range(len(atoms))
            )
            if not (value - quartic_target).contains(0):
                raise AssertionError(f"quartic translate {J} misses 1/533: {value}")
            values.append(value)
            quartic_count += 1
        all_quartets.update(orbit)
        orbit_records.append({
            "representative": list(I),
            "distinct_translation_count": len(orbit),
            "first_moment_interval": str(values[0]),
            "last_moment_interval": str(values[-1]),
        })
    if quartic_count != len(all_quartets) or quartic_count != 231:
        raise AssertionError("six quartic orbits do not cover exactly 231 coordinates")

    # The degree-eight row is a pure harmonic coordinate and is centered
    # exactly under the balanced-slice target.
    witness_mean = sum(
        weights[k] * degree8_row[k]
        for k in range(len(atoms))
    )
    if not witness_mean.contains(0):
        raise AssertionError(f"degree-eight harmonic coordinate is nonzero: {witness_mean}")
    target_mean, exact_quartic_target = exact_theory_checks()
    if exact_quartic_target != Fraction(1, 533):
        raise AssertionError("exact target identity failed")

    min_index = min(range(len(weights)), key=lambda j: float(weights[j]))
    max_index = max(range(len(weights)), key=lambda j: float(weights[j]))
    result = {
        "schema": "eui_n42_period_two_six_quartic_degree8_ensemble_arb_v1",
        "status": "certified_N42_period_two_pair_six_quartic_one_degree8_harmonic_ensemble",
        "N": N,
        "n": n,
        "precision_bits": ctx.prec,
        "base_atom_count": len(atoms),
        "expanded_atom_count_after_one_site_symmetrization": 2 * len(atoms),
        "free_atom_count": free_count,
        "fixed_escape_atom_index": fixed_index,
        "fixed_escape_weight_exact": data["fixed_atom_weight"],
        "free_weight_floor_exact": data["free_weight_floor"],
        "all_42_couplings_strictly_positive": True,
        "atom_input_sha256": sha256(raw),
        "free_moment_matrix_determinant_interval": str(determinant),
        "minimum_weight": str(weights[min_index]),
        "minimum_weight_atom_index": min_index,
        "maximum_weight": str(weights[max_index]),
        "weight_sum_interval": str(weight_sum),
        "weights": [str(weight) for weight in weights],
        "pair_target_Q": "-1/41",
        "all_unordered_pair_coordinates_certified": pair_count,
        "quartic_target": "1/533",
        "matched_quartic_orbits": orbit_records,
        "distinct_matched_quartic_coordinates": quartic_count,
        "degree8_harmonic_probe": list(probe),
        "degree8_harmonic_target_mean_exact": str(target_mean),
        "degree8_harmonic_expectation_interval": str(witness_mean),
        "degree8_harmonic_D42_orbit_size": 42,
        "degree8_harmonic_equation_certified": witness_mean.contains(0),
        "max_pair_residual_radius": str(max_pair_radius),
        "one_site_symmetrization": "Each base atom (a,b) and its translate (b,a) receive equal half mass.",
        "scope": (
            "Exact-real positive ensemble matching all 861 pair coordinates, "
            "six complete quartic translation orbits (231 coordinates), and "
            "one degree-eight harmonic D42 orbit. It is not a complete quartic, "
            "degree-eight, or all-even-moment design and implies no Choi/diamond bound."
        ),
        "discovery": data["discovery"],
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "base_atoms": len(atoms),
        "expanded_atoms": 2 * len(atoms),
        "free_matrix_determinant": result["free_moment_matrix_determinant_interval"],
        "minimum_weight": result["minimum_weight"],
        "fixed_escape_weight": data["fixed_atom_weight"],
        "pair_coordinates": pair_count,
        "quartic_coordinates": quartic_count,
        "degree8_harmonic_expectation": result["degree8_harmonic_expectation_interval"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

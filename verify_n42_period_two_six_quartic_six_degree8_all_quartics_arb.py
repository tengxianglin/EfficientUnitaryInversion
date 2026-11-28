#!/usr/bin/env python3
"""Full D42 quartic audit of the Run-80 44-base / 88-labelled ensemble.

The Run-80 certificate matches all pair moments, six quartic D42 orbits, and
six degree-eight harmonic D42 orbits. This independent audit reconstructs its
exact-real weights from the frozen rational-decimal couplings, then prices
all 1,440 quartic D42 orbits at 256-bit Arb precision.

A strict residual interval is a certificate about this frozen ensemble only.
It is not a no-go theorem for the period-two family or the full cycle family.
"""
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as pair_quartic
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_all_quartics_arb.json"
N = 42
N_HALF = 21
QUARTIC_TARGET = Fraction(1, 533)


def canonical_d42(indices):
    return min(
        tuple(sorted((sign * i + shift) % N for i in indices))
        for sign in (1, -1)
        for shift in range(N)
    )


def d42_orbit(indices):
    return {
        tuple(sorted((sign * i + shift) % N for i in indices))
        for sign in (1, -1)
        for shift in range(N)
    }


def all_quartic_orbits():
    records = {}
    for indices in combinations(range(N), 4):
        representative = canonical_d42(indices)
        records[representative] = len(d42_orbit(indices))
    if len(records) != 1440:
        raise AssertionError(f"expected 1,440 D42 quartic orbits, got {len(records)}")
    if sum(records.values()) != comb(N, 4):
        raise AssertionError("D42 quartic orbit sizes do not cover all 111,930 quartets")
    return records


def reconstruct():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    ctx.prec = int(data["precision_bits"])
    atoms = data["atoms"]
    if (data["N"], data["n"], len(atoms)) != (42, 21, 44):
        raise AssertionError("unexpected Run-80 frozen support dimensions")
    if data["free_atom_count"] != 43 or data["fixed_atom_index"] != 43:
        raise AssertionError("expected 43 free atoms and one fixed-mass atom")

    exact_pairs = [(Fraction(a["a"]), Fraction(a["b"])) for a in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all 88 physical couplings must be strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 44:
        raise AssertionError("duplicate base atoms modulo one-site translation")

    cosine, sine = pair_quartic.build_tables(N_HALF)
    base_atoms = [
        pair_quartic.build_atom(atom, N_HALF, cosine, sine)
        for atom in atoms
    ]
    shifted_inputs = [{"a": atom["b"], "b": atom["a"]} for atom in atoms]
    shifted_atoms = [
        pair_quartic.build_atom(atom, N_HALF, cosine, sine)
        for atom in shifted_inputs
    ]

    cache = {}

    def minor(indices, atom_index, atom):
        key = (atom_index, tuple(indices))
        if key not in cache:
            cache[key] = pair_quartic.principal_minor(indices, atom, N_HALF)
        return cache[key]

    matched_quartics = [tuple(map(int, x)) for x in data["matched_quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if len(matched_quartics) != 6 or probes != run80.PROBES:
        raise AssertionError("frozen quartic or degree-eight witness list changed")

    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(44)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (minor(indices, j, base_atoms[j])
             + minor(indices, 44 + j, shifted_atoms[j])) / 2
            for j in range(44)
        ]
        for indices in matched_quartics
    ]
    degree8_rows = [
        [
            (
                run80.local_witness(indices, j, base_atoms[j], cache)
                + run80.local_witness(indices, 44 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(44)
        ]
        for indices in probes
    ]
    rows = pair_rows + quartic_rows + degree8_rows + [[arb(1) for _ in atoms]]
    if len(rows) != 43 or any(len(row) != 44 for row in rows):
        raise AssertionError("Run-80 exact-real weight system must be 43 by 44")

    free_count = 43
    fixed_index = 43
    free_matrix = arb_mat([[rows[i][j] for j in range(free_count)] for i in range(43)])
    fixed_column = arb_mat([[rows[i][fixed_index]] for i in range(43)])
    determinant = free_matrix.det()
    if determinant.contains(0):
        raise AssertionError("Run-80 free moment matrix is not certified invertible")

    fixed_weight = run80.rational(data["fixed_atom_weight"])
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(6)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    free_weights = free_matrix.solve(rhs - fixed_column * fixed_weight)
    weights = [free_weights[j, 0] for j in range(free_count)] + [fixed_weight]
    floor = run80.rational(data["free_weight_floor"])
    if not all(weight > floor for weight in weights[:free_count]):
        raise AssertionError("a free exact-real weight is not above its certified floor")
    if not all(weight > 0 for weight in weights):
        raise AssertionError("the reconstructed ensemble has a nonpositive weight")
    if not sum(weights, arb(0)).contains(1):
        raise AssertionError("reconstructed exact-real weights do not sum to one")

    for row_index in range(43):
        residual = sum(
            rows[row_index][j] * weights[j] for j in range(44)
        ) - rhs[row_index, 0]
        if not residual.contains(0):
            raise AssertionError(f"defining Run-80 equation {row_index} failed")

    return raw, data, base_atoms, shifted_atoms, weights, determinant, minor


def midpoint_float(interval):
    return float(str(interval).split(" +/- ")[0].strip().strip("[]"))


def verify():
    raw, data, base_atoms, shifted_atoms, weights, determinant, minor = reconstruct()
    target = run80.rational("1/533")
    orbit_map = all_quartic_orbits()
    records = []
    matched = set(canonical_d42(x) for x in data["matched_quartic_witnesses"])
    if len(matched) != 6:
        raise AssertionError("the six frozen quartic constraints are not six D42 orbits")

    strict = []
    contains = []
    cache = {}
    for representative, orbit_size in sorted(orbit_map.items()):
        value = sum(
            weights[j] * (
                minor(list(representative), j, base_atoms[j])
                + minor(list(representative), 44 + j, shifted_atoms[j])
            ) / 2
            for j in range(44)
        )
        residual = value - target
        record = {
            "representative": list(representative),
            "orbit_size": orbit_size,
            "moment_interval": str(value),
            "residual_interval": str(residual),
            "residual_contains_zero": bool(residual.contains(0)),
        }
        records.append(record)
        if residual.contains(0):
            contains.append(record)
        else:
            strict.append(record)

    if len(records) != 1440 or not strict:
        raise AssertionError("full quartic orbit audit did not produce a strict mismatch")
    for representative in matched:
        record = next(
            item for item in records
            if tuple(item["representative"]) == representative
        )
        if not record["residual_contains_zero"]:
            raise AssertionError(f"one of the six defining quartic orbits failed: {representative}")

    strict_ranked = sorted(strict, key=lambda row: abs(midpoint_float(row["residual_interval"])))
    closest = strict_ranked[0]
    largest = max(strict, key=lambda row: abs(midpoint_float(row["residual_interval"])))
    largest_rep = tuple(largest["representative"])
    largest_residual = run80.arb(largest["residual_interval"])
    abs_residual = largest_residual if largest_residual > 0 else -largest_residual

    result = {
        "schema": "eui_n42_run80_full_quartic_d42_audit_arb_v1",
        "status": "certified_full_quartic_audit_of_run80_partial_ensemble",
        "N": N,
        "n": N_HALF,
        "group": "D_42",
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": len(base_atoms),
        "expanded_atom_count_after_one_site_symmetrization": 2 * len(base_atoms),
        "all_88_physical_atoms_strictly_positive": True,
        "free_moment_matrix_determinant_interval": str(determinant),
        "all_weights_strictly_positive": True,
        "weight_sum_contains_one": True,
        "quartic_subset_count": comb(N, 4),
        "quartic_orbit_count": len(records),
        "quartic_orbit_size_sum": sum(row["orbit_size"] for row in records),
        "quartic_target": "1/533",
        "orbits_whose_residual_interval_contains_zero": len(contains),
        "orbits_with_strict_certified_mismatch": len(strict),
        "six_defining_quartic_orbits_rechecked": True,
        "closest_strict_mismatch_by_midpoint": closest,
        "largest_strict_mismatch_by_midpoint": largest,
        "single_character_program_tv_lower_bound_interval_for_this_ensemble": str(abs_residual / 2),
        "single_character_chi_square_lower_bound_interval_for_this_ensemble": str(abs_residual ** 2),
        "ranking_note": "Closest/largest are selected by Arb interval midpoint; strict mismatch status is certified by interval exclusion of zero.",
        "all_orbit_records": records,
        "scope": (
            "This is a complete 1,440-orbit quartic audit of the frozen Run-80 "
            "44-base/88-labelled strictly-positive period-two ensemble. It is "
            "candidate-specific: it neither excludes other period-two measures "
            "nor the full real 42-cycle exponential family, and it gives no "
            "Choi trace-distance or diamond-norm bound."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "quartic_orbits": len(records),
        "matched_orbits": len(contains),
        "strict_mismatches": len(strict),
        "closest_strict_mismatch": closest,
        "largest_strict_mismatch": largest,
        "program_tv_lower_bound": result["single_character_program_tv_lower_bound_interval_for_this_ensemble"],
        "chi_square_lower_bound": result["single_character_chi_square_lower_bound_interval_for_this_ensemble"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

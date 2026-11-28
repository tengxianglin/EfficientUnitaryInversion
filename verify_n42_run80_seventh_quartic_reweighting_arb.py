#!/usr/bin/env python3
"""Test whether the closest Run-80 quartic miss can be repaired by reweighting.

The 44 frozen positive period-two base atoms are held fixed. We solve the
square 44x44 exact-real system for all 44 weights, imposing all 30 independent
pair equations, the six already matched quartic D42 orbits, the closest
seventh quartic orbit identified by the full 1,440-orbit Arb audit, six
degree-eight harmonic equations, and normalization.

If the unique solution is strictly positive, it certifies a stronger partial
ensemble. If a weight is rigorously negative, it proves that this frozen
support has no nonnegative reweighting satisfying the enlarged system.
Neither outcome settles the full period-two or cycle-exponential family.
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
AUDIT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_all_quartics_arb.json"
OUTPUT = ROOT / "evidence/n42_run80_seventh_quartic_reweighting_arb.json"
N = 42
N_HALF = 21
NEW_QUARTIC = (0, 1, 8, 12)
PRECISION_BITS = 512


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


def reconstruct_and_solve():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    audit = json.loads(AUDIT.read_text())
    if audit["schema"] != "eui_n42_run80_full_quartic_d42_audit_arb_v1":
        raise AssertionError("unexpected full-quartic audit schema")
    if tuple(audit["closest_strict_mismatch_by_midpoint"]["representative"]) != NEW_QUARTIC:
        raise AssertionError("the selected seventh quartic is not the frozen closest miss")
    if (data["N"], data["n"], len(data["atoms"])) != (42, 21, 44):
        raise AssertionError("unexpected frozen Run-80 support")
    ctx.prec = PRECISION_BITS

    atoms = data["atoms"]
    exact_pairs = [(Fraction(a["a"]), Fraction(a["b"])) for a in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("the frozen physical support is not strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 44:
        raise AssertionError("duplicate support atoms modulo one-site translation")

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

    quartics = [tuple(map(int, x)) for x in data["matched_quartic_witnesses"]]
    quartics.append(NEW_QUARTIC)
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if len(quartics) != 7 or probes != run80.PROBES:
        raise AssertionError("unexpected quartic or degree-eight constraints")
    canonical_quartics = [canonical_d42(x) for x in quartics]
    if len(set(canonical_quartics)) != 7:
        raise AssertionError("the seventh quartic is not a new D42 orbit")

    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(44)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (
                minor(indices, j, base_atoms[j])
                + minor(indices, 44 + j, shifted_atoms[j])
            ) / 2
            for j in range(44)
        ]
        for indices in quartics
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
    if len(rows) != 44 or any(len(row) != 44 for row in rows):
        raise AssertionError("the enlarged moment system must be square 44x44")

    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("512-bit Arb does not yet certify the 44x44 determinant")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(7)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    weights = [solution[j, 0] for j in range(44)]
    residual = matrix * solution - rhs
    if not all(residual[i, 0].contains(0) for i in range(44)):
        raise AssertionError("the 44 defining equations are not enclosed by zero")

    signs = []
    for weight in weights:
        if weight > 0:
            signs.append("positive")
        elif weight < 0:
            signs.append("negative")
        else:
            signs.append("undetermined")
    return raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, probes, signs


def verify():
    raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, probes, signs = reconstruct_and_solve()
    cache = {}
    target_pair = run80.rational("-1/41")
    target_quartic = run80.rational("1/533")

    def moment(indices):
        return sum(
            weights[j] * (
                minor(indices, j, base_atoms[j])
                + minor(indices, 44 + j, shifted_atoms[j])
            ) / 2
            for j in range(44)
        )

    pair_records = []
    for indices in combinations(range(N), 2):
        value = moment(list(indices))
        residual = value - target_pair
        if not residual.contains(0):
            raise AssertionError(f"reweighted pair moment {indices} misses target: {residual}")
        pair_records.append({"indices": list(indices), "residual_interval": str(residual)})

    quartic_records = []
    quartic_coordinate_count = 0
    for representative in quartics:
        orbit = sorted(d42_orbit(representative))
        values = []
        for indices in orbit:
            value = moment(list(indices))
            residual = value - target_quartic
            if not residual.contains(0):
                raise AssertionError(f"reweighted quartic {indices} misses target: {residual}")
            values.append(value)
        quartic_coordinate_count += len(orbit)
        quartic_records.append({
            "representative": list(representative),
            "canonical_D42_representative": list(canonical_d42(representative)),
            "orbit_size": len(orbit),
            "first_moment_interval": str(values[0]),
            "last_moment_interval": str(values[-1]),
        })

    degree8_records = []
    for probe in probes:
        mean = sum(
            weights[j] * (
                run80.local_witness(probe, j, base_atoms[j], cache)
                + run80.local_witness(probe, 44 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(44)
        )
        if not mean.contains(0):
            raise AssertionError(f"degree-eight harmonic probe {probe} misses zero: {mean}")
        degree8_records.append({
            "representative": list(probe),
            "orbit_size": len(d42_orbit(probe)),
            "expectation_interval": str(mean),
        })

    positive = [i for i, sign in enumerate(signs) if sign == "positive"]
    negative = [i for i, sign in enumerate(signs) if sign == "negative"]
    undetermined = [i for i, sign in enumerate(signs) if sign == "undetermined"]
    if len(positive) == 44:
        status = "certified_positive_7_quartic_6_degree8_partial_ensemble"
    elif negative:
        status = "certified_unique_reweighting_not_positive_on_frozen_support"
    else:
        status = "reweighting_sign_inconclusive_at_512_bits"

    min_index = min(range(44), key=lambda i: float(weights[i]))
    result = {
        "schema": "eui_n42_run80_seventh_quartic_reweighting_arb_v1",
        "status": status,
        "N": N,
        "n": N_HALF,
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 44,
        "expanded_atom_count_after_one_site_symmetrization": 88,
        "all_physical_couplings_strictly_positive": True,
        "new_quartic_representative": list(NEW_QUARTIC),
        "new_quartic_D42_orbit_size": len(d42_orbit(NEW_QUARTIC)),
        "moment_matrix_determinant_interval": str(determinant),
        "all_44_equations_verified": True,
        "positive_weight_indices": positive,
        "negative_weight_indices": negative,
        "undetermined_weight_indices": undetermined,
        "minimum_weight_index": min_index,
        "minimum_weight_interval": str(weights[min_index]),
        "weights": [str(w) for w in weights],
        "all_861_pair_coordinates_certified": len(pair_records) == comb(N, 2),
        "quartic_D42_orbits_certified": len(quartic_records),
        "quartic_coordinates_certified": quartic_coordinate_count,
        "quartic_orbits": quartic_records,
        "degree8_harmonic_orbits_certified": len(degree8_records),
        "degree8_harmonic_orbits": degree8_records,
        "scope": (
            "This solves the unique 44-weight reweighting problem on the frozen "
            "Run-80 support after adding the closest previously missed quartic "
            "D42 orbit. A positive result is a stronger partial physical "
            "ensemble. A certified negative weight excludes only nonnegative "
            "reweightings on this fixed support. Neither result settles the "
            "full period-two or real cycle-exponential convex hull; no "
            "Choi/diamond conclusion is implied."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": status,
        "positive_weights": len(positive),
        "negative_weights": len(negative),
        "undetermined_weights": len(undetermined),
        "minimum_weight_index": min_index,
        "minimum_weight_interval": str(weights[min_index]),
        "moment_matrix_determinant": str(determinant),
        "quartic_orbits": len(quartic_records),
        "quartic_coordinates": quartic_coordinate_count,
        "degree8_harmonic_orbits": len(degree8_records),
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

#!/usr/bin/env python3
"""512-bit full quartic D42 audit of the eight-quartic partial ensemble."""
import hashlib
import json
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as pair_quartic
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80
import verify_n42_period_two_eight_quartic_six_degree8_ensemble_arb as eight

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_all_quartics_arb.json"
N = 42
N_HALF = 21


def all_quartic_orbits():
    records = {}
    for indices in combinations(range(N), 4):
        representative = eight.canonical_d42(indices)
        records[representative] = len(eight.d42_orbit(indices))
    if len(records) != 1440 or sum(records.values()) != comb(N, 4):
        raise AssertionError("D42 orbit partition failed")
    return records


def midpoint_float(interval):
    return float(str(interval).split(" +/- ")[0].strip().strip("[]"))


def reconstruct():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    ctx.prec = int(data["precision_bits"])
    atoms = data["atoms"]
    if (data["N"], data["n"], len(atoms)) != (42, 21, 45):
        raise AssertionError("unexpected eight-quartic frozen support")
    cosine, sine = pair_quartic.build_tables(N_HALF)
    base_atoms = [
        pair_quartic.build_atom(atom, N_HALF, cosine, sine)
        for atom in atoms
    ]
    shifted_atoms = [
        pair_quartic.build_atom({"a": atom["b"], "b": atom["a"]}, N_HALF, cosine, sine)
        for atom in atoms
    ]
    cache = {}

    def minor(indices, atom_index, atom):
        key = (atom_index, tuple(indices))
        if key not in cache:
            cache[key] = pair_quartic.principal_minor(indices, atom, N_HALF)
        return cache[key]

    quartics = [tuple(map(int, x)) for x in data["quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(45)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (
                minor(indices, j, base_atoms[j])
                + minor(indices, 45 + j, shifted_atoms[j])
            ) / 2
            for j in range(45)
        ]
        for indices in quartics
    ]
    degree8_rows = [
        [
            (
                run80.local_witness(indices, j, base_atoms[j], cache)
                + run80.local_witness(indices, 45 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(45)
        ]
        for indices in probes
    ]
    rows = pair_rows + quartic_rows + degree8_rows + [[arb(1) for _ in atoms]]
    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("the 45x45 exact-real moment matrix is not certified invertible")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(8)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    weights = [solution[j, 0] for j in range(45)]
    if not all(weight > 0 for weight in weights):
        raise AssertionError("the reconstructed eight-quartic ensemble is not positive")
    return raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics


def verify():
    raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics = reconstruct()
    target = run80.rational("1/533")
    orbit_map = all_quartic_orbits()
    records, strict, contains = [], [], []
    for representative, orbit_size in sorted(orbit_map.items()):
        value = sum(
            weights[j] * (
                minor(list(representative), j, base_atoms[j])
                + minor(list(representative), 45 + j, shifted_atoms[j])
            ) / 2
            for j in range(45)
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
        (contains if residual.contains(0) else strict).append(record)

    defining = {eight.canonical_d42(x) for x in quartics}
    if len(defining) != 8:
        raise AssertionError("expected eight distinct defining quartic D42 orbits")
    for representative in defining:
        row = next(x for x in records if tuple(x["representative"]) == representative)
        if not row["residual_contains_zero"]:
            raise AssertionError(f"defining quartic orbit failed: {representative}")
    if len(records) != 1440 or not strict:
        raise AssertionError("incomplete full quartic audit")

    ranked = sorted(strict, key=lambda x: abs(midpoint_float(x["residual_interval"])))
    closest = ranked[0]
    largest = max(strict, key=lambda x: abs(midpoint_float(x["residual_interval"])))
    largest_residual = run80.arb(largest["residual_interval"])
    abs_residual = largest_residual if largest_residual > 0 else -largest_residual

    result = {
        "schema": "eui_n42_eight_quartic_full_d42_audit_arb_v1",
        "status": "certified_full_quartic_audit_of_eight_quartic_partial_ensemble",
        "N": N,
        "group": "D_42",
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 45,
        "expanded_atom_count_after_one_site_symmetrization": 90,
        "all_90_physical_atoms_strictly_positive": True,
        "moment_matrix_determinant_interval": str(determinant),
        "quartic_subset_count": comb(N, 4),
        "quartic_orbit_count": len(records),
        "quartic_orbit_size_sum": sum(x["orbit_size"] for x in records),
        "quartic_target": "1/533",
        "orbits_whose_residual_interval_contains_zero": len(contains),
        "orbits_with_strict_certified_mismatch": len(strict),
        "eight_defining_quartic_orbits_rechecked": True,
        "closest_strict_mismatch_by_midpoint": closest,
        "largest_strict_mismatch_by_midpoint": largest,
        "candidate_specific_program_label_tv_lower_bound_interval": str(abs_residual / 2),
        "candidate_specific_chi_square_lower_bound_interval": str(abs_residual ** 2),
        "ranking_note": "Closest/largest are selected by interval midpoint; strict mismatch is certified by interval exclusion of zero.",
        "all_orbit_records": records,
        "scope": (
            "Complete 1,440-orbit quartic audit of the exact-real 45-base/90-labelled "
            "strictly-positive period-two ensemble. All discrepancy bounds are "
            "candidate-specific. This does not exclude other period-two measures "
            "or the full real cycle-exponential family and gives no Choi/diamond guarantee."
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
        "candidate_specific_program_label_tv_lower_bound": result["candidate_specific_program_label_tv_lower_bound_interval"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

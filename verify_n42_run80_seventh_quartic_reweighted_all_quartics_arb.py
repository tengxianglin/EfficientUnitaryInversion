#!/usr/bin/env python3
"""Full 1,440-orbit quartic audit of the seventh-orbit reweighted ensemble."""
import hashlib
import json
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb

import verify_n42_run80_seventh_quartic_reweighting_arb as reweight
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n42_run80_seventh_quartic_reweighted_all_quartics_arb.json"
N = 42


def all_quartic_orbits():
    records = {}
    for indices in combinations(range(N), 4):
        representative = reweight.canonical_d42(indices)
        records[representative] = len(reweight.d42_orbit(indices))
    if len(records) != 1440 or sum(records.values()) != comb(N, 4):
        raise AssertionError("D42 orbit partition failed")
    return records


def midpoint_float(interval):
    return float(str(interval).split(" +/- ")[0].strip().strip("[]"))


def verify():
    raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, probes, signs = reweight.reconstruct_and_solve()
    if not all(sign == "positive" for sign in signs):
        raise AssertionError("the seventh-orbit reweighting is not strictly positive")
    target = run80.rational("1/533")
    orbit_map = all_quartic_orbits()
    records = []
    strict = []
    contains = []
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
        (contains if residual.contains(0) else strict).append(record)

    defining = {reweight.canonical_d42(x) for x in quartics}
    if len(defining) != 7:
        raise AssertionError("expected seven distinct defining quartic D42 orbits")
    for representative in defining:
        row = next(x for x in records if tuple(x["representative"]) == representative)
        if not row["residual_contains_zero"]:
            raise AssertionError(f"defining quartic orbit failed: {representative}")
    if len(records) != 1440 or not strict:
        raise AssertionError("incomplete all-quartic audit")

    ranked = sorted(strict, key=lambda x: abs(midpoint_float(x["residual_interval"])))
    closest = ranked[0]
    largest = max(strict, key=lambda x: abs(midpoint_float(x["residual_interval"])))
    largest_residual = run80.arb(largest["residual_interval"])
    abs_residual = largest_residual if largest_residual > 0 else -largest_residual

    result = {
        "schema": "eui_n42_run80_seventh_reweighted_full_quartic_audit_arb_v1",
        "status": "certified_full_quartic_audit_of_seventh_reweighted_ensemble",
        "N": N,
        "group": "D_42",
        "precision_bits": 512,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 44,
        "expanded_atom_count_after_one_site_symmetrization": 88,
        "all_88_physical_atoms_strictly_positive": True,
        "reweighting_moment_matrix_determinant_interval": str(determinant),
        "quartic_subset_count": comb(N, 4),
        "quartic_orbit_count": len(records),
        "quartic_orbit_size_sum": sum(x["orbit_size"] for x in records),
        "quartic_target": "1/533",
        "orbits_whose_residual_interval_contains_zero": len(contains),
        "orbits_with_strict_certified_mismatch": len(strict),
        "seven_defining_quartic_orbits_rechecked": True,
        "closest_strict_mismatch_by_midpoint": closest,
        "largest_strict_mismatch_by_midpoint": largest,
        "candidate_specific_program_label_tv_lower_bound_interval": str(abs_residual / 2),
        "candidate_specific_chi_square_lower_bound_interval": str(abs_residual ** 2),
        "ranking_note": "Closest/largest are selected by interval midpoint; strict mismatch is certified by interval exclusion of zero.",
        "all_orbit_records": records,
        "scope": (
            "Complete 1,440-orbit quartic audit of the exact-real seventh-orbit "
            "reweighted 44-base/88-labelled strictly-positive period-two "
            "ensemble. All discrepancy bounds are candidate-specific. This "
            "does not exclude other period-two measures or the full real "
            "cycle-exponential family and gives no Choi/diamond guarantee."
        ),
    }
    (ROOT / "evidence").mkdir(exist_ok=True)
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

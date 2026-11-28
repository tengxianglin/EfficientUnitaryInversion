#!/usr/bin/env python3
"""512-bit full quartic D42 audit of the ten-quartic partial ensemble."""
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as pair_quartic
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80
import verify_n42_period_two_eight_quartic_six_degree8_ensemble_arb as previous
import verify_n42_period_two_ten_quartic_six_degree8_ensemble_arb as ten

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_all_quartics_arb.json"
N = 42
N_HALF = 21


def all_quartic_orbits():
    records = {}
    for indices in combinations(range(N), 4):
        representative = previous.canonical_d42(indices)
        records[representative] = len(previous.d42_orbit(indices))
    if len(records) != 1440 or sum(records.values()) != comb(N, 4):
        raise AssertionError("D42 orbit partition failed")
    return records


def midpoint_float(interval):
    return float(str(interval).split(" +/- ")[0].strip().strip("[]"))


def reconstruct():
    return ten.reconstruct()


def verify():
    (
        raw, data, base_atoms, shifted_atoms, weights, determinant,
        minor, quartics, weight_sum
    ) = reconstruct()

    def sym_minor(indices):
        return sum(
            weights[j] * (
                minor(indices, j, base_atoms[j])
                + minor(indices, 47 + j, shifted_atoms[j])
            ) / 2
            for j in range(47)
        )

    pair_target = run80.rational("-1/41")
    pair_count = 0
    max_pair_radius = arb(0)
    for indices in combinations(range(N), 2):
        residual = sym_minor(list(indices)) - pair_target
        if not residual.contains(0):
            raise AssertionError(f"pair coordinate {indices} misses -1/41: {residual}")
        if residual.rad() > max_pair_radius:
            max_pair_radius = residual.rad()
        pair_count += 1
    if pair_count != comb(N, 2):
        raise AssertionError("did not verify all 861 pair coordinates")

    orbit_map = all_quartic_orbits()
    defining = {previous.canonical_d42(x) for x in quartics}
    if len(defining) != 10:
        raise AssertionError("expected exactly ten defining quartic D42 orbits")
    defining_coordinate_count = sum(orbit_map[x] for x in defining)
    if defining_coordinate_count != 609:
        raise AssertionError(f"unexpected defining quartic coordinate count: {defining_coordinate_count}")

    records, strict, contains = [], [], []
    target = run80.rational("1/533")
    for representative, orbit_size in sorted(orbit_map.items()):
        value = sym_minor(list(representative))
        residual = value - target
        record = {
            "representative": list(representative),
            "orbit_size": orbit_size,
            "moment_interval": str(value),
            "residual_interval": str(residual),
            "residual_interval_contains_zero": bool(residual.contains(0)),
        }
        records.append(record)
        (contains if residual.contains(0) else strict).append(record)

    for representative in defining:
        row = next(x for x in records if tuple(x["representative"]) == representative)
        if not row["residual_interval_contains_zero"]:
            raise AssertionError(f"defining quartic orbit failed: {representative}")

    inconclusive = [
        x for x in contains
        if tuple(x["representative"]) not in defining
    ]
    if len(contains) != 10 or inconclusive:
        raise AssertionError("a nondefining quartic orbit is not strictly separated from the target")
    if len(records) != 1440 or len(strict) + len(contains) != 1440:
        raise AssertionError("incomplete full quartic orbit audit")

    ranked = sorted(strict, key=lambda x: abs(midpoint_float(x["residual_interval"])))
    closest = ranked[0] if ranked else None
    largest = max(strict, key=lambda x: abs(midpoint_float(x["residual_interval"]))) if strict else None
    tv_lower = None
    chi_square_lower = None
    if largest is not None:
        largest_residual = run80.arb(largest["residual_interval"])
        abs_residual = largest_residual if largest_residual > 0 else -largest_residual
        tv_lower = str(abs_residual / 2)
        chi_square_lower = str(abs_residual ** 2)

    min_index = min(range(47), key=lambda j: float(weights[j]))
    max_index = max(range(47), key=lambda j: float(weights[j]))
    result = {
        "schema": "eui_n42_ten_quartic_full_d42_audit_arb_v1",
        "status": "certified_full_quartic_orbit_audit_of_ten_quartic_partial_ensemble",
        "N": N,
        "group": "D_42",
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 47,
        "expanded_atom_count_after_one_site_symmetrization": 94,
        "all_94_physical_couplings_strictly_positive": True,
        "moment_matrix_determinant_interval": str(determinant),
        "all_47_defining_equations_interval_verified": True,
        "weight_sum_interval": str(weight_sum),
        "minimum_weight_interval": str(weights[min_index]),
        "maximum_weight_interval": str(weights[max_index]),
        "pair_coordinate_count": pair_count,
        "all_861_pair_coordinates_interval_verified": True,
        "pair_target_Q": "-1/41",
        "quartic_subset_count": comb(N, 4),
        "quartic_orbit_count": len(records),
        "quartic_orbit_size_sum": sum(x["orbit_size"] for x in records),
        "defining_quartic_orbit_count": len(defining),
        "defining_quartic_coordinate_count": defining_coordinate_count,
        "quartic_target": "1/533",
        "orbits_whose_residual_interval_contains_zero": len(contains),
        "orbits_with_strict_certified_mismatch": len(strict),
        "nondefining_orbits_inconclusive_at_512_bits": len(inconclusive),
        "defining_quartic_orbits_rechecked": True,
        "closest_strict_mismatch_by_midpoint": closest,
        "largest_strict_mismatch_by_midpoint": largest,
        "candidate_specific_program_label_tv_lower_bound_interval": tv_lower,
        "candidate_specific_chi_square_lower_bound_interval": chi_square_lower,
        "ranking_note": "Closest/largest are selected by interval midpoint. A nondefining interval containing zero is reported as inconclusive, not as an exact match.",
        "all_orbit_records": records,
        "scope": (
            "Complete 1,440-orbit D42 audit of all 111,930 quartets for the exact-real "
            "47-base/94-labelled strictly-positive period-two ensemble. One representative "
            "per orbit suffices because the ensemble is D42-invariant. This does not exclude "
            "other period-two measures or the full real cycle-exponential family and gives "
            "no Choi/diamond guarantee."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "pair_coordinates": pair_count,
        "quartic_subsets": result["quartic_subset_count"],
        "quartic_orbits": len(records),
        "quartic_orbit_size_sum": result["quartic_orbit_size_sum"],
        "defining_quartic_coordinates": defining_coordinate_count,
        "intervals_containing_zero": len(contains),
        "strict_mismatches": len(strict),
        "nondefining_inconclusive": len(inconclusive),
        "closest_strict_mismatch": closest,
        "largest_strict_mismatch": largest,
        "candidate_specific_program_label_tv_lower_bound": tv_lower,
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

#!/usr/bin/env python3
"""Optimal fourth-harmonic chi-square certificate for the Run-86 12-orbit law."""
import hashlib
import json
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, fmpq, ctx

import verify_n42_period_two_twelve_quartic_six_degree8_ensemble_arb as pair_audit
import verify_n42_period_two_twelve_quartic_six_degree8_all_quartics_arb as quartic_audit

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_all_quartics_arb.json"
OUTPUT = ROOT / "evidence/n42_run86_optimal_quartic_chi_square_arb.json"
N = 42
LAMBDA4 = fmpq(21888, 19721)


def orbit_lookup(records):
    lookup = {}
    for record in records:
        representative = tuple(record["representative"])
        for sign in (1, -1):
            for shift in range(N):
                image = tuple(sorted((sign * x + shift) % N for x in representative))
                old = lookup.setdefault(image, representative)
                if old != representative:
                    raise AssertionError("quartic D42 orbits overlap")
    if len(lookup) != comb(N, 4):
        raise AssertionError("D42 orbit map does not cover all quartets")
    return lookup


def verify_down_relations(records):
    residual_by_rep = {
        tuple(record["representative"]): arb(record["residual_interval"])
        for record in records
    }
    lookup = orbit_lookup(records)
    checked = 0
    for triple in combinations(range(N), 3):
        total = arb(0)
        triple_set = set(triple)
        for i in range(N):
            if i in triple_set:
                continue
            quartet = tuple(sorted((*triple, i)))
            total += residual_by_rep[lookup[quartet]]
        if not total.contains(0):
            raise AssertionError(f"D4 down relation fails at {triple}: {total}")
        checked += 1
    if checked != comb(N, 3):
        raise AssertionError("incorrect number of D4 down relations")
    return checked


def balanced_slice_moment(order):
    if order % 2:
        return fmpq(0)
    value = fmpq(1)
    for j in range(1, order // 2 + 1):
        value *= fmpq(-(2 * j - 1), N - (2 * j - 1))
    return value


def exact_lambda_hierarchy():
    hierarchy = []
    moments4 = None
    for degree in (0, 2, 4, 6, 8):
        moments = [balanced_slice_moment(2 * j) for j in range(degree + 1)]
        finite_difference = sum(
            (fmpq((-1) ** j * comb(degree, j)) * moments[j] for j in range(degree + 1)),
            fmpq(0),
        )
        closed_form = fmpq(
            4 ** degree * comb(N - 2 * degree, 21 - degree),
            comb(N, 21),
        )
        if finite_difference != closed_form:
            raise AssertionError(f"harmonic eigenvalue mismatch at degree {degree}")
        hierarchy.append({"degree": degree, "eigenvalue": str(closed_form)})
        if degree == 4:
            moments4 = moments
            if finite_difference != LAMBDA4:
                raise AssertionError(f"unexpected lambda_4: {finite_difference}")
    return moments4, hierarchy


def verify():
    pair_audit.verify()
    quartic_audit.verify()

    data = json.loads(INPUT.read_text())
    ctx.prec = 512
    if data["precision_bits"] != 512:
        raise AssertionError("expected a 512-bit full quartic audit")
    if data["quartic_orbit_count"] != 1440 or data["quartic_subset_count"] != comb(N, 4):
        raise AssertionError("the full quartic audit is incomplete")
    if data["defining_quartic_orbit_count"] != 12:
        raise AssertionError("expected twelve defining quartic orbits")
    if data["orbits_whose_residual_interval_contains_zero"] != 12:
        raise AssertionError("unexpected number of zero-containing quartic intervals")
    if data["orbits_with_strict_certified_mismatch"] != 1428:
        raise AssertionError("unexpected number of strict quartic mismatches")
    if data["nondefining_orbits_inconclusive_at_512_bits"] != 0:
        raise AssertionError("a nondefining quartic interval is inconclusive")

    moments4, hierarchy = exact_lambda_hierarchy()
    down_relations = verify_down_relations(data["all_orbit_records"])

    residual_norm2 = arb(0)
    for record in data["all_orbit_records"]:
        residual = arb(record["residual_interval"])
        residual_norm2 += record["orbit_size"] * residual * residual
    if not (residual_norm2 > 0):
        raise AssertionError("quartic residual norm is not strictly positive")

    chi_square_lower_bound = residual_norm2 / arb(LAMBDA4)
    if not (chi_square_lower_bound > 0):
        raise AssertionError("optimal quartic chi-square bound is not positive")

    largest = data["largest_strict_mismatch_by_midpoint"]
    largest_residual = arb(largest["residual_interval"])
    if not (abs(largest_residual) > arb("0.0056")):
        raise AssertionError("largest quartic residual did not exceed the expected certified threshold")
    program_label_tv_lower_bound = abs(largest_residual) / 2

    d = comb(N, 21)
    frame_potential_target = arb(fmpq(4, d))
    frame_potential_lower_bound = frame_potential_target * (1 + chi_square_lower_bound)

    result = {
        "schema": "eui_n42_run86_optimal_quartic_chi_square_arb_v1",
        "status": "run86_optimal_fourth_harmonic_chi_square_certified",
        "N": N,
        "n": 21,
        "group": "D_42",
        "precision_bits": ctx.prec,
        "pair_target": "-1/41",
        "quartic_target": "1/533",
        "pair_coordinates_recomputed": comb(N, 2),
        "quartic_subset_count": comb(N, 4),
        "quartic_orbit_count": data["quartic_orbit_count"],
        "quartic_orbit_size_sum": data["quartic_orbit_size_sum"],
        "defining_quartic_orbits": 12,
        "strict_mismatch_orbits": 1428,
        "down_operator": "D_4[a]_J = sum_{i notin J} a_{J union {i}}",
        "all_triple_down_relations_interval_contain_zero": True,
        "triple_down_relations_checked": down_relations,
        "balanced_slice_moments_order_0_to_8": [str(x) for x in moments4],
        "quartic_gram_harmonic_eigenvalue_exact": str(LAMBDA4),
        "balanced_slice_harmonic_eigenvalue_hierarchy_even_degrees_0_to_8": hierarchy,
        "quartic_residual_l2_squared_interval": str(residual_norm2),
        "optimal_quartic_chi_square_lower_bound_interval": str(chi_square_lower_bound),
        "largest_quartic_witness": largest,
        "program_label_tv_lower_bound_interval": str(program_label_tv_lower_bound),
        "program_label_tv_lower_bound_scope": "This is a candidate-specific lower bound for the complement-folded program-label distribution, not Choi trace distance or diamond distance.",
        "frame_potential_target_interval": str(frame_potential_target),
        "frame_potential_lower_bound_interval": str(frame_potential_lower_bound),
        "full_quartic_audit_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        "optimality_scope": (
            "Because the pair moments are exact, the fourth-order residual lies in ker(D_4). "
            "The balanced-slice quartic Gram kernel acts as lambda_4=21888/19721 on this "
            "subspace. Thus residual_norm2/lambda_4 is the exact optimal Cauchy-Schwarz "
            "chi-square lower bound obtainable from all fourth-order character moments. "
            "It is not the full chi-square unless higher harmonic discrepancies vanish."
        ),
        "scope": (
            "Candidate-specific for the frozen 49-base/98-labelled period-two ensemble. "
            "It does not exclude another period-two measure or the general continuous "
            "cycle-exponential family. No Choi or diamond-distance claim is made."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "quartic_residual_l2_squared_interval": result["quartic_residual_l2_squared_interval"],
        "lambda4_exact": result["quartic_gram_harmonic_eigenvalue_exact"],
        "optimal_quartic_chi_square_lower_bound_interval": result["optimal_quartic_chi_square_lower_bound_interval"],
        "program_label_tv_lower_bound_interval": result["program_label_tv_lower_bound_interval"],
        "frame_potential_lower_bound_interval": result["frame_potential_lower_bound_interval"],
        "down_relations_checked": down_relations,
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

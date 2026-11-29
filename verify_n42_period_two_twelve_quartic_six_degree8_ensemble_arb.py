#!/usr/bin/env python3
"""512-bit Arb exact-real certificate for the twelve-quartic N=42 ensemble."""
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as pair_quartic
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80
import verify_n42_period_two_eight_quartic_six_degree8_ensemble_arb as orbit_tools
import verify_n42_period_two_eleven_quartic_six_degree8_ensemble_arb as eleven

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_atoms.json"
DISCOVERY = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_discovery.json"
OUTPUT = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_ensemble_arb.json"
N, N_HALF = 42, 21
NEW_QUARTIC = (0, 4, 12, 32)
EXPECTED_QUARTICS = eleven.EXPECTED_QUARTICS + [NEW_QUARTIC]


def reconstruct():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    discovery = json.loads(DISCOVERY.read_text())
    if discovery["atom_input_sha256"] != hashlib.sha256(raw).hexdigest():
        raise AssertionError("discovery record does not bind the frozen atom input")
    if discovery["support_size"] != 49 or discovery["selected_seed"] not in discovery["screening_seeds"]:
        raise AssertionError("unexpected deterministic discovery metadata")
    ctx.prec = int(data["precision_bits"])
    if ctx.prec != 512:
        raise AssertionError(f"expected 512-bit Arb precision, got {ctx.prec}")
    atoms = data["atoms"]
    if (data["N"], data["n"], len(atoms)) != (42, 21, 49):
        raise AssertionError("unexpected twelve-quartic support dimensions")
    exact_pairs = [(Fraction(x["a"]), Fraction(x["b"])) for x in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all period-two couplings must be strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 49:
        raise AssertionError("duplicate base atoms modulo one-site translation")

    quartics = [tuple(map(int, x)) for x in data["quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if quartics != EXPECTED_QUARTICS:
        raise AssertionError("the twelve defining quartic representatives changed")
    if len({orbit_tools.canonical_d42(x) for x in quartics}) != 12:
        raise AssertionError("the twelve quartic representatives are not distinct D42 orbits")
    if sum(len(orbit_tools.d42_orbit(x)) for x in quartics) != 777:
        raise AssertionError("unexpected total coordinate count in twelve quartic orbits")
    if probes != run80.PROBES or len(probes) != 6:
        raise AssertionError("the six degree-eight harmonic probes changed")

    cosine, sine = pair_quartic.build_tables(N_HALF)
    base_atoms = [pair_quartic.build_atom(atom, N_HALF, cosine, sine) for atom in atoms]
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

    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(49)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (minor(indices, j, base_atoms[j]) + minor(indices, 49 + j, shifted_atoms[j])) / 2
            for j in range(49)
        ]
        for indices in quartics
    ]
    degree8_rows = [
        [
            (
                run80.local_witness(indices, j, base_atoms[j], cache)
                + run80.local_witness(indices, 49 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(49)
        ]
        for indices in probes
    ]
    rows = pair_rows + quartic_rows + degree8_rows + [[arb(1) for _ in atoms]]
    if len(rows) != 49 or any(len(row) != 49 for row in rows):
        raise AssertionError("the exact-real moment system must be 49 by 49")
    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("the 49x49 exact-real moment matrix is not certified invertible")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(12)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    residual = matrix * solution - rhs
    if not all(residual[i, 0].contains(0) for i in range(49)):
        raise AssertionError("one of the 49 defining equations failed interval verification")
    weights = [solution[j, 0] for j in range(49)]
    if not all(weight > 0 for weight in weights):
        raise AssertionError("the exact-real ensemble is not strictly positive")
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("the exact-real weights do not sum to one")
    return raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, weight_sum, degree8_rows


def verify():
    raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, weight_sum, degree8_rows = reconstruct()

    def sym_minor(indices):
        return sum(
            weights[j] * (
                minor(indices, j, base_atoms[j])
                + minor(indices, 49 + j, shifted_atoms[j])
            ) / 2
            for j in range(49)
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
    if pair_count != comb(N, 2) or pair_count != 861:
        raise AssertionError("did not verify all 861 pair coordinates")

    quartic_target = run80.rational("1/533")
    quartic_records = []
    quartic_coordinate_count = 0
    for representative in quartics:
        orbit = sorted(orbit_tools.d42_orbit(representative))
        for indices in orbit:
            residual = sym_minor(list(indices)) - quartic_target
            if not residual.contains(0):
                raise AssertionError(f"quartic D42 image {indices} misses 1/533: {residual}")
        quartic_coordinate_count += len(orbit)
        quartic_records.append({
            "representative": list(representative),
            "canonical_D42_representative": list(orbit_tools.canonical_d42(representative)),
            "orbit_size": len(orbit),
        })
    if quartic_coordinate_count != 777:
        raise AssertionError(f"did not verify all 777 quartic coordinates: {quartic_coordinate_count}")

    degree8_records = []
    for probe, row in zip(data["degree8_harmonic_witnesses"], degree8_rows):
        mean = sum(weights[j] * row[j] for j in range(49))
        if not mean.contains(0):
            raise AssertionError(f"degree-eight harmonic probe {probe} misses zero: {mean}")
        degree8_records.append({
            "representative": probe,
            "orbit_size": len(orbit_tools.d42_orbit(probe)),
            "expectation_interval": str(mean),
        })

    min_index = min(range(49), key=lambda j: float(weights[j]))
    max_index = max(range(49), key=lambda j: float(weights[j]))
    result = {
        "schema": "eui_n42_period_two_twelve_quartic_six_degree8_ensemble_arb_v1",
        "status": "certified_N42_positive_twelve_quartic_six_degree8_partial_ensemble",
        "N": N,
        "n": N_HALF,
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 49,
        "expanded_atom_count_after_one_site_symmetrization": 98,
        "all_98_physical_couplings_strictly_positive": True,
        "moment_matrix_determinant_interval": str(determinant),
        "minimum_weight": str(weights[min_index]),
        "minimum_weight_index": min_index,
        "maximum_weight": str(weights[max_index]),
        "weight_sum_interval": str(weight_sum),
        "weights": [str(weight) for weight in weights],
        "all_49_defining_equations_verified": True,
        "all_unordered_pair_coordinates_certified": pair_count,
        "pair_target_Q": "-1/41",
        "quartic_target": "1/533",
        "quartic_D42_orbits_certified": len(quartic_records),
        "quartic_coordinates_certified": quartic_coordinate_count,
        "quartic_orbits": quartic_records,
        "degree8_harmonic_orbits_certified": len(degree8_records),
        "degree8_harmonic_orbits": degree8_records,
        "max_pair_residual_radius": str(max_pair_radius),
        "one_site_symmetrization": "Each base atom (a,b) and its translate (b,a) receive equal half mass.",
        "discovery": data["discovery"],
        "scope": (
            "Exact-real positive ensemble on 98 strictly-positive physical period-two atoms "
            "matching all 861 pair coordinates, twelve complete quartic D42 orbits (777 "
            "coordinates), and six degree-eight harmonic probes. Not a complete quartic, "
            "degree-eight, or all-even-moment design; no Choi/diamond guarantee."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "base_atoms": 49,
        "expanded_atoms": 98,
        "determinant": result["moment_matrix_determinant_interval"],
        "minimum_weight": result["minimum_weight"],
        "pair_coordinates": pair_count,
        "quartic_orbits": len(quartic_records),
        "quartic_coordinates": quartic_coordinate_count,
        "degree8_harmonic_orbits": len(degree8_records),
        "weight_sum": result["weight_sum_interval"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

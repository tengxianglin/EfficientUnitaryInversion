#!/usr/bin/env python3
"""512-bit Arb certificate for the N=42 ten-quartic partial ensemble."""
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
import verify_n42_period_two_nine_quartic_six_degree8_ensemble_arb as nine

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_ensemble_arb.json"
N = 42
N_HALF = 21
NEW_QUARTIC = (0, 1, 10, 12)
EXPECTED_QUARTICS = nine.EXPECTED_QUARTICS + [NEW_QUARTIC]



def reconstruct():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    ctx.prec = int(data["precision_bits"])
    if ctx.prec != 512:
        raise AssertionError(f"expected 512-bit Arb precision, got {ctx.prec}")
    atoms = data["atoms"]
    discovery_path = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_discovery.json"
    discovery = json.loads(discovery_path.read_text())
    if discovery["atom_input_sha256"] != hashlib.sha256(raw).hexdigest():
        raise AssertionError("discovery record does not bind the frozen atom input")
    if discovery["selected_seed"] != 2026112915 or discovery["support_size"] != 47:
        raise AssertionError("unexpected conditioning-screen discovery record")
    if (data["N"], data["n"], len(atoms)) != (42, 21, 47):
        raise AssertionError("unexpected ten-quartic frozen support")
    exact_pairs = [(Fraction(x["a"]), Fraction(x["b"])) for x in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all period-two couplings must be strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 47:
        raise AssertionError("duplicate base atoms modulo one-site translation")

    quartics = [tuple(map(int, x)) for x in data["quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if quartics != EXPECTED_QUARTICS or len({previous.canonical_d42(x) for x in quartics}) != 10:
        raise AssertionError("the ten defining quartic D42 orbits changed")
    if probes != run80.PROBES or len(probes) != 6:
        raise AssertionError("the six degree-eight harmonic probes changed")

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

    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(47)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (
                minor(indices, j, base_atoms[j])
                + minor(indices, 47 + j, shifted_atoms[j])
            ) / 2
            for j in range(47)
        ]
        for indices in quartics
    ]
    degree8_rows = [
        [
            (
                run80.local_witness(indices, j, base_atoms[j], cache)
                + run80.local_witness(indices, 47 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(47)
        ]
        for indices in probes
    ]
    rows = pair_rows + quartic_rows + degree8_rows + [[arb(1) for _ in atoms]]
    if len(rows) != 47 or any(len(row) != 47 for row in rows):
        raise AssertionError("the exact-real moment system must be 47 by 47")
    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("the 47x47 exact-real moment matrix is not certified invertible")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(10)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    equation_residual = matrix * solution - rhs
    if not all(equation_residual[i, 0].contains(0) for i in range(47)):
        raise AssertionError("one of the 47 defining equations failed interval verification")
    weights = [solution[j, 0] for j in range(47)]
    if not all(weight > 0 for weight in weights):
        raise AssertionError("the reconstructed exact-real ensemble is not strictly positive")
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("the exact-real weights do not sum to one")
    return raw, data, base_atoms, shifted_atoms, weights, determinant, minor, quartics, weight_sum

def verify():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    discovery_path = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_discovery.json"
    discovery = json.loads(discovery_path.read_text())
    if discovery["atom_input_sha256"] != hashlib.sha256(raw).hexdigest():
        raise AssertionError("discovery record does not bind the frozen atom input")
    if discovery["selected_seed"] != 2026112915 or discovery["support_size"] != 47:
        raise AssertionError("unexpected conditioning-screen discovery record")
    ctx.prec = int(data["precision_bits"])
    if ctx.prec != 512:
        raise AssertionError(f"expected 512-bit Arb precision, got {ctx.prec}")
    if (data["N"], data["n"], len(data["atoms"])) != (42, 21, 47):
        raise AssertionError("unexpected ten-quartic support dimensions")

    atoms = data["atoms"]
    exact_pairs = [(Fraction(x["a"]), Fraction(x["b"])) for x in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all period-two couplings must be strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 47:
        raise AssertionError("duplicate base atoms modulo one-site translation")

    quartics = [tuple(map(int, x)) for x in data["quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if quartics != EXPECTED_QUARTICS or len({previous.canonical_d42(x) for x in quartics}) != 10:
        raise AssertionError("the ten quartic D42 representatives changed")
    if probes != run80.PROBES or len(probes) != 6:
        raise AssertionError("the six degree-eight harmonic probes changed")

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

    pair_rows = [
        [base_atoms[j]["features"][i] for j in range(47)]
        for i in range(30)
    ]
    quartic_rows = [
        [
            (
                minor(indices, j, base_atoms[j])
                + minor(indices, 47 + j, shifted_atoms[j])
            ) / 2
            for j in range(47)
        ]
        for indices in quartics
    ]
    degree8_rows = [
        [
            (
                run80.local_witness(indices, j, base_atoms[j], cache)
                + run80.local_witness(indices, 47 + j, shifted_atoms[j], cache)
            ) / 2
            for j in range(47)
        ]
        for indices in probes
    ]
    rows = pair_rows + quartic_rows + degree8_rows + [[arb(1) for _ in atoms]]
    if len(rows) != 47 or any(len(row) != 47 for row in rows):
        raise AssertionError("the exact-real moment system must be 47 by 47")

    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("512-bit Arb does not certify the 47x47 determinant")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(10)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    residual = matrix * solution - rhs
    if not all(residual[i, 0].contains(0) for i in range(47)):
        raise AssertionError("one of the 47 defining equations failed")
    weights = [solution[j, 0] for j in range(47)]
    if not all(weight > 0 for weight in weights):
        raise AssertionError("an exact-real ensemble weight is not strictly positive")
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("the exact-real weights do not sum to one")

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
        interval = sym_minor(list(indices)) - pair_target
        if not interval.contains(0):
            raise AssertionError(f"pair {indices} misses -1/41: {interval}")
        if interval.rad() > max_pair_radius:
            max_pair_radius = interval.rad()
        pair_count += 1
    if pair_count != comb(N, 2):
        raise AssertionError("did not verify all 861 pair coordinates")

    quartic_target = run80.rational("1/533")
    quartic_records = []
    quartic_coordinate_count = 0
    for representative in quartics:
        orbit = sorted(previous.d42_orbit(representative))
        for indices in orbit:
            interval = sym_minor(list(indices)) - quartic_target
            if not interval.contains(0):
                raise AssertionError(f"quartic D42 image {indices} misses 1/533: {interval}")
        quartic_coordinate_count += len(orbit)
        quartic_records.append({
            "representative": list(representative),
            "canonical_D42_representative": list(previous.canonical_d42(representative)),
            "orbit_size": len(orbit),
        })
    if quartic_coordinate_count != 609:
        raise AssertionError(f"did not verify all 609 quartic coordinates: {quartic_coordinate_count}")

    degree8_records = []
    for probe, row in zip(probes, degree8_rows):
        mean = sum(weights[j] * row[j] for j in range(47))
        if not mean.contains(0):
            raise AssertionError(f"degree-eight harmonic probe {probe} misses zero: {mean}")
        degree8_records.append({
            "representative": list(probe),
            "orbit_size": len(previous.d42_orbit(probe)),
            "expectation_interval": str(mean),
        })

    min_index = min(range(47), key=lambda j: float(weights[j]))
    max_index = max(range(47), key=lambda j: float(weights[j]))
    result = {
        "schema": "eui_n42_period_two_ten_quartic_six_degree8_ensemble_arb_v1",
        "status": "certified_N42_positive_ten_quartic_six_degree8_partial_ensemble",
        "N": N,
        "n": N_HALF,
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 47,
        "expanded_atom_count_after_one_site_symmetrization": 94,
        "all_94_physical_couplings_strictly_positive": True,
        "moment_matrix_determinant_interval": str(determinant),
        "minimum_weight": str(weights[min_index]),
        "minimum_weight_index": min_index,
        "maximum_weight": str(weights[max_index]),
        "weight_sum_interval": str(weight_sum),
        "weights": [str(weight) for weight in weights],
        "all_47_defining_equations_verified": True,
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
            "Exact-real positive ensemble on 94 strictly-positive physical period-two atoms "
            "matching all 861 pair coordinates, ten complete quartic D42 orbits (609 "
            "coordinates), and six degree-eight harmonic D42 orbits. Not a complete quartic, "
            "degree-eight, or all-even-moment design; no Choi/diamond guarantee."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "base_atoms": 47,
        "expanded_atoms": 94,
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

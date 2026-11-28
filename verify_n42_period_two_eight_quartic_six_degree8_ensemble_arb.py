#!/usr/bin/env python3
"""512-bit Arb certificate for the N=42 eight-quartic partial ensemble."""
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
INPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_ensemble_arb.json"
N = 42
N_HALF = 21
EXPECTED_QUARTICS = [
    (0, 1, 2, 3),
    (0, 3, 10, 15),
    (0, 2, 4, 6),
    (0, 10, 20, 30),
    (0, 2, 21, 23),
    (6, 13, 14, 30),
    (0, 1, 8, 12),
    (0, 6, 17, 31),
]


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


def verify():
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    ctx.prec = int(data["precision_bits"])
    if (data["N"], data["n"], len(data["atoms"])) != (42, 21, 45):
        raise AssertionError("unexpected eight-quartic support dimensions")
    atoms = data["atoms"]
    exact_pairs = [(Fraction(x["a"]), Fraction(x["b"])) for x in atoms]
    if not all(a > 0 and b > 0 for a, b in exact_pairs):
        raise AssertionError("all period-two couplings must be strictly positive")
    if len({tuple(sorted(pair)) for pair in exact_pairs}) != 45:
        raise AssertionError("duplicate base atoms modulo one-site translation")

    quartics = [tuple(map(int, x)) for x in data["quartic_witnesses"]]
    probes = [tuple(map(int, x)) for x in data["degree8_harmonic_witnesses"]]
    if quartics != EXPECTED_QUARTICS or len(set(canonical_d42(x) for x in quartics)) != 8:
        raise AssertionError("the eight quartic D42 representatives changed")
    if probes != run80.PROBES:
        raise AssertionError("the six degree-eight harmonic probes changed")
    orbit_sizes = [len(d42_orbit(x)) for x in quartics]
    if sum(orbit_sizes) != 441:
        raise AssertionError(f"unexpected total quartic D42 coordinate count: {orbit_sizes}")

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
    if len(rows) != 45 or any(len(row) != 45 for row in rows):
        raise AssertionError("the exact-real moment system must be 45 by 45")

    matrix = arb_mat(rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError("512-bit Arb does not certify the 45x45 determinant")
    rhs = arb_mat(
        [[run80.rational("-1/41")] for _ in range(30)]
        + [[run80.rational("1/533")] for _ in range(8)]
        + [[arb(0)] for _ in range(6)]
        + [[arb(1)]]
    )
    solution = matrix.solve(rhs)
    weights = [solution[j, 0] for j in range(45)]
    residual = matrix * solution - rhs
    if not all(residual[i, 0].contains(0) for i in range(45)):
        raise AssertionError("one of the 45 defining equations failed")
    if not all(weight > 0 for weight in weights):
        raise AssertionError("an exact-real ensemble weight is not strictly positive")

    escape_index = data.get("escape_atom_index")
    escape_weight = None
    if escape_index is not None:
        escape_index = int(escape_index)
        if not (weights[escape_index] > 0):
            raise AssertionError("the retained Run-79 escape atom has nonpositive weight")
        escape_weight = str(weights[escape_index])
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("the exact-real weights do not sum to one")

    def sym_minor(indices):
        return sum(
            weights[j] * (
                minor(indices, j, base_atoms[j])
                + minor(indices, 45 + j, shifted_atoms[j])
            ) / 2
            for j in range(45)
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
        orbit = sorted(d42_orbit(representative))
        values = []
        for indices in orbit:
            interval = sym_minor(list(indices)) - quartic_target
            if not interval.contains(0):
                raise AssertionError(f"quartic D42 image {indices} misses 1/533: {interval}")
            values.append(interval + quartic_target)
        quartic_coordinate_count += len(orbit)
        quartic_records.append({
            "representative": list(representative),
            "canonical_D42_representative": list(canonical_d42(representative)),
            "orbit_size": len(orbit),
            "first_moment_interval": str(values[0]),
            "last_moment_interval": str(values[-1]),
        })
    if quartic_coordinate_count != 441:
        raise AssertionError("did not verify all 441 quartic coordinates in eight D42 orbits")

    degree8_records = []
    for probe, row in zip(probes, degree8_rows):
        mean = sum(
            weights[j] * row[j] for j in range(45)
        )
        if not mean.contains(0):
            raise AssertionError(f"degree-eight harmonic probe {probe} misses zero: {mean}")
        degree8_records.append({
            "representative": list(probe),
            "orbit_size": len(d42_orbit(probe)),
            "expectation_interval": str(mean),
        })

    min_index = min(range(45), key=lambda j: float(weights[j]))
    max_index = max(range(45), key=lambda j: float(weights[j]))
    result = {
        "schema": "eui_n42_period_two_eight_quartic_six_degree8_ensemble_arb_v1",
        "status": "certified_N42_positive_eight_quartic_six_degree8_partial_ensemble",
        "N": N,
        "n": N_HALF,
        "precision_bits": ctx.prec,
        "atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 45,
        "expanded_atom_count_after_one_site_symmetrization": 90,
        "all_90_physical_couplings_strictly_positive": True,
        "escape_atom_index": escape_index,
        "escape_atom_weight_interval": escape_weight,
        "escape_atom_weight_floor": None,
        "moment_matrix_determinant_interval": str(determinant),
        "minimum_weight": str(weights[min_index]),
        "minimum_weight_index": min_index,
        "maximum_weight": str(weights[max_index]),
        "weight_sum_interval": str(weight_sum),
        "weights": [str(weight) for weight in weights],
        "all_defining_equations_verified": True,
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
            "Exact-real positive ensemble on 90 strictly-positive physical "
            "period-two atoms matching all 861 pair coordinates, eight complete "
            "quartic D42 orbits (483 coordinates), and six degree-eight "
            "harmonic D42 orbits. Not a complete quartic, degree-eight, or "
            "all-even-moment design; no Choi/diamond guarantee."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "base_atoms": 45,
        "expanded_atoms": 90,
        "determinant": result["moment_matrix_determinant_interval"],
        "minimum_weight": result["minimum_weight"],
        "escape_weight": result["escape_atom_weight_interval"],
        "pair_coordinates": pair_count,
        "quartic_orbits": len(quartic_records),
        "quartic_coordinates": quartic_coordinate_count,
        "degree8_harmonic_orbits": len(degree8_records),
        "weight_sum": result["weight_sum_interval"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

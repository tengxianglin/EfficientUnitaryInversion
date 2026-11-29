#!/usr/bin/env python3
"""512-bit Arb certificate for the complete N=12 physical cycle ensemble.

The 35 frozen decimal coupling vectors are exact rationals. The verifier
recomputes all atom exponentials, solves the unique 35x35 moment system, proves
strict positivity of every exact-real weight, and audits all D12 pair,
quartic, and sixth-order orbit moments. The exact incidence identities and
complementary-minor theorem then cover all 2048 even subsets.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n12_positive_cycle_ensemble_atoms.json"
OUTPUT = ROOT / "evidence/n12_positive_cycle_ensemble_arb.json"
N = 12
PAIR_TARGET = Fraction(-1, 11)
QUARTIC_TARGET = Fraction(1, 33)
SIXTH_TARGET = Fraction(-5, 231)

FREE_QUARTIC_REPS = [
    (0, 1, 3, 10), (0, 1, 4, 5), (0, 1, 4, 6), (0, 1, 4, 7),
    (0, 1, 4, 9), (0, 1, 5, 6), (0, 1, 5, 7), (0, 1, 5, 8),
    (0, 1, 6, 7), (0, 2, 4, 6), (0, 2, 4, 7), (0, 2, 4, 8),
    (0, 2, 5, 7), (0, 2, 5, 8), (0, 2, 5, 9), (0, 2, 6, 8),
    (0, 3, 6, 9),
]
FREE_SIXTH_REPS = [
    (0, 1, 2, 5, 7, 9), (0, 1, 2, 6, 7, 8),
    (0, 1, 3, 4, 6, 9), (0, 1, 3, 4, 7, 9),
    (0, 1, 3, 5, 7, 9), (0, 1, 3, 5, 7, 10),
    (0, 1, 3, 5, 8, 9), (0, 1, 3, 5, 8, 10),
    (0, 1, 3, 6, 7, 9), (0, 1, 3, 6, 7, 10),
    (0, 1, 4, 5, 8, 9), (0, 2, 4, 6, 8, 10),
]


def rational(value: Fraction | int | str) -> arb:
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def dihedral_orbit(subset: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    orbit = set()
    for shift in range(N):
        orbit.add(tuple(sorted((i + shift) % N for i in subset)))
        orbit.add(tuple(sorted((shift - i) % N for i in subset)))
    return tuple(sorted(orbit))


def subset_orbits(size: int):
    groups: dict[tuple[int, ...], set[tuple[int, ...]]] = {}
    for subset in combinations(range(N), size):
        representative = min(dihedral_orbit(subset))
        groups.setdefault(representative, set()).add(subset)
    representatives = tuple(sorted(groups))
    return representatives, tuple(groups[rep] for rep in representatives)


def check_zero(value: arb, label: str) -> None:
    if not value.contains(0):
        raise AssertionError(f"{label} interval excludes zero: {value}")


def principal_minor(q: arb_mat, subset: tuple[int, ...]) -> arb:
    return arb_mat([[q[i, j] for j in subset] for i in subset]).det()


def orbit_average(q: arb_mat, orbit: tuple[tuple[int, ...], ...]) -> arb:
    return sum((principal_minor(q, subset) for subset in orbit), arb(0)) / len(orbit)


def build_rotation(couplings: tuple[Fraction, ...]) -> arb_mat:
    generator = arb_mat(N, N)
    for j, coupling in enumerate(couplings):
        edge = 2 * rational(coupling)
        generator[j, (j + 1) % N] = edge
        generator[(j + 1) % N, j] = -edge
    return generator.exp()


def build_q(rotation: arb_mat) -> arb_mat:
    q = arb_mat(N, N)
    for i in range(N):
        for j in range(N):
            q[i, j] = rotation[i, j] * ((-1) ** j)
    return q


def main():
    ctx.prec = 512
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    if data.get("schema") != "eui-n12-positive-cycle-ensemble-atoms-v1":
        raise AssertionError("unexpected frozen N=12 atom schema")
    atoms = tuple(tuple(Fraction(value) for value in row) for row in data["atoms"])
    if len(atoms) != 35 or any(len(row) != N for row in atoms):
        raise AssertionError("expected exactly 35 twelve-edge atoms")
    if not all(value > 0 for row in atoms for value in row):
        raise AssertionError("all frozen base couplings must be strictly positive")

    pair_reps, pair_groups = subset_orbits(2)
    quartic_reps, quartic_groups = subset_orbits(4)
    sixth_reps, sixth_groups = subset_orbits(6)
    if (len(pair_reps), len(quartic_reps), len(sixth_reps)) != (6, 29, 50):
        raise AssertionError("unexpected D12 pair/quartic/sixth orbit counts")
    if sum(map(len, pair_groups)) != 66 or sum(map(len, quartic_groups)) != 495:
        raise AssertionError("pair or quartic orbits do not partition their subset layers")
    if sum(map(len, sixth_groups)) != 924:
        raise AssertionError("sixth-order orbits do not partition all 924 six-sets")

    pair_index = {subset: i for i, group in enumerate(pair_groups) for subset in group}
    quartic_index = {subset: i for i, group in enumerate(quartic_groups) for subset in group}
    sixth_index = {subset: i for i, group in enumerate(sixth_groups) for subset in group}
    selected_pair_indices = [pair_index[tuple(rep)] for rep in pair_reps[:5]]
    selected_quartic_indices = [quartic_index[tuple(rep)] for rep in FREE_QUARTIC_REPS]
    selected_sixth_indices = [sixth_index[tuple(rep)] for rep in FREE_SIXTH_REPS]
    if len(set(selected_quartic_indices)) != 17 or len(set(selected_sixth_indices)) != 12:
        raise AssertionError("free quartic/sixth representatives are not distinct")

    # Confirm that the twelve selected sixth representatives belong to twelve
    # distinct complement classes, not both members of any one class.
    complement = []
    for rep in sixth_reps:
        complement_set = tuple(i for i in range(N) if i not in set(rep))
        complement.append(sixth_index[complement_set])
    class_keys = [min(i, complement[i]) for i in selected_sixth_indices]
    if len(set(class_keys)) != 12:
        raise AssertionError("selected sixth coordinates repeat a complement class")

    pair_columns = []
    quartic_columns = []
    sixth_columns = []
    atom_records = []
    non_monomial_witnesses = []
    for atom_index, couplings in enumerate(atoms):
        rotation = build_rotation(couplings)
        q = build_q(rotation)
        orthogonality = rotation.transpose() * rotation
        involution = q * q
        for i in range(N):
            for j in range(N):
                check_zero(
                    orthogonality[i, j] - (1 if i == j else 0),
                    f"atom {atom_index}: R^T R-I",
                )
                check_zero(q[i, j] - q[j, i], f"atom {atom_index}: Q symmetry")
                check_zero(
                    involution[i, j] - (1 if i == j else 0),
                    f"atom {atom_index}: Q^2-I",
                )
        trace_q = sum((q[i, i] for i in range(N)), arb(0))
        check_zero(trace_q, f"atom {atom_index}: trace(Q)")
        det_r = rotation.det()
        if not det_r.contains(1):
            raise AssertionError(f"atom {atom_index}: det(R) does not enclose one: {det_r}")
        det_q = q.det()
        if not det_q.contains(1):
            raise AssertionError(f"atom {atom_index}: det(Q) does not enclose one: {det_q}")
        # Two rigorously nonzero entries in one row certify that this atom is
        # not a signed permutation. Signed-permutation conjugation preserves
        # this property for every D12 image.
        if rotation[0, 0].contains(0) or rotation[0, 1].contains(0):
            raise AssertionError(f"atom {atom_index}: row-0 non-monomial witness is unresolved")
        non_monomial_witness = {
            "atom_index": atom_index,
            "row": 0,
            "columns": [0, 1],
            "entry_intervals": [str(rotation[0, 0]), str(rotation[0, 1])],
        }
        non_monomial_witnesses.append(non_monomial_witness)

        pair_values = [orbit_average(q, orbit) for orbit in pair_groups]
        quartic_values = [orbit_average(q, orbit) for orbit in quartic_groups]
        sixth_values = [orbit_average(q, orbit) for orbit in sixth_groups]
        pair_columns.append(pair_values)
        quartic_columns.append(quartic_values)
        sixth_columns.append(sixth_values)
        atom_records.append({
            "index": atom_index,
            "minimum_coupling_exact": str(min(couplings)),
            "maximum_coupling_exact": str(max(couplings)),
            "det_R_interval": str(det_r),
            "det_Q_interval": str(det_q),
            "trace_Q_interval": str(trace_q),
            "non_monomial_witness": non_monomial_witness,
        })

    # Five pair + seventeen quartic + twelve sixth coordinates, plus
    # normalization: a square 35x35 system.
    matrix_rows = [
        [pair_columns[j][i] for j in range(35)]
        for i in selected_pair_indices
    ] + [
        [quartic_columns[j][i] for j in range(35)]
        for i in selected_quartic_indices
    ] + [
        [sixth_columns[j][i] for j in range(35)]
        for i in selected_sixth_indices
    ] + [[arb(1) for _ in range(35)]]
    rhs = arb_mat(
        [[rational(PAIR_TARGET)] for _ in range(5)]
        + [[rational(QUARTIC_TARGET)] for _ in range(17)]
        + [[rational(SIXTH_TARGET)] for _ in range(12)]
        + [[arb(1)]]
    )
    matrix = arb_mat(matrix_rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError(f"35x35 moment matrix is not certified invertible: {determinant}")
    weights = matrix.solve(rhs)
    weight_intervals = [weights[j, 0] for j in range(35)]
    if not all(weight > 0 for weight in weight_intervals):
        raise AssertionError("at least one exact-real ensemble weight is not certified positive")
    if not sum(weight_intervals, arb(0)).contains(1):
        raise AssertionError("exact-real weights do not enclose normalization")

    selected_residuals = matrix * weights - rhs
    for row in range(35):
        check_zero(selected_residuals[row, 0], f"selected system row {row}")

    # Independent audit of every raw D12 orbit at orders 2, 4, and 6.
    pair_mixture = [
        sum((weight_intervals[j] * pair_columns[j][i] for j in range(35)), arb(0))
        for i in range(6)
    ]
    quartic_mixture = [
        sum((weight_intervals[j] * quartic_columns[j][i] for j in range(35)), arb(0))
        for i in range(29)
    ]
    sixth_mixture = [
        sum((weight_intervals[j] * sixth_columns[j][i] for j in range(35)), arb(0))
        for i in range(50)
    ]
    pair_residuals = [value - rational(PAIR_TARGET) for value in pair_mixture]
    quartic_residuals = [value - rational(QUARTIC_TARGET) for value in quartic_mixture]
    sixth_residuals = [value - rational(SIXTH_TARGET) for value in sixth_mixture]
    for i, residual in enumerate(pair_residuals):
        check_zero(residual, f"pair orbit residual {i}")
    for i, residual in enumerate(quartic_residuals):
        check_zero(residual, f"quartic orbit residual {i}")
    for i, residual in enumerate(sixth_residuals):
        check_zero(residual, f"sixth orbit residual {i}")

    # The exact N=12 incidence verifier separately certifies ranks 12 and 23,
    # pivot determinants 768 and -576, and target consistency. Together with
    # Q^{-1}=Q and det(Q)=1, these identities recover orders 8, 10, and 12.
    all_even_orbits = 1 + 6 + 29 + 50 + 29 + 6 + 1
    if all_even_orbits != 122:
        raise AssertionError("unexpected total D12 even-subset orbit count")

    result = {
        "schema": "eui-n12-positive-cycle-ensemble-arb-v1",
        "status": "arb_certified_exact_real_positive_cycle_ensemble_n12",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 35,
        "dihedral_group_order": 24,
        "labelled_symmetrized_atom_count_with_multiplicity": 840,
        "all_base_couplings_strictly_positive": True,
        "all_base_atoms_non_monomial": True,
        "all_symmetrized_atoms_non_monomial": True,
        "non_monomial_witnesses": non_monomial_witnesses,
        "minimum_base_coupling_exact": str(min(min(row) for row in atoms)),
        "maximum_base_coupling_exact": str(max(max(row) for row in atoms)),
        "moment_coordinate_counts": {"pair": 5, "quartic": 17, "sixth": 12, "normalization": 1},
        "all_even_subset_d12_orbit_count": all_even_orbits,
        "pair_orbit_count": 6,
        "quartic_orbit_count": 29,
        "sixth_orbit_count": 50,
        "selected_pair_representatives": [list(pair_reps[i]) for i in selected_pair_indices],
        "selected_quartic_representatives": [list(FREE_QUARTIC_REPS[i]) for i in range(17)],
        "selected_sixth_representatives": [list(FREE_SIXTH_REPS[i]) for i in range(12)],
        "moment_matrix_determinant_interval": str(determinant),
        "exact_real_weight_intervals": [str(value) for value in weight_intervals],
        "minimum_exact_real_weight_interval": str(min(weight_intervals)),
        "all_exact_real_weights_strictly_positive": True,
        "strictly_positive_exact_real_weights": True,
        "weight_sum_interval": str(sum(weight_intervals, arb(0))),
        "pair_orbit_residual_intervals": [str(value) for value in pair_residuals],
        "quartic_orbit_residual_intervals": [str(value) for value in quartic_residuals],
        "sixth_orbit_residual_intervals": [str(value) for value in sixth_residuals],
        "atom_structural_checks": atom_records,
        "proof": (
            "The 35 exact-rational coupling vectors define physical cycle exponentials. "
            "Arb proves the 35x35 matrix of five independent pair, seventeen free "
            "quartic, twelve free sixth-order orbit coordinates, and normalization "
            "has determinant excluding zero; its unique exact-real weight vector is "
            "strictly positive. The independent exact incidence certificate proves "
            "that the five pair coordinates determine the sixth pair orbit, the "
            "seventeen free quartic coordinates plus pair coordinates determine all "
            "29 quartic orbits (rank 12, pivot determinant 768), and the twelve free "
            "sixth complement classes plus quartics determine all 50 sixth orbits "
            "(rank 23, pivot determinant -576). For every atom Q is a symmetric "
            "orthogonal involution with determinant +1, so Jacobi complementary-minor "
            "identity gives orders 8, 10, and 12 from orders 4, 2, and 0. Therefore "
            "the D12-symmetrized positive ensemble matches every one of the 2048 "
            "even-principal-minor coordinates exactly."
        ),
        "scope": (
            "Exact positive ensemble for the N=12 real nearest-neighbour cycle-exponential "
            "family. The 35 base atoms have strictly positive rational-decimal couplings; "
            "D12 symmetrization uses only physical conjugates. This is not an N=42 "
            "construction and gives no Choi/diamond-distance bound."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": result["precision_bits"],
        "input_sha256": result["input_sha256"],
        "moment_matrix_determinant_interval": result["moment_matrix_determinant_interval"],
        "minimum_exact_real_weight_interval": result["minimum_exact_real_weight_interval"],
        "all_base_atoms_non_monomial": result["all_base_atoms_non_monomial"],
        "weight_sum_interval": result["weight_sum_interval"],
        "pair_quartic_sixth_residual_counts": [len(pair_residuals), len(quartic_residuals), len(sixth_residuals)],
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

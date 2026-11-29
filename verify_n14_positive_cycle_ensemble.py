#!/usr/bin/env python3
"""512-bit Arb certificate for the N=14 positive physical cycle ensemble.

The 85 frozen path parameters are exact rational decimals. The verifier
recomputes the cycle exponentials, proves the 85x85 moment matrix is
nonsingular, solves for its unique exact-real weights, and certifies every
weight strictly positive. The exact D14 incidence ranks then lift the 84
selected coordinates to the complete even-principal-minor hierarchy.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n14_positive_cycle_ensemble_path_atoms.json"
OUTPUT = ROOT / "evidence/n14_positive_cycle_ensemble_arb.json"
N = 14
PRIME = 65521
PAIR_TARGET = Fraction(-1, 13)
QUARTIC_TARGET = Fraction(3, 143)
SIXTH_TARGET = Fraction(-5, 429)


def rational(value: Fraction | int | str) -> arb:
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def mask(items: tuple[int, ...] | list[int]) -> int:
    return sum(1 << i for i in items)


def items(value: int) -> tuple[int, ...]:
    return tuple(i for i in range(N) if (value >> i) & 1)


def orbit_masks(value: int) -> tuple[int, ...]:
    full = (1 << N) - 1
    orbit = set()
    for shift in range(N):
        rotation = ((value << shift) | (value >> (N - shift))) & full if shift else value
        reflection = sum(
            1 << ((shift - i) % N)
            for i in range(N) if (value >> i) & 1
        )
        orbit.update((rotation, reflection))
    return tuple(sorted(orbit))


def subset_orbits(size: int):
    # Match the repository's frozen mask ordering exactly: orbit representatives
    # are sorted by their integer bit masks, not by lexicographic tuples.
    groups = {}
    for subset in combinations(range(N), size):
        orbit = orbit_masks(mask(subset))
        groups.setdefault(orbit[0], orbit)
    representatives = sorted(groups)
    return representatives, tuple(
        tuple(items(value) for value in groups[representative])
        for representative in representatives
    )


def incidence(small_groups, large_groups) -> list[list[int]]:
    index = {
        subset: j
        for j, group in enumerate(large_groups)
        for subset in group
    }
    rows = []
    for group in small_groups:
        row = [0] * len(large_groups)
        for subset in group:
            for vertex in range(N):
                if vertex not in subset:
                    image = tuple(sorted((*subset, vertex)))
                    row[index[image]] += 1
        rows.append(row)
    return rows


def lower_incidence(small_groups, lower_groups, lower_size: int) -> list[list[int]]:
    index = {
        subset: j
        for j, group in enumerate(lower_groups)
        for subset in group
    }
    rows = []
    for group in small_groups:
        row = [0] * len(lower_groups)
        for subset in group:
            for lower in combinations(subset, lower_size):
                row[index[lower]] += 1
        rows.append(row)
    return rows


def pivots_mod(matrix: list[list[int]], prime: int):
    work = [[value % prime for value in row] for row in matrix]
    row_count, column_count = len(work), len(work[0])
    rank, pivot_columns = 0, []
    for column in range(column_count):
        pivot = next(
            (row for row in range(rank, row_count) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(value * inverse) % prime for value in work[rank]]
        for row in range(row_count):
            if row != rank and work[row][column]:
                factor = work[row][column]
                work[row] = [
                    (work[row][j] - factor * work[rank][j]) % prime
                    for j in range(column_count)
                ]
        pivot_columns.append(column)
        rank += 1
        if rank == row_count:
            break
    return rank, pivot_columns


def bareiss_determinant(matrix: list[list[int]]) -> int:
    work = [row[:] for row in matrix]
    size = len(work)
    sign, previous = 1, 1
    for column in range(size - 1):
        if work[column][column] == 0:
            pivot = next(
                (row for row in range(column + 1, size)
                 if work[row][column]),
                None,
            )
            if pivot is None:
                return 0
            work[column], work[pivot] = work[pivot], work[column]
            sign = -sign
        pivot_value = work[column][column]
        for row in range(column + 1, size):
            for j in range(column + 1, size):
                numerator = (
                    work[row][j] * pivot_value
                    - work[row][column] * work[column][j]
                )
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                work[row][j] = numerator // previous
        for row in range(column + 1, size):
            work[row][column] = 0
        previous = pivot_value
    return sign * work[-1][-1]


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


def non_monomial_witness(rotation: arb_mat, atom_index: int) -> dict:
    for row in range(N):
        nonzero = [
            column for column in range(N)
            if not rotation[row, column].contains(0)
        ]
        if len(nonzero) >= 2:
            return {
                "atom_index": atom_index,
                "row": row,
                "columns": nonzero[:2],
                "entry_intervals": [
                    str(rotation[row, nonzero[0]]),
                    str(rotation[row, nonzero[1]]),
                ],
            }
    raise AssertionError(
        f"atom {atom_index}: could not certify two nonzero entries in one row"
    )


def main() -> None:
    ctx.prec = 512
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    if data.get("schema") != "eui-n14-positive-cycle-ensemble-path-atoms-v1":
        raise AssertionError("unexpected N14 frozen-atom schema")
    if data.get("N") != N:
        raise AssertionError("unexpected cycle size")
    endpoint = Fraction(data["endpoint_coupling"])
    path_parameters = [
        tuple(Fraction(value) for value in row.split(","))
        for row in data["path_parameters"]
    ]
    if len(path_parameters) != 85 or any(len(row) != 6 for row in path_parameters):
        raise AssertionError("expected exactly 85 six-parameter path atoms")
    atoms = tuple(
        (endpoint, *path, *reversed(path), endpoint)
        for path in path_parameters
    )
    if any(len(row) != N for row in atoms):
        raise AssertionError("path reconstruction did not produce 14 couplings")
    if not all(value > 0 for row in atoms for value in row):
        raise AssertionError("every base coupling must be strictly positive")
    if any(row != tuple(reversed(row)) for row in atoms):
        raise AssertionError("reconstructed full coupling vectors are not reflection-symmetric")

    pair_reps, pair_groups = subset_orbits(2)
    triple_reps, triple_groups = subset_orbits(3)
    quartic_reps, quartic_groups = subset_orbits(4)
    quintic_reps, quintic_groups = subset_orbits(5)
    sixth_reps, sixth_groups = subset_orbits(6)
    if (
        len(pair_reps), len(triple_reps), len(quartic_reps),
        len(quintic_reps), len(sixth_reps)
    ) != (7, 16, 47, 79, 126):
        raise AssertionError("unexpected D14 orbit counts")
    if (
        sum(map(len, pair_groups)) != comb(N, 2)
        or sum(map(len, quartic_groups)) != comb(N, 4)
        or sum(map(len, sixth_groups)) != comb(N, 6)
    ):
        raise AssertionError("D14 orbits do not partition subset layers")
    if sorted(map(len, pair_groups)) != [7, 14, 14, 14, 14, 14, 14]:
        raise AssertionError("unexpected D14 pair-orbit sizes")

    # Exact incidence ranks select 6 + 31 + 47 = 84 independent features.
    quartic_incidence = incidence(triple_groups, quartic_groups)
    sixth_incidence = incidence(quintic_groups, sixth_groups)
    pair_lower = lower_incidence(triple_groups, pair_groups, 2)
    quartic_lower = lower_incidence(quintic_groups, quartic_groups, 4)
    quartic_rank, quartic_pivots = pivots_mod(quartic_incidence, PRIME)
    sixth_rank, sixth_pivots = pivots_mod(sixth_incidence, PRIME)
    if (quartic_rank, sixth_rank) != (16, 79):
        raise AssertionError("unexpected exact D14 incidence ranks")
    quartic_pivot_det = bareiss_determinant([
        [row[column] for column in quartic_pivots]
        for row in quartic_incidence
    ])
    sixth_pivot_det = bareiss_determinant([
        [row[column] for column in sixth_pivots]
        for row in sixth_incidence
    ])
    if quartic_pivot_det != 1141874799573399574151168:
        raise AssertionError("unexpected quartic pivot determinant")
    if sixth_pivot_det != (
        100613940097058354863175909058512366666248160228373131133430068821637477820014681835154153565747948520426757231571486769932140544
    ):
        raise AssertionError("unexpected sixth-order pivot determinant")
    if (quartic_pivot_det % PRIME, sixth_pivot_det % PRIME) != (11285, 43244):
        raise AssertionError("unexpected modular pivot determinant")

    quartic_free = [
        index for index in range(len(quartic_reps))
        if index not in set(quartic_pivots)
    ]
    sixth_free = [
        index for index in range(len(sixth_reps))
        if index not in set(sixth_pivots)
    ]
    if (len(quartic_free), len(sixth_free)) != (31, 47):
        raise AssertionError("unexpected free-coordinate counts")

    # The target must satisfy every exact incidence equation.
    if comb(N, 2) * PAIR_TARGET != -7:
        raise AssertionError("pair target violates e2(Q)=-7")
    if not all(
        sum(quartic_incidence[i]) * QUARTIC_TARGET
        + sum(pair_lower[i]) * PAIR_TARGET == 0
        for i in range(len(triple_groups))
    ):
        raise AssertionError("target fails triple-to-quartic incidence")
    if not all(
        sum(sixth_incidence[i]) * SIXTH_TARGET
        + sum(quartic_lower[i]) * QUARTIC_TARGET == 0
        for i in range(len(quintic_groups))
    ):
        raise AssertionError("target fails quintic-to-sixth incidence")
    for r in range(8):
        low = Fraction((-1) ** r * comb(7, r), comb(14, 2 * r))
        high = Fraction((-1) ** (7 - r) * comb(7, 7 - r), comb(14, 14 - 2 * r))
        if high != -low:
            raise AssertionError("target fails odd-sign complementarity")

    pair_columns = []
    quartic_columns = []
    sixth_columns = []
    atom_records = []
    non_monomial_witnesses = []
    selected_pair_indices = list(range(6))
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
        det_q = q.det()
        if not det_r.contains(1):
            raise AssertionError(f"atom {atom_index}: det(R) misses one: {det_r}")
        if not det_q.contains(-1):
            raise AssertionError(f"atom {atom_index}: det(Q) misses minus one: {det_q}")
        witness = non_monomial_witness(rotation, atom_index)
        non_monomial_witnesses.append(witness)

        pair_columns.append([
            orbit_average(q, orbit) for orbit in pair_groups
        ])
        quartic_columns.append([
            orbit_average(q, quartic_groups[index])
            for index in quartic_free
        ])
        sixth_columns.append([
            orbit_average(q, sixth_groups[index])
            for index in sixth_free
        ])
        atom_records.append({
            "index": atom_index,
            "minimum_coupling_exact": str(min(couplings)),
            "maximum_coupling_exact": str(max(couplings)),
            "det_R_interval": str(det_r),
            "det_Q_interval": str(det_q),
            "trace_Q_interval": str(trace_q),
            "non_monomial_witness": witness,
        })

    # Square 85x85 system: normalization + 6 pair + 31 quartic + 47 sixth.
    matrix_rows = [[arb(1) for _ in range(85)]]
    matrix_rows += [
        [pair_columns[j][i] for j in range(85)]
        for i in selected_pair_indices
    ]
    matrix_rows += [
        [quartic_columns[j][i] for j in range(85)]
        for i in range(31)
    ]
    matrix_rows += [
        [sixth_columns[j][i] for j in range(85)]
        for i in range(47)
    ]
    rhs = arb_mat(
        [[arb(1)]]
        + [[rational(PAIR_TARGET)] for _ in range(6)]
        + [[rational(QUARTIC_TARGET)] for _ in range(31)]
        + [[rational(SIXTH_TARGET)] for _ in range(47)]
    )
    matrix = arb_mat(matrix_rows)
    determinant = matrix.det()
    if determinant.contains(0):
        raise AssertionError(f"85x85 moment matrix is not certified invertible: {determinant}")
    weights = matrix.solve(rhs)
    weight_intervals = [weights[j, 0] for j in range(85)]
    if not all(weight > 0 for weight in weight_intervals):
        raise AssertionError("at least one exact-real ensemble weight is not strictly positive")
    weight_sum = sum(weight_intervals, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError(f"exact-real weights do not enclose one: {weight_sum}")
    selected_residuals = matrix * weights - rhs
    for row in range(85):
        check_zero(selected_residuals[row, 0], f"selected moment row {row}")

    # Independently audit all seven pair orbits and every selected free orbit.
    pair_mixture = [
        sum((weight_intervals[j] * pair_columns[j][i] for j in range(85)), arb(0))
        for i in range(7)
    ]
    quartic_mixture = [
        sum((weight_intervals[j] * quartic_columns[j][i] for j in range(85)), arb(0))
        for i in range(31)
    ]
    sixth_mixture = [
        sum((weight_intervals[j] * sixth_columns[j][i] for j in range(85)), arb(0))
        for i in range(47)
    ]
    pair_residuals = [value - rational(PAIR_TARGET) for value in pair_mixture]
    quartic_residuals = [value - rational(QUARTIC_TARGET) for value in quartic_mixture]
    sixth_residuals = [value - rational(SIXTH_TARGET) for value in sixth_mixture]
    for i, residual in enumerate(pair_residuals):
        check_zero(residual, f"pair orbit residual {i}")
    for i, residual in enumerate(quartic_residuals):
        check_zero(residual, f"free quartic orbit residual {i}")
    for i, residual in enumerate(sixth_residuals):
        check_zero(residual, f"free sixth orbit residual {i}")

    # Incidence ranks plus target consistency determine all 47 quartic and
    # 126 sixth-order orbits from the selected free coordinates. Since det(Q)=-1
    # and Q^{-1}=Q, Jacobi complementarity determines orders 8,10,12,14.
    all_even_subsets = sum(comb(N, order) for order in range(0, N + 1, 2))
    if all_even_subsets != 8192:
        raise AssertionError("unexpected count of even subsets")

    result = {
        "schema": "eui-n14-positive-cycle-ensemble-arb-v1",
        "status": "arb_certified_exact_real_positive_cycle_ensemble_n14",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_atom_count": 85,
        "dihedral_group_order": 28,
        "labelled_symmetrized_atom_count_with_multiplicity": 2380,
        "all_base_couplings_strictly_positive": True,
        "minimum_base_coupling_exact": str(min(min(row) for row in atoms)),
        "maximum_base_coupling_exact": str(max(max(row) for row in atoms)),
        "all_base_atoms_non_monomial": True,
        "all_symmetrized_atoms_non_monomial": True,
        "non_monomial_witnesses": non_monomial_witnesses,
        "moment_coordinate_counts": {
            "pair": 6, "quartic": 31, "sixth": 47, "normalization": 1
        },
        "incidence_certificate": {
            "prime": PRIME,
            "quartic_matrix_shape": [16, 47],
            "quartic_rank": quartic_rank,
            "quartic_pivot_determinant": str(quartic_pivot_det),
            "quartic_free_representatives": [
                list(items(quartic_reps[index])) for index in quartic_free
            ],
            "sixth_matrix_shape": [79, 126],
            "sixth_rank": sixth_rank,
            "sixth_pivot_determinant": str(sixth_pivot_det),
            "sixth_free_representatives": [
                list(items(sixth_reps[index])) for index in sixth_free
            ],
            "target_incidence_consistency": True,
            "complement_target_consistency": True,
        },
        "all_even_subset_count": all_even_subsets,
        "moment_matrix_determinant_interval": str(determinant),
        "exact_real_weight_intervals": [str(value) for value in weight_intervals],
        "minimum_exact_real_weight_interval": str(min(weight_intervals)),
        "maximum_exact_real_weight_interval": str(max(weight_intervals)),
        "all_exact_real_weights_strictly_positive": True,
        "weight_sum_interval": str(weight_sum),
        "pair_orbit_residual_intervals": [str(value) for value in pair_residuals],
        "free_quartic_residual_intervals": [str(value) for value in quartic_residuals],
        "free_sixth_residual_intervals": [str(value) for value in sixth_residuals],
        "atom_structural_checks": atom_records,
        "proof": (
            "The 85 frozen exact-rational cycle coupling vectors define physical "
            "cycle exponentials. Arb certifies the 85x85 matrix of normalization, "
            "six pair, thirty-one free quartic, and forty-seven free sixth-order "
            "D14-orbit coordinates has determinant excluding zero; its unique "
            "exact-real weight vector is strictly positive. The exact D14 incidence "
            "matrices have ranks 16 and 79 with the displayed nonzero integer pivot "
            "determinants, and the balanced-slice target satisfies every incidence "
            "equation. Thus the selected coordinates determine all seven pair, "
            "forty-seven quartic, and 126 sixth-order orbit averages. Every base "
            "atom obeys Q^T=Q, Q^2=I and det(Q)=-1, so Jacobi complementarity "
            "determines orders eight through fourteen. D14 symmetrization therefore "
            "matches all 8192 even-principal-minor coordinates exactly."
        ),
        "scope": (
            "Complete N=14 balanced-slice even-principal-minor convex-hull membership "
            "for the real nearest-neighbour cycle-exponential family. The 85 base "
            "coupling vectors have strictly positive rational-decimal entries; "
            "dihedral images are also legal because the physical domain allows real "
            "couplings. This does not establish N=42 membership, a general-even-N "
            "construction, or a Choi/diamond-distance bound."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": result["precision_bits"],
        "input_sha256": result["input_sha256"],
        "moment_matrix_determinant_interval": result["moment_matrix_determinant_interval"],
        "minimum_exact_real_weight_interval": result["minimum_exact_real_weight_interval"],
        "maximum_exact_real_weight_interval": result["maximum_exact_real_weight_interval"],
        "all_base_atoms_non_monomial": result["all_base_atoms_non_monomial"],
        "weight_sum_interval": result["weight_sum_interval"],
        "residual_counts": [
            len(pair_residuals), len(quartic_residuals), len(sixth_residuals)
        ],
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

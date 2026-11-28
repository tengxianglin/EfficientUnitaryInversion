#!/usr/bin/env python3
"""Discover an eight-quartic / six-degree-eight N=42 period-two support.

The input warm start is the Run-80 44-base support. The new eighth quartic
orbit is the closest strict mismatch of the seventh-orbit reweighted measure,
as certified by the Run-81 all-quartic Arb audit. Discovery is floating point
only; exact-real certification is performed by the separate Arb verifier.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

import discover_n42_period_two_nine_quartic_ensemble as base

ROOT = Path(__file__).resolve().parent
WARM_INPUT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_atoms.json"
PREVIOUS_AUDIT = ROOT / "evidence/n42_run80_seventh_quartic_reweighted_all_quartics_arb.json"
OUTPUT_INPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_atoms.json"
OUTPUT_DISCOVERY = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_discovery.json"

N, n = 42, 21
SEED = 2026112902
CANDIDATE_COUNT = 50_000
LOG10_MIN, LOG10_MAX = -2.0, 2.7
ESCAPE_WEIGHT_FLOOR = 0.0
QUARTICS = [
    (0, 1, 2, 3),
    (0, 3, 10, 15),
    (0, 2, 4, 6),
    (0, 10, 20, 30),
    (0, 2, 21, 23),
    (6, 13, 14, 30),
    (0, 1, 8, 12),
    (0, 6, 17, 31),
]
PROBES = [
    (0, 1, 2, 3, 4, 5, 6, 7),
    (0, 2, 4, 6, 8, 10, 12, 14),
    (0, 1, 8, 9, 16, 17, 24, 25),
    (0, 5, 10, 15, 20, 25, 30, 35),
    (0, 1, 2, 3, 20, 21, 22, 23),
    (0, 2, 5, 9, 14, 20, 27, 35),
]


def canonical_d42(indices):
    return min(
        tuple(sorted((sign * i + shift) % N for i in indices))
        for sign in (1, -1)
        for shift in range(N)
    )


def qsub_batch(indices, C, S):
    B = len(C)
    k = len(indices)
    M = np.empty((B, k, k), dtype=float)
    for p, i in enumerate(indices):
        for q, j in enumerate(indices):
            if i % 2 == 0 and j % 2 == 0:
                M[:, p, q] = C[:, (j // 2 - i // 2) % n]
            elif i % 2 == 1 and j % 2 == 1:
                M[:, p, q] = -C[:, (j // 2 - i // 2) % n]
            elif i % 2 == 0 and j % 2 == 1:
                M[:, p, q] = -S[:, (j // 2 - i // 2) % n]
            else:
                M[:, p, q] = -S[:, (i // 2 - j // 2) % n]
    return M


def determinant_batch(indices, C, S):
    return np.linalg.det(qsub_batch(indices, C, S))


def degree8_batch(indices, C, S):
    eigenvalues = np.linalg.eigvalsh(qsub_batch(indices, C, S))
    elementary = np.zeros((len(C), 9), dtype=float)
    elementary[:, 0] = 1.0
    for eigenvalue in eigenvalues.T:
        for k in range(8, 0, -1):
            elementary[:, k] += eigenvalue * elementary[:, k - 1]
    return (
        elementary[:, 8]
        + elementary[:, 6] / 29.0
        + 3.0 * elementary[:, 4] / 899.0
        + 5.0 * elementary[:, 2] / 9889.0
        + 1.0 / 9889.0
    )


def feature_batch(a, b):
    C, S = base.build_cs_batch(a, b)
    C1, S1 = base.build_cs_batch(b, a)
    pair = base.pair_features(C, S)
    quartic = np.column_stack([
        (
            determinant_batch(I, C, S)
            + determinant_batch(I, C1, S1)
        ) / 2.0
        for I in QUARTICS
    ])
    degree8 = np.column_stack([
        (
            degree8_batch(I, C, S)
            + degree8_batch(I, C1, S1)
        ) / 2.0
        for I in PROBES
    ])
    return np.column_stack((pair, quartic, degree8))


def main():
    if np.__version__ != "2.3.5" or scipy.__version__ != "1.17.0":
        raise RuntimeError(
            "Pinned to NumPy 2.3.5 / SciPy 1.17.0; found "
            f"NumPy {np.__version__} / SciPy {scipy.__version__}."
        )
    warm = json.loads(WARM_INPUT.read_text())
    previous_audit = json.loads(PREVIOUS_AUDIT.read_text())
    if tuple(previous_audit["closest_strict_mismatch_by_midpoint"]["representative"]) != QUARTICS[-1]:
        raise AssertionError("eighth quartic is not the latest certified closest miss")
    old_atoms = warm["atoms"]
    if len(old_atoms) != 44:
        raise AssertionError("expected the 44-base Run-80 warm start")
    canonical = [canonical_d42(I) for I in QUARTICS]
    if len(set(canonical)) != len(QUARTICS):
        raise AssertionError("quartic constraints contain duplicate D42 orbits")

    old_a = np.array([float(atom["a"]) for atom in old_atoms])
    old_b = np.array([float(atom["b"]) for atom in old_atoms])
    old_features = feature_batch(old_a, old_b)

    rng = np.random.default_rng(SEED)
    a = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    b = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    candidate_features = feature_batch(a, b)
    all_features = np.vstack((old_features, candidate_features))

    # 30 pair + 8 quartic + 6 degree-eight + normalization = 45 equations.
    target = np.r_[
        np.full(30, -1.0 / 41.0),
        np.full(8, 1.0 / 533.0),
        np.zeros(6),
        1.0,
    ]
    Aeq = np.vstack((all_features.T, np.ones((1, len(all_features)))))
    scales = np.maximum(np.max(np.abs(Aeq), axis=1), np.abs(target))
    scaled_Aeq = Aeq / scales[:, None]
    scaled_target = target / scales

    escape_index = 43
    bounds = [(0.0, None)] * len(all_features)
    feasibility = linprog(
        np.zeros(len(all_features)),
        A_eq=scaled_Aeq,
        b_eq=scaled_target,
        bounds=bounds,
        method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not feasibility.success:
        raise RuntimeError(f"Discovery LP failed: {feasibility.message}")

    support = np.flatnonzero(feasibility.x > 1e-10)
    if len(support) < 45:
        support = np.flatnonzero(feasibility.x > 1e-12)
    support_weights = feasibility.x[support].copy()
    if len(support) < 45:
        raise RuntimeError(f"Expected at least 45 positive columns, found {len(support)}")

    # HiGHS can return a numerically non-basic point with 46 tiny-positive
    # columns. Reduce its support along an exact-row-space null direction
    # until 45 columns remain, preserving all 45 equalities and nonnegativity.
    while len(support) > 45:
        support_Aeq_full = scaled_Aeq[:, support]
        rank = int(np.linalg.matrix_rank(support_Aeq_full))
        if rank != 45:
            raise RuntimeError(f"Support rank is {rank}, expected full row rank 45")
        _, _, vh = np.linalg.svd(support_Aeq_full, full_matrices=True)
        null = vh[rank]
        lower, upper = -np.inf, np.inf
        for weight, direction in zip(support_weights, null):
            if direction > 1e-12:
                lower = max(lower, -weight / direction)
            elif direction < -1e-12:
                upper = min(upper, -weight / direction)
        endpoint_candidates = []
        for step in (lower, upper):
            candidate_weights = support_weights + step * null
            keep = candidate_weights > 1e-10
            if np.min(candidate_weights) >= -1e-8 and int(np.count_nonzero(keep)) == 45:
                reduced_matrix = support_Aeq_full[:, keep]
                if np.linalg.matrix_rank(reduced_matrix) == 45:
                    endpoint_candidates.append((
                        float(np.min(candidate_weights[keep])),
                        support[keep],
                        candidate_weights[keep],
                    ))
        if not endpoint_candidates:
            raise RuntimeError("Could not reduce the positive LP support to 45 independent columns")
        _, support, support_weights = max(endpoint_candidates, key=lambda item: item[0])

    if len(support) != 45 or np.linalg.matrix_rank(scaled_Aeq[:, support]) != 45:
        raise RuntimeError("Selected support is not a full-rank 45-column basis")

    # On the selected 45 columns, maximize the minimum weight. This is a
    # discovery-stage robustness objective, not part of the exact proof.
    support_Aeq = scaled_Aeq[:, support]
    Aeq_maxmin = np.hstack((support_Aeq, np.zeros((45, 1))))
    Aub_maxmin = np.hstack((-np.eye(45), np.ones((45, 1))))
    bounds_maxmin = [(0.0, None)] * 46
    maxmin = linprog(
        np.r_[np.zeros(45), -1.0],
        A_eq=Aeq_maxmin,
        b_eq=scaled_target,
        A_ub=Aub_maxmin,
        b_ub=np.zeros(45),
        bounds=bounds_maxmin,
        method="highs",
    )
    if not maxmin.success:
        raise RuntimeError(f"Max-min reweighting failed: {maxmin.message}")
    selected_weights = maxmin.x[:45]
    min_weight = float(maxmin.x[-1])
    if min_weight <= 1e-8 or np.any(selected_weights <= 0):
        raise RuntimeError(f"Selected support is not robustly positive: min={min_weight}")

    scaled_residual = float(np.max(np.abs(support_Aeq @ selected_weights - scaled_target)))
    if scaled_residual >= 1e-10:
        raise AssertionError("selected support residual exceeds discovery threshold")

    selected_atoms = []
    for index in support:
        if index < len(old_atoms):
            selected_atoms.append(old_atoms[int(index)])
        else:
            j = int(index - len(old_atoms))
            selected_atoms.append({"a": repr(float(a[j])), "b": repr(float(b[j]))})
    selected_escape_matches = [
        i for i, atom in enumerate(selected_atoms)
        if atom == old_atoms[escape_index]
    ]
    selected_escape = selected_escape_matches[0] if selected_escape_matches else None
    if len({tuple(sorted((atom["a"], atom["b"]))) for atom in selected_atoms}) != 45:
        raise AssertionError("selected support contains duplicate atoms modulo translation")

    input_data = {
        "schema": "eui_n42_period_two_eight_quartic_six_degree8_input_v1",
        "status": "frozen_eight_quartic_six_degree8_discovery_support",
        "N": N,
        "n": n,
        "precision_bits": 512,
        "family": "strictly-positive period-two nearest-neighbour cycle couplings",
        "atoms": selected_atoms,
        "escape_atom_index": selected_escape,
        "escape_atom_weight_floor_discovery": None,
        "quartic_witnesses": [list(I) for I in QUARTICS],
        "degree8_harmonic_witnesses": [list(I) for I in PROBES],
        "discovery": {
            "method": "HiGHS feasibility LP over the 44-atom Run-80 warm start plus 50,000 log-uniform positive period-two candidates, followed by max-min weight optimization on the selected 45-column support",
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "seed": SEED,
            "candidate_count": CANDIDATE_COUNT,
            "search_box": "a,b independently log-uniform on [1e-2, 10^2.7]",
            "equation_count": 45,
            "support_size": 45,
            "escape_atom_index": selected_escape,
            "escape_weight_lower_bound": None,
            "discovery_minimum_weight": min_weight,
            "discovery_maximum_weight": float(selected_weights.max()),
            "max_scaled_equality_residual": scaled_residual,
            "selected_weights": [repr(float(x)) for x in selected_weights],
            "warm_start_sha256": hashlib.sha256(WARM_INPUT.read_bytes()).hexdigest(),
            "previous_full_quartic_audit_sha256": hashlib.sha256(PREVIOUS_AUDIT.read_bytes()).hexdigest(),
            "note": "Floating-point discovery only. Exact-real weights and every claimed moment are reconstructed independently by the 512-bit Arb verifier.",
        },
        "scope": "Candidate support for all 861 pair coordinates, eight complete quartic D42 orbits, and six degree-eight harmonic D42 orbits. Not a complete quartic, degree-eight, or all-even-moment ensemble.",
    }
    OUTPUT_INPUT.write_text(json.dumps(input_data, indent=2, sort_keys=True) + "\n")
    discovery_record = {
        "status": "reproduced_eight_quartic_six_degree8_discovery_support",
        "discovery_only": True,
        "seed": SEED,
        "candidate_count": CANDIDATE_COUNT,
        "support_size": len(selected_atoms),
        "selected_escape_atom_index": selected_escape,
        "minimum_weight": min_weight,
        "maximum_weight": float(selected_weights.max()),
        "max_scaled_equality_residual": scaled_residual,
        "atom_input_sha256": hashlib.sha256(OUTPUT_INPUT.read_bytes()).hexdigest(),
        "selected_weights": [repr(float(x)) for x in selected_weights],
    }
    OUTPUT_DISCOVERY.write_text(json.dumps(discovery_record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(discovery_record, indent=2), flush=True)


if __name__ == "__main__":
    main()

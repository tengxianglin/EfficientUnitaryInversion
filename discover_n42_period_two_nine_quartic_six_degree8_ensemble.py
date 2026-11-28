#!/usr/bin/env python3
"""Discover a nine-quartic / six-degree-eight N=42 period-two support.

The ninth quartic is selected from the 512-bit full D42 audit of the
Run-82 eight-quartic ensemble. This script is floating-point discovery only;
the separate Arb verifier certifies the frozen support and exact-real weights.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

import discover_n42_period_two_eight_quartic_six_degree8_ensemble as previous

ROOT = Path(__file__).resolve().parent
WARM_INPUT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_atoms.json"
PREVIOUS_AUDIT = ROOT / "evidence/n42_period_two_eight_quartic_six_degree8_all_quartics_arb.json"
OUTPUT_INPUT = ROOT / "evidence/n42_period_two_nine_quartic_six_degree8_atoms.json"
OUTPUT_DISCOVERY = ROOT / "evidence/n42_period_two_nine_quartic_six_degree8_discovery.json"

N, n = 42, 21
SEED = 2026112903
CANDIDATE_COUNT = 50_000
LOG10_MIN, LOG10_MAX = -2.0, 2.7
NEW_QUARTIC = (0, 6, 13, 30)
QUARTICS = previous.QUARTICS + [NEW_QUARTIC]
PROBES = previous.PROBES
base = previous.base


def feature_batch(a, b):
    old = previous.feature_batch(a, b)
    C, S = base.build_cs_batch(a, b)
    C1, S1 = base.build_cs_batch(b, a)
    new_quartic = (
        base.quartic_minor_batch(NEW_QUARTIC, C, S)
        + base.quartic_minor_batch(NEW_QUARTIC, C1, S1)
    ) / 2.0
    # previous columns are 30 pair + 8 quartic + 6 degree-eight;
    # insert the ninth quartic before the six harmonic coordinates.
    return np.column_stack((old[:, :38], new_quartic, old[:, 38:]))


def reduce_support(A, support, weights, target_size):
    support = np.asarray(support, dtype=int)
    weights = np.asarray(weights, dtype=float)
    while len(support) > target_size:
        matrix = A[:, support]
        rank = int(np.linalg.matrix_rank(matrix))
        if rank != target_size:
            raise RuntimeError(f"support rank is {rank}, expected {target_size}")
        _, _, vh = np.linalg.svd(matrix, full_matrices=True)
        null = vh[rank]
        lower, upper = -np.inf, np.inf
        for weight, direction in zip(weights, null):
            if direction > 1e-12:
                lower = max(lower, -weight / direction)
            elif direction < -1e-12:
                upper = min(upper, -weight / direction)
        endpoints = []
        for step in (lower, upper):
            candidate = weights + step * null
            keep = candidate > 1e-10
            if np.min(candidate) >= -1e-8 and np.count_nonzero(keep) == target_size:
                reduced = matrix[:, keep]
                if np.linalg.matrix_rank(reduced) == target_size:
                    endpoints.append((float(np.min(candidate[keep])), support[keep], candidate[keep]))
        if not endpoints:
            raise RuntimeError("could not reduce LP support to a positive full-rank basis")
        _, support, weights = max(endpoints, key=lambda item: item[0])
    if len(support) != target_size or np.linalg.matrix_rank(A[:, support]) != target_size:
        raise RuntimeError("reduced support is not a full-rank basis")
    return support, weights


def main():
    if np.__version__ != "2.3.5" or scipy.__version__ != "1.17.0":
        raise RuntimeError(
            "Pinned to NumPy 2.3.5 / SciPy 1.17.0; found "
            f"NumPy {np.__version__} / SciPy {scipy.__version__}."
        )
    warm = json.loads(WARM_INPUT.read_text())
    audit = json.loads(PREVIOUS_AUDIT.read_text())
    if audit["status"] != "certified_full_quartic_orbit_audit_of_eight_quartic_partial_ensemble":
        raise AssertionError("the previous full-quartic audit is not certified")
    if tuple(audit["closest_strict_mismatch_by_midpoint"]["representative"]) != NEW_QUARTIC:
        raise AssertionError("ninth quartic is not the latest certified closest miss")
    if audit["nondefining_orbits_inconclusive_at_512_bits"] != 0:
        raise AssertionError("previous audit has unresolved nondefining quartic intervals")
    old_atoms = warm["atoms"]
    if len(old_atoms) != 45:
        raise AssertionError("expected the 45-base Run-82 warm start")
    if len({previous.canonical_d42(x) for x in QUARTICS}) != 9:
        raise AssertionError("the nine quartic constraints are not distinct D42 orbits")

    old_a = np.array([float(atom["a"]) for atom in old_atoms])
    old_b = np.array([float(atom["b"]) for atom in old_atoms])
    old_features = feature_batch(old_a, old_b)

    rng = np.random.default_rng(SEED)
    a = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    b = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    candidate_features = feature_batch(a, b)
    all_features = np.vstack((old_features, candidate_features))

    # 30 pair + 9 quartic + 6 degree-eight + normalization = 46 equations.
    target = np.r_[
        np.full(30, -1.0 / 41.0),
        np.full(9, 1.0 / 533.0),
        np.zeros(6),
        1.0,
    ]
    Aeq = np.vstack((all_features.T, np.ones((1, len(all_features)))))
    scales = np.maximum(np.max(np.abs(Aeq), axis=1), np.abs(target))
    scaled_Aeq = Aeq / scales[:, None]
    scaled_target = target / scales

    feasibility = linprog(
        np.zeros(len(all_features)),
        A_eq=scaled_Aeq,
        b_eq=scaled_target,
        bounds=[(0.0, None)] * len(all_features),
        method="highs",
        options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9},
    )
    if not feasibility.success:
        raise RuntimeError(f"discovery LP failed: {feasibility.message}")

    support = np.flatnonzero(feasibility.x > 1e-10)
    if len(support) < 46:
        support = np.flatnonzero(feasibility.x > 1e-12)
    if len(support) < 46:
        raise RuntimeError(f"expected at least 46 positive columns, found {len(support)}")
    support, support_weights = reduce_support(scaled_Aeq, support, feasibility.x[support], 46)

    support_Aeq = scaled_Aeq[:, support]
    Aeq_maxmin = np.hstack((support_Aeq, np.zeros((46, 1))))
    Aub_maxmin = np.hstack((-np.eye(46), np.ones((46, 1))))
    maxmin = linprog(
        np.r_[np.zeros(46), -1.0],
        A_eq=Aeq_maxmin,
        b_eq=scaled_target,
        A_ub=Aub_maxmin,
        b_ub=np.zeros(46),
        bounds=[(0.0, None)] * 47,
        method="highs",
    )
    if not maxmin.success:
        raise RuntimeError(f"max-min reweighting failed: {maxmin.message}")
    selected_weights = maxmin.x[:46]
    min_weight = float(maxmin.x[-1])
    if min_weight <= 1e-8 or np.any(selected_weights <= 0):
        raise RuntimeError(f"selected support is not robustly positive: {min_weight}")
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
    if len({tuple(sorted((atom["a"], atom["b"]))) for atom in selected_atoms}) != 46:
        raise AssertionError("selected support contains duplicate atoms modulo translation")

    input_data = {
        "schema": "eui_n42_period_two_nine_quartic_six_degree8_input_v1",
        "status": "frozen_nine_quartic_six_degree8_discovery_support",
        "N": N,
        "n": n,
        "precision_bits": 512,
        "family": "strictly-positive period-two nearest-neighbour cycle couplings",
        "atoms": selected_atoms,
        "quartic_witnesses": [list(I) for I in QUARTICS],
        "degree8_harmonic_witnesses": [list(I) for I in PROBES],
        "discovery": {
            "method": "HiGHS feasibility LP over the 45-base Run-82 warm start plus 50,000 log-uniform positive period-two candidates, nullspace support reduction, then max-min weight optimization",
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "seed": SEED,
            "candidate_count": CANDIDATE_COUNT,
            "search_box": "a,b independently log-uniform on [1e-2, 10^2.7]",
            "equation_count": 46,
            "support_size": 46,
            "discovery_minimum_weight": min_weight,
            "discovery_maximum_weight": float(selected_weights.max()),
            "max_scaled_equality_residual": scaled_residual,
            "selected_weights": [repr(float(x)) for x in selected_weights],
            "warm_start_sha256": hashlib.sha256(WARM_INPUT.read_bytes()).hexdigest(),
            "previous_full_quartic_audit_sha256": hashlib.sha256(PREVIOUS_AUDIT.read_bytes()).hexdigest(),
            "note": "Floating-point discovery only. Exact-real weights and all claimed moments are reconstructed independently by the 512-bit Arb verifier.",
        },
        "scope": "Candidate support for all 861 pair coordinates, nine complete quartic D42 orbits, and six degree-eight harmonic D42 orbits. Not a complete quartic, degree-eight, or all-even-moment ensemble.",
    }
    OUTPUT_INPUT.write_text(json.dumps(input_data, indent=2, sort_keys=True) + "\n")
    discovery_record = {
        "status": "reproduced_nine_quartic_six_degree8_discovery_support",
        "discovery_only": True,
        "seed": SEED,
        "candidate_count": CANDIDATE_COUNT,
        "support_size": len(selected_atoms),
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

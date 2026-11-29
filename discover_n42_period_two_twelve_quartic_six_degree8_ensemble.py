#!/usr/bin/env python3
"""Deterministic discovery for a twelve-quartic N=42 period-two support.

Run-86 proved that Run-85's 48-orbit support cannot be reweighted to match
I12. This discovery therefore adds genuinely new candidate columns.
Floating-point output is discovery only; the independent Arb verifier certifies.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

import discover_n42_period_two_eleven_quartic_six_degree8_ensemble as previous

ROOT = Path(__file__).resolve().parent
WARM_INPUT = ROOT / "evidence/n42_period_two_eleven_quartic_six_degree8_atoms.json"
PREVIOUS_AUDIT = ROOT / "evidence/n42_period_two_eleven_quartic_six_degree8_all_quartics_arb.json"
OUTPUT_INPUT = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_atoms.json"
OUTPUT_DISCOVERY = ROOT / "evidence/n42_period_two_twelve_quartic_six_degree8_discovery.json"

N, n = 42, 21
SCREENING_SEEDS = [2026112940, 2026112941, 2026112942]
CANDIDATE_COUNT = 50_000
LOG10_MIN, LOG10_MAX = -2.0, 2.7
SENSITIVITY_EPSILON = 1e-5
NEW_QUARTIC = (0, 4, 12, 32)
QUARTICS = previous.QUARTICS + [NEW_QUARTIC]
PROBES = previous.PROBES
base = previous.base

EXPECTED_WARM_GIT_BLOB = "b718c9ff3d2cbfeac0699119707f2393938a5131"
EXPECTED_AUDIT_GIT_BLOB = "7fb72ce52153d1a46a02c7652d0e576db3fa5c16"
EXPECTED_WARM_SHA256 = "889f05617f0c55670d5ba6021475fc27fbdfcfbcf89cb3bafa7ebd5c3b886987"


def git_blob_sha(path):
    raw = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()


def canonical_d42(indices):
    return min(
        tuple(sorted((sign * i + shift) % N for i in indices))
        for sign in (1, -1)
        for shift in range(N)
    )


def feature_batch(a, b):
    old = previous.feature_batch(a, b)
    C, S = base.build_cs_batch(a, b)
    C1, S1 = base.build_cs_batch(b, a)
    new_quartic = (
        base.quartic_minor_batch(NEW_QUARTIC, C, S)
        + base.quartic_minor_batch(NEW_QUARTIC, C1, S1)
    ) / 2.0
    # Eleven-quartic columns are 30 pair + 11 quartic + 6 degree-eight.
    return np.column_stack((old[:, :41], new_quartic, old[:, 41:]))


def target_vector():
    return np.r_[
        np.full(30, -1.0 / 41.0),
        np.full(12, 1.0 / 533.0),
        np.zeros(6),
        1.0,
    ]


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
            if not np.isfinite(step):
                continue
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
        raise RuntimeError("reduced support is not a full-rank square basis")
    return support, weights


def local_sensitivity(atoms, target):
    aa = np.asarray([float(atom["a"]) for atom in atoms])
    bb = np.asarray([float(atom["b"]) for atom in atoms])
    features = feature_batch(aa, bb)
    matrix = np.vstack((features.T, np.ones(len(atoms))))
    weights = np.linalg.solve(matrix, target)
    if not np.all(weights > 0):
        raise RuntimeError("selected support has a nonpositive reconstructed weight")
    maximum_absolute = 0.0
    maximum_relative = 0.0
    worst = None
    eps = SENSITIVITY_EPSILON
    for j in range(len(atoms)):
        for parameter in ("a", "b"):
            ap, am = aa.copy(), aa.copy()
            bp, bm = bb.copy(), bb.copy()
            if parameter == "a":
                ap[j] *= np.exp(eps)
                am[j] *= np.exp(-eps)
            else:
                bp[j] *= np.exp(eps)
                bm[j] *= np.exp(-eps)
            fp = feature_batch(ap[j:j + 1], bp[j:j + 1])[0]
            fm = feature_batch(am[j:j + 1], bm[j:j + 1])[0]
            plus, minus = matrix.copy(), matrix.copy()
            plus[:-1, j] = fp
            minus[:-1, j] = fm
            derivative = (
                np.linalg.solve(plus, target) - np.linalg.solve(minus, target)
            ) / (2.0 * eps)
            absolute = float(np.max(np.abs(derivative)))
            relative = float(np.max(np.abs(derivative) / np.maximum(np.abs(weights), 1e-12)))
            if absolute > maximum_absolute:
                maximum_absolute = absolute
                worst = {"atom_index": j, "parameter": parameter}
            maximum_relative = max(maximum_relative, relative)
    return {
        "epsilon": eps,
        "max_abs_dweight_dlog_parameter": maximum_absolute,
        "max_relative_dweight_dlog_parameter": maximum_relative,
        "worst_parameter": worst,
    }


def discover_seed(seed, warm_atoms, warm_features, target):
    rng = np.random.default_rng(seed)
    a = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    b = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    all_features = np.vstack((warm_features, feature_batch(a, b)))
    Aeq = np.vstack((all_features.T, np.ones((1, len(all_features)))))
    scales = np.maximum(np.max(np.abs(Aeq), axis=1), np.abs(target))
    scaled_Aeq = Aeq / scales[:, None]
    scaled_target = target / scales
    result = linprog(
        np.zeros(len(all_features)),
        A_eq=scaled_Aeq,
        b_eq=scaled_target,
        bounds=[(0.0, None)] * len(all_features),
        method="highs",
        options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9},
    )
    if not result.success:
        raise RuntimeError(result.message)
    support = np.flatnonzero(result.x > 1e-10)
    if len(support) < 49:
        support = np.flatnonzero(result.x > 1e-12)
    if len(support) < 49:
        raise RuntimeError(f"LP returned only {len(support)} positive columns")
    support, _ = reduce_support(scaled_Aeq, support, result.x[support], 49)
    atoms = []
    for index in support:
        if index < len(warm_atoms):
            atoms.append(warm_atoms[int(index)])
        else:
            j = int(index - len(warm_atoms))
            atoms.append({"a": repr(float(a[j])), "b": repr(float(b[j]))})
    if len({tuple(sorted((atom["a"], atom["b"]))) for atom in atoms}) != 49:
        raise RuntimeError("support contains duplicate atoms modulo one-site translation")
    selected_features = feature_batch(
        np.asarray([float(atom["a"]) for atom in atoms]),
        np.asarray([float(atom["b"]) for atom in atoms]),
    )
    matrix = np.vstack((selected_features.T, np.ones(49)))
    weights = np.linalg.solve(matrix, target)
    if not np.all(weights > 0):
        raise RuntimeError("re-solved support has a nonpositive weight")
    residual = float(np.max(np.abs(matrix @ weights - target)))
    scaled_residual = float(np.max(np.abs(scaled_Aeq[:, support] @ weights - scaled_target)))
    sensitivity = local_sensitivity(atoms, target)
    record = {
        "seed": seed,
        "support_size": 49,
        "minimum_weight": float(weights.min()),
        "maximum_weight": float(weights.max()),
        "condition_number_2": float(np.linalg.cond(matrix)),
        "minimum_singular_value": float(np.linalg.svd(matrix, compute_uv=False)[-1]),
        "max_abs_dweight_dlog_parameter": sensitivity["max_abs_dweight_dlog_parameter"],
        "max_relative_dweight_dlog_parameter": sensitivity["max_relative_dweight_dlog_parameter"],
        "worst_parameter": sensitivity["worst_parameter"],
        "max_equality_residual": residual,
        "max_scaled_equality_residual": scaled_residual,
    }
    if scaled_residual >= 1e-9:
        raise RuntimeError(f"scaled residual too large: {scaled_residual}")
    return {"record": record, "atoms": atoms, "weights": weights, "sensitivity": sensitivity}


def main():
    if np.__version__ != "2.3.5" or scipy.__version__ != "1.17.0":
        raise RuntimeError(f"pinned NumPy/SciPy mismatch: {np.__version__}/{scipy.__version__}")
    if git_blob_sha(WARM_INPUT) != EXPECTED_WARM_GIT_BLOB:
        raise AssertionError("eleven-quartic warm-start blob changed")
    if git_blob_sha(PREVIOUS_AUDIT) != EXPECTED_AUDIT_GIT_BLOB:
        raise AssertionError("eleven-quartic full-audit blob changed")
    warm_raw = WARM_INPUT.read_bytes()
    if hashlib.sha256(warm_raw).hexdigest() != EXPECTED_WARM_SHA256:
        raise AssertionError("eleven-quartic atom SHA256 changed")
    warm = json.loads(warm_raw)
    audit = json.loads(PREVIOUS_AUDIT.read_text())
    if warm["status"] != "frozen_eleven_quartic_six_degree8_discovery_support":
        raise AssertionError("unexpected eleven-quartic warm-start status")
    if len(warm["atoms"]) != 48 or len(warm["quartic_witnesses"]) != 11:
        raise AssertionError("expected the frozen 48-atom / eleven-quartic warm start")
    if audit["status"] != "certified_full_quartic_orbit_audit_of_eleven_quartic_partial_ensemble":
        raise AssertionError("eleven-quartic parent audit is not certified")
    if tuple(audit["closest_strict_mismatch_by_midpoint"]["representative"]) != NEW_QUARTIC:
        raise AssertionError("twelfth quartic is not the latest certified closest miss")
    if audit["nondefining_orbits_inconclusive_at_512_bits"] != 0:
        raise AssertionError("parent full-quartic audit has inconclusive nondefining intervals")
    if len({canonical_d42(I) for I in QUARTICS}) != 12:
        raise AssertionError("twelve quartic constraints are not distinct D42 orbits")

    target = target_vector()
    warm_atoms = warm["atoms"]
    warm_features = feature_batch(
        np.asarray([float(atom["a"]) for atom in warm_atoms]),
        np.asarray([float(atom["b"]) for atom in warm_atoms]),
    )
    screened, failures = [], []
    for seed in SCREENING_SEEDS:
        try:
            screened.append(discover_seed(seed, warm_atoms, warm_features, target))
        except Exception as exc:
            failures.append({"seed": seed, "error": str(exc)})
    if not screened:
        raise RuntimeError("all deterministic candidate pools failed: " + json.dumps(failures))
    selected = min(
        screened,
        key=lambda item: (
            item["record"]["max_abs_dweight_dlog_parameter"],
            -item["record"]["minimum_weight"],
            item["record"]["condition_number_2"],
        ),
    )
    atoms = selected["atoms"]
    selected_record = selected["record"]
    sensitivity = selected["sensitivity"]
    input_data = {
        "schema": "eui_n42_period_two_twelve_quartic_six_degree8_input_v1",
        "status": "frozen_twelve_quartic_six_degree8_discovery_support",
        "N": N,
        "n": n,
        "precision_bits": 512,
        "family": "strictly-positive period-two nearest-neighbour cycle couplings",
        "atoms": atoms,
        "quartic_witnesses": [list(I) for I in QUARTICS],
        "degree8_harmonic_witnesses": [list(I) for I in PROBES],
        "discovery": {
            "method": "Deterministic log-uniform candidate pools; positive full-rank 49-column support selected by finite-difference weight sensitivity.",
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "screening_seeds": SCREENING_SEEDS,
            "successful_seeds": [x["record"]["seed"] for x in screened],
            "failed_seeds": failures,
            "selected_seed": selected_record["seed"],
            "candidate_count_per_seed": CANDIDATE_COUNT,
            "search_box": "a,b independently log-uniform on [1e-2, 10^2.7]",
            "equation_count": 49,
            "support_size": 49,
            "warm_start_blob_sha": EXPECTED_WARM_GIT_BLOB,
            "previous_full_quartic_audit_blob_sha": EXPECTED_AUDIT_GIT_BLOB,
            "note": "Floating-point discovery only; exact-real weights are independently reconstructed by the 512-bit Arb verifier.",
        },
        "scope": "Candidate support for all 861 pair coordinates, twelve complete quartic D42 orbits, and six degree-eight harmonic probes; not a complete quartic, degree-eight, or all-even-moment ensemble.",
    }
    OUTPUT_INPUT.write_text(json.dumps(input_data, indent=2, sort_keys=True) + "\n")
    atom_sha = hashlib.sha256(OUTPUT_INPUT.read_bytes()).hexdigest()
    discovery_record = {
        "schema": "eui_n42_period_two_twelve_quartic_six_degree8_discovery_v1",
        "status": "reproduced_twelve_quartic_six_degree8_discovery_support",
        "discovery_only": True,
        "screening_seeds": SCREENING_SEEDS,
        "successful_seeds": [x["record"]["seed"] for x in screened],
        "failed_seeds": failures,
        "selected_seed": selected_record["seed"],
        "candidate_count_per_seed": CANDIDATE_COUNT,
        "support_size": len(atoms),
        "minimum_weight": selected_record["minimum_weight"],
        "maximum_weight": selected_record["maximum_weight"],
        "max_scaled_equality_residual": selected_record["max_scaled_equality_residual"],
        "condition_number_2": selected_record["condition_number_2"],
        "max_abs_dweight_dlog_parameter": sensitivity["max_abs_dweight_dlog_parameter"],
        "max_relative_dweight_dlog_parameter": sensitivity["max_relative_dweight_dlog_parameter"],
        "worst_parameter": sensitivity["worst_parameter"],
        "atom_input_sha256": atom_sha,
        "selected_weights": [repr(float(x)) for x in selected["weights"]],
        "screening_records": [x["record"] for x in screened],
    }
    OUTPUT_DISCOVERY.write_text(json.dumps(discovery_record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(discovery_record, indent=2), flush=True)


if __name__ == "__main__":
    main()

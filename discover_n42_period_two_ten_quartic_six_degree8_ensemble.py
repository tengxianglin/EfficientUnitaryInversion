#!/usr/bin/env python3
"""Conditioning-aware discovery of a ten-quartic N=42 period-two ensemble.

Three deterministic 50,000-column candidate pools are screened.  Among the
full-rank 47-atom supports, selection minimizes the maximum central finite-
difference sensitivity of the exact linear weights to log-coupling changes.
This is discovery only; the separate Arb verifier reconstructs the exact-real
weights from the frozen decimal couplings.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

import discover_n42_period_two_nine_quartic_six_degree8_ensemble as previous

ROOT = Path(__file__).resolve().parent
WARM_INPUT = ROOT / "evidence/n42_period_two_nine_quartic_six_degree8_atoms.json"
PREVIOUS_AUDIT = ROOT / "evidence/n42_period_two_nine_quartic_six_degree8_all_quartics_arb.json"
OUTPUT_INPUT = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_atoms.json"
OUTPUT_DISCOVERY = ROOT / "evidence/n42_period_two_ten_quartic_six_degree8_discovery.json"

N, n = 42, 21
SCREENING_SEEDS = [2026112904, 2026112906, 2026112915]
CANDIDATE_COUNT = 50_000
LOG10_MIN, LOG10_MAX = -2.0, 2.7
SENSITIVITY_EPSILON = 1e-5
NEW_QUARTIC = (0, 1, 10, 12)
QUARTICS = previous.QUARTICS + [NEW_QUARTIC]
PROBES = previous.PROBES
base = previous.base
EXPECTED_WARM_GIT_BLOB = "fec3c89389970017d1656c85425a757bc0d64886"
EXPECTED_AUDIT_GIT_BLOB = "0a3cabe7956bb4782d01b8416dc4853c1475fea0"


def git_blob_sha(path):
    raw = path.read_bytes()
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    return hashlib.sha1(header + raw).hexdigest()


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
    # Nine-quartic columns are 30 pair + 9 quartic + 6 degree-eight.
    return np.column_stack((old[:, :39], new_quartic, old[:, 39:]))


def target_vector():
    return np.r_[
        np.full(30, -1.0 / 41.0),
        np.full(10, 1.0 / 533.0),
        np.zeros(6),
        1.0,
    ]


def local_sensitivity(atoms, target):
    """Finite-difference d(weight)/d(log a_j or log b_j), discovery diagnostic."""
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
            matrix_plus, matrix_minus = matrix.copy(), matrix.copy()
            matrix_plus[:-1, j] = fp
            matrix_minus[:-1, j] = fm
            weights_plus = np.linalg.solve(matrix_plus, target)
            weights_minus = np.linalg.solve(matrix_minus, target)
            derivative = (weights_plus - weights_minus) / (2.0 * eps)
            absolute = float(np.max(np.abs(derivative)))
            relative = float(np.max(
                np.abs(derivative) / np.maximum(np.abs(weights), 1e-12)
            ))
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
    candidate_features = feature_batch(a, b)
    all_features = np.vstack((warm_features, candidate_features))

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
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not result.success:
        raise RuntimeError(f"seed {seed} discovery LP failed: {result.message}")

    support = np.flatnonzero(result.x > 1e-10)
    if len(support) != 47:
        support = np.flatnonzero(result.x > 1e-12)
    if len(support) != 47:
        raise RuntimeError(
            f"seed {seed} produced support size {len(support)}, expected 47"
        )

    atoms = []
    for index in support:
        if index < len(warm_atoms):
            atoms.append(warm_atoms[int(index)])
        else:
            j = int(index - len(warm_atoms))
            atoms.append({"a": repr(float(a[j])), "b": repr(float(b[j]))})
    if len({tuple(sorted((atom["a"], atom["b"]))) for atom in atoms}) != 47:
        raise RuntimeError(f"seed {seed} support has duplicate atoms modulo translation")

    selected_features = feature_batch(
        np.asarray([float(atom["a"]) for atom in atoms]),
        np.asarray([float(atom["b"]) for atom in atoms]),
    )
    matrix = np.vstack((selected_features.T, np.ones(47)))
    weights = np.linalg.solve(matrix, target)
    residual = float(np.max(np.abs(matrix @ weights - target)))
    scaled_residual = float(np.max(np.abs(scaled_Aeq[:, support] @ weights - scaled_target)))
    if not np.all(weights > 0):
        raise RuntimeError(f"seed {seed} has a nonpositive re-solved weight")

    sensitivity = local_sensitivity(atoms, target)
    record = {
        "seed": seed,
        "support_size": len(atoms),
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
    return {
        "record": record,
        "atoms": atoms,
        "weights": weights,
        "matrix": matrix,
        "sensitivity": sensitivity,
    }


def main():
    if np.__version__ != "2.3.5" or scipy.__version__ != "1.17.0":
        raise RuntimeError(
            "Pinned to NumPy 2.3.5 / SciPy 1.17.0; found "
            f"NumPy {np.__version__} / SciPy {scipy.__version__}."
        )
    if git_blob_sha(WARM_INPUT) != EXPECTED_WARM_GIT_BLOB:
        raise AssertionError("the nine-quartic warm-start blob changed")
    if git_blob_sha(PREVIOUS_AUDIT) != EXPECTED_AUDIT_GIT_BLOB:
        raise AssertionError("the previous full-quartic audit blob changed")

    warm = json.loads(WARM_INPUT.read_text())
    audit = json.loads(PREVIOUS_AUDIT.read_text())
    if warm["status"] != "frozen_nine_quartic_six_degree8_discovery_support":
        raise AssertionError("unexpected warm-start status")
    if len(warm["atoms"]) != 46 or len(warm["quartic_witnesses"]) != 9:
        raise AssertionError("expected the frozen 46-atom / nine-quartic warm start")
    if audit["status"] != "certified_full_quartic_orbit_audit_of_nine_quartic_partial_ensemble":
        raise AssertionError("the previous full-quartic audit is not certified")
    if tuple(audit["closest_strict_mismatch_by_midpoint"]["representative"]) != NEW_QUARTIC:
        raise AssertionError("the tenth quartic is not the latest certified closest miss")
    if audit["nondefining_orbits_inconclusive_at_512_bits"] != 0:
        raise AssertionError("the previous quartic audit contains unresolved intervals")
    if len({canonical_d42(I) for I in QUARTICS}) != 10:
        raise AssertionError("the ten quartic constraints are not distinct D42 orbits")

    target = target_vector()
    warm_atoms = warm["atoms"]
    warm_features = feature_batch(
        np.asarray([float(atom["a"]) for atom in warm_atoms]),
        np.asarray([float(atom["b"]) for atom in warm_atoms]),
    )
    screened = [
        discover_seed(seed, warm_atoms, warm_features, target)
        for seed in SCREENING_SEEDS
    ]
    selected = min(
        screened,
        key=lambda item: (
            item["record"]["max_abs_dweight_dlog_parameter"],
            -item["record"]["minimum_weight"],
            item["record"]["condition_number_2"],
        ),
    )
    if selected["record"]["seed"] != 2026112915:
        raise AssertionError("the pinned sensitivity-screen winner changed")

    atoms = selected["atoms"]
    weights = selected["weights"]
    matrix = selected["matrix"]
    sensitivity = selected["sensitivity"]
    selected_record = selected["record"]
    screening_records = [item["record"] for item in screened]

    input_data = {
        "schema": "eui_n42_period_two_ten_quartic_six_degree8_input_v1",
        "status": "frozen_ten_quartic_six_degree8_discovery_support",
        "N": N,
        "n": n,
        "precision_bits": 512,
        "family": "strictly-positive period-two nearest-neighbour cycle couplings",
        "atoms": atoms,
        "quartic_witnesses": [list(I) for I in QUARTICS],
        "degree8_harmonic_witnesses": [list(I) for I in PROBES],
        "discovery": {
            "method": (
                "Three-seed deterministic log-uniform candidate screening; choose the "
                "full-rank 47-column support with the smallest maximum central finite-"
                "difference sensitivity of exact linear weights to log-coupling perturbations."
            ),
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "screening_seeds": SCREENING_SEEDS,
            "selected_seed": selected_record["seed"],
            "candidate_count_per_seed": CANDIDATE_COUNT,
            "search_box": "a,b independently log-uniform on [1e-2, 10^2.7]",
            "equation_count": 47,
            "support_size": 47,
            "minimum_weight": selected_record["minimum_weight"],
            "maximum_weight": selected_record["maximum_weight"],
            "max_scaled_equality_residual": selected_record["max_scaled_equality_residual"],
            "moment_matrix_condition_number_2": selected_record["condition_number_2"],
            "moment_matrix_determinant_binary64": float(np.linalg.det(matrix)),
            "minimum_singular_value_binary64": selected_record["minimum_singular_value"],
            "local_sensitivity": {
                "finite_difference": "central difference in log(a_j) or log(b_j)",
                "epsilon": sensitivity["epsilon"],
                "max_abs_dweight_dlog_parameter": sensitivity["max_abs_dweight_dlog_parameter"],
                "max_relative_dweight_dlog_parameter": sensitivity["max_relative_dweight_dlog_parameter"],
                "worst_parameter": sensitivity["worst_parameter"],
                "interpretation": "Discovery-stage conditioning diagnostic only; not used in the Arb proof.",
            },
            "screening_records": screening_records,
            "selected_weights": [repr(float(x)) for x in weights],
            "warm_start_blob_sha": EXPECTED_WARM_GIT_BLOB,
            "previous_full_quartic_audit_blob_sha": EXPECTED_AUDIT_GIT_BLOB,
            "note": (
                "Floating-point discovery and sensitivity screening only. Exact-real weights "
                "and all claimed moments are reconstructed independently by the 512-bit Arb verifier."
            ),
        },
        "scope": (
            "Candidate support for all 861 pair coordinates, ten complete quartic D42 orbits, "
            "and six degree-eight harmonic D42 probes. Not a complete quartic, degree-eight, "
            "or all-even-moment ensemble."
        ),
    }
    OUTPUT_INPUT.write_text(json.dumps(input_data, indent=2, sort_keys=True) + "\n")
    atom_sha = hashlib.sha256(OUTPUT_INPUT.read_bytes()).hexdigest()
    discovery_record = {
        "schema": "eui_n42_period_two_ten_quartic_six_degree8_discovery_v1",
        "status": "reproduced_ten_quartic_six_degree8_discovery_support",
        "discovery_only": True,
        "screening_seeds": SCREENING_SEEDS,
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
        "selected_weights": [repr(float(x)) for x in weights],
        "screening_records": screening_records,
    }
    OUTPUT_DISCOVERY.write_text(json.dumps(discovery_record, indent=2, sort_keys=True) + "\n")
    print(json.dumps(discovery_record, indent=2), flush=True)


if __name__ == "__main__":
    main()

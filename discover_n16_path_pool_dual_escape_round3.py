#!/usr/bin/env python3
"""Third N=16 column-generation round with continuous multistart pricing.

The finite-pool LP and L-BFGS-B search are discovery only. The frozen
rational-decimal atom and affine functional are checked independently by Arb.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import discover_n16_path_pool_dual_escape as base

ROOT = Path(__file__).resolve().parent
ROUND1_INPUT = ROOT / "evidence/n16_path_pool_dual_escape_input.json"
ROUND1_ARB = ROOT / "evidence/n16_path_pool_dual_escape_arb.json"
ROUND2_INPUT = ROOT / "evidence/n16_path_pool_dual_escape_round2_input.json"
ROUND2_ARB = ROOT / "evidence/n16_path_pool_dual_escape_round2_arb.json"
OUTPUT = ROOT / "evidence/n16_path_pool_dual_escape_round3_input.json"

POOL_SIZE = 10_000
PRICING_SIZE = 5_000
INITIAL_SEED = 2026112902
PRICING_SEED = 2026112935
N_STARTS = 6
MAXITER = 45
LOG_BOUNDS = (float(np.log(1e-4)), float(np.log(20.0)))
COMPLEX_STEP = 1e-20


def certified_path(input_path: Path, arb_path: Path, expected_status: str) -> tuple[np.ndarray, str]:
    raw = input_path.read_bytes()
    data = json.loads(raw)
    cert = json.loads(arb_path.read_text())
    digest = hashlib.sha256(raw).hexdigest()
    if cert.get("input_sha256") != digest:
        raise AssertionError(f"{arb_path.name} does not certify {input_path.name}")
    if cert.get("status") != expected_status:
        raise AssertionError(f"unexpected prior certificate status in {arb_path.name}")
    path = np.asarray([float(x) for x in data["path_parameters"]], dtype=float)
    if path.shape != (7,) or np.any(path <= 0):
        raise AssertionError(f"{input_path.name} does not contain a positive 7-vector")
    return path, digest


def feature_vector_complex(path: np.ndarray) -> np.ndarray:
    """Analytic continuation of the frozen feature map for complex-step AD."""
    path = np.asarray(path, dtype=np.complex128)
    couplings = np.asarray(
        [float(base.EPSILON), *path, *path[::-1], float(base.EPSILON)],
        dtype=np.complex128,
    )
    generator = np.zeros((base.N, base.N), dtype=np.complex128)
    for j, coupling in enumerate(couplings):
        generator[j, (j + 1) % base.N] = 2.0 * coupling
        generator[(j + 1) % base.N, j] = -2.0 * coupling
    from scipy.linalg import expm

    rotation = expm(generator)
    q = rotation * ((-1.0) ** np.arange(base.N))[None, :]
    result = np.empty(base.FEATURE_COUNT, dtype=np.complex128)
    for _order, (subsets, group_ids) in base.FLAT_BY_ORDER.items():
        blocks = q[subsets[:, :, None], subsets[:, None, :]]
        determinants = np.linalg.det(blocks)
        sums = np.zeros(base.FEATURE_COUNT, dtype=np.complex128)
        np.add.at(sums, group_ids, determinants)
        counts = np.bincount(group_ids, minlength=base.FEATURE_COUNT)
        active = counts > 0
        result[active] = sums[active] / counts[active]
    return result


def main() -> None:
    round1_path, round1_hash = certified_path(
        ROUND1_INPUT, ROUND1_ARB, "arb_certified_n16_physical_escape_of_candidate_dual"
    )
    round2_path, round2_hash = certified_path(
        ROUND2_INPUT, ROUND2_ARB, "arb_certified_n16_round2_physical_escape_of_candidate_dual"
    )
    round2_data = json.loads(ROUND2_INPUT.read_text())
    if round2_data.get("previous_round_input_sha256") != round1_hash:
        raise AssertionError("round-2 input does not pin the certified round-1 input")

    target = np.asarray(
        [-1.0 / 15.0] * 7
        + [1.0 / 65.0] * 51
        + [-1.0 / 143.0] * 133
        + [7.0 / 1287.0] * 65,
        dtype=float,
    )

    # Reconstruct the same deterministic base pool, then append both independently
    # Arb-certified physical atoms. No discovery LP weights are treated as evidence.
    rng = np.random.default_rng(INITIAL_SEED)
    pool = np.column_stack(
        [base.feature_vector(base.sample_path(rng)) for _ in range(POOL_SIZE)]
    )
    pool = np.column_stack((
        pool,
        base.feature_vector(round1_path),
        base.feature_vector(round2_path),
    ))
    scales = pool.std(axis=1)
    if np.any(scales <= 0):
        raise AssertionError("feature scaling contains a zero standard deviation")

    phase, _rhs = base.phase_one(pool, target, scales)
    dual = np.asarray(phase.eqlin.marginals, dtype=float)
    pool_scores = dual[0] + dual[1:] @ (pool / scales[:, None])
    pool_max = float(np.max(pool_scores))
    if pool_max > 1e-7:
        raise AssertionError(f"round-3 dual violates its own pool: {pool_max}")

    coefficients = dual[1:] / scales

    def score_real(path: np.ndarray) -> float:
        return float(dual[0] + np.dot(coefficients, base.feature_vector(path)))

    def score_complex_log(log_path: np.ndarray) -> complex:
        path = np.exp(np.asarray(log_path, dtype=np.complex128))
        return complex(dual[0] + np.dot(coefficients, feature_vector_complex(path)))

    def gradient_log(log_path: np.ndarray) -> np.ndarray:
        point = np.asarray(log_path, dtype=float)
        gradient = np.empty(7, dtype=float)
        for j in range(7):
            perturbed = point.astype(np.complex128)
            perturbed[j] += 1j * COMPLEX_STEP
            gradient[j] = np.imag(score_complex_log(perturbed)) / COMPLEX_STEP
        return gradient

    def objective(log_path: np.ndarray) -> float:
        return -score_real(np.exp(np.asarray(log_path, dtype=float)))

    def objective_gradient(log_path: np.ndarray) -> np.ndarray:
        return -gradient_log(log_path)

    # Verify the complex-step derivative against an independent central difference
    # before using it in the continuous optimizer.
    check_point = np.log(np.asarray([0.2, 0.7, 1.3, 2.1, 0.4, 3.0, 0.9]))
    complex_gradient = gradient_log(check_point)
    finite_gradient = np.empty(7, dtype=float)
    fd_step = 2e-5
    for j in range(7):
        plus = check_point.copy()
        minus = check_point.copy()
        plus[j] += fd_step
        minus[j] -= fd_step
        finite_gradient[j] = (
            score_real(np.exp(plus)) - score_real(np.exp(minus))
        ) / (2.0 * fd_step)
    gradient_defect = float(
        np.max(np.abs(complex_gradient - finite_gradient))
        / max(1.0, float(np.max(np.abs(finite_gradient))))
    )
    if not np.isfinite(gradient_defect) or gradient_defect > 2e-5:
        raise AssertionError(f"complex-step gradient regression failed: {gradient_defect}")

    pricing_rng = np.random.default_rng(PRICING_SEED)
    pricing_paths = [base.sample_path(pricing_rng) for _ in range(PRICING_SIZE)]
    pricing_pool = np.column_stack([base.feature_vector(path) for path in pricing_paths])
    pricing_scores = dual[0] + dual[1:] @ (pricing_pool / scales[:, None])
    order = np.argsort(pricing_scores)[::-1]
    starts = [pricing_paths[int(index)] for index in order[:N_STARTS]]

    optimized = []
    for start_index, path in enumerate(starts):
        result = minimize(
            objective,
            np.log(path),
            method="L-BFGS-B",
            jac=objective_gradient,
            bounds=[LOG_BOUNDS] * 7,
            options={
                "maxiter": MAXITER,
                "maxfun": 500,
                "ftol": 1e-12,
                "gtol": 1e-7,
                "maxls": 20,
            },
        )
        candidate = np.exp(np.asarray(result.x, dtype=float))
        optimized.append({
            "start_index": start_index,
            "success": bool(result.success),
            "message": str(result.message),
            "iterations": int(result.nit),
            "function_evaluations": int(result.nfev),
            "score_binary64": score_real(candidate),
            "path": candidate,
        })

    # Compare the best optimized point with all random pricing points. Freeze
    # only a 12-decimal rational path; the Arb verifier recomputes its exact value.
    random_best_index = int(order[0])
    candidates = [
        (float(pricing_scores[random_best_index]), pricing_paths[random_best_index], "random")
    ]
    candidates.extend((item["score_binary64"], item["path"], "lbfgsb") for item in optimized)
    best_score, best_path, best_source = max(candidates, key=lambda item: item[0])
    path_strings = [format(float(value), ".12f") for value in best_path]
    frozen_path = np.asarray([float(value) for value in path_strings], dtype=float)
    frozen_feature = base.feature_vector(frozen_path)
    dual_strings = [format(float(value), ".17g") for value in dual]
    scale_strings = [format(float(value), ".17g") for value in scales]
    frozen_dual = np.asarray([float(value) for value in dual_strings])
    frozen_scales = np.asarray([float(value) for value in scale_strings])
    target_score = float(
        frozen_dual[0] + np.dot(frozen_dual[1:], target / frozen_scales)
    )
    atom_score = float(
        frozen_dual[0] + np.dot(frozen_dual[1:], frozen_feature / frozen_scales)
    )
    frozen_pool_max = float(np.max(
        frozen_dual[0] + frozen_dual[1:] @ (pool / frozen_scales[:, None])
    ))

    if target_score <= 0:
        raise AssertionError(f"phase-I dual target score is not positive: {target_score}")
    if frozen_pool_max > 1e-7:
        raise AssertionError(f"rounded round-3 dual violates its pool: {frozen_pool_max}")

    data = {
        "schema": "eui-n16-path-pool-dual-escape-round3-input-v1",
        "round": 3,
        "N": base.N,
        "endpoint_coupling": base.EPSILON,
        "path_parameters": path_strings,
        "coupling_convention": (
            "c=(eps,a1,...,a7,a7,...,a1,eps); every entry is a positive rational decimal"
        ),
        "dual_coefficients": dual_strings,
        "feature_scales": scale_strings,
        "feature_order": [
            "7 pair orbit averages",
            "51 free quartic orbit averages",
            "133 free sixth-order orbit averages",
            "65 free eighth-order complement-class orbit averages",
        ],
        "coordinate_certificate_commit": "d99545664f7cbebac57443abd51d1ab7ecc2c8f0",
        "coordinate_certificate_sha256": hashlib.sha256(
            (ROOT / "evidence/d16_moment_incidence_reduction.json").read_bytes()
        ).hexdigest(),
        "previous_round_input_sha256": round2_hash,
        "previous_round_arb_sha256": hashlib.sha256(ROUND2_ARB.read_bytes()).hexdigest(),
        "all_prior_certified_atoms_added_as_columns": True,
        "prior_certified_atom_count": 2,
        "discovery": {
            "family": "strictly-positive reflection-symmetric 16-cycle couplings",
            "free_path_parameter_count": 7,
            "initial_pool_seed": INITIAL_SEED,
            "initial_pool_size": POOL_SIZE,
            "added_certified_atoms": 2,
            "pricing_pool_seed": PRICING_SEED,
            "pricing_pool_size": PRICING_SIZE,
            "phase_one_l1_residual_binary64": float(phase.fun),
            "initial_pool_max_dual_score_binary64": pool_max,
            "rounded_dual_pool_max_score_binary64": frozen_pool_max,
            "target_score_binary64": target_score,
            "best_atom_score_binary64": atom_score,
            "best_atom_source": best_source,
            "best_random_pricing_score_binary64": float(pricing_scores[random_best_index]),
            "gradient_check_relative_defect": gradient_defect,
            "optimizer_runs": [
                {
                    "start_index": item["start_index"],
                    "success": item["success"],
                    "message": item["message"],
                    "iterations": item["iterations"],
                    "function_evaluations": item["function_evaluations"],
                    "score_binary64": item["score_binary64"],
                }
                for item in optimized
            ],
            "numpy_version": np.__version__,
            "scipy_version": base.scipy.__version__,
            "status": (
                "finite-pool LP, random pricing and L-BFGS-B continuous pricing are "
                "binary64 discovery only; the frozen atom and functional require Arb verification"
            ),
        },
    }
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "n16_round3_continuous_pricing_frozen",
        "phase_one_l1_residual_binary64": data["discovery"]["phase_one_l1_residual_binary64"],
        "target_score_binary64": target_score,
        "best_atom_score_binary64": atom_score,
        "best_atom_source": best_source,
        "gradient_check_relative_defect": gradient_defect,
        "optimizer_runs": data["discovery"]["optimizer_runs"],
        "path_parameters": path_strings,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""N=16 full-parameter positive-cycle pricing round 4 (16 independent couplings).

The LP and multistart optimizer are discovery only. The frozen exact-rational
atom and affine functional are independently checked by a separate Arb script.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

import discover_n16_path_pool_dual_escape as base

ROOT = Path(__file__).resolve().parent
PARENTS = [
    (
        ROOT / "evidence/n16_path_pool_dual_escape_input.json",
        ROOT / "evidence/n16_path_pool_dual_escape_arb.json",
        "arb_certified_n16_physical_escape_of_candidate_dual",
    ),
    (
        ROOT / "evidence/n16_path_pool_dual_escape_round2_input.json",
        ROOT / "evidence/n16_path_pool_dual_escape_round2_arb.json",
        "arb_certified_n16_round2_physical_escape_of_candidate_dual",
    ),
    (
        ROOT / "evidence/n16_path_pool_dual_escape_round3_input.json",
        ROOT / "evidence/n16_path_pool_dual_escape_round3_arb.json",
        "arb_certified_n16_round3_physical_escape_of_candidate_dual",
    ),
    (
        ROOT / "evidence/n16_fullpath_dual_pricing_input.json",
        ROOT / "evidence/n16_fullpath_dual_pricing_arb.json",
        "arb_certified_n16_fullpath_physical_escape_of_candidate_dual",
    ),
    (
        ROOT / "evidence/n16_fullpath_dual_pricing_round2_input.json",
        ROOT / "evidence/n16_fullpath_dual_pricing_round2_arb.json",
        "arb_certified_n16_fullpath_round2_physical_escape_of_candidate_dual",
    ),
    (
        ROOT / "evidence/n16_fullpath_dual_pricing_round3_input.json",
        ROOT / "evidence/n16_fullpath_dual_pricing_round3_arb.json",
        "arb_certified_n16_fullpath_round3_physical_escape_of_candidate_dual",
    ),
]
OUTPUT = ROOT / "evidence/n16_fullpath_dual_pricing_round4_input.json"

POOL_SIZE = 12_000
PRICING_SIZE = 8_000
INITIAL_SEED = 2026113007
PRICING_SEED = 2026113008
N_STARTS = 16
MAXITER = 180
LOG_BOUNDS = (float(np.log(1e-4)), float(np.log(20.0)))
COMPLEX_STEP = 1e-20


def load_certified_atoms() -> tuple[list[np.ndarray], list[str], list[str]]:
    atoms: list[np.ndarray] = []
    input_hashes: list[str] = []
    arb_hashes: list[str] = []
    for input_path, arb_path, expected_status in PARENTS:
        raw = input_path.read_bytes()
        cert_raw = arb_path.read_bytes()
        cert = json.loads(cert_raw)
        digest = hashlib.sha256(raw).hexdigest()
        if cert.get("input_sha256") != digest or cert.get("status") != expected_status:
            raise AssertionError(f"parent certificate mismatch: {arb_path.name}")
        couplings = np.asarray([float(Fraction(x)) for x in cert["couplings_exact"]])
        if couplings.shape != (base.N,) or np.any(couplings <= 0):
            raise AssertionError(f"parent atom is not a strictly-positive 16-cycle coupling")
        atoms.append(couplings)
        input_hashes.append(digest)
        arb_hashes.append(hashlib.sha256(cert_raw).hexdigest())
    if len(atoms) != 6:
        raise AssertionError("expected exactly six prior certified atoms")
    return atoms, input_hashes, arb_hashes


def build_q_couplings(couplings: np.ndarray) -> np.ndarray:
    couplings = np.asarray(couplings, dtype=float)
    if couplings.shape != (base.N,) or np.any(couplings <= 0):
        raise AssertionError("all 16 independent cycle couplings must be positive")
    generator = np.zeros((base.N, base.N), dtype=float)
    for j, coupling in enumerate(couplings):
        generator[j, (j + 1) % base.N] = 2.0 * coupling
        generator[(j + 1) % base.N, j] = -2.0 * coupling
    rotation = expm(generator)
    return rotation * ((-1.0) ** np.arange(base.N))[None, :]


def feature_vector_couplings(couplings: np.ndarray) -> np.ndarray:
    q = build_q_couplings(couplings)
    result = np.empty(base.FEATURE_COUNT, dtype=float)
    for _order, (subsets, group_ids) in base.FLAT_BY_ORDER.items():
        blocks = q[subsets[:, :, None], subsets[:, None, :]]
        determinants = np.linalg.det(blocks)
        sums = np.bincount(group_ids, weights=determinants, minlength=base.FEATURE_COUNT)
        counts = np.bincount(group_ids, minlength=base.FEATURE_COUNT)
        active = counts > 0
        result[active] = sums[active] / counts[active]
    return result


def feature_vector_complex(couplings: np.ndarray) -> np.ndarray:
    """Analytic continuation of the 16-coupling feature map for complex-step AD."""
    couplings = np.asarray(couplings, dtype=np.complex128)
    generator = np.zeros((base.N, base.N), dtype=np.complex128)
    for j, coupling in enumerate(couplings):
        generator[j, (j + 1) % base.N] = 2.0 * coupling
        generator[(j + 1) % base.N, j] = -2.0 * coupling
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


def sample_couplings(rng: np.random.Generator) -> np.ndarray:
    """Stratified positive sampler targeting structures seen in certified atoms.

    Strata: 30% log-continuous, 20% uniform-continuous, 25% near k*pi/4
    rotation-angle landmarks, and 25% sparse/near-decoupled edge patterns.
    These are discovery heuristics only; every returned coupling is positive.
    """
    mode = rng.random()
    if mode < 0.30:
        return np.exp(rng.uniform(np.log(1e-4), np.log(8.0), size=base.N))
    if mode < 0.50:
        return rng.uniform(0.02, 7.5, size=base.N)
    if mode < 0.75:
        landmarks = np.arange(9, dtype=float) * (np.pi / 4.0)
        centers = rng.choice(landmarks, size=base.N, replace=True)
        jitter = rng.normal(0.0, 0.025, size=base.N)
        return np.clip(centers + jitter, 1e-4, 20.0)

    active = rng.random(base.N) < 0.30
    values = np.empty(base.N, dtype=float)
    values[active] = np.exp(
        rng.uniform(np.log(0.05), np.log(8.0), size=int(active.sum()))
    )
    values[~active] = 1e-4 * np.exp(
        rng.uniform(0.0, 2.0, size=int((~active).sum()))
    )
    return values


def main() -> None:
    prior_atoms, parent_input_hashes, parent_arb_hashes = load_certified_atoms()
    target = np.asarray(
        [-1.0 / 15.0] * 7
        + [1.0 / 65.0] * 51
        + [-1.0 / 143.0] * 133
        + [7.0 / 1287.0] * 65,
        dtype=float,
    )

    # This is the full 16-parameter positive coupling family, not the
    # 7-parameter reflection-symmetric slice used in Runs 96-98.
    rng = np.random.default_rng(INITIAL_SEED)
    pool = np.column_stack(
        [feature_vector_couplings(sample_couplings(rng)) for _ in range(POOL_SIZE)]
    )
    for atom in prior_atoms:
        pool = np.column_stack((pool, feature_vector_couplings(atom)))
    scales = pool.std(axis=1)
    if np.any(scales <= 0):
        raise AssertionError("feature scaling contains a zero standard deviation")

    phase, _rhs = base.phase_one(pool, target, scales)
    dual = np.asarray(phase.eqlin.marginals, dtype=float)
    pool_scores = dual[0] + dual[1:] @ (pool / scales[:, None])
    pool_max = float(np.max(pool_scores))
    if pool_max > 1e-7:
        raise AssertionError(f"full-path candidate dual violates its own pool: {pool_max}")
    coefficients = dual[1:] / scales

    def score_real(couplings: np.ndarray) -> float:
        return float(dual[0] + np.dot(coefficients, feature_vector_couplings(couplings)))

    def score_complex_log(log_couplings: np.ndarray) -> complex:
        couplings = np.exp(np.asarray(log_couplings, dtype=np.complex128))
        return complex(dual[0] + np.dot(coefficients, feature_vector_complex(couplings)))

    def gradient_log(log_couplings: np.ndarray) -> np.ndarray:
        point = np.asarray(log_couplings, dtype=float)
        gradient = np.empty(base.N, dtype=float)
        for j in range(base.N):
            perturbed = point.astype(np.complex128)
            perturbed[j] += 1j * COMPLEX_STEP
            gradient[j] = np.imag(score_complex_log(perturbed)) / COMPLEX_STEP
        return gradient

    def objective(log_couplings: np.ndarray) -> float:
        return -score_real(np.exp(np.asarray(log_couplings, dtype=float)))

    def objective_gradient(log_couplings: np.ndarray) -> np.ndarray:
        return -gradient_log(log_couplings)

    # Regression-check the 16-dimensional complex-step gradient before use.
    check_couplings = np.exp(np.linspace(np.log(0.15), np.log(2.8), base.N))
    check_point = np.log(check_couplings)
    complex_gradient = gradient_log(check_point)
    finite_gradient = np.empty(base.N, dtype=float)
    fd_step = 2e-5
    for j in range(base.N):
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
    if not np.isfinite(gradient_defect) or gradient_defect > 3e-5:
        raise AssertionError(f"16D complex-step gradient regression failed: {gradient_defect}")

    pricing_rng = np.random.default_rng(PRICING_SEED)
    pricing_atoms = [sample_couplings(pricing_rng) for _ in range(PRICING_SIZE)]
    pricing_pool = np.column_stack(
        [feature_vector_couplings(atom) for atom in pricing_atoms]
    )
    pricing_scores = dual[0] + dual[1:] @ (pricing_pool / scales[:, None])
    order = np.argsort(pricing_scores)[::-1]
    starts = [pricing_atoms[int(index)] for index in order[:N_STARTS]]

    optimized = []
    for start_index, atom in enumerate(starts):
        result = minimize(
            objective,
            np.log(atom),
            method="L-BFGS-B",
            jac=objective_gradient,
            bounds=[LOG_BOUNDS] * base.N,
            options={
                "maxiter": MAXITER,
                "maxfun": 1200,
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
            "couplings": candidate,
        })

    random_best_index = int(order[0])
    candidates = [
        (float(pricing_scores[random_best_index]), pricing_atoms[random_best_index], "random")
    ]
    candidates.extend(
        (item["score_binary64"], item["couplings"], "lbfgsb") for item in optimized
    )
    best_score, best_couplings, best_source = max(candidates, key=lambda item: item[0])
    coupling_strings = [format(float(value), ".12f") for value in best_couplings]
    frozen_couplings = np.asarray([float(value) for value in coupling_strings])
    frozen_feature = feature_vector_couplings(frozen_couplings)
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
        raise AssertionError(f"full-path Phase-I dual target score is not positive: {target_score}")
    if frozen_pool_max > 1e-7:
        raise AssertionError(f"rounded full-path dual violates its pool: {frozen_pool_max}")

    data = {
        "schema": "eui-n16-fullpath-dual-pricing-round4-input-v1",
        "round": 4,
        "site_count": base.N,
        "couplings_exact_decimal": coupling_strings,
        "coupling_domain": "all 16 cycle couplings are strictly positive; independent, not reflection constrained",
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
        "parent_input_sha256": parent_input_hashes,
        "parent_arb_sha256": parent_arb_hashes,
        "all_six_prior_certified_atoms_added_as_columns": True,
        "discovery": {
            "family": "full 16-dimensional strictly-positive cycle couplings",
            "sampling_design": (
                "30% log-uniform [1e-4,8], 20% uniform [0.02,7.5], "
                "25% k*pi/4 landmarks with Gaussian jitter sigma=0.025, "
                "25% sparse patterns with 30% active edges and positive near-zero inactive edges"
            ),
            "parameter_count": base.N,
            "initial_pool_seed": INITIAL_SEED,
            "initial_pool_size": POOL_SIZE,
            "added_certified_atoms": len(prior_atoms),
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
                "full 16D positive-coupling pool, Phase-I LP, random pricing and L-BFGS-B "
                "are binary64 discovery only; frozen exact-decimal atom and functional require Arb"
            ),
        },
    }
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "n16_fullpath_candidate_dual_pricing_frozen",
        "phase_one_l1_residual_binary64": data["discovery"]["phase_one_l1_residual_binary64"],
        "target_score_binary64": target_score,
        "best_atom_score_binary64": atom_score,
        "best_atom_source": best_source,
        "gradient_check_relative_defect": gradient_defect,
        "optimizer_runs": data["discovery"]["optimizer_runs"],
        "couplings": coupling_strings,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

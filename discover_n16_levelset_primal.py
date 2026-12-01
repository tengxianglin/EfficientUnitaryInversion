#!/usr/bin/env python3
"""Finite N=16 primal screen on the certified scalar level set.

The Run-105 path proves that the restricted-dual target level is attained by
strictly positive cycle couplings.  This script samples many such level-set
points by bisection from the common positive low endpoint, then solves a raw
coordinate minimax LP over the resulting physical atoms.

All optimization and matrix arithmetic in this file are binary64 discovery
calculations.  The selected support is serialized as exact rational decimal
strings so that an independent interval verifier can audit the reported
finite-pool residual and the scalar level-set constraint.
"""
from __future__ import annotations

import glob
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import discover_n16_fullpath_dual_pricing_round4 as full
from verify_n16_cycle_cut_block_reversal_subfamily_no_go import TERMS

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n16_levelset_primal_screen.json"
COORDINATES = ROOT / "evidence/d16_moment_incidence_reduction.json"
N = 16
FEATURE_COUNT = 256
POOL_SIZE = 2_400
ROOT_BISECTION_STEPS = 32
SEED = 20261202
LOW_ENDPOINT = np.full(N, 1e-6, dtype=float)
HIGH_CLIP = (1e-6, 20.0)
SIGMAS = np.asarray([0.04, 0.08, 0.15, 0.25, 0.4, 0.6, 0.9, 1.2, 1.6])
TARGET_SCALAR = Fraction(-8383, 281151)
TARGET = np.asarray(
    [-1.0 / 15.0] * 7
    + [1.0 / 65.0] * 51
    + [-1.0 / 143.0] * 133
    + [7.0 / 1287.0] * 65,
    dtype=float,
)


def load_scalar_terms() -> list[tuple[np.ndarray, float]]:
    terms: list[tuple[np.ndarray, float]] = []
    for representative, numerator, _expected_size in TERMS:
        orbit = full.base.orbit_masks(representative)
        for mask in orbit:
            subset = np.asarray(
                [i for i in range(N) if (mask >> i) & 1], dtype=np.int16
            )
            terms.append((subset, numerator / (2403.0 * len(orbit))))
    return terms


SCALAR_TERMS = load_scalar_terms()


def scalar_score(couplings: np.ndarray) -> float:
    q = full.build_q_couplings(couplings)
    return float(
        sum(
            weight * np.linalg.det(q[np.ix_(subset, subset)])
            for subset, weight in SCALAR_TERMS
        )
    )


def scalar_residual(couplings: np.ndarray) -> float:
    return scalar_score(couplings) - float(TARGET_SCALAR)


def load_positive_anchors() -> tuple[list[np.ndarray], list[dict[str, str]]]:
    anchors: list[np.ndarray] = []
    provenance: list[dict[str, str]] = []
    for path_string in sorted(glob.glob(str(ROOT / "evidence/n16_*_arb.json"))):
        path = Path(path_string)
        data = json.loads(path.read_text())
        values = data.get("couplings_exact")
        if not values or len(values) != N:
            continue
        try:
            anchor = np.asarray([float(Fraction(value)) for value in values])
        except (TypeError, ValueError, ZeroDivisionError):
            continue
        if np.any(anchor <= 0):
            continue
        if any(np.max(np.abs(np.log(anchor / old))) < 1e-10 for old in anchors):
            continue
        anchors.append(anchor)
        provenance.append(
            {
                "file": str(path.relative_to(ROOT)),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
        )
    if len(anchors) < 3:
        raise AssertionError("too few certified positive N=16 anchors")
    return anchors, provenance


def generate_level_set_atoms(
    anchors: list[np.ndarray], rng: np.random.Generator
) -> tuple[np.ndarray, int]:
    atoms: list[np.ndarray] = []
    trials = 0
    low_residual = scalar_residual(LOW_ENDPOINT)
    if low_residual <= 0:
        raise AssertionError("the common positive low endpoint is below the target")

    while len(atoms) < POOL_SIZE:
        trials += 1
        if trials > 100 * POOL_SIZE:
            raise RuntimeError("level-set sampler did not find enough crossings")
        anchor = anchors[int(rng.integers(0, len(anchors)))]
        sigma = float(SIGMAS[int(rng.integers(0, len(SIGMAS)))])
        high = np.clip(anchor * np.exp(rng.normal(0.0, sigma, N)), *HIGH_CLIP)
        high_residual = scalar_residual(high)
        if high_residual >= -1e-7:
            continue

        left = 0.0
        right = 1.0
        for _ in range(ROOT_BISECTION_STEPS):
            midpoint = (left + right) / 2.0
            point = (1.0 - midpoint) * LOW_ENDPOINT + midpoint * high
            if scalar_residual(point) > 0.0:
                left = midpoint
            else:
                right = midpoint
        parameter = (left + right) / 2.0
        atoms.append((1.0 - parameter) * LOW_ENDPOINT + parameter * high)
    return np.column_stack(atoms), trials


def solve_minimax(pool: np.ndarray) -> tuple[np.ndarray, float]:
    rows, columns = pool.shape
    inequalities = np.zeros((2 * rows, columns + 1), dtype=float)
    rhs = np.empty(2 * rows, dtype=float)
    inequalities[:rows, :columns] = pool
    inequalities[:rows, columns] = -1.0
    rhs[:rows] = TARGET
    inequalities[rows:, :columns] = -pool
    inequalities[rows:, columns] = -1.0
    rhs[rows:] = -TARGET

    equality = np.zeros((1, columns + 1), dtype=float)
    equality[0, :columns] = 1.0
    objective = np.zeros(columns + 1, dtype=float)
    objective[-1] = 1.0
    result = linprog(
        objective,
        A_ub=inequalities,
        b_ub=rhs,
        A_eq=equality,
        b_eq=[1.0],
        bounds=[(0.0, None)] * columns + [(0.0, None)],
        method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not result.success:
        raise RuntimeError(f"minimax LP failed: {result.message}")
    return result.x[:columns], float(result.x[-1])


def normalized_exact_weights(weights: np.ndarray, indices: np.ndarray) -> list[Fraction]:
    raw = [Fraction(format(float(weights[index]), ".17g")) for index in indices]
    total = sum(raw, Fraction(0))
    if total <= 0:
        raise AssertionError("selected LP weights have nonpositive total")
    return [value / total for value in raw]


def main() -> None:
    anchors, anchor_provenance = load_positive_anchors()
    rng = np.random.default_rng(SEED)
    level_set_pool, trials = generate_level_set_atoms(anchors, rng)
    features = np.column_stack(
        [full.feature_vector_couplings(level_set_pool[:, j]) for j in range(POOL_SIZE)]
    )

    weights, lp_bound = solve_minimax(features)
    selected = np.flatnonzero(weights > 1e-9)
    if selected.size == 0:
        raise AssertionError("minimax LP returned an empty support")
    exact_weights = normalized_exact_weights(weights, selected)
    normalized_weights = np.asarray([float(value) for value in exact_weights])
    selected_features = features[:, selected]
    residual = selected_features @ normalized_weights - TARGET
    selected_atoms = level_set_pool[:, selected]
    scalar_residuals = np.asarray(
        [scalar_residual(selected_atoms[:, j]) for j in range(selected.size)]
    )

    augmented_rank = int(
        np.linalg.matrix_rank(
            np.vstack((np.ones(POOL_SIZE), features)), tol=1e-10
        )
    )
    difference_rank = int(
        np.linalg.matrix_rank(features[:, 1:] - features[:, [0]], tol=1e-10)
    )
    support_weight_sum = sum(exact_weights, Fraction(0))
    if support_weight_sum != 1:
        raise AssertionError("exact support weights do not sum to one")

    support_couplings = [
        [format(float(value), ".17g") for value in selected_atoms[:, j]]
        for j in range(selected.size)
    ]
    evidence = {
        "schema": "eui-n16-levelset-primal-screen-v1",
        "status": "binary64_levelset_minimax_screen",
        "site_count": N,
        "feature_coordinate_count": FEATURE_COUNT,
        "feature_order": [
            "7 pair orbit averages",
            "51 free quartic orbit averages",
            "133 free sixth-order orbit averages",
            "65 free eighth-order complement-class orbit averages",
        ],
        "target_scalar_exact": str(TARGET_SCALAR),
        "target_vector": [format(float(value), ".17g") for value in TARGET],
        "level_set_domain": "strictly positive 16-cycle couplings",
        "low_endpoint": [format(float(value), ".17g") for value in LOW_ENDPOINT],
        "sampler": {
            "seed": SEED,
            "pool_size": POOL_SIZE,
            "accepted_pool_size": int(level_set_pool.shape[1]),
            "crossing_trials": trials,
            "root_bisection_steps": ROOT_BISECTION_STEPS,
            "sigma_values": [format(float(value), ".17g") for value in SIGMAS],
            "high_clip": [format(value, ".17g") for value in HIGH_CLIP],
            "anchor_count": len(anchors),
            "anchor_provenance": anchor_provenance,
        },
        "pool_rank": {
            "augmented_feature_rank": augmented_rank,
            "difference_feature_rank": difference_rank,
        },
        "lp": {
            "objective": "minimize raw feature l_infinity residual",
            "binary64_optimum": lp_bound,
            "normalized_support_linf": float(np.max(np.abs(residual))),
            "normalized_support_l1": float(np.sum(np.abs(residual))),
            "normalized_support_l2": float(np.linalg.norm(residual)),
            "support_size": int(selected.size),
            "support_weight_sum_exact": str(support_weight_sum),
            "weighted_scalar_residual_binary64": float(
                np.dot(normalized_weights, scalar_residuals)
            ),
        },
        "support": [
            {
                "weight_exact": str(weight),
                "couplings_exact_decimal": couplings,
                "scalar_residual_binary64": float(scalar_error),
            }
            for weight, couplings, scalar_error in zip(
                exact_weights, support_couplings, scalar_residuals
            )
        ],
        "residual_vector_binary64": [format(float(value), ".17g") for value in residual],
        "coordinate_certificate_sha256": hashlib.sha256(
            COORDINATES.read_bytes()
        ).hexdigest(),
        "discovery_scope": (
            "The level-set roots, feature evaluations, and minimax LP are binary64 "
            "finite-pool discovery. The support is not an exact target ensemble. "
            "The scalar level-set constraint and the finite residual require an "
            "independent interval audit before being used as evidence."
        ),
    }
    OUTPUT.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "status": evidence["status"],
                "pool_size": POOL_SIZE,
                "crossing_trials": trials,
                "support_size": int(selected.size),
                "minimax_bound_binary64": lp_bound,
                "normalized_linf_binary64": float(np.max(np.abs(residual))),
                "normalized_l2_binary64": float(np.linalg.norm(residual)),
                "augmented_feature_rank": augmented_rank,
                "difference_feature_rank": difference_rank,
                "weighted_scalar_residual_binary64": float(
                    np.dot(normalized_weights, scalar_residuals)
                ),
                "output": str(OUTPUT.relative_to(ROOT)),
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

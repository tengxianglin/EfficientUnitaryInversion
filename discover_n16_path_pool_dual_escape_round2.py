#!/usr/bin/env python3
"""Round-2 N=16 column-generation discovery after adding the certified round-1 atom.

All optimization and pricing in this file are discovery only. The resulting
exact-rational candidate and one physical atom are independently checked by
the separate 512-bit Arb verifier.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

import discover_n16_path_pool_dual_escape as base

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT / "evidence/n16_path_pool_dual_escape_input.json"
OUTPUT = ROOT / "evidence/n16_path_pool_dual_escape_round2_input.json"
N = 16
FEATURE_COUNT = 256
POOL_SIZE = 10_000
INITIAL_SEED = 2026112902
PRICING_SEED = 2026112924


def main() -> None:
    previous_raw = PREVIOUS.read_bytes()
    previous = json.loads(previous_raw)
    if previous.get("schema") != "eui-n16-path-pool-dual-escape-input-v1":
        raise AssertionError("round-1 input schema mismatch")
    prior_path = np.asarray([float(x) for x in previous["path_parameters"]], dtype=float)
    if prior_path.shape != (7,) or np.any(prior_path <= 0):
        raise AssertionError("round-1 certified path is not strictly positive")

    target = np.asarray(
        [-1.0 / 15.0] * 7
        + [1.0 / 65.0] * 51
        + [-1.0 / 143.0] * 133
        + [7.0 / 1287.0] * 65,
        dtype=float,
    )
    rng = np.random.default_rng(INITIAL_SEED)
    pool = np.column_stack(
        [base.feature_vector(base.sample_path(rng)) for _ in range(POOL_SIZE)]
    )
    # The round-1 path is a certified physical column, not merely a float LP point.
    prior_feature = base.feature_vector(prior_path)
    pool = np.column_stack((pool, prior_feature))
    scales = pool.std(axis=1)
    if np.any(scales <= 0):
        raise AssertionError("feature scaling contains a zero standard deviation")

    phase, rhs = base.phase_one(pool, target, scales)
    dual = phase.eqlin.marginals
    pool_scores = dual[0] + dual[1:] @ (pool / scales[:, None])
    pool_max = float(np.max(pool_scores))
    if pool_max > 1e-8:
        raise AssertionError(f"round-2 candidate violates its discovery pool: {pool_max}")

    pricing_rng = np.random.default_rng(PRICING_SEED)
    pricing_paths = [base.sample_path(pricing_rng) for _ in range(POOL_SIZE)]
    pricing_pool = np.column_stack(
        [base.feature_vector(path) for path in pricing_paths]
    )
    pricing_scores = dual[0] + dual[1:] @ (pricing_pool / scales[:, None])
    escape_index = int(np.argmax(pricing_scores))

    dual_strings = [format(float(value), ".17g") for value in dual]
    scale_strings = [format(float(value), ".17g") for value in scales]
    path_strings = [format(float(value), ".12f") for value in pricing_paths[escape_index]]
    frozen_dual = np.asarray([float(value) for value in dual_strings])
    frozen_scales = np.asarray([float(value) for value in scale_strings])
    frozen_path = np.asarray([float(value) for value in path_strings])
    frozen_feature = base.feature_vector(frozen_path)
    target_score = frozen_dual[0] + np.dot(frozen_dual[1:], target / frozen_scales)
    escape_score = frozen_dual[0] + np.dot(frozen_dual[1:], frozen_feature / frozen_scales)
    frozen_pool_max = float(np.max(
        frozen_dual[0] + frozen_dual[1:] @ (pool / frozen_scales[:, None])
    ))
    if target_score <= 1e-8 or escape_score <= 1e-8 or frozen_pool_max > 1e-8:
        raise AssertionError(
            f"weak or inconsistent round-2 discovery: target={target_score}, "
            f"escape={escape_score}, pool_max={frozen_pool_max}"
        )

    data = {
        "schema": "eui-n16-path-pool-dual-escape-input-v1",
        "round": 2,
        "N": N,
        "endpoint_coupling": "0.000001",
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
        "previous_round_input_sha256": hashlib.sha256(previous_raw).hexdigest(),
        "previous_certified_path_added_as_column": True,
        "discovery": {
            "family": "strictly-positive reflection-symmetric 16-cycle couplings",
            "free_path_parameter_count": 7,
            "initial_pool_seed": INITIAL_SEED,
            "initial_pool_size": POOL_SIZE,
            "additional_certified_round1_columns": 1,
            "pricing_pool_seed": PRICING_SEED,
            "pricing_pool_size": POOL_SIZE,
            "numpy_version": np.__version__,
            "scipy_version": base.scipy.__version__,
            "phase_one_l1_residual_binary64": float(phase.fun),
            "initial_pool_max_dual_score_binary64": pool_max,
            "rounded_dual_initial_pool_max_score_binary64": frozen_pool_max,
            "target_score_binary64": float(target_score),
            "independent_pool_escape_score_binary64": float(escape_score),
            "independent_pool_escape_index": escape_index,
            "status": (
                "round-2 phase-I LP and random pricing are binary64 discovery only; "
                "the exact-rational candidate is not asserted to separate the continuous family"
            ),
        },
    }
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "n16_round2_candidate_dual_escape_frozen",
        "phase_one_l1_residual_binary64": data["discovery"]["phase_one_l1_residual_binary64"],
        "initial_pool_max_dual_score_binary64": pool_max,
        "target_score_binary64": float(target_score),
        "escape_score_binary64": float(escape_score),
        "escape_path_parameters": path_strings,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

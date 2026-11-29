#!/usr/bin/env python3
"""Discover and freeze an N=16 path-family escape from one finite-pool dual.

This is a discovery script, not a feasibility or global-separation proof.
The independent Arb verifier checks the frozen rational functional and atom.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parent
COORDINATES = ROOT / "evidence/d16_moment_incidence_reduction.json"
OUTPUT = ROOT / "evidence/n16_path_pool_dual_escape_input.json"
N = 16
FEATURE_COUNT = 256
POOL_SIZE = 10_000
EPSILON = "0.000001"


def bits(mask: int) -> list[int]:
    return [i for i in range(N) if (mask >> i) & 1]


def orbit_masks(mask: int) -> list[int]:
    full = (1 << N) - 1
    support = bits(mask)
    result = set()
    for shift in range(N):
        rotation = ((mask << shift) | (mask >> (N - shift))) & full if shift else mask
        reflection = sum(1 << ((shift - i) % N) for i in support)
        result.update((rotation, reflection))
    return sorted(result)


def load_feature_groups() -> list[list[int]]:
    data = json.loads(COORDINATES.read_text())
    free = data["free_coordinate_representatives"]
    groups = []
    for key in ("pair", "quartic", "sixth", "eighth_complement_classes"):
        for representative in free[key]:
            mask = sum(1 << int(i) for i in representative)
            groups.append(orbit_masks(mask))
    counts = [sum(1 for group in groups if group[0].bit_count() == k)
              for k in (2, 4, 6, 8)]
    if counts != [7, 51, 133, 65] or len(groups) != FEATURE_COUNT:
        raise AssertionError(f"unexpected frozen D16 feature basis: {counts}")
    return groups


FEATURE_GROUPS = load_feature_groups()
FLAT_BY_ORDER = {}
for group_index, group in enumerate(FEATURE_GROUPS):
    order = group[0].bit_count()
    subsets, group_ids = FLAT_BY_ORDER.setdefault(order, ([], []))
    for subset in group:
        subsets.append(bits(subset))
        group_ids.append(group_index)
FLAT_BY_ORDER = {
    order: (np.asarray(subsets, dtype=np.int16), np.asarray(group_ids, dtype=np.int16))
    for order, (subsets, group_ids) in FLAT_BY_ORDER.items()
}
GROUP_COUNTS = np.bincount(
    np.concatenate([entry[1] for entry in FLAT_BY_ORDER.values()]),
    minlength=FEATURE_COUNT,
)
if int(GROUP_COUNTS.sum()) != 6610 or np.any(GROUP_COUNTS == 0):
    raise AssertionError("unexpected D16 orbit-minor evaluation count")


def build_q(path: np.ndarray) -> np.ndarray:
    couplings = np.asarray([float(EPSILON), *path, *path[::-1], float(EPSILON)])
    if couplings.shape != (N,) or np.any(couplings <= 0):
        raise AssertionError("path construction must give 16 strictly-positive couplings")
    generator = np.zeros((N, N), dtype=float)
    for j, coupling in enumerate(couplings):
        generator[j, (j + 1) % N] = 2.0 * coupling
        generator[(j + 1) % N, j] = -2.0 * coupling
    rotation = expm(generator)
    return rotation * ((-1.0) ** np.arange(N))[None, :]


def feature_vector(path: np.ndarray) -> np.ndarray:
    q = build_q(path)
    result = np.empty(FEATURE_COUNT, dtype=float)
    for order, (subsets, group_ids) in FLAT_BY_ORDER.items():
        blocks = q[subsets[:, :, None], subsets[:, None, :]]
        determinants = np.linalg.det(blocks)
        sums = np.bincount(group_ids, weights=determinants, minlength=FEATURE_COUNT)
        counts = np.bincount(group_ids, minlength=FEATURE_COUNT)
        active = counts > 0
        result[active] = sums[active] / counts[active]
    return result


def sample_path(rng: np.random.Generator) -> np.ndarray:
    if rng.random() < 0.55:
        return np.exp(rng.uniform(np.log(1e-3), np.log(8.0), size=7))
    return rng.uniform(0.02, 7.5, size=7)


def phase_one(pool: np.ndarray, target: np.ndarray, scales: np.ndarray):
    columns = pool.shape[1]
    # Variables: nonnegative atom weights, then positive/negative residual slacks.
    # Normalization is exact in the LP; all 256 feature rows are L1-penalized.
    matrix = np.zeros((FEATURE_COUNT + 1, columns + 2 * FEATURE_COUNT))
    matrix[0, :columns] = 1.0
    matrix[1:, :columns] = pool / scales[:, None]
    for j in range(FEATURE_COUNT):
        matrix[1 + j, columns + j] = 1.0 / scales[j]
        matrix[1 + j, columns + FEATURE_COUNT + j] = -1.0 / scales[j]
    rhs = np.concatenate(([1.0], target / scales))
    objective = np.concatenate((np.zeros(columns), np.ones(2 * FEATURE_COUNT)))
    result = linprog(
        objective, A_eq=matrix, b_eq=rhs, bounds=(0, None), method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not result.success:
        raise RuntimeError(f"N16 phase-I LP failed: {result.message}")
    return result, rhs


def main() -> None:
    target = np.asarray(
        [-1.0 / 15.0] * 7
        + [1.0 / 65.0] * 51
        + [-1.0 / 143.0] * 133
        + [7.0 / 1287.0] * 65,
        dtype=float,
    )
    rng = np.random.default_rng(2026112902)
    pool = np.column_stack([feature_vector(sample_path(rng)) for _ in range(POOL_SIZE)])
    scales = pool.std(axis=1)
    if np.any(scales <= 0):
        raise AssertionError("feature scaling contains a zero standard deviation")
    phase, rhs = phase_one(pool, target, scales)
    dual = phase.eqlin.marginals
    pool_scores = dual[0] + dual[1:] @ (pool / scales[:, None])
    pool_max = float(np.max(pool_scores))
    if pool_max > 1e-8:
        raise AssertionError(f"candidate dual violates its own discovery pool: {pool_max}")

    # Independent positive path sample: this is continuous-family pricing by
    # discovery, not a global optimization. Freeze its best escape for Arb.
    pricing_rng = np.random.default_rng(2026112923)
    pricing_paths = [sample_path(pricing_rng) for _ in range(POOL_SIZE)]
    pricing_pool = np.column_stack([feature_vector(path) for path in pricing_paths])
    pricing_scores = dual[0] + dual[1:] @ (pricing_pool / scales[:, None])
    escape_index = int(np.argmax(pricing_scores))

    dual_strings = [format(float(value), ".17g") for value in dual]
    scale_strings = [format(float(value), ".17g") for value in scales]
    path_strings = [format(float(value), ".12f") for value in pricing_paths[escape_index]]
    frozen_dual = np.asarray([float(value) for value in dual_strings])
    frozen_scales = np.asarray([float(value) for value in scale_strings])
    frozen_path = np.asarray([float(value) for value in path_strings])
    frozen_feature = feature_vector(frozen_path)
    target_score = frozen_dual[0] + np.dot(frozen_dual[1:], target / frozen_scales)
    escape_score = frozen_dual[0] + np.dot(frozen_dual[1:], frozen_feature / frozen_scales)
    frozen_pool_max = float(np.max(
        frozen_dual[0] + frozen_dual[1:] @ (pool / frozen_scales[:, None])
    ))
    if target_score <= 0.05 or escape_score <= 0.5 or frozen_pool_max > 1e-8:
        raise AssertionError(
            f"weak or inconsistent discovery: target={target_score}, "
            f"escape={escape_score}, pool_max={frozen_pool_max}"
        )

    data = {
        "schema": "eui-n16-path-pool-dual-escape-input-v1",
        "N": N,
        "endpoint_coupling": EPSILON,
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
        "coordinate_certificate_sha256": hashlib.sha256(COORDINATES.read_bytes()).hexdigest(),
        "discovery": {
            "family": "strictly-positive reflection-symmetric 16-cycle couplings",
            "free_path_parameter_count": 7,
            "initial_pool_seed": 2026112902,
            "initial_pool_size": POOL_SIZE,
            "pricing_pool_seed": 2026112923,
            "pricing_pool_size": POOL_SIZE,
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "phase_one_l1_residual_binary64": float(phase.fun),
            "initial_pool_max_dual_score_binary64": pool_max,
            "rounded_dual_initial_pool_max_score_binary64": frozen_pool_max,
            "target_score_binary64": float(target_score),
            "independent_pool_escape_score_binary64": float(escape_score),
            "independent_pool_escape_index": escape_index,
            "status": (
                "finite-pool LP and random pricing are binary64 discovery only; "
                "the frozen functional is not asserted to separate the continuous family"
            ),
        },
    }
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "n16_candidate_dual_escape_frozen",
        "phase_one_l1_residual_binary64": data["discovery"]["phase_one_l1_residual_binary64"],
        "initial_pool_max_dual_score_binary64": pool_max,
        "target_score_binary64": float(target_score),
        "escape_score_binary64": float(escape_score),
        "escape_path_parameters": path_strings,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

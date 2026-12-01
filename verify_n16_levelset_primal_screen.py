#!/usr/bin/env python3
"""Independent Arb audit for the finite N=16 level-set primal screen."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq

from verify_n16_fullpath_dual_pricing_round4_arb import (
    build_q,
    build_rotation,
    load_feature_groups,
    orbit_average,
)
from verify_n16_cycle_cut_block_reversal_dual_fullpath_escape_arb import (
    TERMS,
    bits,
    orbit_masks,
    principal_minor,
)

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n16_levelset_primal_screen.json"
OUTPUT = ROOT / "evidence/n16_levelset_primal_screen_arb.json"
N = 16
FEATURE_COUNT = 256
PRECISION_BITS = 256
SCALAR_TOLERANCE = Fraction(1, 10**7)
RESIDUAL_TOLERANCE = Fraction(21713, 10**6)


def rational(value: Fraction | int | str) -> arb:
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def scalar_score(q: arb_mat) -> arb:
    total = arb(0)
    for representative, numerator, expected_size in TERMS:
        masks = orbit_masks(representative)
        if len(masks) != expected_size:
            raise AssertionError("unexpected dual orbit size")
        average = sum(
            (
                principal_minor(q, bits(mask))
                for mask in masks
            ),
            arb(0),
        ) / len(masks)
        total += rational(Fraction(numerator, 2403)) * average
    return total


def check_contains_zero(value: arb, label: str) -> None:
    if not value.contains(0):
        raise AssertionError(f"{label} does not contain zero: {value}")


def check_orthogonal_involution(rotation: arb_mat, q: arb_mat, label: str) -> None:
    orthogonality = rotation.transpose() * rotation
    involution = q * q
    for i in range(N):
        for j in range(N):
            check_contains_zero(
                orthogonality[i, j] - (1 if i == j else 0),
                f"{label} R^T R-I[{i},{j}]",
            )
            check_contains_zero(q[i, j] - q[j, i], f"{label} Q symmetry[{i},{j}]")
            check_contains_zero(
                involution[i, j] - (1 if i == j else 0),
                f"{label} Q^2-I[{i},{j}]",
            )


def main() -> None:
    ctx.prec = PRECISION_BITS
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    if data.get("schema") != "eui-n16-levelset-primal-screen-v1":
        raise AssertionError("unexpected level-set input schema")
    support = data.get("support")
    if not isinstance(support, list) or not support:
        raise AssertionError("missing finite support")
    if len(support) != data["lp"]["support_size"]:
        raise AssertionError("support size metadata mismatch")

    groups = load_feature_groups()
    if len(groups) != FEATURE_COUNT:
        raise AssertionError("unexpected D16 feature count")
    target = (
        [Fraction(-1, 15)] * 7
        + [Fraction(1, 65)] * 51
        + [Fraction(-1, 143)] * 133
        + [Fraction(7, 1287)] * 65
    )
    if str(Fraction(data["target_scalar_exact"])) != "-8383/281151":
        raise AssertionError("unexpected scalar target")
    target_scalar = rational(Fraction(-8383, 281151))

    weights = []
    feature_rows = []
    scalar_intervals = []
    scalar_errors = []
    structural_checks = []
    for index, item in enumerate(support):
        weight = Fraction(item["weight_exact"])
        couplings = tuple(Fraction(value) for value in item["couplings_exact_decimal"])
        if len(couplings) != N or any(value <= 0 for value in couplings):
            raise AssertionError(f"support atom {index} is not strictly positive")
        rotation = build_rotation(couplings)
        q = build_q(rotation)
        check_orthogonal_involution(rotation, q, f"atom {index}")
        det_r = rotation.det()
        det_q = q.det()
        if not det_r.contains(1) or not det_q.contains(1):
            raise AssertionError(f"atom {index} determinant check failed")
        features = [orbit_average(q, group) for group in groups]
        scalar = scalar_score(q)
        scalar_error = scalar - target_scalar
        if not abs(scalar_error) < rational(SCALAR_TOLERANCE):
            raise AssertionError(
                f"atom {index} misses scalar level-set tolerance: {scalar_error}"
            )
        weights.append(weight)
        feature_rows.append(features)
        scalar_errors.append(scalar_error)
        scalar_intervals.append(str(scalar_error))
        structural_checks.append(
            {
                "index": index,
                "det_R_interval": str(det_r),
                "det_Q_interval": str(det_q),
                "scalar_minus_target_interval": str(scalar_error),
            }
        )

    if sum(weights, Fraction(0)) != 1:
        raise AssertionError("support weights do not sum to one exactly")
    weighted_features = []
    residual_intervals = []
    for coordinate in range(FEATURE_COUNT):
        value = sum(
            (rational(weight) * feature_rows[index][coordinate]
             for index, weight in enumerate(weights)),
            arb(0),
        )
        residual = value - rational(target[coordinate])
        if not abs(residual) < rational(RESIDUAL_TOLERANCE):
            raise AssertionError(
                f"coordinate {coordinate} exceeds finite residual tolerance: {residual}"
            )
        weighted_features.append(str(value))
        residual_intervals.append(str(residual))

    weighted_scalar = sum(
        (rational(weight) * error for weight, error in zip(weights, scalar_errors)),
        arb(0),
    )

    result = {
        "schema": "eui-n16-levelset-primal-screen-arb-v1",
        "status": "arb_audited_binary64_levelset_minimax_screen",
        "precision_bits": PRECISION_BITS,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "coordinate_certificate_sha256": hashlib.sha256(
            (ROOT / "evidence/d16_moment_incidence_reduction.json").read_bytes()
        ).hexdigest(),
        "support_size": len(support),
        "all_support_couplings_strictly_positive": True,
        "support_weights_sum_exact": str(sum(weights, Fraction(0))),
        "all_scalar_level_set_errors_lt": str(SCALAR_TOLERANCE),
        "all_coordinate_residuals_lt": str(RESIDUAL_TOLERANCE),
        "scalar_minus_target_intervals": scalar_intervals,
        "weighted_scalar_minus_target_interval": str(weighted_scalar),
        "weighted_feature_intervals": weighted_features,
        "coordinate_residual_intervals": residual_intervals,
        "structural_checks": structural_checks,
        "scope": (
            "Arb certifies positivity, orthogonality, involution, determinants, "
            "the scalar level-set tolerance, and the stated finite 256-coordinate "
            "residual for the frozen support. This is not an exact target ensemble "
            "and does not prove N=16 convex-hull membership or non-membership."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "status": result["status"],
                "precision_bits": PRECISION_BITS,
                "support_size": len(support),
                "all_scalar_level_set_errors_lt": str(SCALAR_TOLERANCE),
                "all_coordinate_residuals_lt": str(RESIDUAL_TOLERANCE),
                "weighted_scalar_minus_target_interval": str(weighted_scalar),
                "output": str(OUTPUT.relative_to(ROOT)),
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()

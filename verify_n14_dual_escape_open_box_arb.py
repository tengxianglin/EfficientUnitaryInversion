#!/usr/bin/env python3
"""512-bit Arb proof of a full-dimensional positive-domain escape region.

This extends the pointwise N14 escape certificate. It proves that the frozen
candidate functional remains strictly negative on an explicit open L-infinity
box of strictly positive cycle couplings. It does not prove a global bound.
"""
from __future__ import annotations
import hashlib, json
from fractions import Fraction
from pathlib import Path
from flint import arb, arb_mat, ctx
import verify_n14_finite_pool_dual_escape_arb as base

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n14_finite_pool_dual_escape_input.json"
POINT_CERT = ROOT / "evidence/n14_finite_pool_dual_escape_arb.json"
OUTPUT = ROOT / "evidence/n14_dual_escape_open_box_arb.json"
DELTA = Fraction(1, 100000)

def main() -> None:
    ctx.prec = 512
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    point = json.loads(POINT_CERT.read_text())
    digest = hashlib.sha256(raw).hexdigest()
    if point.get("input_sha256") != digest:
        raise AssertionError("the existing point certificate is not pinned to this input")
    couplings = tuple(Fraction(x) for x in data["couplings"])
    dual = tuple(Fraction(x) for x in data["dual_coefficients"])
    if len(couplings) != 14 or len(dual) != 84:
        raise AssertionError("expected 14 couplings and 84 dual coefficients")
    if not all(x > 0 for x in couplings):
        raise AssertionError("base point must lie in the strictly positive orthant")
    min_coupling = min(couplings)
    if min_coupling - DELTA <= 0:
        raise AssertionError("the proposed open box leaves the positive orthant")
    dual_l1 = sum((abs(x) for x in dual), Fraction(0))
    variation_bound = 24 * DELTA * dual_l1

    _, pair_groups = base.layer(2)
    _, quartic_groups = base.layer(4)
    _, sixth_groups = base.layer(6)
    selected_groups = (
        pair_groups[:6]
        + [g for i, g in enumerate(quartic_groups)
           if i not in set(base.QUARTIC_PIVOTS)]
        + [g for i, g in enumerate(sixth_groups)
           if i not in set(base.SIXTH_PIVOTS)]
    )
    if len(selected_groups) != 84:
        raise AssertionError("unexpected N14 feature ordering")

    generator = arb_mat(14, 14)
    for j, coupling in enumerate(couplings):
        edge = 2 * base.rational(coupling)
        generator[j, (j + 1) % 14] = edge
        generator[(j + 1) % 14, j] = -edge
    rotation = generator.exp()
    q = arb_mat(14, 14)
    for i in range(14):
        for j in range(14):
            q[i, j] = rotation[i, j] * ((-1) ** j)
    orthogonality = rotation.transpose() * rotation
    for i in range(14):
        for j in range(14):
            base.check_zero(
                orthogonality[i, j] - (1 if i == j else 0),
                f"R^T R-I[{i},{j}]",
            )
    det_r = rotation.det()
    if not det_r.contains(1):
        raise AssertionError(f"det(R) does not enclose one: {det_r}")

    features = [base.orbit_average(q, group) for group in selected_groups]
    escape_value = sum(
        (base.rational(dual[i]) * features[i] for i in range(84)), arb(0)
    )
    robust_upper = escape_value + base.rational(variation_bound)
    if not escape_value < 0:
        raise AssertionError(f"base point is not an escape: {escape_value}")
    if not robust_upper < 0:
        raise AssertionError(
            f"the Lipschitz bound does not certify the whole box: {robust_upper}"
        )

    result = {
        "schema": "eui-n14-dual-escape-open-box-arb-v1",
        "status": "arb_certified_open_box_of_strictly_positive_couplings_violating_candidate_dual",
        "precision_bits": ctx.prec,
        "input_sha256": digest,
        "point_certificate_sha256": hashlib.sha256(POINT_CERT.read_bytes()).hexdigest(),
        "base_couplings_exact": [str(x) for x in couplings],
        "minimum_base_coupling_exact": str(min_coupling),
        "open_box_linf_radius_exact": str(DELTA),
        "uniform_lower_bound_on_each_coupling_exact": str(min_coupling - DELTA),
        "dual_l1_norm_exact": str(dual_l1),
        "feature_linf_variation_bound_exact": str(24 * DELTA),
        "dual_score_variation_bound_exact": str(variation_bound),
        "base_escape_score_interval": str(escape_value),
        "open_box_score_upper_interval": str(robust_upper),
        "det_R_interval": str(det_r),
        "scope": (
            "Every real coupling vector in the stated open L-infinity box is strictly "
            "positive and violates this particular candidate dual. This is a local "
            "continuum certificate, not a global separator, and proves neither N14 "
            "convex-hull membership nor non-membership."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": ctx.prec,
        "box_radius": result["open_box_linf_radius_exact"],
        "minimum_coupling_lower_bound": result["uniform_lower_bound_on_each_coupling_exact"],
        "dual_l1": result["dual_l1_norm_exact"],
        "score_variation_bound": result["dual_score_variation_bound_exact"],
        "base_escape_score": result["base_escape_score_interval"],
        "open_box_score_upper": result["open_box_score_upper_interval"],
    }, indent=2))

if __name__ == "__main__":
    main()

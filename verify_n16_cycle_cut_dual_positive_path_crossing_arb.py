#!/usr/bin/env python3
"""Arb-certified IVT crossing of the Run-104 restricted dual on a positive N=16 path.

Both endpoints have exact rational, strictly-positive couplings.  The first is
near the zero-coupling diagonal atom; the second is the already certified
Run-102 connected-cycle atom.  The verifier recomputes the 15-orbit Run-104
functional at 512-bit Arb and bisects a sign-changing rational parameter
bracket.  It proves existence of a positive-coupling atom with L(Q(c))=L(tau),
but not full 256-coordinate moment membership.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

from verify_n16_fullpath_dual_pricing_round4_arb import (
    INPUT as ROUND4_INPUT,
    OUTPUT as ROUND4_CERTIFICATE,
    bits,
    build_q,
    build_rotation,
    orbit_masks,
    principal_minor,
    rational,
)
from verify_n16_cycle_cut_block_reversal_dual_fullpath_escape_arb import (
    TARGET,
    TERMS,
)

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n16_cycle_cut_dual_positive_path_crossing_arb.json"
LOW_ENDPOINT = tuple(Fraction(1, 10**6) for _ in range(16))
BISECTION_STEPS = 32


def score(couplings: tuple[Fraction, ...]) -> arb:
    rotation = build_rotation(couplings)
    q = build_q(rotation)
    total = arb(0)
    for representative, numerator, expected_size in TERMS:
        masks = orbit_masks(representative)
        if len(masks) != expected_size:
            raise AssertionError(f"wrong D16 orbit size for {representative}")
        subsets = [bits(mask) for mask in masks]
        average = sum(
            (principal_minor(q, subset) for subset in subsets), arb(0)
        ) / len(subsets)
        total += rational(Fraction(numerator, 2403)) * average
    return total


def sign(value: arb) -> int:
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


def main() -> None:
    ctx.prec = 512
    input_raw = ROUND4_INPUT.read_bytes()
    certificate_raw = ROUND4_CERTIFICATE.read_bytes()
    input_data = json.loads(input_raw)
    parent_certificate = json.loads(certificate_raw)
    input_hash = hashlib.sha256(input_raw).hexdigest()
    certificate_hash = hashlib.sha256(certificate_raw).hexdigest()
    if parent_certificate.get("input_sha256") != input_hash:
        raise AssertionError("Run-102 input hash does not match its Arb certificate")
    if parent_certificate.get("status") != (
        "arb_certified_n16_fullpath_round4_physical_escape_of_candidate_dual"
    ):
        raise AssertionError("unexpected Run-102 parent certificate status")

    high_endpoint = tuple(
        Fraction(value) for value in input_data["couplings_exact_decimal"]
    )
    if len(high_endpoint) != 16 or any(value <= 0 for value in high_endpoint):
        raise AssertionError("Run-102 endpoint is not strictly positive")

    target = rational(TARGET)
    low_score = score(LOW_ENDPOINT)
    high_score = score(high_endpoint)
    low_difference = low_score - target
    high_difference = high_score - target
    if sign(low_difference) != 1:
        raise AssertionError(
            f"near-zero positive endpoint is not above target: {low_difference}"
        )
    if sign(high_difference) != -1:
        raise AssertionError(
            f"Run-102 endpoint is not below target: {high_difference}"
        )

    left = Fraction(0)
    right = Fraction(1)
    left_value = low_difference
    right_value = high_difference
    completed_steps = 0
    midpoint_uncertain = None

    for _ in range(BISECTION_STEPS):
        midpoint = (left + right) / 2
        couplings = tuple(
            (1 - midpoint) * a + midpoint * b
            for a, b in zip(LOW_ENDPOINT, high_endpoint)
        )
        midpoint_value = score(couplings) - target
        midpoint_sign = sign(midpoint_value)
        if midpoint_sign == 0:
            midpoint_uncertain = {
                "t_exact": str(midpoint),
                "functional_minus_target_interval": str(midpoint_value),
            }
            break
        if midpoint_sign == 1:
            left, left_value = midpoint, midpoint_value
        else:
            right, right_value = midpoint, midpoint_value
        completed_steps += 1

    if not (left_value > 0 and right_value < 0):
        raise AssertionError("final rational parameter bracket lost its strict signs")
    if not (Fraction(0) <= left < right <= Fraction(1)):
        raise AssertionError("invalid interpolation bracket")

    minimum_endpoint_coupling = min(
        min(LOW_ENDPOINT), min(high_endpoint)
    )
    result = {
        "schema": "eui-n16-cycle-cut-dual-positive-path-crossing-arb-v1",
        "status": "arb_certified_positive_path_crosses_restricted_dual_target",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "restricted_dual_target_exact": str(TARGET),
        "restricted_dual_l1_norm_exact": "1",
        "low_endpoint": {
            "couplings_exact": [str(x) for x in LOW_ENDPOINT],
            "all_strictly_positive": True,
            "functional_interval": str(low_score),
            "functional_minus_target_interval": str(low_difference),
        },
        "high_endpoint": {
            "source": "Run-102 frozen full-16D exact-rational coupling vector",
            "input_sha256": input_hash,
            "arb_certificate_sha256": certificate_hash,
            "couplings_exact": [str(x) for x in high_endpoint],
            "all_strictly_positive": True,
            "functional_interval": str(high_score),
            "functional_minus_target_interval": str(high_difference),
        },
        "path": "c(t)=(1-t)*LOW_ENDPOINT+t*RUN102_ENDPOINT, t in [0,1]",
        "path_parameter_bracket_exact": {
            "left": str(left),
            "right": str(right),
            "width": str(right - left),
        },
        "left_functional_minus_target_interval": str(left_value),
        "right_functional_minus_target_interval": str(right_value),
        "bisection_steps_with_certified_sign": completed_steps,
        "midpoint_interval_contained_zero": midpoint_uncertain,
        "uniform_strict_positive_coupling_lower_bound": str(
            minimum_endpoint_coupling
        ),
        "all_15_dual_orbit_terms_recomputed_at_512_bit_arb": True,
        "mathematical_consequence": (
            "The affine interpolation remains in (0,infinity)^16. The "
            "matrix exponential, principal minors, and finite orbit functional "
            "are continuous in t. The endpoint Arb intervals have opposite "
            "strict signs, so the intermediate value theorem gives at least "
            "one t* in (left,right) with L(Q(c(t*)))=L(tau)."
        ),
        "limitations": (
            "This matches only one scalar functional value. It does not match "
            "the 256 invariant moment coordinates, prove N=16 convex-hull "
            "membership, or rule out other global separating functionals."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": ctx.prec,
        "low_endpoint_difference": str(low_difference),
        "high_endpoint_difference": str(high_difference),
        "parameter_bracket": result["path_parameter_bracket_exact"],
        "left_difference": str(left_value),
        "right_difference": str(right_value),
        "uniform_positive_coupling_lower_bound": str(minimum_endpoint_coupling),
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

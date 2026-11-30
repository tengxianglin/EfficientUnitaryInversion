#!/usr/bin/env python3
"""512-bit Arb pricing of the Run-102 connected atom against the Run-104 dual."""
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
    check_zero,
    non_monomial_witness,
    orbit_masks,
    principal_minor,
    rational,
)

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n16_cycle_cut_block_reversal_dual_fullpath_escape_arb.json"
TERMS = [
    (0, -114, 1),
    (21845, -41, 2),
    (5, -288, 16),
    (255, 280, 16),
    (1799, -8, 8),
    (387, 288, 16),
    (11565, 16, 8),
    (1045, -8, 16),
    (1023, -64, 16),
    (33, 32, 16),
    (99, 272, 16),
    (10239, 360, 16),
    (15, 592, 16),
    (10965, 16, 16),
    (119, -24, 16),
]
TARGET = Fraction(-8383, 281151)


def main():
    ctx.prec = 512
    input_raw = ROUND4_INPUT.read_bytes()
    certificate_raw = ROUND4_CERTIFICATE.read_bytes()
    input_data = json.loads(input_raw)
    parent_certificate = json.loads(certificate_raw)

    if parent_certificate.get("input_sha256") != hashlib.sha256(input_raw).hexdigest():
        raise AssertionError("Run-102 input hash does not match its Arb certificate")
    if parent_certificate.get("status") != "arb_certified_n16_fullpath_round4_physical_escape_of_candidate_dual":
        raise AssertionError("unexpected Run-102 parent certificate status")

    couplings = tuple(Fraction(x) for x in input_data["couplings_exact_decimal"])
    if len(couplings) != 16 or any(x <= 0 for x in couplings):
        raise AssertionError("Run-102 atom is not strictly positive in all 16 couplings")

    rotation = build_rotation(couplings)
    q = build_q(rotation)
    orthogonality = rotation.transpose() * rotation
    involution = q * q
    for i in range(16):
        for j in range(16):
            check_zero(orthogonality[i, j] - (1 if i == j else 0), f"R^T R[{i},{j}]")
            check_zero(q[i, j] - q[j, i], f"Q symmetry[{i},{j}]")
            check_zero(involution[i, j] - (1 if i == j else 0), f"Q^2[{i},{j}]")
    det_r = rotation.det()
    det_q = q.det()
    if not det_r.contains(1) or not det_q.contains(1):
        raise AssertionError("SO(16) determinant check failed")
    trace_q = sum((q[i, i] for i in range(16)), arb(0))
    check_zero(trace_q, "trace(Q)")
    witness = non_monomial_witness(rotation)

    score = arb(0)
    term_diagnostics = []
    for representative, numerator, expected_size in TERMS:
        masks = orbit_masks(representative)
        if len(masks) != expected_size:
            raise AssertionError(f"wrong D16 orbit size for {representative}")
        subsets = [bits(mask) for mask in masks]
        orbit_sum = sum((principal_minor(q, subset) for subset in subsets), arb(0))
        average = orbit_sum / len(subsets)
        coefficient = rational(Fraction(numerator, 2403))
        contribution = coefficient * average
        score += contribution
        term_diagnostics.append({
            "representative": list(bits(representative)),
            "orbit_size": len(subsets),
            "coefficient": str(Fraction(numerator, 2403)),
            "orbit_average_interval": str(average),
            "contribution_interval": str(contribution),
        })

    target = rational(TARGET)
    difference = score - target
    if not score < 0:
        raise AssertionError(f"Run-102 connected atom does not violate L>=0: {score}")
    if not score < target:
        raise AssertionError(f"connected atom did not fall below target score: {difference}")

    result = {
        "schema": "eui-n16-cycle-cut-dual-fullpath-escape-arb-v1",
        "status": "arb_certified_fullpath_atom_below_target_for_cycle_cut_dual",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "round4_input_sha256": hashlib.sha256(input_raw).hexdigest(),
        "round4_arb_sha256": hashlib.sha256(certificate_raw).hexdigest(),
        "couplings_exact": [str(x) for x in couplings],
        "all_couplings_strictly_positive": True,
        "reflection_symmetric": couplings == tuple(reversed(couplings)),
        "orthogonality_verified": True,
        "det_R_interval": str(det_r),
        "det_Q_interval": str(det_q),
        "trace_Q_interval": str(trace_q),
        "non_monomial_witness": witness,
        "dual_l1_norm_exact": "1",
        "restricted_subfamily_atom_score_interval": str(score),
        "target_score_exact": str(TARGET),
        "atom_minus_target_interval": str(difference),
        "all_15_orbit_terms_recomputed": True,
        "term_diagnostics": term_diagnostics,
        "interpretation": (
            "This exact positive-coupling connected-cycle atom violates the "
            "Run-104 functional's L>=0 inequality and lies strictly below "
            "the target score. Together with the exact nonnegative scores of "
            "all cycle-cut block atoms, this shows that the same functional "
            "takes values on both sides of the target and cannot globally "
            "separate the full 16D physical family. This does not establish "
            "convex-hull membership or disprove every other possible separator."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": ctx.prec,
        "atom_score_interval": str(score),
        "target_score_exact": str(TARGET),
        "atom_minus_target_interval": str(difference),
        "all_couplings_strictly_positive": True,
        "non_monomial_witness": witness,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

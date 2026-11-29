#!/usr/bin/env python3
"""Arb certificate: no reweighting of the frozen Run-85 support can add orbit 12."""
import hashlib
import json
from pathlib import Path

from flint import ctx

import verify_n42_period_two_eleven_quartic_six_degree8_ensemble_arb as eleven
import verify_n42_period_two_six_quartic_six_degree8_ensemble_arb as run80

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n42_run85_same_support_reweighting_no_go_arb.json"
NEXT_QUARTIC = (0, 4, 12, 32)


def verify():
    (
        raw, data, base_atoms, shifted_atoms, weights, determinant,
        minor, quartics, weight_sum, degree8_rows
    ) = eleven.reconstruct()
    ctx.prec = int(data["precision_bits"])

    if not determinant.is_finite() or determinant.contains(0):
        raise AssertionError("the 48x48 defining matrix is not certified nonsingular")
    if len(weights) != 48 or not all(w > 0 for w in weights):
        raise AssertionError("the frozen 48-vector is not strictly positive")
    if not weight_sum.contains(1):
        raise AssertionError("the certified weights do not normalize")

    next_moment = sum(
        weights[j] * (
            minor(NEXT_QUARTIC, j, base_atoms[j])
            + minor(NEXT_QUARTIC, 48 + j, shifted_atoms[j])
        ) / 2
        for j in range(48)
    )
    residual = next_moment - run80.rational("1/533")
    if residual.contains(0):
        raise AssertionError("the twelfth quartic residual does not exclude zero")

    result = {
        "schema": "eui_n42_run85_same_support_reweighting_no_go_arb_v1",
        "status": "certified_no_reweighting_of_frozen_96_label_support",
        "precision_bits": ctx.prec,
        "source_atom_input_sha256": hashlib.sha256(raw).hexdigest(),
        "base_orbit_count": 48,
        "physical_label_count": 96,
        "defining_system": {
            "pair_features": 30,
            "quartic_D42_orbits": 11,
            "degree8_harmonic_probes": 6,
            "normalization": 1,
            "equations": 48,
        },
        "defining_matrix_determinant_interval": str(determinant),
        "unique_defining_weight_vector_minimum_interval": str(min(weights)),
        "weight_sum_interval": str(weight_sum),
        "excluded_next_quartic_representative": list(NEXT_QUARTIC),
        "next_quartic_orbit_size": 84,
        "next_quartic_target": "1/533",
        "next_quartic_moment_interval": str(next_moment),
        "next_quartic_residual_interval": str(residual),
        "next_quartic_residual_excludes_zero": True,
        "conclusion": (
            "The 48x48 defining moment matrix is nonsingular, so its 48 defining "
            "equations have a unique real weight vector. That unique vector gives "
            "a twelfth-quartic residual interval excluding zero. Hence no real "
            "reweighting, including no nonnegative reweighting or support deletion, "
            "of these 48 translation-paired atom orbits can match the twelfth "
            "quartic target while preserving the 48 defining equations. Any law "
            "on the 96 labelled atoms that matched the translation-invariant full "
            "target could be averaged over the one-site translation within this "
            "same support, reducing to the excluded paired-weight case."
        ),
        "scope": (
            "Finite-support exclusion only. This does not exclude a different "
            "period-two support, a larger support, non-period-two cycle couplings, "
            "or the full continuous physical family."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "determinant_interval": result["defining_matrix_determinant_interval"],
        "next_quartic": list(NEXT_QUARTIC),
        "next_quartic_residual_interval": result["next_quartic_residual_interval"],
        "scope": result["scope"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

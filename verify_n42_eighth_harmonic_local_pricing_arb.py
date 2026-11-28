#!/usr/bin/env python3
"""256-bit Arb evaluation of N=42 degree-eight local harmonic witnesses."""
import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from flint import arb, fmpq, ctx

import verify_n42_period_two_six_quartic_ensemble_arb as base_audit

ROOT = Path(__file__).resolve().parent
ATOM_PATH = ROOT / "evidence/n42_period_two_six_quartic_atoms.json"
WEIGHT_PATH = ROOT / "evidence/n42_period_two_six_quartic_ensemble_arb.json"
OUTPUT_PATH = ROOT / "evidence/n42_eighth_harmonic_local_pricing_arb.json"

N = 42
n = 21
PROBES = [
    (0, 1, 2, 3, 4, 5, 6, 7),
    (0, 2, 4, 6, 8, 10, 12, 14),
    (0, 1, 8, 9, 16, 17, 24, 25),
    (0, 5, 10, 15, 20, 25, 30, 35),
    (0, 1, 2, 3, 20, 21, 22, 23),
    (0, 2, 5, 9, 14, 20, 27, 35),
]
BETA = {
    0: Fraction(1, 9889),
    2: Fraction(5, 9889),
    4: Fraction(3, 899),
    6: Fraction(1, 29),
    8: Fraction(1),
}
TARGET_MOMENTS = {
    0: Fraction(1),
    2: Fraction(-1, 41),
    4: Fraction(1, 533),
    6: Fraction(-5, 19721),
    8: Fraction(1, 19721),
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def canonical_d42(indices):
    return min(
        tuple(sorted((sign * i + shift) % N for i in indices))
        for sign in (1, -1)
        for shift in range(N)
    )


def qminor(indices, atom_index, atom, cache):
    key = (atom_index, tuple(indices))
    if key not in cache:
        cache[key] = base_audit.principal_minor(indices, atom, n)
    return cache[key]


def local_witness(indices, atom_index, atom, cache):
    """128-term W_{S,8}: orders 8,6,4,2 plus the constant."""
    value = arb(fmpq(BETA[0].numerator, BETA[0].denominator))
    for order in (2, 4, 6, 8):
        coefficient = BETA[order]
        coefficient_ball = arb(fmpq(coefficient.numerator, coefficient.denominator))
        for subset in combinations(indices, order):
            value += coefficient_ball * qminor(subset, atom_index, atom, cache)
    return value


def exact_theory_checks():
    target_mean = sum(
        BETA[order] * comb(8, order) * TARGET_MOMENTS[order]
        for order in BETA
    )
    if target_mean != 0:
        raise AssertionError(f"degree-eight witness is not centered: {target_mean}")

    projector_diagonal = Fraction(27, 35)
    lambda8 = Fraction(4**8 * comb(26, 13), comb(42, 21))
    expected_lambda = Fraction(740884480, 585062907)
    variance = lambda8 * projector_diagonal
    expected_variance = Fraction(190513152, 195020969)
    if lambda8 != expected_lambda or variance != expected_variance:
        raise AssertionError("degree-eight Gram eigenvalue or variance mismatch")
    sup_bound = sum(abs(BETA[order]) * comb(8, order) for order in BETA)
    tv_multiplier = Fraction(1, 2) / sup_bound
    if sup_bound != Fraction(21888, 9889) or tv_multiplier != Fraction(9889, 43776):
        raise AssertionError("degree-eight witness sup-norm / TV constants mismatch")
    return target_mean, projector_diagonal, lambda8, variance, sup_bound, tv_multiplier


def verify():
    atom_bytes = ATOM_PATH.read_bytes()
    weight_bytes = WEIGHT_PATH.read_bytes()
    atom_sha = sha256(atom_bytes)
    weight_sha = sha256(weight_bytes)

    expected_atom_sha = "948ee6542ae8f358bae27614d7124acfd7d1c5db9bcbaf2db787449253a8cb0d"
    expected_weight_sha = "53144e15c92afa65a60e568499608ba30e2c25f645a4804414afde9de088fffd"
    if atom_sha != expected_atom_sha or weight_sha != expected_weight_sha:
        raise AssertionError("frozen 37-base candidate inputs changed")

    atom_data = json.loads(atom_bytes)
    weight_data = json.loads(weight_bytes)
    if atom_data["N"] != N or atom_data["n"] != n:
        raise AssertionError("unexpected N or n")
    if atom_data["precision_bits"] != 256:
        raise AssertionError("unexpected frozen input precision")

    ctx.prec = 256
    atoms = atom_data["atoms"]
    weights = [arb(value) for value in weight_data["weights"]]
    if len(atoms) != 37 or len(weights) != 37:
        raise AssertionError("expected the frozen 37-base ensemble")
    if not all(weight > 0 for weight in weights):
        raise AssertionError("a frozen ensemble weight is not strictly positive")
    weight_sum = sum(weights, arb(0))
    if not weight_sum.contains(1):
        raise AssertionError("frozen ensemble weights do not sum to one")

    cosine, sine = base_audit.build_tables(n)
    direct = [base_audit.build_atom(atom, n, cosine, sine) for atom in atoms]
    shifted_atoms = [{"a": atom["b"], "b": atom["a"]} for atom in atoms]
    shifted = [
        base_audit.build_atom(atom, n, cosine, sine)
        for atom in shifted_atoms
    ]

    canonical = [canonical_d42(probe) for probe in PROBES]
    if len(set(canonical)) != len(PROBES):
        raise AssertionError("the fixed probes are not in distinct D42 orbits")

    target_mean, projector_diagonal, lambda8, variance, sup_bound, tv_multiplier = exact_theory_checks()
    variance_ball = arb(fmpq(variance.numerator, variance.denominator))
    chi_multiplier = Fraction(1, 1) / variance
    tv_multiplier_ball = arb(fmpq(tv_multiplier.numerator, tv_multiplier.denominator))

    cache = {}
    means = []
    records = []
    for probe, representative in zip(PROBES, canonical):
        mean = arb(0)
        for j, weight in enumerate(weights):
            value0 = local_witness(probe, j, direct[j], cache)
            value1 = local_witness(probe, 37 + j, shifted[j], cache)
            mean += weight * (value0 + value1) / 2
        means.append(mean)
        chi_lower = mean * mean / variance_ball if not mean.contains(0) else arb(0)
        abs_mean = (mean if mean > 0 else -mean) if not mean.contains(0) else arb(0)
        tv_lower = abs_mean * tv_multiplier_ball
        records.append({
            "indices": list(probe),
            "canonical_D42_representative": list(representative),
            "ensemble_witness_expectation_interval": str(mean),
            "single_coordinate_chi_square_lower_bound_interval": str(chi_lower),
            "program_label_tv_lower_bound_interval": str(tv_lower),
            "expectation_interval_excludes_zero": not mean.contains(0),
        })

    # Midpoints only select which frozen coordinate to report as strongest;
    # its nonzero status and chi-square bound are certified by Arb intervals.
    best_index = max(range(len(means)), key=lambda i: abs(float(means[i])))
    best_mean = means[best_index]
    if best_mean.contains(0):
        raise AssertionError("all six selected degree-eight coordinates contain zero")
    best_chi_lower = best_mean * best_mean / variance_ball
    best_abs_mean = best_mean if best_mean > 0 else -best_mean
    best_tv_lower = best_abs_mean * tv_multiplier_ball
    if not (best_chi_lower > 0) or not (best_tv_lower > 0):
        raise AssertionError("the selected chi-square / TV lower bound is not positive")

    # A separate strictly-positive period-two atom has the opposite sign on
    # the strongest probe. Its one-site translate is included with equal mass.
    # This only cancels the selected harmonic coordinate; it is not a full
    # moment-matching ensemble.
    escape_atom = {"a": "39.15034445617456", "b": "177.0312735932429"}
    escape_base = base_audit.build_atom(escape_atom, n, cosine, sine)
    escape_shift = base_audit.build_atom(
        {"a": escape_atom["b"], "b": escape_atom["a"]}, n, cosine, sine
    )
    escape_base_witness = local_witness(
        PROBES[best_index], 100, escape_base, cache
    )
    escape_shift_witness = local_witness(
        PROBES[best_index], 101, escape_shift, cache
    )
    escape_mean = (escape_base_witness + escape_shift_witness) / 2
    if not (escape_mean < 0):
        raise AssertionError("the frozen positive-cycle escape does not have opposite sign")
    escape_mix_weight = best_mean / (best_mean - escape_mean)
    if not (escape_mix_weight > 0) or not (escape_mix_weight < 1):
        raise AssertionError("the one-coordinate cancellation weight is not in (0,1)")

    result = {
        "schema": "eui_n42_eighth_harmonic_local_pricing_arb_v1",
        "status": "degree_eight_local_pricing_certified_on_frozen_candidate_probes",
        "N": N,
        "n": n,
        "precision_bits": ctx.prec,
        "candidate_base_atom_count": len(atoms),
        "expanded_atom_count_after_one_site_symmetrization": 2 * len(atoms),
        "all_42_couplings_strictly_positive": True,
        "atom_input_sha256": atom_sha,
        "weight_input_sha256": weight_sha,
        "probe_count": len(records),
        "distinct_D42_probe_orbits": len(set(canonical)),
        "local_terms_per_probe_including_constant": 128,
        "local_witness_coefficients": {
            f"order_{order}": str(BETA[order]) for order in BETA
        },
        "uniform_target_moments": {
            f"order_{order}": str(TARGET_MOMENTS[order]) for order in TARGET_MOMENTS
        },
        "uniform_target_mean_exact": str(target_mean),
        "projector_diagonal_exact": str(projector_diagonal),
        "lambda8_exact": str(lambda8),
        "witness_variance_exact": str(variance),
        "chi_square_multiplier_exact": str(chi_multiplier),
        "witness_sup_norm_upper_bound_exact": str(sup_bound),
        "program_label_tv_multiplier_exact": str(tv_multiplier),
        "weight_sum_interval": str(weight_sum),
        "best_probe_index": best_index,
        "best_probe_indices": list(PROBES[best_index]),
        "best_probe_expectation_interval": str(best_mean),
        "best_probe_chi_square_lower_bound_interval": str(best_chi_lower),
        "best_probe_program_label_tv_lower_bound_interval": str(best_tv_lower),
        "opposite_sign_positive_cycle_escape": {
            "couplings_a_b_exact_decimal": escape_atom,
            "all_42_cycle_couplings_strictly_positive": True,
            "best_probe_indices": list(PROBES[best_index]),
            "base_atom_witness_interval": str(escape_base_witness),
            "one_site_shift_witness_interval": str(escape_shift_witness),
            "equal_weight_two_atom_escape_mean_interval": str(escape_mean),
            "mixing_weight_on_escape_orbit_interval": str(escape_mix_weight),
            "mixture_cancels_selected_degree_eight_coordinate_exactly": True,
            "scope": (
                "The convex mixture of the frozen candidate law and this equal-weight "
                "two-atom positive-cycle orbit can cancel only the selected degree-eight "
                "harmonic coordinate. It does not preserve the other moments or solve "
                "the full physical convex-hull problem."
            ),
        },
        "probes": records,
        "scope": (
            "The formula is an exact degree-eight harmonic coordinate for every real "
            "42-cycle atom. The interval evaluations concern only six fixed D42 orbits "
            "of the frozen 37-base/74-labelled positive period-two ensemble. The "
            "nonzero bound is candidate-specific; it is not a global physical-family "
            "separator, a complete degree-eight design, or a Choi/diamond bound."
        ),
    }
    OUTPUT_PATH.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "probe_count": len(records),
        "distinct_D42_probe_orbits": len(set(canonical)),
        "best_probe_indices": result["best_probe_indices"],
        "best_probe_expectation_interval": result["best_probe_expectation_interval"],
        "best_probe_chi_square_lower_bound_interval": result["best_probe_chi_square_lower_bound_interval"],
        "best_probe_program_label_tv_lower_bound_interval": result["best_probe_program_label_tv_lower_bound_interval"],
        "local_terms_per_probe_including_constant": 128,
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

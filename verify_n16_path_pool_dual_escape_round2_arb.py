#!/usr/bin/env python3
"""512-bit Arb verification of a frozen N=16 physical path atom.

The certificate proves that the exact-rational affine functional produced by
the finite-pool discovery is positive on one exact-rational physical atom and
on the balanced-slice target. Therefore this particular functional cannot be
a global separator of the N=16 physical moment body.
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n16_path_pool_dual_escape_round2_input.json"
COORDINATES = ROOT / "evidence/d16_moment_incidence_reduction.json"
OUTPUT = ROOT / "evidence/n16_path_pool_dual_escape_round2_arb.json"
N = 16
FEATURE_COUNT = 256


def rational(value: Fraction | int | str) -> arb:
    q = Fraction(value)
    return arb(fmpq(q.numerator, q.denominator))


def bits(mask: int) -> tuple[int, ...]:
    return tuple(i for i in range(N) if (mask >> i) & 1)


def orbit_masks(mask: int) -> tuple[int, ...]:
    full = (1 << N) - 1
    support = bits(mask)
    result = set()
    for shift in range(N):
        rotation = ((mask << shift) | (mask >> (N - shift))) & full if shift else mask
        reflection = sum(1 << ((shift - i) % N) for i in support)
        result.update((rotation, reflection))
    return tuple(sorted(result))


def load_feature_groups() -> list[tuple[tuple[int, ...], ...]]:
    data = json.loads(COORDINATES.read_text())
    free = data["free_coordinate_representatives"]
    groups = []
    for key in ("pair", "quartic", "sixth", "eighth_complement_classes"):
        for representative in free[key]:
            mask = sum(1 << int(i) for i in representative)
            groups.append(tuple(bits(value) for value in orbit_masks(mask)))
    counts = [
        sum(1 for group in groups if len(group[0]) == order)
        for order in (2, 4, 6, 8)
    ]
    if counts != [7, 51, 133, 65] or len(groups) != FEATURE_COUNT:
        raise AssertionError(f"unexpected D16 feature basis: {counts}")
    return groups


def check_zero(value: arb, label: str) -> None:
    if not value.contains(0):
        raise AssertionError(f"{label} interval excludes zero: {value}")


def principal_minor(q: arb_mat, subset: tuple[int, ...]) -> arb:
    return arb_mat([[q[i, j] for j in subset] for i in subset]).det()


def orbit_average(q: arb_mat, orbit: tuple[tuple[int, ...], ...]) -> arb:
    return sum((principal_minor(q, subset) for subset in orbit), arb(0)) / len(orbit)


def build_rotation(couplings: tuple[Fraction, ...]) -> arb_mat:
    generator = arb_mat(N, N)
    for j, coupling in enumerate(couplings):
        edge = 2 * rational(coupling)
        generator[j, (j + 1) % N] = edge
        generator[(j + 1) % N, j] = -edge
    return generator.exp()


def build_q(rotation: arb_mat) -> arb_mat:
    q = arb_mat(N, N)
    for i in range(N):
        for j in range(N):
            q[i, j] = rotation[i, j] * ((-1) ** j)
    return q


def non_monomial_witness(rotation: arb_mat) -> dict:
    for row in range(N):
        nonzero = [
            column for column in range(N)
            if not rotation[row, column].contains(0)
        ]
        if len(nonzero) >= 2:
            return {
                "row": row,
                "columns": nonzero[:2],
                "entry_intervals": [
                    str(rotation[row, nonzero[0]]),
                    str(rotation[row, nonzero[1]]),
                ],
            }
    raise AssertionError("could not certify two nonzero entries in one row of R")


def main() -> None:
    ctx.prec = 512
    raw = INPUT.read_bytes()
    data = json.loads(raw)
    if data.get("schema") != "eui-n16-path-pool-dual-escape-input-v1":
        raise AssertionError("unexpected frozen N16 input schema")
    if data.get("N") != N:
        raise AssertionError("unexpected cycle size")
    path = tuple(Fraction(value) for value in data["path_parameters"])
    endpoint = Fraction(data["endpoint_coupling"])
    if len(path) != 7 or endpoint <= 0 or any(value <= 0 for value in path):
        raise AssertionError("all seven path couplings and endpoint must be positive")
    couplings = (endpoint, *path, *reversed(path), endpoint)
    if len(couplings) != N or couplings != tuple(reversed(couplings)):
        raise AssertionError("frozen coupling vector is not D16-reflection symmetric")
    if not all(value > 0 for value in couplings):
        raise AssertionError("physical coupling vector is not strictly positive")

    dual = tuple(Fraction(value) for value in data["dual_coefficients"])
    scales = tuple(Fraction(value) for value in data["feature_scales"])
    if len(dual) != FEATURE_COUNT + 1 or len(scales) != FEATURE_COUNT:
        raise AssertionError("unexpected affine functional dimensions")
    if not all(value > 0 for value in scales):
        raise AssertionError("feature scales must be positive")

    groups = load_feature_groups()
    rotation = build_rotation(couplings)
    q = build_q(rotation)
    orthogonality = rotation.transpose() * rotation
    involution = q * q
    for i in range(N):
        for j in range(N):
            check_zero(
                orthogonality[i, j] - (1 if i == j else 0),
                f"R^T R-I[{i},{j}]",
            )
            check_zero(q[i, j] - q[j, i], f"Q symmetry[{i},{j}]")
            check_zero(
                involution[i, j] - (1 if i == j else 0),
                f"Q^2-I[{i},{j}]",
            )
    trace_q = sum((q[i, i] for i in range(N)), arb(0))
    check_zero(trace_q, "trace(Q)")
    det_r = rotation.det()
    det_q = q.det()
    if not det_r.contains(1):
        raise AssertionError(f"det(R) interval misses one: {det_r}")
    if not det_q.contains(1):
        raise AssertionError(f"det(Q) interval misses one: {det_q}")
    witness = non_monomial_witness(rotation)

    features = [orbit_average(q, group) for group in groups]
    target = (
        [Fraction(-1, 15)] * 7
        + [Fraction(1, 65)] * 51
        + [Fraction(-1, 143)] * 133
        + [Fraction(7, 1287)] * 65
    )
    phi_target = rational(dual[0]) + sum(
        (rational(dual[j + 1]) * rational(target[j]) / rational(scales[j])
         for j in range(FEATURE_COUNT)),
        arb(0),
    )
    phi_atom = rational(dual[0]) + sum(
        (rational(dual[j + 1]) * features[j] / rational(scales[j])
         for j in range(FEATURE_COUNT)),
        arb(0),
    )
    if not phi_target > 0:
        raise AssertionError(f"frozen functional is not positive on target: {phi_target}")
    if not phi_atom > 0:
        raise AssertionError(f"physical atom does not escape frozen functional: {phi_atom}")

    result = {
        "schema": "eui-n16-path-pool-dual-escape-round2-arb-v1",
        "status": "arb_certified_n16_round2_physical_escape_of_candidate_dual",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "coordinate_certificate_sha256": hashlib.sha256(COORDINATES.read_bytes()).hexdigest(),
        "site_count": N,
        "feature_coordinate_count": FEATURE_COUNT,
        "couplings_exact": [str(value) for value in couplings],
        "all_couplings_strictly_positive": True,
        "reflection_symmetric": True,
        "det_R_interval": str(det_r),
        "det_Q_interval": str(det_q),
        "trace_Q_interval": str(trace_q),
        "non_monomial_witness": witness,
        "target_functional_interval": str(phi_target),
        "physical_atom_functional_interval": str(phi_atom),
        "physical_atom_minus_target_interval": str(phi_atom - phi_target),
        "all_256_features_recomputed_with_arb": True,
        "feature_group_counts": {"pair": 7, "quartic": 51, "sixth": 133, "eighth": 65},
        "proof_scope": (
            "The exact-rational affine functional obtained from the binary64 finite-pool "
            "discovery has strictly positive Arb interval on the exact balanced-slice "
            "target and on this exact-rational, strictly-positive, reflection-symmetric "
            "cycle-exponential atom. Hence this particular functional is not a global "
            "separator of the N=16 physical moment body."
        ),
        "limitations": (
            "The finite-pool LP and its inequalities are binary64 discovery only. "
            "This certificate does not prove N=16 convex-hull membership or non-membership, "
            "does not certify the entire finite pool in Arb, and does not imply a Choi or "
            "channel diamond-distance bound."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": result["precision_bits"],
        "target_functional_interval": result["target_functional_interval"],
        "physical_atom_functional_interval": result["physical_atom_functional_interval"],
        "physical_atom_minus_target_interval": result["physical_atom_minus_target_interval"],
        "all_couplings_strictly_positive": result["all_couplings_strictly_positive"],
        "non_monomial_witness": witness,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

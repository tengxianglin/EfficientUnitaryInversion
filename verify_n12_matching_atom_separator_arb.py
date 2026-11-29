#!/usr/bin/env python3
"""256-bit Arb counterexample to global validity of the N=12 matching separator."""
from __future__ import annotations

import json
from pathlib import Path

from flint import arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n12_matching_atom_separator_arb.json"
N = 12


def dihedral_orbit(subset: tuple[int, ...]):
    orbit = set()
    for shift in range(N):
        orbit.add(tuple(sorted((i + shift) % N for i in subset)))
        orbit.add(tuple(sorted((shift - i) % N for i in subset)))
    return tuple(sorted(orbit))


def principal_minor(q: arb_mat, subset: tuple[int, ...]) -> arb:
    return arb_mat([[q[i, j] for j in subset] for i in subset]).det()


def orbit_average(q: arb_mat, orbit: tuple[tuple[int, ...], ...]) -> arb:
    return sum((principal_minor(q, subset) for subset in orbit), arb(0)) / len(orbit)


def check_zero(value: arb, label: str) -> None:
    if not value.contains(0):
        raise AssertionError(f"{label} interval excludes zero: {value}")


def main():
    ctx.prec = 256

    # Exact rational physical coupling vector c=(1,...,1).
    generator = arb_mat(N, N)
    for j in range(N):
        generator[j, (j + 1) % N] = 2
        generator[(j + 1) % N, j] = -2
    rotation = generator.exp()

    q = arb_mat(N, N)
    for i in range(N):
        for j in range(N):
            q[i, j] = rotation[i, j] * ((-1) ** j)

    orthogonality = rotation.transpose() * rotation
    involution = q * q
    for i in range(N):
        for j in range(N):
            check_zero(
                orthogonality[i, j] - (1 if i == j else 0),
                "R^T R-I",
            )
            check_zero(q[i, j] - q[j, i], "Q symmetry")
            check_zero(involution[i, j] - (1 if i == j else 0), "Q^2-I")

    # Two certified nonzero entries in one row prove this is not monomial.
    if rotation[0, 0].contains(0) or rotation[0, 1].contains(0):
        raise AssertionError("expected two nonzero entries in row 0")

    det_rotation = rotation.det()
    if not det_rotation.contains(1):
        raise AssertionError(f"det(R) does not enclose one: {det_rotation}")

    pair_orbit = dihedral_orbit((0, 1))
    quartic_orbit = dihedral_orbit((0, 3, 6, 9))
    if len(pair_orbit) != 12 or len(quartic_orbit) != 3:
        raise AssertionError("unexpected D12 feature orbit sizes")

    pair_value = orbit_average(q, pair_orbit)
    quartic_value = orbit_average(q, quartic_orbit)
    separator_value = -4 * pair_value + quartic_value - 1
    if not separator_value < 0:
        raise AssertionError(
            "uniform-coupling physical atom did not cross the matching-only separator: "
            f"{separator_value}"
        )

    result = {
        "schema": "eui_n12_matching_atom_separator_arb_v1",
        "status": "arb_certified_physical_counterexample_to_global_separator",
        "precision_bits": ctx.prec,
        "interval_backend": "python-flint 0.9.0 / Arb",
        "couplings_exact": ["1"] * N,
        "pair_orbit_average_interval": str(pair_value),
        "quartic_orbit_average_interval": str(quartic_value),
        "separator_interval": str(separator_value),
        "separator_upper_endpoint_strictly_negative": True,
        "det_rotation_interval": str(det_rotation),
        "scope": (
            "This certifies that the N=12 matching-atom separator is not valid "
            "for the full continuous physical cycle-exponential family."
        ),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "precision_bits": result["precision_bits"],
        "pair_orbit_average_interval": result["pair_orbit_average_interval"],
        "quartic_orbit_average_interval": result["quartic_orbit_average_interval"],
        "separator_interval": result["separator_interval"],
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

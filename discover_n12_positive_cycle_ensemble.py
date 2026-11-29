#!/usr/bin/env python3
"""Deterministic discovery of a 35-atom N=12 positive cycle ensemble.

This script is a floating-point support finder only. The exact-real theorem is
established independently by verify_n12_positive_cycle_ensemble.py using Arb.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n12_positive_cycle_ensemble_atoms.json"
N = 12
SEED = 20261129
CANDIDATES = 9000
FROZEN_SUPPORT = [166, 811, 1871, 1894, 2049, 2311, 2462, 2553, 2896, 2962, 3166, 3856, 4095, 4274, 5009, 5112, 5526, 5792, 5861, 5871, 6046, 6186, 6236, 6593, 6633, 7030, 7039, 7147, 7442, 7616, 7655, 7948, 8375, 8686, 8834]

PAIR_REPS = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]
QUARTIC_REPS = [
    (0, 1, 3, 10), (0, 1, 4, 5), (0, 1, 4, 6), (0, 1, 4, 7),
    (0, 1, 4, 9), (0, 1, 5, 6), (0, 1, 5, 7), (0, 1, 5, 8),
    (0, 1, 6, 7), (0, 2, 4, 6), (0, 2, 4, 7), (0, 2, 4, 8),
    (0, 2, 5, 7), (0, 2, 5, 8), (0, 2, 5, 9), (0, 2, 6, 8),
    (0, 3, 6, 9),
]
SIXTH_REPS = [
    (0, 1, 2, 5, 7, 9), (0, 1, 2, 6, 7, 8),
    (0, 1, 3, 4, 6, 9), (0, 1, 3, 4, 7, 9),
    (0, 1, 3, 5, 7, 9), (0, 1, 3, 5, 7, 10),
    (0, 1, 3, 5, 8, 9), (0, 1, 3, 5, 8, 10),
    (0, 1, 3, 6, 7, 9), (0, 1, 3, 6, 7, 10),
    (0, 1, 4, 5, 8, 9), (0, 2, 4, 6, 8, 10),
]


def dihedral_orbit(subset):
    orbit = set()
    for shift in range(N):
        orbit.add(tuple(sorted((i + shift) % N for i in subset)))
        orbit.add(tuple(sorted((shift - i) % N for i in subset)))
    return tuple(sorted(orbit))


ORBITS = [
    np.asarray(dihedral_orbit(rep), dtype=np.int64)
    for rep in PAIR_REPS + QUARTIC_REPS + SIXTH_REPS
]


def feature(couplings):
    generator = np.zeros((N, N), dtype=np.float64)
    for j, coupling in enumerate(couplings):
        generator[j, (j + 1) % N] = 2.0 * coupling
        generator[(j + 1) % N, j] = -2.0 * coupling
    q = expm(generator) @ np.diag([(-1.0) ** j for j in range(N)])
    values = []
    for orbit in ORBITS:
        minors = q[orbit[:, :, None], orbit[:, None, :]]
        values.append(float(np.linalg.det(minors).mean()))
    return np.asarray(values, dtype=np.float64)


def candidate_pool():
    rng = np.random.default_rng(SEED)
    pool = []
    for k in range(CANDIDATES):
        mode = k % 10
        if mode == 0:
            base = np.exp(rng.uniform(np.log(0.1), np.log(8.0)))
            c = np.full(N, base)
        elif mode == 1:
            a, b = np.exp(rng.uniform(np.log(0.03), np.log(8.0), 2))
            c = np.asarray([a, b] * 6)
        elif mode == 2:
            base = np.exp(rng.uniform(np.log(0.05), np.log(5.0)))
            c = base * np.exp(rng.normal(0.0, 0.15, N))
        elif mode == 3:
            a, b = np.exp(rng.uniform(np.log(0.05), np.log(8.0), 2))
            c = np.asarray([a, b] * 6) * np.exp(rng.normal(0.0, 0.25, N))
        elif mode == 4:
            c = np.exp(rng.uniform(np.log(0.01), np.log(10.0), N))
        elif mode == 5:
            c = np.exp(rng.uniform(np.log(0.01), np.log(2.0), N))
        elif mode == 6:
            c = np.exp(rng.uniform(np.log(0.5), np.log(5.0), N))
        elif mode == 7:
            c = np.exp(rng.uniform(np.log(0.01), np.log(3.0), N))
            c[rng.integers(N)] = np.exp(rng.uniform(np.log(3.0), np.log(12.0)))
        elif mode == 8:
            c = np.exp(rng.uniform(np.log(0.05), np.log(8.0), N))
            c[rng.integers(N)] = 1e-4
        else:
            c = np.exp(rng.uniform(np.log(0.01), np.log(12.0), N))
        pool.append(c)
    return np.asarray(pool, dtype=np.float64)


def main():
    pool = candidate_pool()
    if pool.shape != (CANDIDATES, N) or not np.all(pool > 0):
        raise AssertionError("candidate pool must contain 9000 strictly positive 12-coupling vectors")
    features = np.stack([feature(c) for c in pool], axis=1)
    target = np.asarray(
        [-1.0 / 11.0] * 5 + [1.0 / 33.0] * 17 + [-5.0 / 231.0] * 12 + [1.0],
        dtype=np.float64,
    )
    a_eq = np.vstack([features, np.ones(CANDIDATES)])
    result = linprog(
        np.zeros(CANDIDATES),
        A_eq=a_eq,
        b_eq=target,
        bounds=(0.0, None),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"finite-pool discovery failed: {result.message}")
    support = np.flatnonzero(result.x > 1e-9)
    if support.tolist() != FROZEN_SUPPORT:
        raise AssertionError(f"HiGHS support changed; expected frozen indices {FROZEN_SUPPORT}, got {support.tolist()}")
    residual = float(np.max(np.abs(a_eq @ result.x - target)))
    minimum_weight = float(np.min(result.x[support]))
    atoms = [[format(float(x), ".17g") for x in pool[i]] for i in FROZEN_SUPPORT]
    data = {
        "schema": "eui-n12-positive-cycle-ensemble-atoms-v1",
        "N": N,
        "coupling_interpretation": "Every decimal string is an exact rational number, not a binary floating-point approximation.",
        "discovery": {
            "method": "Deterministic SciPy HiGHS feasibility discovery on D12-orbit-averaged 34-coordinate (5 pair, 17 quartic, 12 sixth-order) features.",
            "seed": SEED,
            "candidate_count": CANDIDATES,
            "support_indices": support.tolist(),
            "support_size": len(support),
            "numpy_version": np.__version__,
            "scipy_version": __import__("scipy").__version__,
            "status": "discovery only; the independent Arb verifier defines and certifies the exact-real weights",
        },
        "atoms": atoms,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": "finite_pool_discovery_only",
        "seed": SEED,
        "candidate_count": CANDIDATES,
        "support_indices": support.tolist(),
        "support_size": len(support),
        "binary64_maximum_absolute_residual": residual,
        "minimum_binary64_weight": minimum_weight,
        "output": str(OUTPUT.relative_to(ROOT)),
    }, indent=2), flush=True)


if __name__ == "__main__":
    main()

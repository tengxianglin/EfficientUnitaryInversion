#!/usr/bin/env python3
"""Reproduce the discovery LP for the N=42 six-degree-eight partial ensemble.

This is a floating-point discovery script only. The exact-real proof is the
separate 256-bit Arb verifier.
"""
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog

import discover_n42_period_two_nine_quartic_ensemble as base_discovery

ROOT = Path(__file__).resolve().parent
BASE_INPUT = ROOT / "evidence/n42_period_two_six_quartic_atoms.json"
FROZEN_INPUT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_atoms.json"
OUTPUT = ROOT / "evidence/n42_period_two_six_quartic_six_degree8_discovery.json"
N, n = 42, 21
SEED = 2026112901
CANDIDATE_COUNT = 20_000
LOG10_MIN, LOG10_MAX = -2.0, 2.7
ESCAPE_WEIGHT = 1e-4
QUARTICS = [
    (0, 1, 2, 3),
    (0, 3, 10, 15),
    (0, 2, 4, 6),
    (0, 10, 20, 30),
    (0, 2, 21, 23),
    (6, 13, 14, 30),
]
PROBES = [
    (0, 1, 2, 3, 4, 5, 6, 7),
    (0, 2, 4, 6, 8, 10, 12, 14),
    (0, 1, 8, 9, 16, 17, 24, 25),
    (0, 5, 10, 15, 20, 25, 30, 35),
    (0, 1, 2, 3, 20, 21, 22, 23),
    (0, 2, 5, 9, 14, 20, 27, 35),
]


def qsub_batch(indices, C, S):
    B = len(C)
    k = len(indices)
    M = np.empty((B, k, k), dtype=float)
    for p, i in enumerate(indices):
        for q, j in enumerate(indices):
            if i % 2 == 0 and j % 2 == 0:
                M[:, p, q] = C[:, (j // 2 - i // 2) % n]
            elif i % 2 == 1 and j % 2 == 1:
                M[:, p, q] = -C[:, (j // 2 - i // 2) % n]
            elif i % 2 == 0 and j % 2 == 1:
                M[:, p, q] = -S[:, (j // 2 - i // 2) % n]
            else:
                M[:, p, q] = -S[:, (i // 2 - j // 2) % n]
    return M


def determinant_batch(indices, C, S):
    return np.linalg.det(qsub_batch(indices, C, S))


def degree8_batch(indices, C, S):
    eigenvalues = np.linalg.eigvalsh(qsub_batch(indices, C, S))
    elementary = np.zeros((len(C), 9), dtype=float)
    elementary[:, 0] = 1.0
    for eigenvalue in eigenvalues.T:
        for k in range(8, 0, -1):
            elementary[:, k] += eigenvalue * elementary[:, k - 1]
    return (
        elementary[:, 8]
        + elementary[:, 6] / 29.0
        + 3.0 * elementary[:, 4] / 899.0
        + 5.0 * elementary[:, 2] / 9889.0
        + 1.0 / 9889.0
    )


def feature_batch(a, b):
    C, S = base_discovery.build_cs_batch(a, b)
    C1, S1 = base_discovery.build_cs_batch(b, a)
    pair = base_discovery.pair_features(C, S)
    quartic = np.column_stack([
        (
            determinant_batch(I, C, S)
            + determinant_batch(I, C1, S1)
        ) / 2.0
        for I in QUARTICS
    ])
    degree8 = np.column_stack([
        (
            degree8_batch(I, C, S)
            + degree8_batch(I, C1, S1)
        ) / 2.0
        for I in PROBES
    ])
    return np.column_stack((pair, quartic, degree8))


def main():
    if np.__version__ != "2.3.5" or scipy.__version__ != "1.17.0":
        raise RuntimeError(
            "Discovery reproduction is pinned to NumPy 2.3.5 / SciPy 1.17.0; "
            f"found NumPy {np.__version__} / SciPy {scipy.__version__}."
        )

    base_data = json.loads(BASE_INPUT.read_text())
    frozen = json.loads(FROZEN_INPUT.read_text())
    base_atoms = base_data["atoms"]
    frozen_atoms = frozen["atoms"]
    escape_atom = frozen["discovery"]["fixed_escape_atom"]

    old_a = np.array([float(atom["a"]) for atom in base_atoms])
    old_b = np.array([float(atom["b"]) for atom in base_atoms])
    old_features = feature_batch(old_a, old_b)

    rng = np.random.default_rng(SEED)
    a = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    b = 10.0 ** rng.uniform(LOG10_MIN, LOG10_MAX, CANDIDATE_COUNT)
    candidate_features = feature_batch(a, b)
    escape_features = feature_batch(
        np.array([float(escape_atom["a"])]),
        np.array([float(escape_atom["b"])]),
    )

    all_features = np.vstack((old_features, candidate_features, escape_features))
    Aeq = np.vstack((all_features.T, np.ones((1, len(all_features)))))
    beq = np.r_[
        np.full(30, -1.0 / 41.0),
        np.full(6, 1.0 / 533.0),
        np.zeros(6),
        1.0,
    ]
    scales = np.maximum(np.max(np.abs(Aeq), axis=1), np.abs(beq))
    scaled_Aeq = Aeq / scales[:, None]
    scaled_beq = beq / scales
    bounds = [(0.0, None)] * (len(all_features) - 1) + [(ESCAPE_WEIGHT, None)]
    lp = linprog(
        np.zeros(len(all_features)),
        A_eq=scaled_Aeq,
        b_eq=scaled_beq,
        bounds=bounds,
        method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    if not lp.success:
        raise RuntimeError(f"Discovery LP failed: {lp.message}")

    support = np.flatnonzero(lp.x > 1e-9)
    selected_atoms = []
    for index in support:
        if index < len(base_atoms):
            selected_atoms.append(base_atoms[int(index)])
        elif index < len(base_atoms) + CANDIDATE_COUNT:
            j = int(index - len(base_atoms))
            selected_atoms.append({
                "a": repr(float(a[j])),
                "b": repr(float(b[j])),
            })
        else:
            selected_atoms.append(escape_atom)

    if selected_atoms != frozen_atoms:
        raise AssertionError("recomputed LP support differs from frozen exact-decimal input")
    if len(support) != 44 or support[-1] != len(all_features) - 1:
        raise AssertionError("expected 43 free atoms plus the fixed escape atom")
    free_weights = lp.x[support[:-1]]
    if not np.all(free_weights > ESCAPE_WEIGHT):
        raise AssertionError("a discovered free weight is not above 1/10000")

    max_scaled_residual = float(np.max(np.abs(scaled_Aeq @ lp.x - scaled_beq)))
    if max_scaled_residual >= 1e-10:
        raise AssertionError("discovery LP residual exceeds the frozen threshold")

    result = {
        "status": "reproduced_six_degree8_discovery_support",
        "discovery_only": True,
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "seed": SEED,
        "candidate_count": CANDIDATE_COUNT,
        "search_box": "a,b independently log-uniform on [1e-2, 10^2.7]",
        "old_support_indices": [int(i) for i in support if i < len(base_atoms)],
        "random_candidate_indices": [
            int(i - len(base_atoms))
            for i in support
            if len(base_atoms) <= i < len(base_atoms) + CANDIDATE_COUNT
        ],
        "support_size": len(support),
        "fixed_escape_atom": escape_atom,
        "fixed_escape_weight_lower_bound": ESCAPE_WEIGHT,
        "discovery_minimum_free_weight": float(free_weights.min()),
        "discovery_maximum_free_weight": float(free_weights.max()),
        "maximum_scaled_equality_residual": max_scaled_residual,
        "frozen_atom_input_sha256": hashlib.sha256(FROZEN_INPUT.read_bytes()).hexdigest(),
        "scope": (
            "Reproduces only the floating discovery support. The exact-real "
            "ensemble theorem is established separately by the Arb verifier."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()

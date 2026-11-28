#!/usr/bin/env python3
"""Arb certificate for a finite 60-column positive/negative-holonomy pool.

The 30 positive seeds are the frozen Run 74 seeds.  For each seed, the
negative-holonomy partner flips only the final seam coupling.  A frozen
rational dual is priced against all 60 exact-real cyclic-orbit columns.
"""
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, arb_mat, ctx

from verify_n42_mixed_cycle_nine_quartic_ensemble_arb import (
    N,
    n,
    build_period_two_atom,
    build_tables,
    cyclic_orbit,
    exact_fraction,
    minimal_period,
    pair_distance_orbit,
    quartic_translation_orbit,
    rational,
    translation_orbit,
)

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "evidence/n42_mixed_cycle_nine_quartic_atoms.json"
OUTPUT = ROOT / "evidence/n42_mixed_holonomy_60_seed_dual_arb.json"
WITNESS_INPUT = ROOT / "evidence/n42_mixed_holonomy_dual_escape_witnesses.json"
PRECISION_BITS = 128
MARGIN_FLOOR = Fraction(17, 10000)

# Feature order: p_1,...,p_21, then the five quartic orbits below.
DUAL_DECIMALS = [
    "0.035990050483",
    "-0.009937735068",
    "0.015044430367",
    "0",
    "0.002780598660",
    "0.042103436311",
    "0.005040613671",
    "-0.007618417222",
    "0",
    "0",
    "-0.002415976588",
    "-0.009241996265",
    "0.002382368870",
    "0",
    "-0.012284964735",
    "0",
    "-0.008862125098",
    "0.022171761102",
    "0.021854793169",
    "-0.011511681091",
    "0",
    "0.041386592590",
    "-0.014002655047",
    "0.049881307416",
    "0.228057339021",
    "0.457431157226",
]

QUARTIC_LABELS = [
    [0, 2, 4, 6],
    [0, 10, 20, 30],
    [0, 2, 21, 23],
    [0, 3, 18, 21],
    [0, 1, 6, 7],
]


def build_general_signed_atom(couplings, sector):
    values = [exact_fraction(x) for x in couplings]
    if len(values) != N or any(x == 0 for x in values):
        raise AssertionError("a full-support signed atom needs 42 nonzero couplings")
    if sector == "positive":
        if not all(x > 0 for x in values):
            raise AssertionError("positive sector has a nonpositive coupling")
    elif sector == "negative":
        if not all(x > 0 for x in values[:-1]) or values[-1] >= 0:
            raise AssertionError("negative sector must have exactly the canonical negative seam")
    else:
        raise AssertionError("unknown holonomy sector")

    A = arb_mat(N, N)
    for j, coupling in enumerate(values):
        k = (j + 1) % N
        edge = rational(2 * coupling)
        A[j, k] = edge
        A[k, j] = -edge

    R = A.exp()
    signs = [1 if j % 2 == 0 else -1 for j in range(N)]
    Q = arb_mat(N, N)
    for i in range(N):
        for j in range(N):
            Q[i, j] = R[i, j] * signs[j]

    for i in range(N):
        for j in range(N):
            if not (Q[i, j] - Q[j, i]).contains(0):
                raise AssertionError(f"Q symmetry failed at ({i},{j})")
    Q2 = Q * Q
    for i in range(N):
        for j in range(N):
            target = arb(1 if i == j else 0)
            if not (Q2[i, j] - target).contains(0):
                raise AssertionError(f"Q involution failed at ({i},{j})")
    trace = sum((Q[i, i] for i in range(N)), arb(0))
    if not trace.contains(0):
        raise AssertionError("Q trace is not certified to be zero")

    return {"kind": "general", "Q": Q, "couplings": values}


def dihedral_orbit(indices):
    orbit = set()
    for shift in range(N):
        orbit.add(tuple(sorted((i + shift) % N for i in indices)))
        orbit.add(tuple(sorted((-i + shift) % N for i in indices)))
    return orbit


def verify():
    data = json.loads(INPUT.read_text())
    ctx.prec = PRECISION_BITS
    if data["N"] != N or data["n"] != n:
        raise AssertionError("unexpected frozen input dimensions")
    if len(data["old_period_two_atoms"]) != 26 or len(data["nonperiodic_atoms"]) != 4:
        raise AssertionError("unexpected Run 74 seed counts")

    matched = [list(map(int, x)) for x in data["matched_quartic_witnesses"]]
    extras = [list(map(int, x)) for x in data["extra_quartic_witnesses"]]
    quartics = [matched[2], matched[3], matched[4], *extras]
    if quartics != QUARTIC_LABELS:
        raise AssertionError("the frozen quartic witness order changed")

    # Each selected quartic cyclic orbit is also a complete D42 orbit.
    for witness in quartics:
        if translation_orbit(witness) != dihedral_orbit(witness):
            raise AssertionError(f"quartic orbit is not D42-stable: {witness}")

    cosine, sine = build_tables(n)
    seed_records = []
    orbit_sets = []
    positive_atoms = []
    negative_atoms = []

    for index, seed in enumerate(data["old_period_two_atoms"]):
        values = [exact_fraction(seed["a"]), exact_fraction(seed["b"])] * n
        if minimal_period(values) != 2:
            raise AssertionError("a frozen period-two seed lost its period")
        positive_atoms.append(build_period_two_atom(seed, cosine, sine))
        negative_values = values.copy()
        negative_values[-1] = -negative_values[-1]
        negative_atoms.append(build_general_signed_atom(negative_values, "negative"))
        seed_records.append((index, "period-two", values, negative_values))
        orbit_sets.append(cyclic_orbit(values))
        orbit_sets.append(cyclic_orbit(negative_values))

    for offset, seed in enumerate(data["nonperiodic_atoms"]):
        index = 26 + offset
        values = [exact_fraction(x) for x in seed["couplings"]]
        if minimal_period(values) != 42:
            raise AssertionError("a frozen positive seed is not primitive period 42")
        positive_atoms.append(build_general_signed_atom(values, "positive"))
        negative_values = values.copy()
        negative_values[-1] = -negative_values[-1]
        negative_atoms.append(build_general_signed_atom(negative_values, "negative"))
        seed_records.append((index, "primitive-period-42", values, negative_values))
        orbit_sets.append(cyclic_orbit(values))
        orbit_sets.append(cyclic_orbit(negative_values))

    # The first 30 columns are positive holonomy; the next 30 are negative.
    atoms = positive_atoms + negative_atoms
    if len(atoms) != 60:
        raise AssertionError("expected exactly 60 columns")
    if any(orbit_sets[i].intersection(orbit_sets[j])
           for i in range(len(orbit_sets)) for j in range(i)):
        raise AssertionError("two frozen cyclic seed orbits overlap")
    unique_atom_count = sum(len(orbit) for orbit in orbit_sets)
    if unique_atom_count != 26 * 2 + 4 * 42 + 30 * 42:
        raise AssertionError("unexpected total number of distinct physical atoms")

    pair_columns = []
    quartic_columns = []
    for atom in atoms:
        pair_columns.append([
            pair_distance_orbit(atom, distance)
            for distance in range(1, N // 2 + 1)
        ])
        quartic_columns.append([
            quartic_translation_orbit(atom, witness)
            for witness in quartics
        ])

    targets = [rational("-1/41") for _ in range(21)]
    targets += [rational("1/533") for _ in quartics]
    dual = [Fraction(x) for x in DUAL_DECIMALS]
    if len(dual) != 26 or sum(abs(x) for x in dual) != 1:
        raise AssertionError("the frozen rational dual does not have exact L1 norm one")
    dual_arb = [rational(x) for x in dual]
    margin_floor = rational(MARGIN_FLOOR)

    columns = []
    scores = []
    for column_index, atom in enumerate(atoms):
        features = pair_columns[column_index] + quartic_columns[column_index]
        score = sum(
            (dual_arb[i] * (features[i] - targets[i]) for i in range(26)),
            arb(0),
        )
        if not (score > margin_floor):
            raise AssertionError(
                f"finite-pool dual failed at column {column_index}: score={score}"
            )
        scores.append(score)
        sector = "positive" if column_index < 30 else "negative"
        seed_index = column_index if column_index < 30 else column_index - 30
        columns.append({
            "column": column_index,
            "sector": sector,
            "seed_index": seed_index,
            "dual_score_interval": str(score),
        })

    positive_scores = scores[:30]
    negative_scores = scores[30:]
    if not all(score > margin_floor for score in positive_scores + negative_scores):
        raise AssertionError("sector-wise finite-pool margin check failed")
    min_index = min(range(60), key=lambda j: float(scores[j]))

    # The finite-pool dual is not a global separator. Freeze one exact-decimal
    # point in each continuous holonomy sector and certify that each violates it.
    witness_data = json.loads(WITNESS_INPUT.read_text())
    if witness_data["N"] != N or len(witness_data["witnesses"]) != 2:
        raise AssertionError("unexpected continuous escape-witness input")
    escape_records = []
    for witness in witness_data["witnesses"]:
        atom = build_general_signed_atom(witness["couplings"], witness["sector"])
        values = [exact_fraction(x) for x in witness["couplings"]]
        if minimal_period(values) != 42:
            raise AssertionError("a continuous escape witness is not primitive period 42")
        features = [
            pair_distance_orbit(atom, distance)
            for distance in range(1, N // 2 + 1)
        ]
        features += [
            quartic_translation_orbit(atom, representative)
            for representative in QUARTIC_LABELS
        ]
        score = sum(
            (dual_arb[i] * (features[i] - targets[i]) for i in range(26)),
            arb(0),
        )
        if not (score < rational("-1/1000")):
            raise AssertionError(
                f"{witness['label']} does not strictly violate the dual: {score}"
            )
        escape_records.append({
            "label": witness["label"],
            "sector": witness["sector"],
            "holonomy": witness["holonomy"],
            "couplings_exact_decimal": witness["couplings"],
            "dual_score_interval": str(score),
            "strict_negative_threshold": "-1/1000",
            "discovery_score_binary64": witness["discovery_score_binary64"],
        })

    result = {
        "schema": "eui_n42_mixed_holonomy_60_seed_dual_arb_v1",
        "N": N,
        "precision_bits": PRECISION_BITS,
        "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        "witness_input_sha256": hashlib.sha256(WITNESS_INPUT.read_bytes()).hexdigest(),
        "status": "certified_finite_pool_separator_with_sector_escape_witnesses",
        "positive_holonomy_seed_count": 30,
        "negative_holonomy_seed_count": 30,
        "cyclic_seed_orbit_column_count": 60,
        "distinct_physical_atoms_across_all_orbits": unique_atom_count,
        "quartic_D42_orbit_representatives": quartics,
        "pair_distance_orbits": 21,
        "feature_dimension": 26,
        "pair_target_Q": "-1/41",
        "quartic_target_Q": "1/533",
        "dual_coefficients_exact": [str(x) for x in dual],
        "dual_l1_norm_exact": "1",
        "strict_margin_floor_exact": str(MARGIN_FLOOR),
        "minimum_score_column_by_interval_midpoint": min_index,
        "minimum_score_interval_by_midpoint": str(scores[min_index]),
        "columns": columns,
        "continuous_dual_escape_witnesses": escape_records,
        "scope": (
            "For every probability mixture of these 60 frozen cyclic seed-orbit columns, "
            "the selected 26-coordinate target discrepancy has l-infinity norm strictly "
            "greater than 17/10000. This is a finite-pool obstruction only; it is not a "
            "separator for other couplings or for the continuous physical family."
        ),
    }
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "positive_columns": 30,
        "negative_columns": 30,
        "distinct_physical_atoms": unique_atom_count,
        "feature_dimension": 26,
        "dual_l1_norm": "1",
        "strict_margin_floor": str(MARGIN_FLOOR),
        "minimum_score_column_by_midpoint": min_index,
        "minimum_score_interval": str(scores[min_index]),
        "positive_minimum_score_interval": str(min(positive_scores, key=float)),
        "negative_minimum_score_interval": str(min(negative_scores, key=float)),
        "continuous_dual_escape_witnesses": escape_records,
    }, indent=2), flush=True)


if __name__ == "__main__":
    verify()

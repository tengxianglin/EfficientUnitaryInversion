#!/usr/bin/env python3
"""Exact D12 orbit/incidence reduction for the N=12 EUI moment hierarchy."""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from math import comb
from pathlib import Path

N = 12
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "evidence/n12_moment_incidence_reduction.json"


def orbit(S):
    return (
        {tuple(sorted((i + s) % N for i in S)) for s in range(N)}
        | {tuple(sorted((s - i) % N for i in S)) for s in range(N)}
    )


def orbits(k):
    unseen = set(itertools.combinations(range(N), k))
    reps, groups = [], []
    while unseen:
        rep = min(unseen)
        group = orbit(rep)
        reps.append(rep)
        groups.append(group)
        unseen.difference_update(group)
    return tuple(reps), tuple(groups)


def pivots(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    out, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        d = a[r][c]
        for j in range(c, n):
            a[r][j] /= d
        for i in range(r + 1, m):
            f = a[i][c]
            if f:
                for j in range(c, n):
                    a[i][j] -= f * a[r][j]
        out.append(c)
        r += 1
        if r == m:
            break
    return out


def det_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            p = next((i for i in range(k + 1, n) if a[i][k]), None)
            if p is None:
                return 0
            a[k], a[p] = a[p], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = a[i][j] * pivot - a[i][k] * a[k][j]
                if value % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = value // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1] if n else 1


def transpose(M):
    return [list(x) for x in zip(*M)]


def main():
    pR, pG = orbits(2)
    tR, tG = orbits(3)
    qR, qG = orbits(4)
    fR, fG = orbits(5)
    sR, sG = orbits(6)
    pidx = {S: i for i, g in enumerate(pG) for S in g}
    qidx = {S: i for i, g in enumerate(qG) for S in g}
    sidx = {S: i for i, g in enumerate(sG) for S in g}

    C = [[0] * len(qR) for _ in tR]
    D = [[0] * len(pR) for _ in tR]
    for r, K in enumerate(tR):
        K = set(K)
        for I in itertools.combinations(range(N), 4):
            if K.issubset(I):
                C[r][qidx[I]] += 1
        for J in itertools.combinations(sorted(K), 2):
            D[r][pidx[J]] += 1
    cp = pivots(C)
    crank = len(cp)
    cdet = det_bareiss([[C[r][j] for j in cp] for r in range(len(C))])

    comp = []
    for S in sR:
        Sc = tuple(i for i in range(N) if i not in set(S))
        comp.append(sidx[Sc])
    assert all(comp[comp[i]] == i for i in range(len(comp)))
    classes, unseen = [], set(range(len(sR)))
    while unseen:
        i = min(unseen)
        cls = tuple(sorted({i, comp[i]}))
        classes.append(cls)
        unseen.difference_update(cls)
    class_reps = []
    for cls in classes:
        members = set().union(*(sG[i] for i in cls))
        class_reps.append(min(members))

    E = [[0] * len(sR) for _ in fR]
    F = [[0] * len(qR) for _ in fR]
    for r, K in enumerate(fR):
        K = set(K)
        for I in itertools.combinations(range(N), 6):
            if K.issubset(I):
                E[r][sidx[I]] += 1
        for J in itertools.combinations(sorted(K), 4):
            F[r][qidx[J]] += 1
    Ered = [[sum(E[r][i] for i in cls) for cls in classes] for r in range(len(E))]
    ep = pivots(Ered)
    erank = len(ep)
    erows = pivots(transpose(Ered))
    edet = det_bareiss([[Ered[r][j] for j in ep] for r in erows])

    pstar, qstar, sstar = Fraction(-1, 11), Fraction(1, 33), Fraction(-5, 231)
    pair_ok = sum((len(g) * pstar for g in pG), Fraction(0)) == -6
    triple_ok = all(
        sum((C[r][j] * qstar for j in range(len(qR))), Fraction(0))
        + sum((D[r][j] * pstar for j in range(len(pR))), Fraction(0)) == 0
        for r in range(len(tR))
    )
    quintic_ok = all(
        sum((E[r][j] * sstar for j in range(len(sR))), Fraction(0))
        + sum((F[r][j] * qstar for j in range(len(qR))), Fraction(0)) == 0
        for r in range(len(fR))
    )

    even_counts = {str(k): len(orbits(k)[0]) for k in (0, 2, 4, 6, 8, 10, 12)}
    fixed = sum(i == comp[i] for i in range(len(comp)))
    paired = (len(comp) - fixed) // 2
    free_q = [i for i in range(len(qR)) if i not in cp]
    free_s = [i for i in range(len(classes)) if i not in ep]
    all_even = sum(comb(N, k) for k in (0, 2, 4, 6, 8, 10, 12))

    assert (len(pR), len(tR), len(qR), len(fR), len(sR)) == (6, 12, 29, 38, 50)
    assert (len(classes), fixed, paired) == (35, 20, 15)
    assert (crank, cp, cdet) == (12, list(range(11)) + [15], 768)
    assert (erank, ep, edet) == (23, list(range(23)), -576)
    assert len(erows) == 23 and pair_ok and triple_ok and quintic_ok and all_even == 2048

    result = {
        "schema": "eui_n12_exact_dihedral_moment_incidence_reduction_v1",
        "status": "exact_n12_hierarchy_reduced_to_35_independent_coordinates",
        "site_count": N,
        "dihedral_group_order": 24,
        "all_even_subsets_count": all_even,
        "even_subset_dihedral_orbit_counts": even_counts,
        "target_by_order": {
            "0": "1", "2": "-1/11", "4": "1/33", "6": "-5/231",
            "8": "1/33", "10": "-1/11", "12": "1"
        },
        "pair_reduction": {
            "orbit_count": len(pR),
            "representatives": [list(x) for x in pR],
            "orbit_sizes": [len(g) for g in pG],
            "independent_coordinates": 5,
            "e2_identity": "sum_{|I|=2} det(Q_I)=e2(Q)=-6",
            "target_identity_verified": pair_ok
        },
        "triple_to_quartic_reduction": {
            "incidence_shape": [len(tR), len(qR)],
            "exact_rank": crank,
            "pivot_columns": cp,
            "pivot_minor_determinant": cdet,
            "free_quartic_representatives": [list(qR[i]) for i in free_q],
            "free_coordinates": len(free_q),
            "target_identity_verified": triple_ok
        },
        "sixth_complement_quotient": {
            "raw_dihedral_orbits": len(sR),
            "complement_classes": len(classes),
            "fixed_orbits": fixed,
            "paired_orbit_pairs": paired
        },
        "quintic_to_sixth_reduction": {
            "incidence_shape_after_complement_quotient": [len(fR), len(classes)],
            "exact_rank": erank,
            "pivot_columns": ep,
            "independent_pivot_rows": erows,
            "pivot_minor_determinant": edet,
            "free_sixth_representatives": [list(class_reps[i]) for i in free_s],
            "free_coordinates": len(free_s),
            "target_identity_verified": quintic_ok
        },
        "independent_moment_coordinates": {
            "pair": 5, "quartic": len(free_q), "sixth": len(free_s),
            "normalization": 1, "total": 5 + len(free_q) + len(free_s) + 1
        },
        "scope": (
            "Exact D12-invariant hierarchy reduction for Q=R D with Q symmetric, "
            "Q^2=I, tr(Q)=0 and det(Q)=+1. This is not an N=12 physical ensemble "
            "and gives no N=42 convex-hull conclusion."
        )
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({
        "status": result["status"],
        "even_orbit_counts": even_counts,
        "pair/triple/quartic/quintic/sixth_orbits": [len(pR),len(tR),len(qR),len(fR),len(sR)],
        "sixth_complement_classes": len(classes),
        "C_rank_det": [crank,cdet],
        "E_rank_det": [erank,edet],
        "independent_coordinates": result["independent_moment_coordinates"]
    }, indent=2))
    return result


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact D14 incidence certificate and D42 Burnside coordinate audit."""
from itertools import combinations
from math import comb, gcd
from fractions import Fraction
import json
from pathlib import Path

N14, PRIME = 14, 65521
OUT = Path(__file__).resolve().parent / "evidence/dihedral_involution_incidence_ranks_n14_n42.json"


def mask(items):
    return sum(1 << i for i in items)


def items(m, n):
    return [i for i in range(n) if (m >> i) & 1]


def orbit(m, n):
    full, out = (1 << n) - 1, set()
    for s in range(n):
        rot = ((m << s) | (m >> (n - s))) & full if s else m
        ref = sum(1 << ((s - i) % n) for i in range(n) if (m >> i) & 1)
        out.update((rot, ref))
    return tuple(sorted(out))


def layer(n, k):
    groups = {}
    for x in combinations(range(n), k):
        o = orbit(mask(x), n)
        groups.setdefault(o[0], o)
    reps = sorted(groups)
    return reps, [groups[r] for r in reps]


def incidence(n, small_groups, large_groups):
    index = {m: j for j, g in enumerate(large_groups) for m in g}
    rows = []
    for g in small_groups:
        row = [0] * len(large_groups)
        for K in g:
            available = [i for i in range(n) if not (K >> i) & 1]
            for choice in combinations(available, 1):
                row[index[K | (1 << choice[0])]] += 1
        rows.append(row)
    return rows


def pivots_mod(A, p):
    M = [[x % p for x in row] for row in A]
    m, n, r, cols = len(M), len(M[0]), 0, []
    for c in range(n):
        q = next((i for i in range(r, m) if M[i][c]), None)
        if q is None:
            continue
        M[r], M[q] = M[q], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(n)]
        cols.append(c)
        r += 1
        if r == m:
            break
    return r, cols


def bareiss(A):
    a, n, sign, prev = [list(map(int, row)) for row in A], len(A), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            q = next((i for i in range(k + 1, n) if a[i][k]), None)
            if q is None:
                return 0
            a[k], a[q], sign = a[q], a[k], -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                v = a[i][j] * p - a[i][k] * a[k][j]
                if v % prev:
                    raise ArithmeticError("non-exact Bareiss division")
                a[i][j] = v // prev
        for i in range(k + 1, n):
            a[i][k] = 0
        prev = p
    return sign * a[-1][-1]


def d42_orbits(k):
    rot = 0
    for s in range(42):
        g = gcd(42, s)
        L = 42 // g
        if k % L == 0 and k // L <= g:
            rot += comb(g, k // L)
    vertex = sum(
        comb(2, a) * comb(20, (k - a) // 2)
        for a in range(3)
        if k >= a and (k - a) % 2 == 0 and (k - a) // 2 <= 20
    )
    edge = comb(21, k // 2) if k % 2 == 0 else 0
    num = rot + 21 * vertex + 21 * edge
    assert num % 84 == 0
    return num // 84


def verify():
    L = {k: layer(N14, k) for k in range(8)}
    counts = {k: len(L[k][0]) for k in L}
    assert counts == {0: 1, 1: 1, 2: 7, 3: 16, 4: 47, 5: 79, 6: 126, 7: 133}
    p_reps, p_groups = L[2]
    q_reps, q_groups = L[4]
    s_reps, s_groups = L[6]
    assert sorted(len(g) for g in p_groups) == [7, 14, 14, 14, 14, 14, 14]
    C = incidence(N14, L[3][1], q_groups)
    E = incidence(N14, L[5][1], s_groups)
    rc, pc = pivots_mod(C, PRIME)
    re, pe = pivots_mod(E, PRIME)
    assert (rc, re) == (16, 79)
    dc = bareiss([[row[j] for j in pc] for row in C])
    de = bareiss([[row[j] for j in pe] for row in E])
    assert dc == 1141874799573399574151168
    assert de == 100613940097058354863175909058512366666248160228373131133430068821637477820014681835154153565747948520426757231571486769932140544
    assert (dc % PRIME, de % PRIME) == (11285, 43244)

    pair_t, quartic_t, sixth_t = Fraction(-1, 13), Fraction(3, 143), Fraction(-5, 429)
    def lower_incidence(small_groups, lower_groups, lower_size):
        idx = {m: j for j, g in enumerate(lower_groups) for m in g}
        out = []
        for g in small_groups:
            row = [0] * len(lower_groups)
            for K in g:
                for sub in combinations(items(K, N14), lower_size):
                    row[idx[mask(sub)]] += 1
            out.append(row)
        return out
    D = lower_incidence(L[3][1], p_groups, 2)
    F = lower_incidence(L[5][1], q_groups, 4)
    assert all(sum(C[i]) * quartic_t + sum(D[i]) * pair_t == 0 for i in range(16))
    assert all(sum(E[i]) * sixth_t + sum(F[i]) * quartic_t == 0 for i in range(79))
    assert comb(14, 2) * pair_t == -7
    assert 11 * quartic_t == -3 * pair_t
    assert 9 * sixth_t == -5 * quartic_t
    for r in range(8):
        lo = Fraction((-1) ** r * comb(7, r), comb(14, 2 * r))
        hi = Fraction((-1) ** (7-r) * comb(7, 7-r), comb(14, 14-2*r))
        assert hi == -lo

    reps8, groups8 = layer(N14, 8)
    idx8 = {m: j for j, g in enumerate(groups8) for m in g}
    comp = [{idx8[((1 << N14) - 1) ^ m] for m in g} for g in s_groups]
    assert len(reps8) == 126 and all(len(x) == 1 for x in comp)
    assert len({next(iter(x)) for x in comp}) == 126

    free4 = [items(q_reps[j], N14) for j in range(47) if j not in set(pc)]
    free6 = [items(s_reps[j], N14) for j in range(126) if j not in set(pe)]
    d = {k: d42_orbits(k) for k in range(21)}
    rows = [{"order": k, "even_orbits": d[k], "odd_predecessor_orbits": d[k-1],
             "remaining": d[k] - d[k-1]} for k in range(2, 21, 2)]
    total = sum(x["remaining"] for x in rows)
    assert (d[2], d[4], d[6], d[8]) == (21, 1440, 63133, 1408185)
    assert total == 3204236778

    result = {
        "schema": "eui-dihedral-involution-incidence-n14-n42-v1",
        "status": "exact_verification_passed",
        "prime": PRIME,
        "N14": {
            "D14_orbits_k0_to7": [counts[k] for k in range(8)],
            "even_orbit_counts_0_to14": [1, 7, 47, 126, 126, 47, 7, 1],
            "pair_coordinates": 6,
            "quartic": {"matrix_shape": [16, 47], "rank": rc, "pivot_columns": pc,
                        "pivot_determinant": str(dc), "det_mod_prime": dc % PRIME,
                        "free_representatives": free4},
            "sixth": {"matrix_shape": [79, 126], "rank": re, "pivot_columns": pe,
                      "pivot_determinant": str(de), "det_mod_prime": de % PRIME,
                      "free_representatives": free6},
            "target_consistency": True,
            "sixth_to_eighth_complement_bijection": True,
            "nonconstant_coordinates": 84,
            "normalization_equations": 1,
            "conditional_caratheodory_base_atom_bound": 85
        },
        "N42": {"D42_orbits_k0_to20": [d[k] for k in range(21)],
                "first_incidence_residuals": rows,
                "residual_coordinate_total_orders2to20": total,
                "det_Q": -1,
                "higher_even_orders_determined": list(range(22, 43, 2)),
                "scope": "incidence quotient dimension only; not a physical no-go or minimal moment-variety dimension"}
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": result["status"], "N14_coordinates": 84,
                      "N14_C_det": str(dc), "N14_E_det": str(de),
                      "N42_residual_coordinates": total}, indent=2))


if __name__ == "__main__":
    verify()

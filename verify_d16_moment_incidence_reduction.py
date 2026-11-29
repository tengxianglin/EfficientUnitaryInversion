#!/usr/bin/env python3
"""Exact D16 even-principal-minor orbit/incidence reduction (stdlib only)."""
from itertools import combinations
from fractions import Fraction
from math import comb
from pathlib import Path
import json

N, P = 16, 65521
FULL = (1 << N) - 1
OUT = Path(__file__).resolve().parent / "evidence/d16_moment_incidence_reduction.json"


def bits(x):
    return [i for i in range(N) if x >> i & 1]


def orbit(x):
    out = set()
    for s in range(N):
        out.add(((x << s) | (x >> (N-s))) & FULL if s else x)
        y = 0
        for i in bits(x):
            y |= 1 << ((s-i) % N)
        out.add(y)
    return out


def layer(k):
    unseen = {sum(1 << i for i in c) for c in combinations(range(N), k)}
    reps, groups = [], []
    while unseen:
        x = min(unseen)
        g = orbit(x)
        reps.append(x)
        groups.append(g)
        unseen.difference_update(g)
    return reps, groups


def index(groups):
    return {x:j for j,g in enumerate(groups) for x in g}


def upper(k, L, comp=False):
    reps, groups = L[k]
    bigreps, biggroups = L[k+1]
    ix = index(biggroups)
    if comp:
        cr = [min(j, ix[FULL ^ next(iter(g))]) for j,g in enumerate(biggroups)]
        ids = sorted(set(cr))
        remap = {x:j for j,x in enumerate(ids)}
        cm = [remap[x] for x in cr]
    else:
        ids, cm = list(range(len(biggroups))), list(range(len(biggroups)))
    A = [[0]*len(ids) for _ in groups]
    for r,g in enumerate(groups):
        for K in g:
            for i in range(N):
                if not (K >> i & 1):
                    A[r][cm[ix[K | (1 << i)]]] += 1
    return A, ids


def lower(k, L):
    reps, groups = L[k]
    ix = index(L[k-1][1])
    A = [[0]*len(L[k-1][0]) for _ in groups]
    for r,g in enumerate(groups):
        for K in g:
            for J in combinations(bits(K), k-1):
                A[r][ix[sum(1 << i for i in J)]] += 1
    return A


def bareiss_rank(A):
    a = [list(map(int,r)) for r in A]
    m,n = len(a),len(a[0])
    rid = list(range(m)); r=0; prev=1; pr=[]; pc=[]
    for c in range(n):
        p = next((i for i in range(r,m) if a[i][c]),None)
        if p is None: continue
        if p != r:
            a[r],a[p]=a[p],a[r]
            rid[r],rid[p]=rid[p],rid[r]
        q=a[r][c]; pr.append(rid[r]); pc.append(c)
        for i in range(r+1,m):
            f=a[i][c]
            for j in range(c+1,n):
                v=a[i][j]*q-f*a[r][j]
                if v % prev: raise ArithmeticError("non-exact Bareiss division")
                a[i][j]=v//prev
            a[i][c]=0
        prev=q; r+=1
        if r==m: break
    if any(x for row in a[r:] for x in row):
        raise ArithmeticError("nonzero trailing row")
    return r,pr,pc


def detmod(A):
    a=[[x%P for x in row] for row in A]
    n=len(a); d=1; sign=1
    for k in range(n):
        p=next((i for i in range(k,n) if a[i][k]),None)
        if p is None: return 0
        if p!=k: a[k],a[p]=a[p],a[k]; sign=-sign
        q=a[k][k]; d=d*q%P; inv=pow(q,-1,P)
        for i in range(k+1,n):
            if a[i][k]:
                f=a[i][k]*inv%P
                for j in range(k+1,n): a[i][j]=(a[i][j]-f*a[k][j])%P
                a[i][k]=0
    return sign*d%P


def main():
    L={k:layer(k) for k in range(9)}
    counts={k:len(L[k][0]) for k in L}
    assert counts=={0:1,1:1,2:8,3:21,4:72,5:147,6:280,7:375,8:440}
    i8=index(L[8][1])
    comp=[i8[FULL ^ next(iter(g))] for g in L[8][1]]
    assert all(comp[comp[j]]==j for j in range(440))
    fixed=sum(j==comp[j] for j in range(440))
    classes=[]; unseen=set(range(440))
    while unseen:
        j=min(unseen); cl=tuple(sorted({j,comp[j]}))
        classes.append(cl); unseen.difference_update(cl)
    assert (fixed,len(classes))==(74,257)

    mats={}; red={}
    for k in (3,5,7):
        U,ids=upper(k,L,k==7); D=lower(k,L)
        r,pr,pc=bareiss_rank(U)
        minor=[[U[i][j] for j in pc] for i in pr]
        dm=detmod(minor)
        assert dm
        assert r=={3:21,5:147,7:192}[k]
        red[k]={"upper_shape":[len(U),len(U[0])],"lower_shape":[len(D),len(D[0])],
                "rank_Q":r,"pivot_rows":pr,"pivot_columns":pc,
                "pivot_minor_det_mod_65521":dm,"trailing_rows_zero":True,
                "complement_class_orbit_ids":ids if k==7 else None}
        mats[k]=(U,D)

    tau={2*r:Fraction((-1)**r*comb(8,r),comb(16,2*r)) for r in range(9)}
    assert all(tau[16-k]==tau[k] for k in tau)
    for k,(U,D) in mats.items():
        assert all(sum(u)*tau[k+1]+sum(d)*tau[k-1]==0 for u,d in zip(U,D))
    assert comb(16,2)*tau[2]==-8

    free={"pair":7,"quartic":72-red[3]["rank_Q"],
          "sixth":280-red[5]["rank_Q"],
          "eighth_complement_classes":257-red[7]["rank_Q"]}
    assert free=={"pair":7,"quartic":51,"sixth":133,"eighth_complement_classes":65}
    qfree=[j for j in range(72) if j not in set(red[3]["pivot_columns"])]
    sfree=[j for j in range(280) if j not in set(red[5]["pivot_columns"])]
    hfree=[j for j in range(257) if j not in set(red[7]["pivot_columns"])]
    coord={"pair":[bits(x) for x in L[2][0][1:]],
           "quartic":[bits(L[4][0][j]) for j in qfree],
           "sixth":[bits(L[6][0][j]) for j in sfree],
           "eighth_complement_classes":[bits(L[8][0][red[7]["complement_class_orbit_ids"][j]]) for j in hfree]}
    assert {k:len(v) for k,v in coord.items()}==free
    assert sum(free.values())==256

    result={"schema":"eui_d16_exact_even_minor_incidence_reduction_v1",
      "status":"exact_d16_hierarchy_reduced_to_257_affine_coordinates",
      "site_count":16,"dihedral_group_order":32,"det_Q":1,"trace_Q":0,
      "Q_symmetric_involution":True,"prime":P,"even_subset_count":32768,
      "even_orbit_counts":[counts[k] if k<=8 else counts[16-k] for k in range(0,17,2)],
      "raw_orbit_counts_k0_to8":counts,
      "target_by_even_order":{str(k):str(v) for k,v in tau.items()},
      "pair_sum":str(comb(16,2)*tau[2]),"complement_fixed_eighth_orbits":fixed,
      "complement_paired_eighth_orbits":183,"eighth_complement_classes":257,
      "incidence_reductions":red,"target_incidence_rows_exact":{str(k):len(mats[k][0]) for k in mats},
      "free_coordinate_counts":free,"free_coordinate_representatives":coord,
      "nonconstant_coordinate_total":256,"normalization_equations":1,
      "conditional_caratheodory_base_atom_bound":257,
      "scope":"Exact D16 invariant coordinate reduction only; no N16 physical convex-hull membership or non-membership is established."}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":result["status"],"orbit_counts":result["even_orbit_counts"],
      "complement_classes":257,"ranks":{str(k):red[k]["rank_Q"] for k in red},
      "pivot_minor_mod_65521":{str(k):red[k]["pivot_minor_det_mod_65521"] for k in red},
      "free_coordinates":free,"affine_coordinate_count":257,"even_subset_count":32768},indent=2))


if __name__=="__main__":
    main()

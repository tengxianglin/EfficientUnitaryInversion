# Exact D16 incidence reduction for the complete N=16 even-minor hierarchy

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), [N=12 incidence reduction](THEORY_N12_DIHEDRAL_MOMENT_INCIDENCE_REDUCTION.md), [N=14 incidence reduction](THEORY_DIHEDRAL_INCIDENCE_RANKS_N14_N42.md), and the physical N=14 construction ([theory](THEORY_PHYSICAL_CYCLE_ENSEMBLE_N14.md)).

## Theorem — exact N=16 coordinate reduction

Let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,
\qquad j\pmod {16},
\]
with all other entries zero, and define
\[
R(c)=e^{A(c)},\qquad
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad
Q(c)=R(c)D.
\]
Since \(DAD=-A\),
\[
Q(c)=e^{A(c)/2}D e^{-A(c)/2}.
\]
Thus every physical atom obeys
\[
Q^T=Q,\qquad Q^2=I,\qquad \operatorname{tr}Q=0,\qquad \det Q=+1.
\]

After symmetrization under the dihedral group \(D_{16}\), the complete balanced-slice even-principal-minor hierarchy is determined by exactly **256 nonconstant invariant coordinates plus normalization**. Equivalently, if the target is in the \(D_{16}\)-invariant physical moment convex hull, Carathéodory gives a representation using at most **257 \(D_{16}\)-symmetrized base physical atoms**.

This is a coordinate-reduction theorem, not an N=16 feasibility or no-go theorem.

## 1. Target and orbit counts

For every even subset \(I\), the target is
\[
\tau_I=\tau_{|I|},\qquad
\tau_{2r}=(-1)^r\frac{\binom 8r}{\binom{16}{2r}}.
\]
The first half of the hierarchy is
\[
\tau_0=1,\quad
\tau_2=-\frac1{15},\quad
\tau_4=\frac1{65},\quad
\tau_6=-\frac1{143},\quad
\tau_8=\frac7{1287}.
\]
Because \(\det Q=+1\) and \(Q^{-1}=Q\), Jacobi complementarity gives
\[
\det Q_{I,I}=\det Q_{I^c,I^c},
\]
so \(\tau_{16-k}=\tau_k\) and orders 10, 12, 14, 16 are complementary to orders 6, 4, 2, 0.

The exact \(D_{16}\)-orbit counts for subset sizes \(0,\ldots,8\) are
\[
1,\ 1,\ 8,\ 21,\ 72,\ 147,\ 280,\ 375,\ 440.
\]
Thus the even-order orbit counts for orders \(0,2,\ldots,16\) are
\[
\boxed{1,\ 8,\ 72,\ 280,\ 440,\ 280,\ 72,\ 8,\ 1,}
\]
representing all \(2^{15}=32768\) even subsets.

At order two,
\[
\sum_{|I|=2}\det Q_{I,I}=e_2(Q)
=\frac{(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)}2=-8.
\]
Therefore one of the eight pair-orbit coordinates is fixed by the other seven.

## 2. General odd-to-even incidence identity

The reductions use an identity valid for every real symmetric involution \(Q\) with zero trace, not a numerical property of the N=16 target.

**Lemma.** Let \(K\subseteq\{0,\ldots,N-1\}\) have odd cardinality \(k\). If \(Q^T=Q\), \(Q^2=I\), and \(\operatorname{tr}Q=0\), then
\[
\boxed{
\sum_{i\notin K}\det Q_{K\cup\{i\},K\cup\{i\}}
=
-\sum_{j\in K}\det Q_{K\setminus\{j\},K\setminus\{j\}}.
}
\tag{1}
\]

**Proof.** Order the indices with \(K\) first and write
\[
Q=\begin{pmatrix}B&C\\ C^T&E\end{pmatrix},
\qquad B=Q_{K,K}.
\]
Expanding each \((k+1)\)-principal determinant along its final row and summing over \(i\notin K\) gives
\[
\sum_{i\notin K}\det Q_{K\cup\{i\}}
=(\operatorname{tr}E)\det B-\operatorname{tr}(\operatorname{adj}(B)CC^T).
\]
The identities \(\operatorname{tr}E=-\operatorname{tr}B\) and \(Q^2=I\), which imply \(CC^T=I-B^2\), turn this into
\[
-\operatorname{tr}B\det B
-\operatorname{tr}(\operatorname{adj}(B)(I-B^2)).
\]
Using \(\operatorname{adj}(B)B^2=\det(B)B\), valid also when \(B\) is singular, the two terms proportional to \(\det(B)\operatorname{tr}B\) cancel. The result is
\[
-\operatorname{tr}(\operatorname{adj}(B))
=-\sum_{j\in K}\det B_{K\setminus\{j\},K\setminus\{j\}},
\]
which is (1). \(\square\)

For the balanced-slice target, (1) is consistent row by row because
\[
(16-k)\tau_{k+1}=-k\tau_{k-1},
\qquad k=3,5,7.
\]

## 3. Exact D16 incidence ranks

Rows are indexed by \(D_{16}\)-orbits of odd \(k\)-subsets. Columns are indexed by \(D_{16}\)-orbits of \((k+1)\)-subsets, with complementary eighth-order orbits identified when \(k=7\). Entries count the incidences in (1). The lower-order incidence matrix records the right-hand side.

All ranks below were computed over \(\mathbb Q\) by fraction-free Bareiss elimination. A selected square pivot minor is independently checked modulo the prime 65521; its nonzero residue certifies the lower bound on rank. Bareiss elimination leaves exactly zero in every trailing row, certifying the matching upper bound.

| Identity | Upper-incidence matrix | Exact rank | Pivot-minor determinant mod 65521 |
|---|---:|---:|---:|
| 3-subset to 4-subset | \(21\times72\) | 21 | 5,766 |
| 5-subset to 6-subset | \(147\times280\) | 147 | 46,492 |
| 7-subset to 8-subset, complement quotient | \(375\times257\) | 192 | 59,513 |

The first identity therefore leaves \(72-21=51\) free quartic coordinates. The second leaves \(280-147=133\) free sixth-order coordinates.

### The self-complementary eighth-order layer

There are 440 raw \(D_{16}\)-orbits of 8-subsets. Complementation fixes 74 of these orbits and pairs the remaining 366 into 183 pairs. Since \(\det Q=+1\), complementary eighth-order minors are equal, leaving
\[
74+183=\boxed{257}
\]
eighth-order complement classes.

The 7-to-8 incidence matrix on these 257 classes has exact rational rank 192. Consequently it leaves
\[
257-192=\boxed{65}
\]
independent eighth-order coordinates. This layer is **not** eliminated by complementarity or by the incidence identity; omitting it would make an N=16 feasibility LP incomplete.

## 4. Dimension and conditional support bound

The independent nonconstant coordinates are therefore
\[
\begin{aligned}
d
&=(8-1)+(72-21)+(280-147)+(257-192)\\
&=7+51+133+65\\
&=\boxed{256}.
\end{aligned}
\]
Including normalization gives 257 affine equations. If the target belongs to the convex hull of the \(D_{16}\)-symmetrized physical feature set, Carathéodory's theorem guarantees a representation with at most \(d+1=257\) base physical atoms.

The free coordinate representatives are frozen in the machine-readable certificate. This removes ambiguity about orbit ordering in any subsequent LP or exact-real reweighting.

## 5. Reproducibility

Run from the repository root:

    python -m py_compile verify_d16_moment_incidence_reduction.py
    python verify_d16_moment_incidence_reduction.py

The verifier uses only the Python standard library. It reconstructs all subset orbits and incidence matrices, checks every target incidence equation with Fraction, performs exact fraction-free rank elimination, and checks the pivot minors modulo 65521.

Artifacts:
- [Exact verifier](verify_d16_moment_incidence_reduction.py)
- [Machine-readable certificate](evidence/d16_moment_incidence_reduction.json)
- [Workflow](.github/workflows/eui-d16-moment-incidence-reduction.yml)

## 6. Scope and next action

**Proved by exact finite combinatorics:** the D16 orbit counts, complement-class count, incidence identities, exact rational ranks, pivot-minor nonvanishing, target consistency, 256-dimensional invariant coordinate reduction, and conditional 257-base-atom Carathéodory bound.

**Not proved:** N=16 physical convex-hull membership, N=16 non-membership, a general-even-N construction, N=42 full-family membership/separation, or any Choi trace-distance/channel diamond-distance bound.

The next decisive step is to generate a reflection-symmetric positive 15-site path pool and price its candidate duals over the continuous eight-parameter family. A finite-pool feasible point is only discovery until the frozen exact-rational couplings and exact-real positive weights are independently certified; a finite-pool dual is not a global converse until continuous pricing is certified.

# Dihedral incidence reduction: N=14 certificate and N=42 dimension audit

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), [N=12 exact physical ensemble](THEORY_PHYSICAL_CYCLE_ENSEMBLE_N12.md), and [N=42 involution sum rules](THEORY_N42_INVOLUTION_MOMENT_SUM_RULES.md).

## 1. Physical involution and balanced-slice target

For an even cycle \(N=2n\), let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,
\]
with cyclic indices, and put
\[
R(c)=e^{A(c)},\qquad
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q(c)=R(c)D.
\]
The cycle graph is bipartite, so in even/odd ordering
\[
A=\begin{pmatrix}0&B\\-B^T&0\end{pmatrix},
\qquad D=\begin{pmatrix}I_n&0\\0&-I_n\end{pmatrix}.
\]
Thus \(DAD=-A\), and
\[
Q=e^{A/2}De^{-A/2},\qquad
Q^T=Q,\qquad Q^2=I.
\]
Because \(Q\) is orthogonally conjugate to \(D\), it has \(n\) eigenvalues of each sign, so
\[
\operatorname{tr}Q=0,\qquad \det Q=(-1)^n.
\]
All statements below use unrestricted real cycle couplings, as in Issue #7; a sign-restricted control domain requires a separate symmetry audit.

The balanced-slice target in this gauge is
\[
\tau_I=(-1)^r\frac{\binom nr}{\binom{2n}{2r}},
\qquad |I|=2r.
\]
For \(N=14\) (\(n=7\)),
\[
\tau_2=-\frac1{13},\qquad
\tau_4=\frac3{143},\qquad
\tau_6=-\frac5{429}.
\]
Since \(n\) is odd, \(\det Q=-1\), and Jacobi's identity gives
\[
\det Q_{I,I}=-\det Q_{I^c,I^c}.
\]
The target obeys the same sign relation. Thus orders \(8,10,12,14\) follow from orders \(6,4,2,0\); no even middle layer is self-complementary.

## 2. A general incidence-rank lemma

Let \(V_k\) be the real vector space of functions on the \(k\)-subsets of an \(N\)-point set. Define the raising operator
\[
(U_k f)(I)=\sum_{\substack{J\subset I\\|J|=k}}f(J),
\qquad |I|=k+1,
\]
and its adjoint (the down-incidence operator)
\[
(D_{k+1}g)(K)=\sum_{\substack{I\supset K\\|I|=k+1}}g(I),
\qquad |K|=k.
\]
The Boolean-lattice commutator identity is
\[
D_{k+1}U_k-U_{k-1}D_k=(N-2k)I_{V_k}.
\]
Taking the inner product with \(f\in V_k\) yields
\[
\|U_kf\|^2-\|D_kf\|^2=(N-2k)\|f\|^2.
\]
For \(k<N/2\), \(U_k\) is injective. Since \(D_{k+1}=U_k^*\), the down-incidence map \(D_{k+1}:V_{k+1}\to V_k\) is surjective.

Now let a finite permutation group \(G\) act on the sites. The incidence operators commute with the group action. If \(g\in V_k\) is \(G\)-invariant, choose \(f\in V_{k+1}\) with \(D_{k+1}f=g\), then average \(f\) over \(G\); the averaged preimage remains a preimage and is \(G\)-invariant. Consequently,
\[
\boxed{
D_{k+1}:V_{k+1}^{G}\longrightarrow V_k^{G}
\text{ is surjective whenever }k<N/2.
}
\]
The dimension of \(V_k^G\) is the number of \(G\)-orbits on \(k\)-subsets. Therefore the orbit-averaged incidence matrix has full row rank equal to that orbit count.

For a symmetric involution \(Q\) with \(\operatorname{tr}Q=0\), the principal-minor generating identity
\[
\sum_{I\supseteq K}t^{|I|}\det Q_{I,I}
=\det(I+tQ)\det\!\left([tQ(I+tQ)^{-1}]_{K,K}\right)
\]
and \(\det(I+tQ)=(1-t^2)^n\) give, for odd \(|K|=k-1\),
\[
\boxed{
\sum_{\substack{I\supset K\\|I|=k}}\det Q_{I,I}
=-\sum_{\substack{J\subset K\\|J|=k-2}}\det Q_{J,J},
\qquad k\text{ even}.
}
\]
Thus, after all lower even orders have been fixed, the one-step incidence equations have exactly the full row rank described above. This is the structural reason the N=14 ranks below are 16 and 79.

## 3. N=14 exact D14 reduction

The exact standard-library verifier enumerates the \(D_{14}\)-orbits by bit masks. The orbit counts at subset sizes \(0,\ldots,7\) are
\[
1,\ 1,\ 7,\ 16,\ 47,\ 79,\ 126,\ 133.
\]
By complementation, the even-order orbit counts at orders \(0,2,4,6,8,10,12,14\) are
\[
1,\ 7,\ 47,\ 126,\ 126,\ 47,\ 7,\ 1.
\]

### Pair coordinates

There are seven pair orbits, indexed by cyclic distance \(1,\ldots,7\). The first six have size 14 and the diameter orbit has size 7. Since
\[
\sum_{|I|=2}\det Q_{I,I}
=e_2(Q)=\frac{(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)}2=-7,
\]
matching six pair-orbit averages to \(-1/13\) forces the seventh. Hence six pair coordinates suffice.

### Quartic coordinates

There are 16 triple orbits and 47 quartic orbits. The orbit-summed triple-to-quartic incidence matrix has shape \(16\times47\). The general rank lemma proves its rank is 16. The exact verifier independently records a full-rank pivot minor:
- zero-based pivot columns: \(0,1,2,3,4,5,7,8,9,13,14,15,22,23,25,34\);
- exact determinant:
\[
\boxed{1141874799573399574151168};
\]
- determinant modulo 65521: \(11285\).

Thus 31 free quartic orbit coordinates, together with the pair coordinates, determine all 47 quartic orbits. The target is consistent with every incidence row because
\[
11\left(\frac3{143}\right)
=-3\left(-\frac1{13}\right).
\]

### Sixth-order coordinates

There are 79 quintic orbits and 126 sixth-order orbits. The orbit-summed quintic-to-sixth incidence matrix has shape \(79\times126\), and the general rank lemma proves rank 79. The exact verifier records:
- zero-based pivot columns: \(0,\ldots,60,62,70,\ldots,82,86,94,96,114\);
- exact pivot determinant:
\[
\boxed{
100613940097058354863175909058512366666248160228373131133430068821637477820014681835154153565747948520426757231571486769932140544
};
\]
- determinant modulo 65521: \(43244\).

Thus 47 free sixth-order orbit coordinates determine all 126 sixth-order orbits once the quartics are fixed. The target is consistent with every incidence row because
\[
9\left(-\frac5{429}\right)
=-5\left(\frac3{143}\right).
\]

Complementarity then determines orders 8, 10, 12, and 14. Therefore the complete \(D_{14}\)-invariant hierarchy can be matched by matching the following **84 selected nonconstant coordinates**:
\[
\boxed{6\text{ pair}+31\text{ quartic}+47\text{ sixth}=84.}
\]
Including normalization gives an \(85\)-equation system. If the target belongs to the actual physical convex hull, Carathéodory gives a witness with at most 85 base physical atoms before \(D_{14}\)-symmetrization (at most 2,380 labelled images counting multiplicity).

This is a coordinate-reduction theorem, **not** an N=14 physical ensemble or a feasibility/no-go result.

## 4. N=42 D42 Burnside audit

For \(N=42\), the dihedral group has order 84. Let \(d_k\) be the number of \(D_{42}\)-orbits on \(k\)-subsets. Burnside's lemma gives
\[
d_k=\frac1{84}\left[
\sum_{s=0}^{41}
\mathbf 1_{L_s\mid k}\binom{g_s}{k/L_s}
+21V_k+21E_k
\right],
\]
where
\[
g_s=\gcd(42,s),\qquad L_s=42/g_s,
\]
\[
V_k=\sum_{\substack{a=0,1,2\\k-a\ {\rm even}}}
\binom2a\binom{20}{(k-a)/2},
\qquad
E_k=
\begin{cases}
\binom{21}{k/2},&k\text{ even},\\
0,&k\text{ odd}.
\end{cases}
\]
Out-of-range binomial coefficients are zero. The two reflection terms correspond to the 21 vertex-axis reflections (two fixed sites and 20 transpositions) and 21 edge-axis reflections (21 transpositions).

For each even order \(k=2,4,\ldots,20\), \(k-1<21=N/2\), so the one-step incidence map from \(k\)-subsets to \((k-1)\)-subsets is surjective on \(D_{42}\)-invariants. The number of orbit coordinates remaining after these exact incidence relations is \(d_k-d_{k-1}\):

| Order \(k\) | \(d_k\) | \(d_{k-1}\) | Remaining coordinates |
|---:|---:|---:|---:|
| 2 | 21 | 1 | 20 |
| 4 | 1,440 | 147 | 1,293 |
| 6 | 63,133 | 10,222 | 52,911 |
| 8 | 1,408,185 | 321,741 | 1,086,444 |
| 10 | 17,527,595 | 5,310,667 | 12,216,928 |
| 12 | 131,672,051 | 50,966,816 | 80,705,235 |
| 14 | 629,347,967 | 303,813,800 | 325,534,167 |
| 16 | 1,982,362,758 | 1,174,710,565 | 807,652,193 |
| 18 | 4,210,830,549 | 3,031,752,594 | 1,179,077,955 |
| 20 | 6,116,747,312 | 5,318,837,680 | 797,909,632 |
| **Total** |  |  | **3,204,236,778** |

Because \(\det Q=-1\), Jacobi complementarity identifies every even order above 20 with its complement below 22. Thus only orders \(0,2,\ldots,20\) need be considered.

**Interpretation guard:** 3,204,236,778 is the dimension of the \(D_{42}\)-invariant orbit-coordinate space after imposing the one-step odd-to-even incidence relations degree by degree. It is not claimed to be the minimal algebraic dimension of the physical moment variety: further identities specific to the physical cycle family may reduce it. It is also not a no-go result. It does show that the generic involution incidence identities alone do not turn the complete N=42 hierarchy into a small LP.

## 5. Reproducibility and scope

    python -m py_compile verify_dihedral_involution_incidence_ranks_n14_n42.py
    python verify_dihedral_involution_incidence_ranks_n14_n42.py

The verifier uses only the Python standard library. For N=14 it regenerates the \(D_{14}\) orbit partitions, constructs both integer incidence matrices, computes pivot columns modulo the prime 65521, evaluates the selected pivot determinants exactly by Bareiss elimination, checks every target incidence row with rational arithmetic, and verifies the six/eight complement-orbit bijection. For N=42 it evaluates Burnside's formula with exact integers and checks the known pair/quartic/sixth/eighth orbit counts.

**Proved:** the incidence-rank lemma; the N=14 orbit counts, exact full-row ranks and pivot determinants, target consistency, and 84-coordinate reduction; the N=42 Burnside orbit counts and the displayed first-incidence residual coordinate counts.

**Not proved:** N=14 physical convex-hull membership; N=42 full physical convex-hull membership or a global separator; any Choi trace-distance or diamond-distance bound. The manuscript/supplementary TeX source is still not present in the repository, so no formal paper text is changed by this note.

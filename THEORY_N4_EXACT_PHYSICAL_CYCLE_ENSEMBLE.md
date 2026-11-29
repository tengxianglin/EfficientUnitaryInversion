# Exact N=4 physical cycle ensemble for the complete balanced-slice even-minor target

Date: 2026-11-29 (Run 89).

## Result

For the four-cycle physical family
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,\qquad j\pmod4,
\]
the complete balanced-slice even-principal-minor target is exactly in the convex hull of four physical exponentials.

Let
\[
\theta=\arccos(-1/3)\in(0,\pi).
\]
For each cycle edge \(E_j=\{j,j+1\}\), define \(c^{(j)}\in\mathbb R^4\) by
\[
c^{(j)}_j=\theta/2,\qquad c^{(j)}_k=0\quad(k\ne j),
\]
and set \(R_j=e^{A(c^{(j)})}\). Use the strictly positive uniform measure
\[
\mu=\frac14\sum_{j=0}^{3}\delta_{R_j}.
\]

Then, for every even subset \(I\subseteq\mathbb Z_4\),
\[
\boxed{
\frac14\sum_{j=0}^{3}\det (R_j)_{I,I}
=(-1)^{\sum_{i\in I}i+|I|/2}
\frac{\binom{2}{|I|/2}}{\binom{4}{|I|}}.
}
\]
Thus all orders \(0,2,4\) match exactly, with positive weights and atoms in the prescribed cycle-exponential family.

## Proof

The generator \(A(c^{(j)})\) is zero outside the two-dimensional coordinate subspace spanned by \(e_j,e_{j+1}\). In the ordered basis \((e_j,e_{j+1})\), its nonzero block is
\[
\begin{pmatrix}0&\theta\\-\theta&0\end{pmatrix}.
\]
Consequently \(R_j\) is the identity outside \(E_j\), and its \(2\times2\) rotation block has
\[
\cos\theta=-\frac13,\qquad
\sin\theta=\frac{2\sqrt2}{3},\qquad
\det R_j|_{E_j}=1.
\]

For any subset \(I\subseteq\mathbb Z_4\), the principal submatrix is block diagonal after grouping the selected coordinates in \(E_j\) and outside \(E_j\). Therefore
\[
\det(R_j)_{I,I}=
\begin{cases}
-\frac13,& |I\cap E_j|=1,\\
1,& |I\cap E_j|\in\{0,2\}.
\end{cases}
\]

For \(I=\varnothing\) and \(I=\mathbb Z_4\), every atom has minor \(1\), matching the order-zero and determinant-one targets.

For a two-element subset:
- If \(I\) is an edge of the four-cycle (equivalently, its vertices have opposite parity), exactly two of the four cycle edges cross \(I\). The average is
  \[
  \frac{2(1)+2(-1/3)}4=\frac13.
  \]
- If \(I\) is an opposite pair (equivalently, its vertices have the same parity), all four cycle edges cross \(I\). The average is
  \[
  -\frac13.
  \]

These are exactly
\[
\tau_I=(-1)^{i+j+1}/3
\]
for \(I=\{i,j\}\). This exhausts every even subset of \(\mathbb Z_4\), proving the claim.

The certificate is rational at the level of all principal-minor expectations: it uses only \(\cos\theta=-1/3\), the determinant-one rotation identity, and four equal weights. The physical coupling itself is the exact real number \(\theta/2\).

## Why this matters for Issue #7

The unrestricted perfect-matching representation is not the only way to realize the target. At \(N=4\), two of the three signed perfect-matching atoms are individually reachable, but the exact ensemble above uses four non-monomial single-edge rotations and matches the entire even-minor hierarchy.

This is a concrete warning against promoting an individual matching-atom reachability obstruction into a convex-hull obstruction. The \(N=42\) global question remains open.

## Reproducibility

- THEORY_N4_EXACT_PHYSICAL_CYCLE_ENSEMBLE.md contains the analytic proof.
- verify_n4_cycle_physical_balanced_slice_ensemble.py checks every even subset with exact fractions.Fraction arithmetic.
- evidence/n4_cycle_physical_balanced_slice_ensemble.json freezes all eight subset checks, all four atom values, the positive weights, and the exact target.
- .github/workflows/eui-n4-physical-ensemble.yml reruns the verifier and requires the committed evidence to be byte-for-byte reproducible.

## Scope

This proves exact physical convex-hull membership only for the four-cycle instance. It neither proves nor disproves membership for \(N=42\), does not extend the four-atom construction to \(N\ge6\), and gives no Choi- or diamond-distance statement.

## Exact limitation of the translated single-edge ansatz at N=6

This does not rule out general six-cycle physical ensembles, but it shows that the N=4 construction cannot be copied verbatim.

Take six atoms, one for each cycle edge, all with the same rotation cosine \(x=\cos\theta\), and average them uniformly. For a pair \(I=\{i,k\}\), the edge-rotation minor is \(x\) exactly when the edge crosses the cut \(\partial I\), and is \(1\) otherwise. Hence
\[
m(I)=1-\frac{|\partial I|}{6}(1-x).
\]
For a pair at cyclic distance \(d\), \(|\partial I|=2\) when \(d=1\), and \(|\partial I|=4\) when \(d=2\) or \(d=3\). Therefore
\[
m_{d=2}=m_{d=3}=\frac{1+2x}{3}.
\]
But the N=6 balanced-slice pair target is
\[
\tau_{\{i,i+2\}}=-\frac15,\qquad
\tau_{\{i,i+3\}}=+\frac15.
\]
The two target values differ, while the ansatz forces them to be equal. Thus no choice of a common single-edge angle \(x\) makes the uniformly translated single-edge ensemble solve N=6. This excludes only that one-parameter ansatz, not a more general mixture or a general six-cycle exponential.

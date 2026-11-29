# Exact N=12 dihedral reduction of the balanced-slice even-minor hierarchy

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), the exact N=8 and N=10 physical ensembles, and the N=4/N=6 constructions.

## Result

For the twelve-cycle family
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,\qquad j\pmod {12},
\]
put
\[
R(c)=e^{A(c)},\qquad D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q(c)=R(c)D.
\]
Because \(DAD=-A\),
\[
Q=e^{A/2}De^{-A/2}.
\]
Thus every physical \(Q\) is a symmetric orthogonal involution with six \(+1\) and six \(-1\) eigenvalues:
\[
Q^T=Q,\quad Q^2=I,\quad \operatorname{tr}Q=0,\quad \det Q=+1.
\]

The balanced-slice target in the \(Q=RD\) convention is
\[
\tau_I=(-1)^r\frac{\binom 6r}{\binom{12}{2r}},\qquad |I|=2r,
\]
so its values at orders \(0,2,4,6,8,10,12\) are
\[
1,\quad -\frac1{11},\quad \frac1{33},\quad -\frac5{231},
\quad \frac1{33},\quad -\frac1{11},\quad 1.
\]

**Theorem (N=12 exact moment-coordinate reduction).** After averaging any physical probability measure over the dihedral group \(D_{12}\), matching the complete even-principal-minor hierarchy is equivalent to matching only **34 nonconstant orbit coordinates**:
- 5 pair-orbit coordinates;
- 17 quartic-orbit coordinates;
- 12 sixth-order complement-class coordinates.

Including normalization gives 35 linear equations. The reduction is exact and is certified by integer incidence matrices with pivot determinants \(768\) and \(-576\).

This is a reduction theorem, **not** an N=12 physical ensemble or a feasibility/no-go result.

## 1. Why dihedral symmetrization is allowed

Conjugating a cycle generator by a rotation or reflection of the cycle gives another real nearest-neighbour cycle generator. Therefore the dihedral orbit of every physical atom remains in the allowed real-coupling family. The target is dihedrally invariant. Averaging a candidate measure over \(D_{12}\) consequently preserves physicality and the target.

For even subsets, the alternating-sign gauge \(D\) only contributes a global sign under a sublattice-swapping reflection; that sign disappears from an even-order principal determinant. It is therefore convenient to use \(Q=RD\) and its \(D_{12}\)-orbit averages.

The even-subset \(D_{12}\)-orbit counts are
\[
1,\ 6,\ 29,\ 50,\ 29,\ 6,\ 1
\]
at orders \(0,2,4,6,8,10,12\), respectively. These 122 orbits partition all
\[
\sum_{r=0}^{6}\binom{12}{2r}=2048
\]
even subsets.

## 2. Pair and quartic coordinates

Since \(Q\) has six eigenvalues of each sign,
\[
\sum_{|I|=2}\det Q_{I,I}
=e_2(Q)
=\frac{(\operatorname{tr}Q)^2-\operatorname{tr}(Q^2)}2=-6.
\]
The six pair orbits have representatives
\[
(0,1),(0,2),(0,3),(0,4),(0,5),(0,6)
\]
and sizes \(12,12,12,12,12,6\). Matching the first five target pair averages \(-1/11\) forces the sixth by the exact \(e_2\) identity. Hence there are five independent pair coordinates.

For any three-set \(K\), the principal-minor generating identity
\[
\sum_{I\supseteq K}t^{|I|}\det Q_{I,I}
=\det(I+tQ)\det\!\left([tQ(I+tQ)^{-1}]_{K,K}\right)
\]
and \(\det(I+tQ)=(1-t^2)^6\) imply, by taking the coefficient of \(t^4\),
\[
\boxed{\sum_{\substack{I\supset K\\|I|=4}}\det Q_{I,I}
=-\sum_{\substack{J\subset K\\|J|=2}}\det Q_{J,J}.}
\]
After \(D_{12}\)-orbit averaging this is the integer incidence system
\[
Cq+Dp=0,
\]
where \(C\) is \(12\times29\) (triple orbits versus quartic orbits) and \(D\) is \(12\times6\).

Exact rational elimination gives
\[
\operatorname{rank}_{\mathbb Q}C=12.
\]
With quartic orbit representatives in lexicographic order, pivot columns are
\[
0,1,\ldots,10,15,
\]
and the corresponding \(12\times12\) minor has determinant
\[
\boxed{\det C_{\rm pivot}=768.}
\]
Thus 12 quartic orbit coordinates are fixed by the pair coordinates, leaving 17 free quartic coordinates. One convenient free-representative list is
\[
\begin{split}
&(0,1,3,10),\ (0,1,4,5),\ (0,1,4,6),\ (0,1,4,7),\\
&(0,1,4,9),\ (0,1,5,6),\ (0,1,5,7),\ (0,1,5,8),\\
&(0,1,6,7),\ (0,2,4,6),\ (0,2,4,7),\ (0,2,4,8),\\
&(0,2,5,7),\ (0,2,5,8),\ (0,2,5,9),\ (0,2,6,8),\ (0,3,6,9).
\end{split}
\]
The target satisfies every triple/quartic incidence equation exactly:
\(9(1/33)= -3(-1/11)=3/11\).

## 3. Sixth order is not removed by complementarity

Jacobi's complementary-minor identity gives
\[
\det Q_{I,I}=\det(Q)\det(Q^{-1})_{I^c,I^c}
=\det Q_{I^c,I^c},
\]
because \(Q^{-1}=Q\) and \(\det Q=+1\). This identifies the 50 raw sixth-order \(D_{12}\)-orbits into 35 complement classes: 20 fixed orbits and 15 paired orbit pairs.

Unlike N=10, order six is self-complementary at N=12. Complementarity alone therefore does **not** reduce it to lower orders.

For every five-set \(K\), the same generating identity, now at coefficient \(t^6\), yields
\[
\boxed{\sum_{\substack{I\supset K\\|I|=6}}\det Q_{I,I}
=-\sum_{\substack{J\subset K\\|J|=4}}\det Q_{J,J}.}
\]
After quotienting the sixth-order columns by complementarity, this is a \(38\times35\) integer matrix \(E_{\rm red}\). Exact rational elimination gives
\[
\operatorname{rank}_{\mathbb Q}E_{\rm red}=23.
\]
A full-rank pivot minor uses columns \(0,\ldots,22\), rows
\[
0,1,\ldots,12,14,16,17,20,21,22,24,25,31,35,
\]
and has determinant
\[
\boxed{\det(E_{\rm red})_{\rm pivot}=-576.}
\]
The target satisfies all 38 quintic/sixth incidence equations exactly:
\[
7\left(-\frac5{231}\right)
=-5\left(\frac1{33}\right)=-\frac5{33}.
\]
Thus 23 sixth-order complement-class coordinates are determined by the quartic coordinates, leaving **12 independent sixth-order coordinates**. A convenient free-representative list is
\[
\begin{split}
&(0,1,2,5,7,9),\ (0,1,2,6,7,8),\\
&(0,1,3,4,6,9),\ (0,1,3,4,7,9),\\
&(0,1,3,5,7,9),\ (0,1,3,5,7,10),\\
&(0,1,3,5,8,9),\ (0,1,3,5,8,10),\\
&(0,1,3,6,7,9),\ (0,1,3,6,7,10),\\
&(0,1,4,5,8,9),\ (0,2,4,6,8,10).
\end{split}
\]

Orders eight, ten, and twelve are then fixed by complementary minors from orders four, two, and zero.

## 4. Consequence for an exact N=12 search

The complete \(D_{12}\)-invariant hierarchy is therefore equivalent to:
\[
5+17+12=34
\]
nonconstant moment coordinates, plus normalization. The independent coordinates can be chosen as:
1. pair representatives \((0,1),(0,2),(0,3),(0,4),(0,5)\);
2. the 17 free quartic representatives listed above;
3. the 12 free sixth-order representatives listed above.

If the target is in the physical convex hull, Carathéodory's theorem applied to this 34-dimensional feature space guarantees a \(D_{12}\)-symmetrized witness with at most **35 base physical atoms** (before expanding their dihedral images). This is the correct finite discovery/certification dimension for N=12; a pair-plus-quartic-only LP would omit 12 genuinely independent sixth-order constraints.

## 5. Reproducibility and scope

Run:
\`\`\`bash
python -m py_compile verify_n12_moment_incidence_reduction.py
python verify_n12_moment_incidence_reduction.py
\`\`\`
The verifier uses only the Python standard library, exact \`fractions.Fraction\` row reduction, and Bareiss determinants. It regenerates [the machine certificate](evidence/n12_moment_incidence_reduction.json).

**Proved:** the exact D12 orbit counts, incidence ranks, pivot determinants, target consistency, and the 35-coordinate reduction.

**Not proved:** existence or nonexistence of an N=12 physical ensemble; any N=42 convex-hull statement; any Choi trace-distance or diamond-distance bound. The result assumes unrestricted real cycle couplings, as in Issue #7.

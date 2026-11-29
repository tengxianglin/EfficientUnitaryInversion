# N=12 separator for physically reachable perfect-matching atoms

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), [N=12 exact moment-coordinate reduction](THEORY_N12_DIHEDRAL_MOMENT_INCIDENCE_REDUCTION.md), and the [cycle block-reflection necessity theorem](THEORY_CYCLE_MATCHING_BLOCK_REFLECTION_BOUND_N42.md).

## Result

This note proves an exact separating inequality for the subset of N=12 cycle exponentials that are perfect-matching signed permutations. It does **not** separate the full continuous cycle-exponential family.

Write
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,\qquad
R(c)=e^{A(c)},\qquad D=\operatorname{diag}(1,-1,\ldots,1,-1).
\]
For a perfect matching \(M\), let \(P_M\) be its endpoint-swap permutation and \(R_M=P_MD\). In the \(Q=RD\) convention, \(Q_M=P_M\).

Let
\[
p_{01}(Q)=\frac1{12}\sum_{j=0}^{11}\det Q_{\{j,j+1\},\{j,j+1\}},
\]
where indices are modulo 12, and
\[
q_{0369}(Q)=\frac13\sum_{r=0}^{2}
\det Q_{C_r,C_r},\qquad
C_r=\{r,r+3,r+6,r+9\}.
\]
These are precisely the \(D_{12}\)-orbit averages of the pair representative \((0,1)\) and quartic representative \((0,3,6,9)\) in the frozen N=12 coordinate system.

**Theorem (matching-atom separator).** If \(R_M=e^{A(c)}\) for some real 12-cycle coupling vector, then
\[
\boxed{\Phi(M):=-4p_{01}(Q_M)+q_{0369}(Q_M)-1\ge0.}
\]
The balanced-slice target has \(p_{01}=-1/11\) and \(q_{0369}=1/33\), hence
\[
\boxed{\Phi(\tau)=-\frac{20}{33}<0.}
\]
Consequently the N=12 target is outside the convex hull, and therefore outside the closed convex hull, of **all individually reachable perfect-matching atoms**.

Equivalently, any positive physical measure that realizes the complete N=12 target must put nonzero mass outside the reachable perfect-matching subset. A quantitative bound is given below.

## Proof of the atom inequality

For a matching permutation \(P_M\), a principal minor on an even set \(I\) is
\[
\det(P_M)_{I,I}=
\begin{cases}
(-1)^{|I|/2},& I\text{ is a union of matching pairs},\\
0,&\text{otherwise}.
\end{cases}
\]
Let \(m(M)\) be the number of matching edges that are edges of the 12-cycle, and let \(k_3(M)\) be the number of the three residue classes \(C_0,C_1,C_2\) that are unions of matching pairs. The two orbit averages therefore obey the exact identities
\[
p_{01}(Q_M)=-\frac{m(M)}{12},\qquad
q_{0369}(Q_M)=\frac{k_3(M)}3,
\]
and
\[
\boxed{\Phi(M)=\frac{m(M)+k_3(M)-3}{3}.}
\]

It remains to use the structural classification from the block-reflection necessity theorem. If the nonzero-edge support of \(A(c)\) is a proper subgraph of the cycle, every component is an even path and the matching reverses each path. Thus its component sizes are \(2\ell_1,\ldots,2\ell_s\), where \(\ell_i\ge1\) and \(\sum_i\ell_i=6\).

- If \(s\ge3\), each path block contributes exactly one matched cycle edge, so \(m=s\ge3\). Since \(k_3\ge0\), \(\Phi\ge0\).
- If \(s=1\), the one-block reversal has two matched cycle edges and exactly one closed residue class: \(m=2,k_3=1\), so \(\Phi=0\).
- If \(s=2\), the five ordered compositions are \((1,5),(2,4),(3,3),(4,2),(5,1)\). Direct exact inspection gives \(m=2,k_3=1\) in every case, so \(\Phi=0\).

If the support is the full cycle, the structural theorem leaves only edge-axis reflections and the half-turn. Edge-axis reflections are the one-block reversal above. The half-turn has no cycle-edge matching pairs and preserves all three residue classes, so \(m=0,k_3=3\), again \(\Phi=0\). This proves the inequality for every structurally possible reachable matching atom. The dependency-free verifier exhausts all 32 ordered compositions and checks the half-turn using exact integer/Fraction arithmetic.

The target values follow directly from the N=12 balanced-slice formula:
\[
\tau_2=-\frac1{11},\qquad \tau_4=\frac1{33}.
\]
Substitution gives
\[
-4\left(-\frac1{11}\right)+\frac1{33}-1
=\frac{12+1-33}{33}=-\frac{20}{33}.
\]

## A quantitative necessary condition on any full physical ensemble

For any orthogonal \(Q\), every principal submatrix \(Q_{I,I}\) is a contraction, so
\[
|\det Q_{I,I}|\le1.
\]
It follows that \(p_{01}(Q)\le1\), \(q_{0369}(Q)\ge-1\), and therefore
\[
\Phi(Q)\ge-6
\]
for every physical cycle exponential (indeed, for every orthogonal \(Q\)).

Let \(\mu\) be any probability measure on the physical cycle family that matches the complete N=12 target, and let
\[
\varepsilon=\mu(\{\text{physical atoms not in the reachable perfect-matching subset}\}).
\]
On the matching subset, \(\Phi\ge0\); on its complement, \(\Phi\ge-6\). Since \(\mathbb E_\mu\Phi=-20/33\),
\[
-\frac{20}{33}=\mathbb E_\mu\Phi\ge-6\varepsilon,
\qquad
\boxed{\varepsilon\ge\frac{10}{99}.}
\]
Thus any hypothetical exact N=12 physical ensemble must place at least \(10/99\) of its probability mass outside the individually reachable perfect-matching atoms. This is a support-mass statement, not a channel-distance bound.

## Explicit scope check: the inequality is not global

The functional \(\Phi\) is **not** nonnegative on the full continuous physical family. For the exact rational coupling vector
\[
c=(1,1,\ldots,1),
\]
the independent Arb verifier evaluates the physical exponential and certifies \(\Phi(e^{A(c)}D)<0\). Thus this matching-only separator cannot be promoted to a global cycle-family separator.

This counterexample is important: the theorem excludes every reachable perfect-matching representation of the target, but non-monomial physical exponentials can cross the separating hyperplane. The full N=12 physical convex-hull question and the N=42 global question remain open.

## Reproduction

Run the dependency-free exact combinatorial check:

    python -m py_compile verify_n12_reachable_matching_atom_separator.py
    python verify_n12_reachable_matching_atom_separator.py

Run the independent 256-bit Arb scope check after installing \`python-flint==0.9.0\`:

    python -m py_compile verify_n12_matching_atom_separator_arb.py
    python verify_n12_matching_atom_separator_arb.py

Artifacts:
- [Exact combinatorial certificate](evidence/n12_reachable_matching_atom_separator.json)
- [Arb physical counterexample certificate](evidence/n12_matching_atom_separator_arb.json)
- [Workflow](.github/workflows/eui-n12-matching-atom-separator.yml)

**Proved:** the exact matching-atom inequality, its strict target violation, the \(10/99\) necessary mass bound, and the finite structural enumeration.

**Certified by Arb:** the uniform-coupling physical counterexample to global validity of the inequality.

**Not proved:** N=12 membership/nonmembership in the full physical convex hull, N=42 membership/nonmembership, or any Choi/diamond operational bound.

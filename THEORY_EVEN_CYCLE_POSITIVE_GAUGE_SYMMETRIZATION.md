# Positive-orthant gauge symmetry for even cycle exponentials

## Scope

This note proves that, although a raw reflection reverses the orientation of every cycle edge and sends a positive coupling vector to a negative one, the **even-principal-minor feature family on the strict positive orthant is nevertheless dihedrally covariant**. The missing ingredient is the bipartite vertex-sign gauge. This applies to every even cycle, including N=10, 12, 14, 16, and 42.

Let N be even, with indices in Z_N, and define
\[
A_N(c)_{j,j+1}=2c_j,\qquad
A_N(c)_{j+1,j}=-2c_j
\]
(indices modulo N), with all other entries zero. Set
\[
D_N=\operatorname{diag}((-1)^j),\qquad
R_N(c)=e^{A_N(c)},\qquad
Q_N(c)=R_N(c)D_N.
\]
For a subset I, write
\[
v_I(c)=\det Q_N(c)_{I,I}.
\]

## Lemma 1 — bipartite sign gauge

For every c in R^N,
\[
D_N A_N(c)D_N=-A_N(c),\qquad
Q_N(-c)=D_NQ_N(c)D_N.
\]
Consequently,
\[
\boxed{v_I(-c)=v_I(c)}
\]
for every subset I (not only even subsets).

**Proof.** Every edge of an even cycle joins opposite parity classes, including the wraparound edge N-1 to 0. Thus conjugation by D_N changes the sign of every nonzero entry of A_N(c). Exponentiation gives D_N R_N(c)D_N=R_N(-c). Since D_N^2=I,
\[
D_NQ_N(c)D_N
=D_NR_N(c)D_ND_N
=R_N(-c)D_N
=Q_N(-c).
\]
Restricting a diagonal conjugation to a principal block multiplies its determinant by det(D_{N,I})^2=1. \(\square\)

## Lemma 2 — gauge-corrected dihedral action on positive couplings

Write the dihedral site permutations as
\[
\pi_{s,+}(j)=j+s \quad\text{(rotation)},\qquad
\pi_{s,-}(j)=s-j \quad\text{(reflection)}.
\]
Let P_pi be the corresponding permutation matrix. Define positive edge permutations by
\[
(\widehat\rho_{s,+}c)_k=c_{k-s},\qquad
(\widehat\rho_{s,-}c)_k=c_{s-k-1}.
\]
Both maps are permutations of the N edge coordinates, so they preserve (0,infinity)^N.

The raw signed action obeys
\[
P_{s,+}A_N(c)P_{s,+}^T=A_N(\widehat\rho_{s,+}c),
\]
\[
P_{s,-}A_N(c)P_{s,-}^T=A_N(-\widehat\rho_{s,-}c).
\]
Also
\[
P_{s,\pm}D_NP_{s,\pm}^T=(-1)^sD_N.
\]
Therefore
\[
P_{s,+}Q_N(c)P_{s,+}^T
=(-1)^sQ_N(\widehat\rho_{s,+}c),
\]
and
\[
P_{s,-}Q_N(c)P_{s,-}^T
=(-1)^sD_NQ_N(\widehat\rho_{s,-}c)D_N.
\]
For every even subset I, the scalar sign disappears from the determinant and the diagonal gauge leaves principal minors unchanged. Hence, for either type of dihedral element,
\[
\boxed{
v_{\pi_{s,\pm}(I)}(\widehat\rho_{s,\pm}c)=v_I(c)
\qquad (|I|\text{ even}).
}
\]

**Proof.** Track the oriented edge (j,j+1). A rotation maps it to the positively oriented edge (j+s,j+s+1). A reflection maps it to the negatively oriented edge (s-j,s-j-1), producing the minus sign in the raw coupling action. Lemma 1 removes that global coupling sign without changing any principal minor. The diagonal identity follows from the parity of s-j. Taking principal determinants of even size removes the remaining global matrix sign. \(\square\)

The maps \(\widehat\rho_{s,\pm}\) form the ordinary induced D_N permutation action on undirected cycle edges. Thus the strict positive orthant is preserved by the **feature-level** dihedral action, even though the raw signed reflection action does not preserve it.

## Theorem — positive-cone symmetrization equivalence

Let V_+ be the set of all even-principal-minor vectors v(c) with c in (0,infinity)^N, and let Pi average these coordinates over D_N. Let phi_+(c) be any exact coordinate representation of Pi v(c) after valid complement/incidence reductions.

If the target tau is D_N-invariant, then
\[
\boxed{
\tau\in\operatorname{conv}(V_+)
\iff
\tau_{\rm inv}\in
\operatorname{conv}\{\phi_+(c):c\in(0,\infty)^N\}.
}
\]
The same equivalence holds for closed convex hulls.

**Proof.** Applying the linear averaging map Pi to a positive-coupling ensemble proves the forward implication. Conversely, take a convex combination of invariant feature vectors from positive base couplings. Replace each base coupling c by its D_N orbit under the positive permutations \(\widehat\rho_g\). Lemma 2 shows that all orbit atoms remain strictly positive and their raw even-minor vectors average to the required invariant vector. Since tau is invariant, this average is tau itself. Continuity of Pi and finite group averaging gives the closed-hull statement. \(\square\)

## Corollary — support bound in the positive physical family

If the invariant feature space has affine dimension at most d and the target belongs to the (nonclosed) positive-coupling convex hull, Caratheodory gives an exact representation using at most d+1 **strictly positive base coupling vectors**. Gauge-corrected D_N symmetrization then gives at most 2N(d+1) labelled physical atoms, all with strictly positive couplings.

For N=16, d=256, so the conditional bound is 257 positive base atoms and at most 8,224 labelled positive atoms. For N=14, d=84, giving 85 base atoms and at most 2,380 labelled positive atoms.

If membership is known only in the closed convex hull, the conclusion is an epsilon-approximation for every epsilon>0, not necessarily an exact finite ensemble.

## Important distinction

The **raw** reflection action on oriented couplings includes a minus sign and does not map the positive orthant to itself. It is incorrect to claim that the raw signed action preserves positive couplings. The correct statement is that the global sign reversal c to -c is invisible to principal-minor features by Lemma 1; composing the raw reflection with this gauge produces the positive edge permutation \(\widehat\rho\).

This theorem does **not** assert that the positive-coupling moment body equals the full-real-coupling moment body. Therefore failure of a positive-only primal search still cannot prove non-membership for the full real family. It does establish that any positive-coupling invariant primal solution can be promoted to a complete raw-moment ensemble without leaving the strict positive orthant.

## Exact finite verification

The dependency-free verifier verify_even_cycle_positive_gauge_symmetrization.py checks, with integer matrices, the edge-generator conjugation signs, the bipartite gauge identity on every edge basis, and the group law for the gauge-corrected edge permutations for every even N from 4 through 42. These checks validate the index/sign bookkeeping; the proof above supplies the all-N algebraic argument.

# Exact positive physical cycle ensemble for the complete N=12 balanced-slice hierarchy

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), the [exact N=12 moment-coordinate reduction](THEORY_N12_DIHEDRAL_MOMENT_INCIDENCE_REDUCTION.md), and the [N=12 reachable-matching separator](THEORY_N12_REACHABLE_MATCHING_ATOM_SEPARATOR.md).

## Theorem (N=12 physical convex-hull membership)

For the real nearest-neighbour cycle generator
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,
\qquad j\pmod{12},
\]
let
\[
R(c)=e^{A(c)},\qquad
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad
Q(c)=R(c)D.
\]
The complete balanced-slice target is
\[
\tau_I=(-1)^{|I|/2}
\frac{\binom{6}{|I|/2}}{\binom{12}{|I|}},
\qquad |I|\text{ even}.
\]

The frozen input [evidence/n12_positive_cycle_ensemble_atoms.json](evidence/n12_positive_cycle_ensemble_atoms.json) specifies 35 coupling vectors, each with strictly positive rational-decimal entries. The exact-real weights are **not** the rounded discovery LP weights: they are defined as the unique solution of the 35-by-35 moment system below.

The independent 512-bit Arb certificate is stored in [evidence/n12_positive_cycle_ensemble_arb.json](evidence/n12_positive_cycle_ensemble_arb.json). It certifies that the moment matrix is nonsingular and every exact-real weight is strictly positive. Together with the exact incidence and complementary-minor identities below, this proves that the D12-symmetrized measure matches all 2,048 even-principal-minor coordinates.

## 1. Physical atoms and symmetry

For every base coupling vector \(c^{(a)}\), define
\[
R_a=e^{A(c^{(a)})},\qquad Q_a=R_aD.
\]
Since \(DAD=-A\),
\[
Q_a=e^{A(c^{(a)})/2}D e^{-A(c^{(a)})/2},
\]
so
\[
Q_a^T=Q_a,\quad Q_a^2=I,\quad
\operatorname{tr}Q_a=0,\quad \det Q_a=+1.
\]
Every base coupling is a strictly positive exact rational decimal. Rotations and reflections of the cycle conjugate a legal cycle generator to another legal real cycle generator. Thus averaging each base atom over the 24-element dihedral group \(D_{12}\) remains inside the physical family. The alternating-sign gauge under a sublattice-swapping reflection does not change an even-order principal determinant.

The resulting measure has 35 base atoms and at most 840 labelled dihedral images counting multiplicity.

## 2. The 35 independent equations

The exact N=12 reduction note proves that the complete D12-invariant even-minor hierarchy is equivalent to 34 nonconstant coordinates plus normalization:

- five pair-orbit representatives:
  \((0,1),(0,2),(0,3),(0,4),(0,5)\), each with target \(-1/11\);
- seventeen free quartic representatives:
  \[
  \begin{split}
  &(0,1,3,10),(0,1,4,5),(0,1,4,6),(0,1,4,7),\\
  &(0,1,4,9),(0,1,5,6),(0,1,5,7),(0,1,5,8),\\
  &(0,1,6,7),(0,2,4,6),(0,2,4,7),(0,2,4,8),\\
  &(0,2,5,7),(0,2,5,8),(0,2,5,9),(0,2,6,8),(0,3,6,9),
  \end{split}
  \]
  each with target \(1/33\);
- twelve free sixth-order complement-class representatives:
  \[
  \begin{split}
  &(0,1,2,5,7,9),(0,1,2,6,7,8),\\
  &(0,1,3,4,6,9),(0,1,3,4,7,9),\\
  &(0,1,3,5,7,9),(0,1,3,5,7,10),\\
  &(0,1,3,5,8,9),(0,1,3,5,8,10),\\
  &(0,1,3,6,7,9),(0,1,3,6,7,10),\\
  &(0,1,4,5,8,9),(0,2,4,6,8,10),
  \end{split}
  \]
  each with target \(-5/231\);
- normalization \(\sum_a w_a=1\).

For the 35 base atoms, let \(M\) be the square matrix whose first 34 rows are the corresponding D12-orbit-averaged principal-minor features and whose last row is all ones. Let
\[
b=\bigl((-1/11)^{\times5},(1/33)^{\times17},
(-5/231)^{\times12},1\bigr)^T.
\]
Define the exact-real weights by
\[
\boxed{w=M^{-1}b.}
\]
The Arb verifier computes every entry from the exact rational-decimal couplings, certifies \(\det M\ne0\), and proves \(w_a>0\) for all 35 atoms. Hence these are exact real positive weights, not the floating-point LP weights.

## 3. Why the 35 equations imply every even order

The independent exact incidence verifier [verify_n12_moment_incidence_reduction.py](verify_n12_moment_incidence_reduction.py) certifies:

1. **Pairs.** The six pair orbits obey
   \[
   \sum_{|I|=2}\det Q_{I,I}=e_2(Q)=-6.
   \]
   Their target orbit sizes are \((12,12,12,12,12,6)\), so the first five target coordinates force the sixth.

2. **Quartics.** The triple-to-quartic incidence matrix is \(12\times29\), has exact rational rank 12, and has pivot determinant \(768\). The target satisfies all incidence equations. Therefore the five pair coordinates and seventeen free quartic coordinates force all 29 quartic orbits.

3. **Sixth order.** Jacobi complementarity identifies the 50 raw sixth-order D12 orbits into 35 complement classes. The quintic-to-sixth incidence matrix after this quotient is \(38\times35\), has exact rank 23, and has pivot determinant \(-576\). The target satisfies all incidence equations. Thus the twelve free sixth-order coordinates, together with the quartics, force all 50 raw sixth-order orbit averages.

4. **Orders eight, ten, and twelve.** Since every atom obeys \(Q^{-1}=Q\) and \(\det Q=+1\), Jacobi's complementary-minor identity gives
   \[
   \det Q_{I,I}=\det Q_{I^c,I^c}.
   \]
   The target has the same complement symmetry. Therefore orders 8, 10, and 12 follow from orders 4, 2, and 0.

The Arb verifier additionally audits all six pair, 29 quartic, and 50 sixth-order orbit residuals directly. The exact incidence identities and complementarity then cover all
\[
\sum_{r=0}^{6}\binom{12}{2r}=2048
\]
even subsets.

## 4. Reproducibility

Discovery (floating-point only):

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python discover_n12_positive_cycle_ensemble.py

Independent exact-real certification:

    python -m pip install python-flint==0.9.0
    python verify_n12_moment_incidence_reduction.py
    python -m py_compile verify_n12_positive_cycle_ensemble.py
    python verify_n12_positive_cycle_ensemble.py

The discovery LP is not part of the proof. The frozen exact-decimal input, Arb matrix exponential, nonzero moment-matrix determinant, strict positivity of all exact-real weights, exact incidence ranks, and complementary-minor identity constitute the proof certificate.

## 5. Scope

**Proved:** the complete N=12 balanced-slice even-principal-minor target belongs to the convex hull of the real nearest-neighbour cycle-exponential family, with a strictly positive 35-base-atom D12-symmetrized witness. The exact-real positivity and all low-order orbit moments are certified by the successful 512-bit Arb run linked above.

**Not implied:** a construction for N=42, an asymptotic construction for all even N, or any Choi trace-distance / diamond-distance bound. The N=12 matching-only separator from Run 91 remains correct: the present witness uses non-monomial physical atoms and therefore lies outside its excluded matching-only support.

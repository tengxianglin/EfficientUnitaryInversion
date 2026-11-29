# D16 symmetrization and the conditional 257-atom reduction (N=16)

## Scope

This note records the exact symmetry reduction used by the N=16 moment experiments and states precisely what the Caratheodory support bound does—and does not—say. The theorem below applies to the full real-coupling family. By the gauge-corrected positive-cone theorem in [THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md](THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md), the same invariant-feature equivalence also holds when all 16 couplings are required to be strictly positive.

Let indices be in \(\mathbb Z_{16}\), let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,
\]
with indices modulo 16, and put
\[
R(c)=e^{A(c)},\qquad D=\operatorname{diag}((-1)^j),\qquad Q(c)=R(c)D.
\]
For every even subset \(I\subseteq\mathbb Z_{16}\), write
\[
v_I(c)=\det Q(c)_{I,I}.
\]
The target is
\[
\tau_I=(-1)^{\sum_{i\in I}i+|I|/2}
\frac{\binom 8{|I|/2}}{\binom{16}{|I|}}.
\]

## Lemma 1 — dihedral covariance of the physical family

For every dihedral permutation \(\pi\) of the cycle, there is a signed permutation \(\rho_\pi\) of the 16 real edge couplings such that
\[
P_\pi A(c)P_\pi^T=A(\rho_\pi c).
\]
For a rotation \(\pi(j)=j+s\), the edge couplings are permuted without sign changes. For a reflection \(\pi(j)=s-j\), edge orientation is reversed, so the corresponding edge couplings are permuted with sign changes. In either case \(\rho_\pi\) maps \(\mathbb R^{16}\) bijectively to itself.

Moreover,
\[
P_\pi D P_\pi^T=(-1)^sD,
\]
and hence
\[
P_\pi Q(c)P_\pi^T=(-1)^sQ(\rho_\pi c).
\]
Because \(|I|\) is even, the global sign disappears from every even principal minor. Therefore
\[
v_I(\rho_\pi c)=v_{\pi^{-1}(I)}(c).
\]

*Proof.* The first identity follows by tracking each oriented cycle edge under \(\pi\). A rotation preserves edge orientation; a reflection reverses it and therefore changes the sign of the associated skew-generator coefficient. The diagonal identity follows from
\((-1)^{\pi^{-1}(j)}=(-1)^s(-1)^j\) for both forms of \(\pi\). Exponentiation commutes with conjugation. Finally, multiplying a principal block of even size by \((-1)^s\) multiplies its determinant by \((-1)^{s|I|}=1\). \(\square\)

## Lemma 2 — the balanced-slice target is D16-invariant

For every dihedral \(\pi\) and every even subset \(I\),
\[
\tau_{\pi(I)}=\tau_I.
\]

*Proof.* A rotation sends each index to \(i+s\); a reflection sends it to \(s-i\). Modulo two, both transformations change the sum of the indices by \(|I|s\), which is even. The subset size is unchanged, so both the sign and binomial ratio in \(\tau_I\) are unchanged. \(\square\)

## Theorem — exact equivalence of full-real-family membership and invariant-feature membership

Let \(G=D_{16}\). Let \(\Pi\) denote averaging over the induced action of \(G\) on the vector of all even principal-minor coordinates. Let \(\phi(c)\in\mathbb R^{256}\) be the 256 orbit/complement-class coordinates certified in `evidence/d16_moment_incidence_reduction.json`; equivalently, \(\phi\) is a coordinate representation of \(\Pi v(c)\) after the exact Jacobi/complement identities.

Then the following are equivalent:

1. \(\tau\) belongs to the convex hull of the full physical moment vectors \(\{v(c):c\in\mathbb R^{16}\}\).
2. The 256-coordinate target \(\tau_{\rm inv}\) belongs to \(\operatorname{conv}\{\phi(c):c\in\mathbb R^{16}\}\).

The same equivalence holds with **closed convex hull** in place of convex hull. The same statement also holds with the coupling domain restricted to (0,infinity)^16, because the gauge-corrected dihedral edge action preserves strict positivity and induces the same even-minor orbit action.

*Proof.* Since tau is invariant, Pi tau = tau. If tau is a convex combination of physical moment vectors, applying Pi gives the same target as a convex combination of orbit-averaged physical vectors. Conversely, for the full real-coupling family, replace each base atom c by its raw dihedral orbit. For the strict positive-coupling family, use instead the gauge-corrected positive edge permutations from the all-even-cycle theorem; these remain strictly positive and induce exactly the same even-minor orbit average. Thus the symmetrized raw moment vector is tau in either domain. The closed-hull statement follows from continuity of Pi and finite group averaging. QED.

## Corollary — what the 257-atom statement means

The invariant feature space has 256 real coordinates. If
\[
\tau_{\rm inv}\in\operatorname{conv}\{\phi(c):c\in\mathbb R^{16}\},
\]
then Caratheodory's theorem gives an **exact** representation using at most 257 base coupling vectors. This also holds for the positive-coupling feature family, in which case every base vector can be chosen strictly positive:
\[
\tau_{\rm inv}=\sum_{a=1}^{m}p_a\phi(c^{(a)}),
\qquad m\le257,\quad p_a>0,\quad\sum_ap_a=1.
\]
After D16 symmetrization this gives a physical ensemble with at most \(32m\le8224\) labelled atoms before duplicate atoms are merged. For a positive-cone representation, use the gauge-corrected edge action so every labelled atom also has strictly positive couplings.

If the target is only known to lie in the **closed** convex hull, the justified conclusion is weaker: for every \(\varepsilon>0\), there is a finite ensemble with at most 257 base atoms whose invariant feature vector is within \(\varepsilon\) of the target. Closed-convex-hull membership alone does **not** imply an exact finite ensemble with 257 atoms; the target may lie on the closure boundary but outside the (nonclosed) convex hull.

## Positive-cone correction — raw signs versus gauge-corrected action

The raw signed reflection action does not preserve the positive orthant, but this does **not** obstruct positive-coupling symmetrization. For even N, D A(c) D = -A(c) and Q(-c) = D Q(c) D, so every principal minor is invariant under global coupling sign reversal. Composing a raw reflection with this gauge gives an ordinary positive permutation of the undirected edge couplings. Therefore a positive-coupling invariant-feature ensemble can be promoted to a complete raw even-moment ensemble with every symmetrized coupling still strictly positive. The proof is in [THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md](THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md).

The positive moment body is not thereby proved equal to the full-real moment body. Failure to find a positive-coupling ensemble still cannot prove non-membership in the full real-coupling family.

## Relation to the frozen coordinate certificate

The exact coordinate file reports 256 free invariant coordinates:
\[
7\text{ pair}+51\text{ quartic}+133\text{ sixth}
+65\text{ eighth/complement}=256,
\]
with 32,768 even subsets in total and \(\det Q=+1\). At order eight there are 440 raw D16 orbits; complement identifies these into 257 classes (74 fixed and 183 paired). The exact seventh-to-eighth incidence matrix has rank 192 on those 257 classes, leaving 65 free eighth-order coordinates. Thus the 65 are **not** the total number of complement classes: they are the residual independent coordinates after the incidence constraints. All 65 must be retained. The machine certificate is the authority for the exact representative lists and incidence identities.

The present note is a structural reduction, not a membership result. It does not certify an N=16 positive ensemble, a global separator, an N=42 theorem, or a Choi/diamond-distance bound.

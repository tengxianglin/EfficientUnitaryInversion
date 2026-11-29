# Exact reachability classification for signed perfect-matching atoms of the 42-cycle exponential

Date: 2026-11-29 (Run 88).

## Statement and domain

Let vertices be \(\mathbb Z_{42}\), and let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j,
\qquad j\pmod {42},
\]
with all other entries zero. Couplings are allowed to be arbitrary real numbers, including zero and either sign. Put
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad
R_M=P_MD,
\]
where \(P_M\) swaps the two endpoints of each edge of a perfect matching \(M\).

A **cyclic block-reflection matching** is obtained by partitioning the cycle, after deleting one or more cycle edges, into consecutive even-length path blocks
\[
B_a=(s_a,s_a+1,\ldots,s_a+L_a-1),\qquad
L_a=2\ell_a\ge2,\qquad \sum_a L_a=42,
\]
and pairing each block by reversal:
\[
p_M(s_a+r)=s_a+L_a-1-r.
\]
The one-block case includes all 21 edge-axis reflections.

## Main theorem: exact classification

\[
\boxed{
R_M=e^{A(c)}\text{ for some }c\in\mathbb R^{42}
\quad\Longleftrightarrow\quad
M\text{ is a cyclic block-reflection matching.}
}
\]

Consequently, the exact number of individually reachable signed perfect-matching atoms is
\[
\boxed{2^{22}-21^2-2=4,193,861.}
\]
The full-cycle half-turn matching is the only additional fixed-point-free involutive dihedral candidate from the Run-87 support theorem, and it is not reachable.

## Proof

### 1. Necessity of the block-reflection form, except possibly the half-turn

If \(R_M=e^A\), then \([A,R_M]=0\). Conjugation by the signed matching permutation preserves the nonzero-edge support graph of \(A\). Moreover, \(A\), and hence \(e^A=R_M\), is block diagonal across the connected components of that support graph. Since \(R_M e_j=(-1)^j e_{p_M(j)}\), the matching involution preserves every support component individually.

If the support is proper, its nontrivial components are paths. An isolated vertex is impossible because \(e^A\) fixes its basis vector while \(R_M\) has no fixed vertex. A fixed-point-free automorphism of a path is reversal of an even-vertex path. Thus every proper-support component is an even path and \(p_M\) reverses each component.

If the support is the full cycle, \(p_M\) is a fixed-point-free involutive dihedral automorphism: an edge-axis reflection or the half-turn \(p_M(j)=j+21\pmod {42}\). The edge-axis reflections are already included in the one-block case. It remains to exclude the half-turn.

### 2. Explicit Krawtchouk construction: every block-reflection matching is reachable

Consider one path block of even length \(L=2m\), starting at global vertex \(s\), with local coordinate \(r=0,\ldots,L-1\). Let \(J_x^{(L)}\) be the spin-\((L-1)/2\) matrix whose only nonzero off-diagonal entries are
\[
(J_x^{(L)})_{r-1,r}=(J_x^{(L)})_{r,r-1}
=\frac12\sqrt{r(L-r)},\qquad r=1,\ldots,L-1.
\]
Set the internal cycle couplings to
\[
\boxed{
 c_{s+r-1}=(-1)^{s+1}\frac{\pi}{4}\sqrt{r(L-r)},
 \qquad r=1,\ldots,L-1,
}
\]
and set the two boundary couplings of the block to zero. Define
\[
Q_L=\operatorname{diag}(1,i,i^2,\ldots,i^{L-1}).
\]
A direct entrywise calculation gives
\[
Q_L^\dagger A_B Q_L=i(-1)^{s+1}\pi J_x^{(L)}.
\]

The spin-\((L-1)/2\) representation is the symmetric subspace of \(L-1\) spin-\(1/2\) systems. A \(\pi\)-rotation about \(x\) therefore flips every spin and gives
\[
e^{-i\pi J_x^{(L)}}=(-i)^{L-1}P_{\rm rev}.
\]
Since \(L\) is even, \(e^{-i2\pi J_x^{(L)}}=-I\), so the opposite rotation differs by a minus sign. Conjugating back by \(Q_L\) yields the exact signed reversal
\[
\boxed{
e^{A_B}e_{s+r}=(-1)^{s+r}e_{s+L-1-r}.
}
\]
Taking the direct sum over the path blocks gives exactly \(R_M=P_MD\). This proves sufficiency for every cyclic block-reflection matching.

This is the Krawtchouk perfect-state-transfer chain in a real-skew gauge. The engineered nearest-neighbour couplings \(J_r=(\lambda/2)\sqrt{r(L-r)}\) and transfer time \(t=\pi/\lambda\) are established in Christandl et al., *Phys. Rev. Lett.* **92**, 187902 (2004), arXiv:quant-ph/0309131. The present use is the exact signed-permutation reachability classification for this EUI cycle family; the underlying perfect-state-transfer construction is not claimed as new.

### 3. The 42-cycle half-turn is impossible

Assume \(p_M(j)=j+21\pmod {42}\). A proper support component would be a nonempty proper cyclic interval preserved by the half-turn, which is impossible. Hence any such logarithm would have full cycle support.

The commutation relation \(R_M A R_M^{-1}=A\), including the alternating signs in \(D\), forces
\[
c_{j+21}=-c_j.
\]
Write \(a_k=c_{2k}\), with \(k\in\mathbb Z_{21}\), and order the basis as even sites \(e_k=|2k\rangle\) followed by odd sites \(o_k=|2k+1\rangle\). Then
\[
A=\begin{pmatrix}0&B\\-B^T&0\end{pmatrix},\qquad
B_{k,k}=2a_k,\qquad B_{k,k-1}=2a_{k+10}.
\]
Let \(Ue_k=e_{k+10}\) on \(\mathbb Z_{21}\). In the same basis the target is
\[
R_M=\begin{pmatrix}0&-U^T\\U&0\end{pmatrix}.
\]
Set \(C=BU\). Its only nonzero entries are
\[
C_{k,k-10}=2a_k,\qquad C_{k,k-11}=2a_{k+10},
\]
with indices modulo 21. These entries occur in symmetric pairs, so \(C=C^T\); also \(\operatorname{tr}C=0\). Since \(B=CU^T\), the power series for the exponential gives
\[
e^A=
\begin{pmatrix}
\cos C&\sin C\,U^T\\
-U\sin C&U\cos C\,U^T
\end{pmatrix}.
\]
Equating this to \(R_M\) forces
\[
\cos C=0,\qquad \sin C=-I.
\]
Every real eigenvalue of the symmetric matrix \(C\) must therefore be
\[
\lambda_j=-\frac\pi2+2\pi k_j,\qquad k_j\in\mathbb Z.
\]
But \(\operatorname{tr}C=0\) and there are 21 eigenvalues, so
\[
0=-\frac{21\pi}{2}+2\pi\sum_{j=1}^{21}k_j
\quad\Longrightarrow\quad
\sum_{j=1}^{21}k_j=\frac{21}{4},
\]
contradicting integrality. Thus the half-turn is not reachable. Together with the first two steps this proves the iff classification.

### 4. Exact count of distinct block-reflection matchings

Put \(n=21\). A raw encoding consists of a cut (\(2n\) choices) and an ordered composition \(\ell_1+\cdots+\ell_k=n\) (\(\binom{n-1}{k-1}\) choices).

For a block beginning at \(s\) with length \(2\ell\), define
\[
q_j=j+p_M(j)\pmod {2n}.
\]
The value \(q_j=2s+2\ell-1\) is constant throughout that block. For adjacent blocks with half-lengths \(\ell_a,\ell_{a+1}\), the successive block values differ by \(2(\ell_a+\ell_{a+1})\) modulo \(2n\).

For \(k\ge3\), every adjacent pair of parts has sum strictly smaller than \(n\), because at least one other positive part remains. Thus the \(q\)-sequence has exactly \(k\) maximal constant runs. These runs recover the block boundaries, so every matching with \(k\ge3\) has exactly \(k\) encodings, one for each choice of a run start as the cut. Its contribution is therefore
\[
\frac{2n}{k}\binom{n-1}{k-1}=2\binom nk.
\]
For \(k=1\) or \(k=2\), the sequence \(q_j\) is constant around the cycle; these encodings all give precisely the \(n\) edge-axis reflections. Hence
\[
\begin{aligned}
|\mathcal B_{2n}|
&=n+2\sum_{k=3}^{n}\binom nk\\
&=n+2\left(2^n-1-n-\binom n2\right)\\
&=2^{n+1}-n^2-2.
\end{aligned}
\]
At \(n=21\), this is
\[
|\mathcal B_{42}|=2^{22}-441-2=4,193,861.
\]
The unrestricted support has
\[
41!!=13,113,070,457,687,988,603,440,625
\]
matchings, so the exact reachable fraction within that particular matching support is
\[
\boxed{
\frac{4,193,861}{41!!}
=\frac{12,227}{38,230,526,115,708,421,584,375}
\approx3.1982295935435965\times10^{-19}.
}
\]
This is an exact count of individually reachable matching atoms, not merely the Run-87 upper bound 44,040,193.

## Verification and literature

- verify_cycle_matching_exact_reachability.py checks the count formula against exhaustive distinct-matching enumeration for \(N=4,6,\ldots,20\), and independently checks the Krawtchouk block exponential with SciPy matrix exponentials for even block lengths 2 through 20 and both start parities.
- count_cycle_block_reflection_n42.cpp exhaustively deduplicates all \(42\cdot2^{20}=44,040,192\) N=42 cut/composition encodings; it returns exactly 4,193,861 distinct proper block-reflection matchings.
- evidence/cycle_matching_exact_reachability_n42.json records the exact count, fraction, small-N checks, and numerical regression tolerances.
- Workflow: .github/workflows/eui-cycle-matching-exact-reachability.yml.

Primary reference for the Krawtchouk chain:

- M. Christandl, N. Datta, A. Ekert, and A. J. Landahl, “Perfect state transfer in quantum spin networks,” *Physical Review Letters* **92**, 187902 (2004), [arXiv:quant-ph/0309131](https://arxiv.org/abs/quant-ph/0309131), [DOI: 10.1103/PhysRevLett.92.187902](https://doi.org/10.1103/PhysRevLett.92.187902).

### 5. Immediate second-order separation for matching-only measures

Every block-reversal pair joins vertices of opposite parity, because
\[
(s+L-1-r)-(s+r)=L-1-2r
\]
is odd when \(L\) is even. Hence every individually reachable matching is bipartite with respect to the even/odd cycle partition.

For a same-parity pair \(I=\{i,j\}\), no reachable matching pairs \(i\) with \(j\). Since \(R_M=P_MD\) is monomial, both columns of its \(2\times2\) principal submatrix indexed by \(I\) are zero, so
\[
\det (R_M)_{I,I}=0
\]
for every reachable matching atom and therefore for every probability measure supported on those atoms.

The balanced-slice target instead has
\[
\tau_{\{i,j\}}=(-1)^{i+j+1}\frac1{41}=-\frac1{41}
\qquad (i\equiv j\pmod2).
\]
Thus any measure supported only on individually reachable matching atoms has an exact second-order coordinate gap
\[
\boxed{\left|\mathbb E\det(R_M)_{I,I}-\tau_I\right|=\frac1{41}.}
\]
Because this feature is bounded in absolute value by one, the total-variation distance between that matching-index measure and the uniform perfect-matching measure is at least \(1/82\).

This rules out replacing the unrestricted perfect-matching ensemble by a measure supported only on its individually reachable matching atoms. It is still a matching-subfamily result: non-permutation cycle exponentials are not covered.

## Scope limitation

The theorem classifies which atoms in the **particular signed perfect-matching representation** are individually of the form \(e^{A(c)}\). It does not show that the balanced-slice target is outside the closed convex hull of all cycle exponentials: a different positive measure supported on non-permutation \(e^{A(c)}\) may still reproduce every target moment. No Choi- or diamond-distance bound follows. The classification assumes arbitrary real couplings; a sign-restricted control domain would require a separate analysis.

# Exact reachability of perfect-matching atoms for every N = 4m + 2 cycle

## Scope

Let N=2n with odd n>=3, so N=4m+2. Index vertices and edges modulo N. Define the real skew-symmetric cycle generator
\[
A_N(c)_{j,j+1}=2c_j,\qquad A_N(c)_{j+1,j}=-2c_j,
\]
with all other entries zero, and let
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1).
\]
For a perfect matching M, let f be its fixed-point-free involution, let P_M be its permutation matrix, and set R_M=P_M D.

A cyclic block-reflection matching is obtained by choosing a nonempty cut set Z contained entirely in one parity class of cycle edges. Deleting Z partitions the cycle into even-length path blocks; each block is matched by reversal.

## Theorem 1 — exact classification for all N = 4m + 2

For every odd n>=3,
\[
\boxed{
P_M D=e^{A_{2n}(c)}\text{ for some }c\in\mathbb R^{2n}
\quad\Longleftrightarrow\quad
M\text{ is a cyclic block-reflection matching}.
}
\]

The exact number of individually reachable signed-perfect-matching atoms is
\[
\boxed{|\mathcal B_{2n}|=2^{n+1}-n^2-2.}
\]

This is an atom-by-atom reachability theorem. It does not decide whether the balanced-slice target lies in the convex hull or closed convex hull of all non-monomial cycle exponentials.

## Proof

### 1. Support-graph necessity

Let Z={j:c_j=0}. If Z is nonempty, the nonzero-edge support graph of A is a disjoint union of paths (isolated vertices included). Since e^A is block diagonal across these components and P_M D is monomial, f preserves each component.

Also e^A commutes with A. Conjugation by P_M D sends each skew edge basis matrix to a signed skew edge basis matrix supported on the edge joining f(j) and f(j+1). Distinct cycle edges have distinct images, so the active-edge support is invariant. Hence f restricts to a graph automorphism of every path component.

The only fixed-point-free automorphism of a path is reversal, and reversal has no fixed vertex only for an even number of vertices. Thus every path block is even. The gaps between consecutive cut edges are therefore even, which is equivalent to all edges in Z having the same parity.

If Z is empty, f is a fixed-point-free involutive automorphism of the full cycle. The possibilities are the half-turn j -> j+n and the edge-axis reflections j -> a-j with a odd. The latter are already cyclic block reflections (they are realized by cutting one edge). It remains to exclude the half-turn.

### 2. The half-turn is impossible when n is odd

Assume f(j)=j+n and all c_j are nonzero. From P_M D A D P_M=A, equivalently from [A,P_M D]=0, one obtains
\[
c_{j+n}=-c_j.
\]
Write a_k=c_{2k}, with k in Z_n, and put h=(n-1)/2. In the basis ordered as even sites followed by odd sites,
\[
A=\begin{pmatrix}0&B\\-B^T&0\end{pmatrix},
\qquad
B_{k,k}=2a_k,\quad B_{k,k-1}=2a_{k+h}.
\]
Let U e_k=e_{k+h} and C=BU. The only nonzero entries of C are
\[
C_{k,k-h}=2a_k,\qquad C_{k,k-h-1}=2a_{k+h}.
\]
Since 2h+1=n, these entries occur in symmetric pairs. Also neither offset is zero modulo n. Hence C is real symmetric and tr(C)=0.

In this basis the half-turn target is
\[
P_M D=\begin{pmatrix}0&-U^T\\U&0\end{pmatrix}.
\]
Because B=CU^T, the exponential is
\[
e^A=
\begin{pmatrix}
\cos C&\sin C\,U^T\\
-U\sin C&U\cos C\,U^T
\end{pmatrix}.
\]
Equality with the target forces cos(C)=0 and sin(C)=-I. Every real eigenvalue of C must therefore equal -pi/2+2pi k_j for an integer k_j. Taking the trace gives
\[
0=-\frac{n\pi}{2}+2\pi\sum_{j=1}^{n}k_j,
\qquad\text{so}\qquad
\sum_{j=1}^{n}k_j=\frac n4.
\]
This is impossible because n is odd. Thus the half-turn is not reachable.

### 3. Every cyclic block reflection is reachable

Let a path block have even length L=2q and vertices s,s+1,...,s+L-1. Set its internal couplings to
\[
c_{s+r-1}=(-1)^{s+1}\frac{\pi}{4}\sqrt{r(L-r)},
\qquad r=1,\ldots,L-1,
\]
and set its boundary cut couplings to zero.

After the diagonal gauge Q_L=diag(1,i,...,i^{L-1}), the block generator is i(-1)^{s+1} pi J_x in the spin-(L-1)/2 representation, where
\[
(J_x)_{r-1,r}=(J_x)_{r,r-1}=\frac12\sqrt{r(L-r)}.
\]
The pi-rotation identity in this symmetric-spin representation gives the exact signed reversal
\[
e^{A_{\rm block}}e_{s+r}
=(-1)^{s+r}e_{s+L-1-r}.
\]
Taking the direct sum over all blocks realizes P_M D. The underlying engineered perfect-state-transfer chain is the Krawtchouk chain of Christandl et al., Phys. Rev. Lett. 92, 187902 (2004), arXiv:quant-ph/0309131; the present theorem uses it as a constructive sufficiency step, not as a new perfect-transfer mechanism.

### 4. Exact count of distinct matchings

For k cut edges, a cut set is a k-subset of one of the two parity classes, giving 2 binom(n,k) cut sets.

For k=1 and k=2, these cut sets generate exactly the same n edge-axis reflections.

For k>=3, a matching determines its blocks: on a block starting at s with length 2ell, the quantity
\[
q_j=j+f(j)\pmod{2n}
\]
is constant and equals 2s+2ell-1. At a boundary between consecutive blocks of half-lengths ell and ell', this value changes by 2(ell+ell'). Since at least one other positive block remains, ell+ell'<n, so the change is nonzero modulo 2n. Thus q_j has exactly k maximal constant runs, recovering the block boundaries. In particular, distinct k-cut sets yield distinct matchings for k>=3.

Consequently
\[
|\mathcal B_{2n}|
=n+\sum_{k=3}^{n}2\binom nk
=2^{n+1}-n^2-2.
\]

## Corollary 1 — a matching-only moment obstruction

The balanced-slice target in the R_M=P_M D coordinates is
\[
\tau_I=(-1)^{\sum_{i\in I}+|I|/2}
\frac{\binom n{|I|/2}}{\binom{2n}{|I|}},
\qquad |I|\text{ even}.
\]
Every reachable matching is bipartite with respect to the even/odd vertex partition. Therefore, for any same-parity pair I={i,j}, the 2x2 principal submatrix of P_M D on I is zero and its determinant is zero. The target instead has
\[
\tau_{\{i,j\}}=-\frac1{2n-1}.
\]
Hence every probability measure supported only on individually reachable matching atoms has an exact second-order coordinate discrepancy 1/(2n-1). Relative to the uniform measure on all perfect matchings, the matching-index total-variation distance is at least 1/[2(2n-1)], since the tested feature lies in [-1,1].

This does not exclude a measure supported on non-monomial cycle exponentials.

## N=42 specialization

For n=21,
\[
|\mathcal B_{42}|=2^{22}-21^2-2=4,193,861,
\]
out of
\[
41!!=13,113,070,457,687,988,603,440,625
\]
perfect matchings. The exact reachable fraction is
\[
\frac{4,193,861}{41!!}
=\frac{12,227}{38,230,526,115,708,421,584,375}
\approx3.1982295935435966\times10^{-19}.
\]
The matching-only pair-moment gap is 1/41 and the corresponding matching-index TV lower bound is 1/82.

## Reproducibility and scope

The standard-library verifier exhaustively enumerates all same-parity cut sets for n=3,5,7,9,11 and checks the distinct-matching count, injectivity for k>=3, parity of every matched pair, and the closed form. The general classification and half-turn exclusion are analytic proofs; finite enumeration is a consistency check, not their proof.

- Verifier: verify_cycle_matching_exact_reachability_even_n_odd.py
- Evidence: evidence/cycle_matching_exact_reachability_even_n_odd.json
- Workflow: .github/workflows/eui-cycle-matching-exact-reachability-even-n-odd.yml

The theorem assumes arbitrary real couplings, including zero. A strictly-positive coupling restriction would require a separate reachability classification. No Choi trace-distance or channel diamond-distance conclusion follows.

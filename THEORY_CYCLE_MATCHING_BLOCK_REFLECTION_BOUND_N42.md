# Block-reflection restriction for perfect-matching atoms of a cycle exponential

Date: 2026-11-29.

## Main theorem

Let \(N=2n\ge 4\), with vertices \(0,\ldots,N-1\) on the cycle \(C_N\). Let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j
\]
with cyclic indices and all other entries zero. For a perfect matching \(M\), let \(p\) be its fixed-point-free involution, \(P_M\) its endpoint-swap permutation matrix, and
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad R_M=P_MD.
\]

**Theorem (block-reflection necessity).** If \(R_M=e^{A(c)}\) for some real cycle coupling vector \(c\), then exactly one of the following necessary structural descriptions applies:

1. The nonzero-edge support graph of \(A(c)\) is a proper subgraph of \(C_N\). Its connected components are even-vertex paths, and \(p\) acts on each component by path reversal.
2. The support graph is the full cycle. Then \(p\) is a fixed-point-free involutive dihedral automorphism of \(C_N\): an edge-axis reflection or the half-turn.

In particular, every reachable matching is encoded by a cyclic partition into even path blocks with reversal on each block, or by one of the full-cycle involutions.

This is a necessary condition, not a sufficient reachability test: the theorem does not assert that every block-reflection matching has a logarithm supported on the cycle.

## Proof

Assume \(R_M=e^A\). Every matrix commutes with its exponential, so
\[
R_M A R_M^{-1}=A.
\]
Conjugation by the signed permutation \(R_M=P_MD\) sends a matrix entry at \((i,j)\) to the entry at \((p(i),p(j))\), up to a nonzero sign. Therefore the support graph
\[
G_A=(V,\{\{j,j+1\}:c_j\ne0\})
\]
is invariant under \(p\).

The matrix \(A\) is block diagonal across the connected components of \(G_A\), hence so is \(e^A=R_M\). Since \(R_M e_j=(-1)^j e_{p(j)}\), block diagonality forces \(p(j)\) to lie in the same connected component as \(j\). Thus \(p\) preserves every component individually.

If \(G_A\) is proper, every nontrivial connected component is a path. An isolated vertex is impossible: its row and column in \(A\) vanish, so \(e^A\) fixes that basis vector, whereas \(R_M\) has no fixed vertex. On each path, support invariance makes \(p\) a graph automorphism. The only automorphisms of a path are identity and reversal. Identity has fixed vertices; reversal has a fixed middle vertex when the path has odd order. Since \(p\) is fixed-point-free, every path has even order and \(p\) is its reversal.

If \(G_A=C_N\), then \(p\) is an automorphism of the full cycle. A fixed-point-free involutive rotation must be the half-turn. A reflection has the form \(p(j)=a-j\pmod N\); it has no fixed vertex exactly when \(a\) is odd. These are precisely the edge-axis reflections. This proves the structural claim.

## Counting consequence for \(N=42\)

For a proper-support matching, the even path-component sizes form an ordered composition
\[
2\ell_1+\cdots+2\ell_k=42,\qquad \ell_i\ge1,\quad
\ell_1+\cdots+\ell_k=21.
\]
There are \(2^{20}\) ordered compositions of 21. Choosing one of 42 cycle edges as a distinguished cut and then a composition determines at most one block-reflection matching. This is an upper bound because a matching may have more than one such encoding.

The 21 fixed-point-free edge reflections from the full-cycle case are already represented by one-block path reversals (choose the cut axis). The full-cycle half-turn is one additional matching. Therefore
\[
\boxed{\#\{M:R_M=e^{A(c)}\text{ for some }c\}
\le 42\cdot 2^{20}+1=44{,}040{,}193.}
\]

The unrestricted perfect-matching ensemble has
\[
41!!=13{,}113{,}070{,}457{,}687{,}988{,}603{,}440{,}625
\]
atoms. Hence the physically reachable fraction *within that particular matching support* is at most
\[
\boxed{
\frac{44{,}040{,}193}{41!!}
=\frac{1{,}914{,}791}{570{,}133{,}498{,}160{,}347{,}330{,}584{,}375}
<3.359\times10^{-18}.
}
\]
Equivalently, at least \(1-3.359\times10^{-18}\) of the uniform matching mass is on individually unreachable atoms. The upper bound is about \(1.1601\times10^{12}\) times smaller than the earlier \(21!/41!!\) parity-only bound.

For \(N=42\), the half-turn shift is 21 (odd), so the structural theorem also implies that every individually reachable matching is bipartite. The block-reflection count is much sharper than that parity condition.

## Exact finite regressions

The dependency-free verifier generates the structural candidates for \(N=4,6,8,10\) and checks each candidate's cycle-commutant matrix over \(\mathbb Q\). The candidate counts are respectively 3, 6, 15, and 38; every generated candidate has nonzero commutant, as required by the necessary commutation condition. These are regression checks, not the proof of the continuum theorem.

- Verifier: \`verify_cycle_matching_block_reflection_bound.py\`
- Machine evidence: \`evidence/cycle_matching_block_reflection_bound_n42.json\`
- Workflow: \`.github/workflows/eui-cycle-matching-block-reflection-bound.yml\`

## Scope

This sharpens the description of which atoms in the *uniform perfect-matching representation* can individually be physical cycle exponentials. It does **not** prove that the balanced-slice target lies outside the closed convex hull of the full cycle-exponential family: a different positive measure supported on non-permutation cycle exponentials could still reproduce the target. It is not a moment-distance, Choi-distance, or diamond-distance lower bound.

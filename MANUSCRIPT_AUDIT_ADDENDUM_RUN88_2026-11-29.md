# Manuscript audit addendum — Run 88 (2026-11-29)

## Selected issue

Continued Issue #7, exact reachability of the unrestricted signed perfect-matching representation under the fixed 42-cycle exponential family.

## New result: exact individual-atom reachability classification

Run 87 proved that a reachable matching must be a cyclic block-reflection matching or a full-cycle half-turn. This run closes both remaining directions:

1. **Sufficiency:** every cyclic even-block reversal matching is realized exactly by a direct sum of Krawtchouk perfect-transfer chains. For a block of length \(L=2m\) starting at \(s\), the real couplings
   \[
   c_{s+r-1}=(-1)^{s+1}\frac{\pi}{4}\sqrt{r(L-r)},\quad r=1,\ldots,L-1,
   \]
   with zero boundary couplings give
   \[
   e^{A_B}e_{s+r}=(-1)^{s+r}e_{s+L-1-r}.
   \]
2. **Half-turn exclusion:** if \(p(j)=j+21\), proper support is impossible. Full support plus \([A,R]=0\) yields a real symmetric zero-diagonal \(21\times21\) matrix \(C\) with \(\cos C=0\), \(\sin C=-I\). Its eigenvalues would be \(-\pi/2+2\pi k_j\), while \(\operatorname{tr}C=0\) forces \(\sum k_j=21/4\), a contradiction.

Therefore, for arbitrary real cycle couplings (zero and either sign allowed),
\[
R_M=e^{A(c)}\quad\Longleftrightarrow\quad
M\text{ is a cyclic even-block reversal matching}.
\]

## Exact count

For \(n=21\), the number of distinct block-reflection matchings is
\[
2^{n+1}-n^2-2=4,193,861.
\]
The count follows by encoding a matching with a cycle cut and an ordered composition of \(n\), then quotienting by the number of constant runs of \(q_j=j+p(j)\pmod{2n}\). A separate C++ enumerator deduplicated all \(42\cdot2^{20}=44,040,192\) encodings and returned exactly 4,193,861.

Since \(41!!=13,113,070,457,687,988,603,440,625\), the exact reachable fraction within the signed perfect-matching support is
\[
\frac{4,193,861}{41!!}
=\frac{12,227}{38,230,526,115,708,421,584,375}
\approx3.1982295935435965\times10^{-19}.
\]
This replaces Run 87's loose upper bound 44,040,193 by an exact count, tightening it by a factor of 10.5011.

## Verification

- The analytic theorem is in THEORY_CYCLE_MATCHING_EXACT_REACHABILITY_N42.md.
- The SciPy regression checks the block exponential for every even length 2 through 20 and both block-start parities; maximum observed block error was \(5.91\times10^{-14}\), below \(2\times10^{-11}\).
- Multi-block tests on seven 42-site partitions had maximum observed error \(2.32\times10^{-13}\), below \(3\times10^{-10}\).
- The dependency-free C++17 enumerator exhaustively deduplicates the N=42 encodings.
- The exact count, rational fraction, small-N exhaustive checks, and test tolerances are frozen in evidence/cycle_matching_exact_reachability_n42.json.
- Workflow: eui-cycle-matching-exact-reachability.yml.

The Krawtchouk chain itself is established perfect-state-transfer technology: Christandl et al., Phys. Rev. Lett. 92, 187902 (2004), arXiv:quant-ph/0309131. The contribution here is its use, together with the half-turn trace obstruction, to obtain an iff classification for the EUI signed-matching atoms.

## Additional exact corollary: matching-only measures already fail at order two

Every block reversal pairs opposite parities. For any same-parity pair \(I=\{i,j\}\), every reachable signed matching atom has \(\det(R_M)_{I,I}=0\), while the balanced-slice target is \(\tau_I=-1/41\). Thus any measure supported only on individually reachable matching atoms has a strict second-order coordinate gap \(1/41\), and its total-variation distance from the uniform matching-index measure is at least \(1/82\).

This excludes a replacement of the unrestricted perfect-matching ensemble by a measure on the reachable matching subset. It does not exclude measures over non-permutation physical cycle exponentials.

## Scope

This is an exact classification of **individual atoms in the perfect-matching representation**. It does not prove that the balanced-slice target is outside the closed convex hull of all cycle exponentials, because a different measure on non-permutation cycle exponentials may reproduce the target. No Choi- or diamond-distance bound follows. The proof assumes arbitrary real couplings; a sign-restricted control domain needs a separate result.

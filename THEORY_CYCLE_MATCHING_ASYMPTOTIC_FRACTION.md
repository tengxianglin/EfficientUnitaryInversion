# Asymptotic scarcity of individually reachable matching atoms

Date: 2026-11-30. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7) and [the exact odd-half cycle reachability theorem](THEORY_CYCLE_MATCHING_EXACT_REACHABILITY_EVEN_N_ODD.md).

## Theorem

Let (N=2n) with odd (nge 3). Among the ((2n-1)!!) fixed-point-free perfect matchings of the (2n)-cycle, exactly

\[
B_n=2^{n+1}-n^2-2
\]

are individually reachable as signed matching atoms (P_M D=e^{A_{2n}(c)}) by a real nearest-neighbour cycle generator (zero couplings allowed). Consequently their exact fraction is

\[
f_n=\frac{2^{n+1}-n^2-2}{(2n-1)!!}.
\]

Moreover,

\[
\boxed{f_n < 2\left(\frac{4}{n+1}\right)^n}
\tag{1}
\]

and therefore (f_n^{1/n}	o0). Thus the individually reachable matching atoms are superexponentially sparse in the uniform perfect-matching ensemble.

### Proof

The exact reachability classification and count (B_n) are proved in
`THEORY_CYCLE_MATCHING_EXACT_REACHABILITY_EVEN_N_ODD.md`. It remains only to bound the denominator. Since

\[
(2n-1)!!=\frac{(2n)!}{2^n n!}
 =\frac{(n+1)(n+2)\cdots(2n)}{2^n},
\]

each of the (n) factors in the numerator is at least (n+1), so

\[
(2n-1)!!\ge\left(\frac{n+1}{2}\right)^n.
\]

Because (B_n<2^{n+1}),

\[
f_n<\frac{2^{n+1}}{((n+1)/2)^n}
 =2\left(\frac{4}{n+1}\right)^n,
\]

which is (1). Taking (n)-th roots gives

\[
0le f_n^{1/n}le 2^{1/n}\frac{4}{n+1}\longrightarrow0.
\]
\(□\)

## N=42 exact consequence

For (n=21), the exact count is (B_{21}=4,193,861), while

\[
(41)!!=13,113,070,457,687,988,603,440,625,
\]

so

\[
f_{21}=\frac{12,227}{38,230,526,115,708,421,584,375}
\approx3.1982295935435966\times10^{-19}.
\]

The elementary upper bound (1) is

\[
f_{21}<2(2/11)^{21}\approx
3.8386\times10^{-16}.
\]

The exact fraction is substantially smaller than this simple analytic envelope; the envelope is included to make the asymptotic statement independent of the large-integer evaluation.

## Interpretation and scope

This theorem quantifies the exact matching-only obstruction: a uniformly random perfect matching is overwhelmingly unlikely to be an individually reachable signed cycle atom as (n) grows. Together with the same-parity second-order gap in the reachability theorem, it rules out any matching-only realization of the balanced-slice target and lower-bounds the matching-index total-variation distance.

It **does not** imply that the balanced-slice target lies outside the convex hull or closed convex hull of the full continuous family ({ e^{A_{2n}(c)} : c\in\mathbb R^{2n}}). The N=4, N=6, N=10, N=12, and N=14 constructions already show why non-monomial physical exponentials cannot be discarded. No Choi trace-distance or channel diamond-distance statement follows.

## Reproducibility

`verify_cycle_matching_asymptotic_fraction.py` recomputes (B_n), ((2n-1)!!), the exact N=42 fraction, and the rational bound (1) with Python integers and `fractions.Fraction`. It also checks the limit-envelope inequality for every odd (n) from 3 through 101.

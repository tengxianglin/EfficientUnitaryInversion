# Manuscript audit addendum — Run 79 (2026-11-29)

## Selected scientific issue

Continue Issue #7's physical reachability / balanced-slice moment problem. The current finite-pool duals have already been shown to admit continuous pricing escapes, so this run advances a different tool: exact local pricing of one degree-eight harmonic coordinate on the full physical cycle family.

## New result: degree-eight local pricing oracle

For every real 42-cycle coupling vector, \(Q(c)=e^{A(c)}D\) is a symmetric involution with 21 eigenvalues of each sign. The balanced-slice harmonic projector at degree eight therefore admits a local formula on any fixed eight-set \(S\):
\[
\begin{aligned}
W_{S,8}(Q)={}&\det Q_{S,S}
+\frac1{29}\sum_{K\subset S,\,|K|=6}\det Q_{K,K}
+\frac3{899}\sum_{K\subset S,\,|K|=4}\det Q_{K,K}\\
&+\frac5{9889}\sum_{K\subset S,\,|K|=2}\det Q_{K,K}
+\frac1{9889}.
\end{aligned}
\]
This equals the degree-eight harmonic projection coordinate
\[
\sum_{|J|=8}(P_8e_S)_J\det Q_{J,J}.
\]
Only 128 terms including the constant are needed, versus \(\binom{42}{8}=118,030,185\) global degree-eight coordinates.

The exact constants are:
- projector diagonal / squared coefficient norm: \(27/35\);
- harmonic Gram eigenvalue: \(740884480/585062907\);
- witness variance: \(190513152/195020969\);
- chi-square multiplier: \(195020969/190513152\);
- exact balanced-slice witness mean: zero.

The local identity is proved for every real symmetric involution with signature \((21,21)\), not only cycle-generated matrices. In particular, each balanced sign vector \(x\) is represented by \(Q_x=\operatorname{diag}(x)\); this closes the pointwise-observable step needed for the total-variation inequality.

A pointwise character bound gives
\[
\|W_{S,8}\|_\infty\le \frac{21888}{9889},
\]
and hence the program-label TV inequality
\[
\operatorname{TV}(q,u)\ge
\frac{9889}{43776}|\mathbb E_qW_{S,8}|.
\]

## Frozen-candidate Arb evaluation

The 256-bit Arb verifier evaluates six pairwise distinct \(D_{42}\)-orbits on the frozen 37-base / 74-labelled, strictly-positive period-two candidate. The exact input hashes are:
- atoms: 948ee6542ae8f358bae27614d7124acfd7d1c5db9bcbaf2db787449253a8cb0d;
- weights: 53144e15c92afa65a60e568499608ba30e2c25f645a4804414afde9de088fffd.

The strongest of the six probes is
\[
S=(0,5,10,15,20,25,30,35).
\]
Arb certifies
\[
\mathbb E_qW_{S,8}
\in[0.0002994816103346599145730433335151977760143874411433979275299029863706762
\pm5.96\times10^{-74}],
\]
so the candidate-specific bounds are
\[
\chi^2(q\Vert u)\ge
[9.18114120785331886377069622924546586825893623221380473756901989081516\times10^{-8}
\pm4.48\times10^{-77}],
\]
and
\[
\operatorname{TV}(q,u)\ge
[6.76529067205649647115502906874038470167735152930158558420872311819174\times10^{-5}
\pm3.27\times10^{-74}].
\]
All six probe expectations exclude zero; the complete intervals are in the machine certificate.

A separate exact-decimal positive period-two atom, \(a=39.15034445617456\), \(b=177.0312735932429\), has the opposite sign. Its two one-site-related witness intervals are \(-0.00352300406350795596\ldots\) and \(-0.00389590904533430999\ldots\); the equal-weight orbit average is
\[
[-0.00370945655442113297501383470398643\pm4.14\times10^{-74}].
\]
The escape decimals were discovered, not proved, by a binary64 search: 250 log-uniform probes on \(10^{-2}\le a,b\le10^2\), followed by SciPy differential evolution on \((\log_{10}a,\log_{10}b)\in[-3,3]^2\) with seeds 20261129, 20261130, 20261201, 20261202, population factor 12, 50 iterations, tolerance \(10^{-8}\), and Nelder–Mead polishing. The discovery procedure is not part of the proof; the frozen decimals are independently certified by 256-bit Arb.

The candidate law and this two-atom orbit can cancel the selected degree-eight coordinate with escape-orbit weight
\[
\lambda\in[0.07470347459272997647773746445660\pm5.66\times10^{-71}]\subset(0,1).
\]
This explicitly shows that the selected degree-eight coordinate takes both signs on the strictly-positive physical family. The two-component mixture cancels only this coordinate and does not preserve the other moments.

This is a rigorous discrepancy certificate for the frozen candidate law and a certified opposite-sign physical pricing witness. It is not a global physical-family separator, not a full degree-eight design, and not a solution or no-go theorem for Issue #7.

## Exact regression and reproducibility

The standard-library rational regression was extended to check the direct \(\binom{N}{8}\)-minor sum against the compact formula at \((N,m)=(16,8)\) and \((18,8)\). It also checks the N=42 degree-eight coefficients, target centering, Gram eigenvalue, projector norm, and variance exactly.

Evidence:
- Theory: [THEORY_N42_EIGHTH_HARMONIC_LOCAL_PRICING.md](THEORY_N42_EIGHTH_HARMONIC_LOCAL_PRICING.md)
- Exact regression: [verify_harmonic_coordinate_pricing.py](verify_harmonic_coordinate_pricing.py)
- Arb verifier: [verify_n42_eighth_harmonic_local_pricing_arb.py](verify_n42_eighth_harmonic_local_pricing_arb.py)
- Machine certificate: [n42_eighth_harmonic_local_pricing_arb.json](evidence/n42_eighth_harmonic_local_pricing_arb.json)
- Exact coefficient certificate: [n42_harmonic_coordinate_pricing_exact.json](evidence/n42_harmonic_coordinate_pricing_exact.json)
- Final Arb workflow including the opposite-sign escape: [46170851410 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46170851410)
- Exact regression workflow: [46169671090 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46169671090)

The Arb workflow used Python 3.11 and pinned python-flint==0.9.0; compilation, exact-input hash checks, six-probe interval evaluation, opposite-sign positive-cycle escape certification, deterministic evidence commit, and artifact upload passed.

## Literature boundary

The slice-harmonic decomposition and down-operator framework are established mathematics, not claimed as new. The theory note cites Filmus–Mossel (CCC 2016, DOI 10.4230/LIPIcs.CCC.2016.16) and Filmus–Kindler–Mossel–Wimmer (DOI 10.1145/3186590). The EUI-specific step is the resolvent/principal-minor compression of one harmonic coordinate to the minors inside \(S\), followed by the N=42 cycle-involution specialization and Arb-certified evaluation.

## Repository and manuscript audit

The final theory note and scientific evidence were checked at main HEAD 39643abac71657388d2755aa9746463be38608f0. Recent commits, open Issues #7/#5/#6/#3, relevant Issue #7 comments, theory notes, evidence, scripts, and workflows were reviewed. The recursive tree still contains no editable .tex, .bib, or standalone supplementary source; this run updates theory/evidence/audit material, not the formal manuscript.

## Remaining blockers and next action

- The full physical convex-hull membership question remains open.
- The frozen 37-base candidate is not a complete quartic or degree-eight design.
- The six degree-eight probes do not cover all \(D_{42}\)-orbits.
- No Choi trace-distance / diamond-norm bridge is established.

Next highest-value action: use the opposite-sign degree-eight atom as a column-generation seed, search for a small set of additional positive/negative-holonomy columns whose lower-order and quartic projections allow a strictly-positive reweighting, then certify the augmented system with Arb. Cancellation of one harmonic coordinate alone is not a solution.

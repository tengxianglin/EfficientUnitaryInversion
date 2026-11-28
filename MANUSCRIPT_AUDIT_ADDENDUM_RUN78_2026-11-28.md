# Manuscript audit addendum — Run 78

Date: 2026-11-28. Repository: tengxianglin/EfficientUnitaryInversion.

## State inspected

- Default branch: \`main\`; Run 77 HEAD before this run: \`5a2032fc87bc349c29b7e34c93a56d5d9cfe6b96\`.
- Rechecked recent commits, open Issues #7, #5, #6, and #3, and Issue #7 comments through Run 77.
- Read the Run 74 frozen 30-seed input, its 256-bit Arb verifier and theory note; the Run 76 D42 orbit reduction; and the Run 77 Z2 holonomy theorem and audit.
- Rechecked README and repository search for manuscript TeX commands and supplementary-material references. The repository still has no editable \`.tex\`/\`.bib\` manuscript or separately versioned supplementary source. The public preprint is not modified by this run.

## Selection

Issue #7 remains the highest-leverage scientific question: complete balanced-slice even-principal-minor membership in the closed convex hull of the fixed 42-cycle exponential family with real couplings.

Run 77 proved that the real-coupling family has two full-support gauge sectors. The Run 74 constructive support has 30 positive-holonomy seed orbits and two quartic misses. The smallest decisive next experiment was to add the canonical negative-holonomy partner of every one of those 30 seeds and test whether the 60-column pool can close the missing quartic coordinates while preserving all pair moments.

## Run 78 — certified finite-pool obstruction after adding negative holonomy

For each of the 30 frozen Run 74 coupling vectors \(c\), the added partner is
\[
c^-=(c_0,\ldots,c_{40},-c_{41}),
\]
which has canonical negative holonomy. The resulting pool has 30 positive and 30 negative cyclic seed-orbit columns, spanning 1,480 distinct physical coupling atoms after cyclic expansion.

A 26-coordinate projection was fixed:
- all 21 cyclic pair-distance moments, target \(-1/41\);
- five quartic orbit moments with representatives
  \[
  (0,2,4,6),\ (0,10,20,30),\ (0,2,21,23),\
  (0,3,18,21),\ (0,1,6,7),
  \]
  each with target \(1/533\).

All five quartic cyclic orbits are also D42 orbits; the verifier checks the set equality of the cyclic and dihedral orbits exactly.

A frozen rational dual \(z\in\mathbb Q^{26}\) has exact \(\|z\|_1=1\). The 128-bit Arb verifier reconstructs all 60 columns from the exact decimal coupling inputs and certifies, separately for every positive- and negative-holonomy column,
\[
z\cdot(\Phi_j-t)>\frac{17}{10000}.
\]
The column with smallest midpoint has interval
\[
[0.001723729608275550359511625043724636
\ \pm 4.16\times10^{-37}],
\]
and the negative-sector column with smallest midpoint has interval
\[
[0.00172372960828507217511115639682
\ \pm 3.68\times10^{-33}].
\]
The theorem uses the common rational floor \(17/10000=0.0017\), not a claim that either midpoint-ranked column is a rigorously identified global minimum.

For any probability mixture \(w\) of the 60 columns,
\[
z\cdot\left(\sum_jw_j\Phi_j-t\right)>\frac{17}{10000}.
\]
Since \(\|z\|_1=1\), this implies
\[
\left\|\sum_jw_j\Phi_j-t\right\|_\infty>\frac{17}{10000}.
\]

This is a rigorous finite-pool minimax obstruction. It proves that adding only the 30 canonical negative-holonomy seam-flipped variants to the Run 74 seed family cannot match even the selected 26-coordinate target projection. It is not a separator for other coupling magnitudes or for the continuous physical family.

## Verification and commits

- Theory: \`THEORY_N42_MIXED_HOLONOMY_60_SEED_DUAL.md\`.
- Verifier: \`verify_n42_mixed_holonomy_60_seed_dual_arb.py\`.
- Machine certificate: \`evidence/n42_mixed_holonomy_60_seed_dual_arb.json\`.
- Workflow: \`eui-n42-mixed-holonomy-60-seed-dual.yml\`.
- Workflow [46156540733 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46156540733).
- Workflow log confirms Python 3.11, pinned \`python-flint==0.9.0\`, successful compilation, all 60 Arb inequalities, deterministic evidence commit, and artifact upload.
- Verifier/workflow setup commits: \`e172cf7b90347b24fe37ffe44782ccfd3b826d53\`, \`0a631688a43c73326914d7e818cf079185e4ea8c\`.
- Arb evidence commit: \`815cf63cbb52ac1f3b5f57f672e490b6ae15f5da\`.
- Frozen input SHA256: \`0cd5ef51956846a610741f846b9fd77795c6dfe883b6754aeffc522cdbea4a58\`.

## Next highest-value action

Do not spend more effort on this 60-column pool. Generate new negative-holonomy magnitudes rather than seam-flipping existing positive seeds. Use a D42-canonical candidate generator, preserve the 21 pair constraints, and add all 1,440 quartic D42 orbit coordinates (with the Run 75 aggregate redundancy removed). Any finite-pool dual should be priced on both holonomy sectors; any global claim still requires a proof over the two continuous orthants.


## Additional Run 78 pricing audit — the finite-pool dual is not global

A deterministic binary64 discovery search (240 candidates per sector, using uniform/log-uniform/correlated log-uniform coupling profiles) found one exact-decimal escape point in each continuous holonomy sector. These points were frozen in \`evidence/n42_mixed_holonomy_dual_escape_witnesses.json\` and independently reconstructed with 128-bit Arb by the same verifier.

The certified dual scores are:
\[
\begin{aligned}
z\cdot(\Phi(c_+)-t)
&\in[-0.017222950091643667207834779162584432\\
&\qquad\pm 7.80\times10^{-37}]<-\frac1{1000},\\
z\cdot(\Phi(c_-)-t)
&\in[-0.03136403541520560833124027277213892\\
&\qquad\pm 5.01\times10^{-36}]<-\frac1{1000}.
\end{aligned}
\]
Here \(c_+\) is strictly positive and \(c_-\) has its first 41 couplings positive and final seam negative. Both are primitive period 42.

Therefore the Run 78 rational dual is a valid separator for the frozen 60-column pool but is explicitly **not** a global separator on either continuous sector. This is a useful exact pricing counterexample, not evidence of target feasibility.

Updated CI: [46156871745 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46156871745), with the updated workflow watching the frozen escape-witness input.

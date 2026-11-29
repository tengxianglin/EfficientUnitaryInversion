# Manuscript audit addendum — Run 86 (2026-11-29)

## Selected issue

Continued Issue #7, the physical closed-convex-hull question. Run 85 supplied a 48-base / 96-labelled strictly-positive period-two partial ensemble matching 30 independent pair features, eleven complete quartic (D_{42})-orbits, and six degree-eight harmonic probes. Its complete quartic audit identified (I_{12}=(0,4,12,32)) as the closest strict mismatch.

## A. Exact same-support reweighting obstruction

The Run-85 48-by-48 exact-real defining matrix has determinant interval
\[
[2.0720624754837657975\ldots\times10^{-67}\pm2.58\times10^{-201}],
\]
which excludes zero. Therefore its 48 defining equations determine a unique real weight vector. The unique Arb-certified vector has all weights strictly positive.

For (I_{12}=(0,4,12,32)), orbit size 84, the unique vector gives
\[
\mathbb E\det Q_{I_{12},I_{12}}-1/533
\in[-2.9385872957820168940960508536729786\ldots\times10^{-7}
\pm6.48\times10^{-130}].
\]
The interval excludes zero.

**Theorem (same-support no-reweighting).** No real reweighting of the 48 frozen translation-paired atom orbits can preserve the 48 Run-85 defining equations and match (I_{12}). Nonsingularity forces the unique old weights, and their (I_{12}) residual is nonzero. This excludes nonnegative reweighting and support deletion as well. Any law on the 96 labels matching the full translation-invariant target can first be averaged with its one-site translate inside the same support, reducing to the paired-orbit weights covered by this argument.

This is a finite-support result, not a no-go for a different or larger support or the continuous physical family.

Evidence:
- `THEORY_N42_RUN85_SAME_SUPPORT_REWEIGHTING_NO_GO.md`
- `verify_n42_run85_same_support_reweighting_no_go_arb.py`
- `evidence/n42_run85_same_support_reweighting_no_go_arb.json`
- [Workflow 46207482294 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46207482294)

## B. A genuinely new atom orbit yields a twelfth quartic constraint

Following the no-reweighting theorem, the next discovery added new candidate columns instead of re-solving the old support. The new constraint is the full (D_{42})-orbit of (I_{12}).

Discovery:
- 150,000 new log-uniform candidate columns (three 50,000-column pools);
- NumPy 2.3.5, SciPy 1.17.0;
- seeds 2026112940, 2026112941, 2026112942; all three succeeded;
- selected seed 2026112940;
- 49 base atoms / 98 labels;
- binary64 scaled equality residual (4.16\times10^{-17});
- discovery minimum weight (7.94\times10^{-7});
- condition number approximately 78,452.

These are discovery-only diagnostics.

## C. Independent 512-bit Arb certification

The exact-real verifier reconstructs the moment matrix from the frozen decimal coupling strings and certifies:

- (49\times49) determinant interval
  [
  [-3.0452885955599315763873686565399844\ldots\times10^{-66}
  \pm2.45\times10^{-200}],
  ]
  excluding zero;
- minimum exact-real weight
  [
  [7.9433610604210728548484633492154489\ldots\times10^{-7}
  \pm5.79\times10^{-135}]>0;
  ]
- weight sum interval contains one;
- all 861 pair coordinates equal (-1/41);
- twelve complete quartic (D_{42})-orbits, 777 coordinates, equal (1/533);
- all six degree-eight harmonic probes have zero expectation;
- all 98 physical labels have strictly-positive couplings.

## D. Complete quartic audit

The new measure was independently evaluated on all 1,440 quartic (D_{42})-orbits / 111,930 four-subsets at 512-bit Arb precision:

- 12 residual intervals contain zero, exactly the defining orbits;
- 1,428 other orbit residuals strictly exclude zero;
- zero nondefining intervals are inconclusive.

The next closest strict miss is
\[
I_{13}=(0,3,8,30),\quad |\mathcal O_{D_{42}}(I_{13})|=84,
\]
\[
\mathbb E\det Q_{I_{13},I_{13}}-1/533
\in[2.9358286353147556635060888140724978616\ldots\times10^{-7}
\pm3.25\times10^{-129}].
\]
The largest strict mismatch is represented by ((0,2,20,24)), with residual approximately (+0.0056210913468554862).

## Repository and reproducibility

Added the twelve-quartic discovery, exact-real verifier, full quartic verifier, CI workflow, theory note, and this addendum. The same-support theorem has its own Arb verifier and CI workflow.

- [Twelve-quartic theory note](THEORY_N42_PERIOD_TWO_TWELVE_QUARTIC_SIX_DEGREE8_PARTIAL_ENSEMBLE.md)
- [Frozen 49-atom support](evidence/n42_period_two_twelve_quartic_six_degree8_atoms.json)
- [Discovery diagnostics](evidence/n42_period_two_twelve_quartic_six_degree8_discovery.json)
- [512-bit Arb certificate](evidence/n42_period_two_twelve_quartic_six_degree8_ensemble_arb.json)
- [Full 1,440-orbit audit](evidence/n42_period_two_twelve_quartic_six_degree8_all_quartics_arb.json)
- [Workflow 46207637318 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46207637318)
- Same-support workflow [46207482294 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46207482294)

Evidence commit for the 12-orbit support and certificates: `f3bffde1c54d2b79fc24f7cf0eda70127152e6d4`.

## Scope and next action

The result is a strictly-positive exact-real **partial** ensemble, not a complete quartic design. It does not establish full even-moment feasibility, exclude another period-two support, or provide a global separator for the real cycle family. It also gives no Choi/diamond guarantee.

The next orbit to impose is (I_{13}=(0,3,8,30)). The Run-86 same-support theorem shows why the next support must contain at least one new translation-paired atom orbit. Start from the frozen 49-atom support, generate new columns, and independently certify any new candidate before interpreting its full quartic audit.


## E. Optimal fourth-order harmonic certificate for the Run-86 measure

Because all 861 pair moments match exactly, the complete quartic residual vector lies in the balanced-slice fourth harmonic subspace \(\ker D_4\). The exact balanced-slice quartic Gram eigenvalue is
\[
\lambda_4=\frac{21888}{19721}.
\]
The verifier recomputed all 1,440 quartic orbit residuals, checked all 11,480 fourth-to-third down relations, and evaluated the orbit-size-weighted residual norm. It certifies
\[
\|\delta_4\|_2^2
\in[0.0826285897322392235289827237597407220\ldots
\pm7.47\times10^{-127}],
\]
hence the optimal Cauchy--Schwarz lower bound obtainable from all fourth-order characters:
\[
\boxed{
\chi^2(q\Vert u)\ge
[0.0744480271431601666308053862968679998\ldots
\pm7.65\times10^{-127}].
}
\]
This is the optimal quartic-only bound, not the full chi-square and not a global physical-family obstruction.

The largest residual witness is \(I=(0,2,20,24)\), orbit size 42:
\[
\delta_I\in[0.00562109134685548618619613891934967910\ldots
\pm5.00\times10^{-129}].
\]
Since the corresponding character is bounded by one in absolute value, it gives a candidate-specific complement-folded program-label bound
\[
\operatorname{TV}(q,u)\ge
[0.00281054567342774309309806945967483955\ldots
\pm2.51\times10^{-129}].
\]
The associated Plucker frame-potential lower bound is
\[
[7.98463396944082924826708002036577135\ldots
\pm3.95\times10^{-138}].
\]

This TV statement concerns the program-label distribution only. No Choi trace-distance or diamond-distance guarantee follows.

Evidence:
- [Optimal quartic theory note](THEORY_N42_RUN86_OPTIMAL_QUARTIC_HARMONIC_BOUND.md)
- [Arb verifier](verify_n42_run86_optimal_quartic_chi_square_arb.py)
- [Machine certificate](evidence/n42_run86_optimal_quartic_chi_square_arb.json)
- [Workflow 46207861543 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46207861543)

## Updated next action

The next quartic orbit remains \(I_{13}=(0,3,8,30)\). However, the more important strategic next step is to use the complete quartic residual vector and its harmonic decomposition for a batch/column-generation step, rather than continue treating each orbit as an isolated scalar constraint. The 12-orbit support remains partial; the full physical convex-hull question is open.

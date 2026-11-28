# Manuscript and research audit — Run 82/83 (2026-11-29)

## Repository and issue inspection

- Selected unresolved scientific track: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), physical closed-convex-hull reachability for the N=42 cycle family.
- Inspected the current main branch, recent commits, open Issues #7/#5/#6/#3, the complete Issue #7 discussion through Run 81, README, theory notes, Run-81 audit, frozen Run-80/81 supports, new eight-/nine-quartic discovery scripts, Arb verifiers, evidence, and Actions workflows.
- The recursive repository tree contains no editable `.tex`, `.bib`, `.bbl`, or separate supplementary source. The formal manuscript was therefore not edited. The Appendix-B normalization issue remains separately tracked in Issue #6.
- Pre-run scientific frontier: Run 81's seven-quartic reweighted support had been audited over all 1,440 quartic D42 orbits; the closest strict miss was (0,6,17,31).

## Run 82 — complete quartic audit of the eight-orbit ensemble

### Scope correction

The eight-orbit verifier's descriptive scope string incorrectly said 483 quartic coordinates. The actual orbit sizes sum to 441:
`42+84+42+42+21+84+84+42=441`.
The machine field already reported 441. The verifier text was corrected to 441, and the full audit independently checks the orbit-size sum against all 111,930 four-subsets.

### Certified full-quartic result

For the exact-real 45-base / 90-labelled strictly-positive period-two ensemble:

- 512-bit Arb determinant interval:
  `[-1.550211444015855302530476004759451426191962810812161146801817944610957935537548490146660533279511882078719748622409321947470265776561387e-61 +/- 3.15e-197]`, excluding zero.
- Minimum exact-real weight:
  `[0.0007374249535448633064524408472231183679095121183812543999614479673761735255709399567488591357061305825463605328759921807217531936397 +/- 4.01e-134]`, strictly positive.
- All 861 pair coordinates were interval-verified.
- All 1,440 D42 quartic orbits / 111,930 four-subsets were audited. The eight defining orbits cover 441 coordinates.
- Exactly eight orbit residual intervals contain zero (the defining orbits); 1,432 strictly exclude zero; zero nondefining orbits are ambiguous at 512 bits.
- Closest strict miss: representative (0,6,13,30), orbit size 84,
  `[4.25354742923917166383925967783054575613988994567576838145413720805205248686438075670227305113250218789191343839606027769768348e-7 +/- 4.59e-133]`.
- Largest strict miss: representative (0,1,4,5), orbit size 42,
  `[0.00601216361186257200322483398131630694559345359783171927942697216981688603243706184500541750029541460559877166215844086401905610726 +/- 5.00e-132]`.

The ensemble is D42-invariant by one-site symmetrization of every period-two atom, so one representative per D42 orbit suffices. The full audit does not imply feasibility or infeasibility for other period-two measures or the full real cycle family.

### Evidence

- [Full-quartic Arb verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n42_period_two_eight_quartic_six_degree8_all_quartics_arb.py)
- [Full-quartic certificate](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n42_period_two_eight_quartic_six_degree8_all_quartics_arb.json)
- [Workflow 46179642354 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46179642354)
- Evidence commit: `0425a836d5df758cf72a826c2dad29cbe45924f9`.

The first audit workflow attempt failed only in its evidence-commit step because the preceding verifier had regenerated a tracked certificate while the job attempted `git pull --rebase`. The workflow was corrected to synchronize before verification and stage both generated evidence files. The rerun passed every step.

## Run 83 — ninth quartic orbit added by positive period-two column discovery

The Run-82 closest strict miss, (0,6,13,30), was added as the ninth quartic D42-orbit equation. A deterministic discovery used NumPy 2.3.5 / SciPy 1.17.0, seed 2026112903, and 50,000 log-uniform positive period-two candidates over `[10^-2,10^2.7]^2`.

Discovery-only values:
- support size: 46 base atoms;
- minimum/maximum HiGHS weights: 0.00041720295244716333 / 0.07379827012445925;
- maximum scaled equality residual: 4.440892098500626e-16.

The independent 512-bit Arb verifier then certified the exact-real solution:

- 46 base atoms and 92 physical atoms after one-site symmetrization; all couplings strictly positive.
- Moment-matrix determinant:
  `[8.614693064362218419889599738700473656508649887395636727232502673766217582600118405224266375443992109463128041089322462364450179349789502e-64 +/- 6.63e-200]`, excluding zero.
- Minimum exact-real weight:
  `[0.0004172029524253617741501257997504193550794491756937107294802050410678807477829483151410021452414842721401371144862958134915803718919767 +/- 3.79e-137]`, strictly positive.
- All 861 pair coordinates pass.
- Nine complete quartic D42 orbits / 525 coordinates pass.
- Six degree-eight harmonic D42 probe expectations contain zero.

## Run 83 follow-up — complete quartic audit of the nine-orbit ensemble

At 512-bit Arb precision:

- all 1,440 D42 quartic orbits / 111,930 four-subsets were evaluated;
- exactly nine orbit residual intervals contain zero (the nine defining orbits);
- 1,431 strictly exclude zero;
- zero nondefining intervals are ambiguous.

The next closest strict miss is (0,1,10,12), orbit size 84:
`[1.11657034058243244382879777951530315401436456752170833656555037207784552270513557778209732086017006197718904723077777766237033e-7 +/- 3.97e-133]`.

The largest strict miss remains (0,1,4,5), orbit size 42:
`[0.005917351334914322860926171671849219843485179118792643891687555287009522538646971698857311034682440202638894424246169352984604658357 +/- 5.36e-133]`.

### Evidence

- [Nine-quartic discovery](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/discover_n42_period_two_nine_quartic_six_degree8_ensemble.py)
- [Nine-quartic Arb verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n42_period_two_nine_quartic_six_degree8_ensemble_arb.py)
- [Frozen 46-atom support](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n42_period_two_nine_quartic_six_degree8_atoms.json)
- [Exact-real certificate](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n42_period_two_nine_quartic_six_degree8_ensemble_arb.json)
- [Full-quartic verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n42_period_two_nine_quartic_six_degree8_all_quartics_arb.py)
- [Full-quartic certificate](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n42_period_two_nine_quartic_six_degree8_all_quartics_arb.json)
- [Discovery/Arb workflow 46179927477 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46179927477)
- [Full-quartic workflow 46180065087 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46180065087)
- Evidence commit for the exact-real nine-quartic ensemble: `8e941f1e09ca654ef4be1c9b811420230ae14de6`.
- Full-quartic evidence commit: `f47cc761fef83ef933813a2a307d8633b5cff5c5`.

## Scope and blockers

- This is a sequence of exact-real positive *partial* ensembles in the strictly-positive period-two subfamily.
- The nine-orbit ensemble still misses 1,431 quartic D42 orbits; it is not a complete quartic ensemble.
- No complete degree-eight moment family or all-even-moment ensemble has been certified.
- No global separator over all real cycle couplings has been proved.
- No operational theorem converts these moment discrepancies into Choi trace-distance or diamond-distance bounds.
- The formal TeX/BibTeX/supplementary source remains absent from this repository.

## Next highest-value action

Use the newly certified closest miss (0,1,10,12) as the tenth quartic constraint, but improve the search beyond blind support growth if possible: compare deterministic candidate generation, rank/conditioning of the 46-column moment matrix, and local sensitivity of the exact-real weights. Then independently Arb-certify the new support and rerun the complete 1,440-orbit audit. Keep every finite-support result explicitly separate from the unresolved full-family convex-hull question.

# Manuscript audit addendum — Run 84 (2026-11-29)

## Selected issue

Continued Issue #7: determine whether the balanced-slice target can be reached by the fixed 42-cycle physical family. Run 83's complete quartic audit identified the next closest mismatch \((0,1,10,12)\). This run added that full \(D_{42}\) quartic orbit and independently audited the resulting measure against every quartic orbit.

## Discovery and support selection

The warm start was the frozen Run-83 46-base-atom / nine-quartic support and its successful full-quartic Arb audit. Three deterministic candidate pools of 50,000 log-uniform positive period-two couplings each were screened (150,000 candidate columns total). A 47-column support was selected by minimizing the maximum central finite-difference sensitivity of the linear weights to log-coupling perturbations among the three screened supports.

Selected seed: 2026112915. Discovery-only diagnostics:

- 47 base atoms, 20 inherited from the 46-atom warm start and 27 new columns;
- minimum binary64 weight \(3.2227728400134565\times10^{-4}\);
- maximum binary64 weight \(8.158504100439147\times10^{-2}\);
- 2-norm condition number \(3.482224559928243\times10^4\);
- maximum finite-difference \(|d w/d\log c|\) \(=59.604851764755\);
- maximum scaled equality residual \(2.0816681711721685\times10^{-17}\).

These values are diagnostics for support selection only. They are not used as proof.

## Exact-real defining-moment certification

The independent 512-bit Arb verifier reconstructed the exact-real weights from the frozen decimal couplings.

- 47 base atoms; 94 labelled physical atoms after one-site symmetrization; all couplings strictly positive.
- \(47\times47\) moment-matrix determinant:
  \[
  [2.9347168440049007920892388557934785851\ldots\times10^{-64}
  \ \pm 7.70\times10^{-199}],
  \]
  which excludes zero.
- Minimum exact-real weight:
  \[
  [0.0003222772840013186416208238650648233\ldots
  \ \pm 2.79\times10^{-132}],
  \]
  strictly positive.
- Weight-sum interval contains one.
- All 861 pair coordinates equal \(-1/41\).
- Ten complete quartic \(D_{42}\)-orbits (609 coordinates) equal \(1/533\).
- Six degree-eight harmonic probe expectations equal zero.

## Full quartic audit

At 512-bit Arb precision, all 1,440 quartic \(D_{42}\)-orbits covering all 111,930 four-subsets were checked.

- Exactly 10 residual intervals contain zero: the ten defining quartic orbits.
- 1,430 other orbit residuals strictly exclude zero.
- Zero nondefining intervals are inconclusive.

Closest strict mismatch:
\[
I=(0,6,14,32),\quad |{\cal O}(I)|=84,
\]
\[
\mathbb E\det Q_{I,I}-1/533
\in[-1.9183453637181496000674961793572528\ldots\times10^{-7}
\pm8.40\times10^{-131}].
\]

Largest strict mismatch:
\[
I=(0,1,12,13),\quad |{\cal O}(I)|=42,
\]
with residual
\[
[0.0050589839136268860056567739063875\ldots
\pm9.15\times10^{-131}].
\]

This is a complete audit of the frozen measure, not a global obstruction for the physical family. The 1,430 strict mismatches do not rule out another physical measure with more support or different couplings.

## Reproducibility and repository changes

- Added the conditioning-aware ten-quartic discovery script.
- Added the ten-quartic 512-bit Arb verifier, including a reusable exact-real reconstruction routine.
- Added the full 1,440-orbit Arb audit.
- Added an independent GitHub Actions workflow.
- CI generated and committed the frozen atom support, discovery record, 512-bit Arb certificate, and full quartic audit certificate.

Successful workflow: [46188377610](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46188377610).

Final evidence files:
- evidence/n42_period_two_ten_quartic_six_degree8_atoms.json
- evidence/n42_period_two_ten_quartic_six_degree8_discovery.json
- evidence/n42_period_two_ten_quartic_six_degree8_ensemble_arb.json
- evidence/n42_period_two_ten_quartic_six_degree8_all_quartics_arb.json

## Remaining blocker and next action

The full physical-family question remains open. This run only constructs a partial moment ensemble and audits its quartic residuals.

The next orbit to impose is the newly certified closest miss \((0,6,14,32)\). A separate binary64 discovery-only trial has found a 48-base-atom support satisfying eleven quartic equations, with minimum floating weight about \(9.93\times10^{-5}\) and a 2-norm condition number about \(4.96\times10^4\). Its approximate full-quartic audit's next closest miss is \((0,6,16,29)\), with residual about \(-4.85\times10^{-7}\). This is **not yet frozen or Arb-certified** and must not be presented as a theorem. The next run should first freeze that support reproducibly, then run the 512-bit defining-moment verifier and all-1,440-orbit audit.

The formal manuscript source is still absent from this repository: a recursive tree inspection found no .tex, .bib, .bbl, .sty, or .cls files. These results are recorded in theory/audit Markdown and machine-readable certificates; no formal TeX manuscript edit is claimed.

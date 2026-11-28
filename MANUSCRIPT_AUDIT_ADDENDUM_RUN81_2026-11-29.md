# Manuscript and research audit — Run 81 (2026-11-29)

## Repository and issue inspection

- Repository: tengxianglin/EfficientUnitaryInversion; default branch main.
- Pre-run HEAD: 2e8486fe4e80ec7e79a6de239b2f251b607bf34e.
- Inspected repository metadata, the latest 12 commits, recursive tree, open Issues #7 and #5, Issue #6, Issue #7 comments through Run 80, Run-80 manuscript audit, Run-80 theory note, frozen support, Arb verifier, discovery script, evidence, and CI workflow.
- The repository contains no editable .tex/.bib manuscript or separate supplementary source. The formal manuscript body was not edited. The existing Appendix B normalization mismatch remains tracked in Issue #6.
- Selected Issue #7: exact physical closed-convex-hull membership remains unresolved; Run 80 supplied a partial positive physical ensemble.

## Selected scientific question

How much of the complete quartic D42 moment system is actually matched by the Run-80 six-quartic/six-degree-eight ensemble, and can its closest missed quartic orbit be added by exact reweighting without changing the physical support?

## Changes

- Added verify_n42_period_two_six_quartic_six_degree8_all_quartics_arb.py.
- Added .github/workflows/eui-n42-run80-full-quartic-audit.yml.
- Added evidence/n42_period_two_six_quartic_six_degree8_all_quartics_arb.json.
- Added verify_n42_run80_seventh_quartic_reweighting_arb.py.
- Added .github/workflows/eui-n42-run80-seventh-quartic-reweighting.yml.
- Added evidence/n42_run80_seventh_quartic_reweighting_arb.json.
- Added THEORY_N42_RUN80_FULL_QUARTIC_AUDIT_AND_SEVENTH_REWEIGHTING.md.

## Verified results

### A. Full quartic audit of the original Run-80 weights

At 256-bit Arb precision, all 1,440 D42 quartic orbits (111,930 quartets) were evaluated. Exactly six residual intervals contain zero; 1,434 strictly exclude zero.

- Closest strict mismatch: (0,1,8,12), orbit size 84, residual midpoint 1.5923818900276079e-8.
- Largest strict mismatch: (0,1,4,5), orbit size 42, residual midpoint 0.00589114129473714.
- Candidate-specific program-label TV lower bound: >0.00294557064736857.
- Candidate-specific chi-square lower bound: >3.47055457545572e-5.

These discrepancy bounds apply only to the original frozen Run-80 weights.

### B. Seventh-quartic reweighting on the same support

Added (0,1,8,12) as a seventh quartic D42-orbit equation. The 44-by-44 exact-real system comprises 30 pair equations, seven quartic equations, six degree-eight harmonic equations, and normalization.

At 512-bit Arb precision:
- determinant interval: [-8.20101864025072759634809826947660009377e-62 +/- 5.75e-196], excluding zero;
- all 44 weights are strictly positive;
- minimum weight interval: [0.0001976992482449651510655275099417873269 +/- 3.75e-137];
- all 861 pair coordinates pass;
- all 399 coordinates in the seven complete quartic D42 orbits pass;
- all six degree-eight harmonic D42 expectations contain zero;
- all 44 defining equations pass.

This is a stronger exact-real positive partial ensemble on the same 88 strictly-positive physical atoms. It is not a full quartic or all-even-moment solution.

## CI and provenance

- Full quartic audit workflow 46177146406: SUCCESS. All job steps passed, including the 1,440-orbit 256-bit Arb audit and evidence commit.
- Seventh-quartic reweighting workflow 46177390108: SUCCESS. All job steps passed, including 512-bit determinant, positivity, 861 pair checks, 399 quartic checks, six degree-eight checks, and evidence commit.
- Commits:
  - 0e04caf27df811ae901139840d0ad05ef5de41c5 — all-quartic audit verifier;
  - 0b4d25d942f889442ba1c03b215a05bb045d2406 — full-audit workflow;
  - 93a06f7bcd68a7a0756464c8808511e2069f1bbe — original Run-80 all-quartic certificate;
  - 105c55a4c79b81faa989caeaaa00d7322723120f — seventh-quartic reweighting verifier;
  - f9aa4aa631faf3fb1553cd4a301d5a13a37f1b46 — reweighting workflow;
  - dea1674529c7eec5762ad5ec1ed84e7bb265d99b — 512-bit reweighting certificate.
- Final observed main HEAD before this documentation update: dea1674529c7eec5762ad5ec1ed84e7bb265d99b.

## Scope and blockers

- The full quartic audit is for the original Run-80 weights; it must not be transferred to the new reweighted ensemble.
- The new ensemble matches seven quartic D42 orbits, not all 1,440.
- No complete degree-eight or all-even-moment ensemble has been certified.
- No global separator over all real cycle couplings exists in the current evidence.
- No moment/program-label-to-Choi/diamond operational theorem has been established.
- No editable manuscript/supplementary source is present.

## Next highest-value action

Run the same 1,440-orbit Arb quartic audit on the newly reweighted 44-atom ensemble. Use its closest strict quartic miss to select the next column-generation constraint, then add genuinely new positive period-two atoms and re-solve with all existing equations retained. Do not infer family-wide infeasibility from any fixed-support failure.

# EUI research audit — Run 94 (2026-11-29)

## Repository and issue selection

Inspected the current main tree, recent commits, open Issues #7/#5/#6/#3, Issue #7's latest discussion, the N=12 exact ensemble, the N=14 incidence reduction and candidate-dual escape, the N=42 incidence audit, and the manuscript/source-file inventory.

Initial head for this run: `75de7b1ec2961240d3825174ea5d687aa8fe7170`.

The N=12 full physical ensemble was already certified. N=14 was the smallest unresolved even size: its 84-coordinate D14 system was known, but the 30,000-column finite-pool LP was only discovery and its candidate dual had already been escaped by a strictly-positive physical point. Issue #7 remained the highest-leverage track.

## New result — complete N=14 physical convex-hull membership

A structured discovery search restricted base atoms to reflection-symmetric 13-site path couplings
\[
c=(10^{-6},a_1,a_2,a_3,a_4,a_5,a_6,a_6,a_5,a_4,a_3,a_2,a_1,10^{-6}),
\]
with all six path parameters positive.

A 10,000-column mixed-distribution pool plus three continuous-pricing cuts produced a binary64 phase-I solution with zero displayed residual and 85-atom support. This was candidate discovery only. The 85 six-parameter rows were rounded to 12 decimal places and frozen as exact rational decimals in `evidence/n14_positive_cycle_ensemble_path_atoms.json`.

The independent 512-bit Arb verifier then recomputed all 85 cycle exponentials from those exact rationals and defined the exact-real weights as the unique solution of the square 85-by-85 system consisting of normalization, six pair, 31 free quartic, and 47 free sixth-order D14 orbit coordinates.

### Certified facts

- 85 base physical atoms; every one of the 14 couplings is strictly positive, with minimum (10^{-6}).
- D14 symmetrization uses 28 physical images per base atom, 2,380 labelled images counting multiplicity.
- The moment-matrix determinant interval is
  \[
  [-1.6370867359159495\ldots\times10^{-91}\ \pm\ 9.72\times10^{-235}],
  \]
  and therefore excludes zero.
- Every exact-real weight is strictly positive. The minimum weight interval is
  \[
  [5.10464389769179817\ldots\times10^{-5}\ \pm\ 1.83\times10^{-148}].
  \]
- The weight-sum interval encloses one.
- All seven pair-orbit residuals, all 31 selected quartic residuals, and all 47 selected sixth-order residuals contain zero.
- Every base atom is independently checked to be a non-monomial physical exponential.
- The exact D14 incidence matrices have ranks 16 and 79, with pivot determinants
  [
  1141874799573399574151168
  ]
  and
  [
  100613940097058354863175909058512366666248160228373131133430068821637477820014681835154153565747948520426757231571486769932140544.
  ]
  Target incidence consistency and (det Q=-1) complementarity lift the selected coordinates to all 7 pair, 47 quartic, 126 sixth-order, and higher complementary orbit averages.

Thus the D14-symmetrized measure matches all 8,192 even-subset principal-minor coordinates. This proves complete N=14 physical convex-hull membership for the stated real cycle-exponential family. It does not prove a general-even-N theorem.

## Changes

- Added `evidence/n14_positive_cycle_ensemble_path_atoms.json`.
- Added `verify_n14_positive_cycle_ensemble.py`.
- Added `evidence/n14_positive_cycle_ensemble_arb.json` (generated and committed by CI).
- Added `THEORY_PHYSICAL_CYCLE_ENSEMBLE_N14.md`.
- Added `.github/workflows/eui-n14-positive-cycle-ensemble.yml`.

The first CI attempt, workflow 46266623357, exposed a verifier basis-ordering mismatch: the new code sorted orbit representatives lexicographically, while the frozen N14 discovery coordinates use integer bit-mask ordering. The verifier was corrected to reproduce the repository's exact mask ordering; this was a reproducibility/implementation issue, not a failure of the candidate ensemble.

## Verification

- [Workflow 46266713760 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46266713760): exact D14 incidence verification, 512-bit Arb moment matrix, strict weight positivity, all selected residuals, and machine evidence.
- [Workflow 46266866701 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46266866701): repeated verification after the theory note was added.
- Frozen input SHA-256: `5abae65dbf86bd512ec9ff0562b5525a8d7e55922518d90f626ec920cb71f2b7`.
- Evidence commit: `8597889297e1ed37d4d16c40495cac10104ebc8d`.
- Theory note commit: `03a4c6c70ceb87877cad5d3bfc7df693602802f2`.

## Current frontier and blockers

Solved constructively at N=4, 6, 8, 10, 12, and now 14. The N=14 candidate-dual escape is superseded as a membership question by the positive ensemble; it remains a valid warning that finite-pool duals are not global separators.

Still open:
- N=42 complete physical convex-hull membership or a global separator.
- A rigorous operational bridge from the program-mass/principal-minor statement to Choi trace distance or channel diamond distance.
- A scalable general-even-N construction.
- Formal manuscript/supplementary source: the repository tree still contains no `.tex`, `.bib`, `.bbl`, or PDF source/artifact, so no formal paper text was edited.

## Next highest-value action

Advance to N=16 with the same disciplined sequence: derive the exact D16 orbit-incidence coordinate basis (paying special attention to the self-complementary eighth-order layer because (det Q=+1) at N=16), then test a reflection-symmetric 15-site path family with an eight-parameter positive base coupling. Any finite-pool solution must be frozen and independently Arb-certified; any finite-pool dual must be priced continuously before being interpreted as a converse.


## Additional exact geometric consequence

The certified nonzero 85-by-85 augmented moment determinant shows that the 85 D14-invariant physical feature points are affinely independent. Together with strict positivity of every exact-real barycentric weight, this places the target in the relative interior of their 84-dimensional simplex. Thus the N=14 physical moment body has full affine dimension 84 in the allowed invariant coordinate space, and the target is an interior point. This gives qualitative local robustness to sufficiently small perturbations of the 84 target coordinates; no explicit numerical radius was computed.

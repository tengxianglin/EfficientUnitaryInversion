# EUI research audit — Run 101 (2026-11-30)

## Repository and issue selection

- Repository: `tengxianglin/EfficientUnitaryInversion`, default branch `main`.
- Pre-audit head before this run's metadata repair: `25206ddc95c8c4117b03c10d9307d94c6764ba15`.
- Recent commits inspected: Runs 100–101, positive-gauge theorem/verification, N=14 ensemble rerun, and the N=16 full-16D round-3 discovery/verifier/workflow/evidence chain.
- Open issues inspected: #7 (physical convex-hull membership), #5 (finite-pool minimax vs full-family gap), #6 (Appendix B L1 normalization), and #3 (type-1.2 classifier correctness). Issue #7 remains the highest-leverage scientific problem because the complete physical-family moment membership question is still open and the latest N=16 run provides a new exact continuous-family witness against a candidate dual.
- Issue #7 was read with its latest comments; it remains open.

## Manuscript and supplementary-source audit

The README identifies the repository as accompanying Yin Mo, Tengxiang Lin, and Xin Wang, *Efficient Inversion of Unknown Unitary Operations with Structured Hamiltonians*, arXiv:2506.20570v1. I opened the public HTML manuscript and inspected the main text and Appendix B. The main paper motivates structured unitary inversion, anti-commute-set query reductions, and numerical robustness. Appendix B (HTML lines 294–313) reports 10,000 random Hamiltonians and average Choi-state fidelity; it does not state a worst-case channel-diamond guarantee. Its raw-Gaussian/`delta` notation issue remains separately tracked in Issue #6.

Default-branch code searches for `documentclass`, `\\bibliography`, and supplementary-material terms surfaced audit notes but no editable tracked TeX/Bib manuscript or separately versioned supplementary source. No formal manuscript body or supplementary file was modified in this run.

## Run 101 — N=16 full-16D positive-coupling pricing round 3

The deterministic discovery rebuilt a 10,000-column pool over all 16 independent strictly-positive cycle couplings, appended the five previously Arb-certified atoms (Runs 96–100), solved the full 256-coordinate Phase-I LP, priced 6,000 fresh positive atoms, and used 12 L-BFGS-B starts (140-iteration cap).

### Discovery-only diagnostics (binary64)

- Phase-I L1 residual: `0.1958926737368393`.
- Target functional: `0.19589267373683916`.
- Best random pricing score: `1.1003276536326212`.
- Best L-BFGS-B score: `10.714324988764245`.
- Complex-step vs central-difference gradient relative defect: `6.154814435888056e-10`.
- Several optimizer starts hit the iteration cap; the search is not a global optimization certificate.

The frozen 16-coupling atom is
```
[0.000100000000, 0.000100000000, 6.207343219178, 4.655241953887,
 1.987572813197, 0.000100000000, 0.000100000000, 1.570799299447,
 0.000100000000, 0.001858734053, 1.570805675958, 0.000100000000,
 1.570804641405, 0.000100000000, 0.000100000000, 1.570793793216]
```
All entries are exact terminating decimals, hence positive rationals.

### Independent 512-bit Arb result

The successful corrected workflow was [46308777814](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46308777814), job `141491673156`. All steps passed, including the independent Arb verifier, hash checks, evidence commit, and artifact upload (artifact `15329870511`, `eui-n16-full-16d-positive-coupling-pricing-round3`).

The verifier recomputed all 256 D16 invariant features and certified:

```
Phi_3(target) =
  [0.1958926737368389850179684682668177704272112678185031545595844415542432284375695617581043200858872719991359332580239244627499341441164459985971654555125 +/- 3.78e-152]

Phi_3(atom) =
  [10.71432498876243643137803008124070457364740570461677541811098878911759803395398356142858415441817179442414985025505854929909657964542323302482997882950 +/- 3.49e-150]

Phi_3(atom)-Phi_3(target) =
  [10.51843231502559744636006161297388680322019443679827226355140434756335480551641399967047983433228452242501391699703462483634664550130678702623281337399 +/- 6.03e-150]
```

The last interval has a strictly positive lower endpoint. Arb also checked:
- all 16 exact-rational couplings are strictly positive;
- all 256 invariant features were recomputed;
- (R^TR=I), (Q^T=Q), (Q^2=I), and (operatorname{tr}Q=0);
- (det R=det Q=1);
- a strict non-monomial witness;
- the frozen coordinate-certificate hash and all five parent input/certificate hashes.

The atom is not reflection-symmetric.

### Provenance-label defect and repair

The successful run's JSON schema correctly identified round 3, but a copied status string labelled its positive escape as `round2`. This was a metadata/provenance defect, not a numerical or interval failure. The independent calculation and all checks passed in workflow 46308777814.

I corrected the verifier without changing its mathematics:
- the Run-100 parent certificate is still expected to carry its correct round-2 status;
- a positive Run-101 atom now emits `arb_certified_n16_fullpath_round3_physical_escape_of_candidate_dual`;
- the committed Run-101 JSON status field was corrected to match the schema and verifier.

Repair commits:
- verifier: [707f6fa7135a24a4dc950c78f40b33f73830a0cb](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/707f6fa7135a24a4dc950c78f40b33f73830a0cb)
- evidence metadata: [17c3094ee5e8fd56226f9e2905a8e8c1b135819f](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/17c3094ee5e8fd56226f9e2905a8e8c1b135819f)

A fresh workflow is triggered by the verifier repair; its post-repair run result was not available at the time this audit was written. The previously successful run certifies the underlying frozen input, functional, and interval calculation; the two follow-up commits only correct the status label and preserve the proper parent-status check.

## Scientific interpretation

This is the sixth Arb-certified N=16 positive-coupling escape in the current sequence (Runs 96–101). It disproves only the specific finite-pool candidate functional generated in Run 101 as a global separator: one exact positive-coupling physical atom has a strictly larger functional value than the target.

It does **not** prove N=16 convex-hull membership, non-membership, or existence of a 257-atom primal ensemble. The Phase-I residual and finite multistart optimization remain discovery diagnostics. It also gives no Choi trace-distance or channel diamond-distance bound.

## Changes, verification, blockers, next action

### Changed
- Corrected the Run-101 verifier's positive-result status label while retaining the correct Run-100 parent status.
- Corrected the committed Arb JSON status field.
- Recorded this audit and updated Issue #7.

### Verified
- Workflow 46308777814: all steps successful; independent 512-bit Arb check and artifact upload completed.
- The frozen atom has 16 strictly-positive exact-rational couplings and a strictly positive Arb escape margin (>10.5184).
- All 256 invariant features and the stated orthogonality/involution/determinant checks were independently recomputed.

### Still blocked
- N=16 exact positive ensemble or global physical separator.
- N=42 full physical convex-hull membership.
- The operational bridge from moment/program-mass bounds to Choi trace distance or channel diamond distance.
- Editable manuscript and supplementary source.

### Next highest-value action
Append the Run-101 atom as the sixth certified column, rebuild and solve the same full 256-coordinate Phase-I problem, and price its new dual over the full 16-dimensional positive-coupling domain. In parallel, use the now-proved positive-gauge D16 action to turn any eventual positive invariant-feature primal into a raw-moment ensemble without leaving the strict positive orthant. If a primal support emerges, certify at most 257 base atoms, exact-real weights, matrix nonsingularity, and all 256 coordinates with Arb.

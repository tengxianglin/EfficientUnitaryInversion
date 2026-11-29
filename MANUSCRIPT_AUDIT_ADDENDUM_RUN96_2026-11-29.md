# EUI research audit — Run 96 (2026-11-29)

## Repository and issue selection

Inspected the live `main` head, the last 15 commits, open Issues #7/#5/#6/#3, the latest Issue #7 discussion, the Run-95 D16 incidence theorem and machine certificate, the N=16 discovery code, and the manuscript/source inventory.

The active smallest-unsolved-size track is N=16 under Issue #7. The exact D16 invariant feature basis is frozen at 256 nonconstant coordinates (7 pair, 51 quartic, 133 sixth, 65 eighth-order complement classes) plus normalization. The self-complementary eighth-order layer is retained. The repository still has no editable `.tex`, `.bib`, `.bbl`, PDF manuscript, or supplementary source; the public paper remains represented by audit notes and the arXiv reference.

## Reproducibility repair

At the start of this run, `verify_n16_path_pool_dual_escape_arb.py` referenced `evidence/n16_path_pool_dual_escape_input.json`, but that frozen input did not exist on main. The discovery and verifier scripts therefore were not runnable end-to-end from a clean checkout.

Added `.github/workflows/eui-n16-path-pool-dual-escape.yml` at commit `af89fa359375bc0c83e9106427fd551233f74e4b`. It pins NumPy 2.3.5, SciPy 1.17.0, and python-flint 0.9.0; compiles both scripts; regenerates the finite-pool candidate and independent pricing sample; runs the 512-bit Arb verifier; commits the frozen rational input and certificate; and uploads both as a workflow artifact.

## Discovery (not a theorem)

The deterministic binary64 discovery used:
- initial pool seed `2026112902`, 10,000 strictly-positive reflection-symmetric path samples;
- independent pricing seed `2026112923`, 10,000 samples;
- 256 invariant feature coordinates and the 257-row phase-I LP.

Recorded discovery diagnostics:
- phase-I L1 residual: `0.07063683999804699`;
- rounded candidate functional on the target: `0.07063683999804765`;
- maximum candidate score on the initial pool: `6.634137683647623e-13`;
- best independent pricing sample: index `9309`, binary64 score `0.9229013700995821`.

These finite-pool and random-pricing numbers are discovery diagnostics only. They are not a global optimization or a finite-pool exact dual certificate.

## Exact-rational physical counterexample to this candidate functional

The frozen atom has
`c=(eps,a_1,...,a_7,a_7,...,a_1,eps)`, with `eps=1/10^6` and all seven path parameters frozen as exact rational decimals. The 16 exact couplings are recorded in `evidence/n16_path_pool_dual_escape_arb.json`; every coupling is strictly positive and the vector is reflection symmetric.

The independent 512-bit Arb verifier recomputed the 256 feature coordinates from the exact-rational coupling vector and exact-rationalized candidate coefficients/scales. It certifies:

- target functional:
  `[0.070636839998047730681776065551761166... +/- 4.63e-152]`;
- physical atom functional:
  `[0.922901370099585976523628603197012652... +/- 7.01e-151]`;
- atom-minus-target margin:
  `[0.852264530101538245841852537645251486... +/- 9.47e-151]`;
- `det(R)` and `det(Q)` both enclose (+1);
- `tr(Q)` encloses zero;
- all Arb orthogonality, symmetry, and involution residual checks contain zero;
- a non-monomial witness is certified in row 0: the entry (R_{0,1}) is
  `[-2.98122626174824996...e-7 +/- 8.93e-160]`, so it is rigorously nonzero.

Thus this exact-rational, strictly-positive physical cycle atom has a strictly positive value under the same frozen affine functional that was positive on the target and nonpositive (up to binary64 tolerance) on the finite discovery pool. **This particular candidate functional is not a global separator of the N=16 physical moment body.**

## Reproducibility

- Workflow: [46279539125 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46279539125).
- Workflow file: `.github/workflows/eui-n16-path-pool-dual-escape.yml`.
- Discovery input: `evidence/n16_path_pool_dual_escape_input.json`, SHA-256 `50153fac7fea1c0df7734508484ec825380a736f427a7b8e54be48371f13178d`.
- Arb certificate: `evidence/n16_path_pool_dual_escape_arb.json`.
- Coordinate certificate SHA-256: `3c8f8b61e4b1516dc308d6ee60722f0988c54b0fdaed519e8fcf0df590c66014`.
- Final evidence commit: `a00435beb9aa9cb06b4269f410b780d6221aa3a9`.

## Scope and next action

**Proved/certified:** the Run-95 D16 coordinate reduction remains the exact coordinate theorem; the new 512-bit Arb certificate proves that one exact-rational physical atom violates the candidate affine inequality with a large positive margin.

**Not proved:** N=16 physical convex-hull membership or non-membership; global pricing of any dual; a general-even-N construction; N=42 full-family membership/separation; or a Choi trace-distance/channel diamond-distance bound.

Next highest-value action: append the certified path atom as a column to the deterministic 10,000-column pool, re-solve phase I in the same 256-coordinate basis, and independently price the new candidate functional on a fresh deterministic positive path sample. Continue cutting-plane iterations only as discovery; a positive ensemble still requires a frozen exact-real moment matrix, nonsingularity, and strictly positive Arb-certified weights.

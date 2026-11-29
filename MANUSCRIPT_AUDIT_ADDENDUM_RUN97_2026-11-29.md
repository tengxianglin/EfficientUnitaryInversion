# EUI research audit — Run 97 (2026-11-29)

## Selection and state

Continued the N=16 physical moment-body problem in Issue #7. The Run-95 exact D16 coordinate theorem fixes the complete invariant basis at 256 nonconstant coordinates (7 pair, 51 quartic, 133 sixth, 65 eighth-order complement classes) plus normalization. Run 96 certified that the first finite-pool candidate functional was escaped by an exact-rational positive physical path atom.

The public repository still has no editable `.tex`, `.bib`, `.bbl`, PDF manuscript, or supplementary source. This run therefore updates the theory/evidence record, not the formal paper source.

## Round-2 column-generation experiment

The new deterministic round-2 script reconstructs the original 10,000-column pool (seed `2026112902`), appends the Run-96 Arb-certified physical atom as one additional column, and re-solves the 257-row phase-I LP in all 256 coordinates. It then prices the new candidate functional on a fresh 10,000-point positive path sample (seed `2026112924`).

Binary64 discovery diagnostics:
- pool size: 10,001 columns, including the certified round-1 atom;
- phase-I L1 residual: `0.06971160095016675` (round 1: `0.07063683999804699`);
- rounded candidate target score: `0.06971160095016682`;
- maximum score on the re-solved pool: `1.176836406102666e-14`;
- best fresh pricing sample: index `2310`, binary64 score `0.6795824729213689`.

The residual decreases by about `9.25239e-4`; this is a discovery diagnostic, not a certified distance or infeasibility bound.

## Independent 512-bit Arb certification of the second escape

The round-2 frozen coupling is again of the form
`c=(10^-6,a_1,...,a_7,a_7,...,a_1,10^-6)`, with all entries exact positive rational decimals. The verifier independently recomputes all 256 D16 orbit features from the exact-rational path and the exact-rationalized dual/scales.

Certified intervals:
- target functional:
  `[0.069711600950166798632838961477845886... +/- 3.73e-152]`;
- second physical atom functional:
  `[0.679582472921396517051131010601072268... +/- 5.52e-150]`;
- atom-minus-target margin:
  `[0.609870871971229718418292049123226381... +/- 5.85e-150]`.

The interval endpoints establish both values and the margin are strictly positive. All 16 couplings are positive and reflection symmetric; `det(R)` and `det(Q)` enclose +1; `tr(Q)` encloses zero; all Arb orthogonality, symmetry and involution residual checks contain zero. A row-0 off-diagonal entry is rigorously nonzero (approximately `-1.9707593269e-7`), so the atom is non-monomial.

Therefore the second-round exact-rational physical atom also escapes its reoptimized finite-pool candidate functional. This is a second certified failure of a particular candidate global separator, not a proof of N=16 membership or non-membership.

## Reproducibility

- Workflow [46279994262 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46279994262).
- Round-2 discovery: `discover_n16_path_pool_dual_escape_round2.py`.
- Independent verifier: `verify_n16_path_pool_dual_escape_round2_arb.py`.
- Workflow: `.github/workflows/eui-n16-path-pool-dual-escape-round2.yml`.
- Frozen input: `evidence/n16_path_pool_dual_escape_round2_input.json`, SHA-256 `9856b4dffd5fcc64246f3fabff27b072539790577b457aaf140c95ac7e5129c5`.
- Arb certificate: `evidence/n16_path_pool_dual_escape_round2_arb.json`.
- Previous-round input SHA-256: `50153fac7fea1c0df7734508484ec825380a736f427a7b8e54be48371f13178d`.
- D16 coordinate certificate SHA-256: `3c8f8b61e4b1516dc308d6ee60722f0988c54b0fdaed519e8fcf0df590c66014`.
- Final evidence commit: `d83b9a0b94b393f58a4b4c1151d7f8951b94aaad`.

## Scope and next action

**Certified:** two different exact-rational, strictly-positive, reflection-symmetric N=16 physical atoms each have strictly positive value under their respective finite-pool candidate affine functionals, independently verified at 512-bit Arb.

**Not proved:** N=16 convex-hull membership or non-membership; a global continuous-family separator; a positive ensemble; a general-even-N theorem; N=42 full-family membership/separation; or any Choi/diamond operational bound.

Next highest-value action: append both certified escape atoms to the deterministic base pool, re-solve phase I in the same complete 256-coordinate basis, and price the next dual on a fresh deterministic positive path sample. If repeated pricing continues to escape, consider switching from random pricing to local continuous optimization. If a primal appears, freeze at most 257 base atoms and certify the exact-real weights with a nonsingular moment matrix and strict Arb positivity.

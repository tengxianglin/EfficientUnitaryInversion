# EUI research audit — Run 102 launch (2026-11-30)

## Repository state and issue selection

- Repository: `tengxianglin/EfficientUnitaryInversion`, default branch `main`.
- Initial head before Run-102 files: `485c691cde65db0ac96130dd79c1dcf889b29e33`.
- Latest head at final audit: `1419aa349b6143eb90698788c9ee0186d5ae16e0`.
- Inspected recent commits through Run 101, the Run-101 metadata repairs, the positive-gauge theorem, N=14 exact ensemble, and the N=16 round-3 evidence chain.
- Open issues: #7 (physical cycle-family reachability), #5 (finite-pool minimax/full-family gap), #6 (Appendix B noise normalization), and #3 (Hamiltonian classifier correctness). Issue #7 remains the highest-leverage open scientific issue because the full physical-family moment membership question is unresolved and the latest exact work is the N=16 positive-coupling frontier.
- Read Issue #7 and its latest comments; no issue was closed or duplicated.

## Current evidence rechecked

- Run 101 workflow [46308777814](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46308777814): job 141491673156 completed successfully; the independent 512-bit Arb verifier and artifact upload passed.
- Run-101 certificate: `evidence/n16_fullpath_dual_pricing_round3_arb.json`; six? No: this is the sixth escape only after counting Runs 96–101; the round-3 verifier's parent chain contains the five earlier certificates.
- The Run-101 certificate reports a strictly positive exact-rational physical atom and a strictly positive Arb margin. This refutes that one candidate dual only; it does not decide N=16 membership.
- The positive-gauge theorem and the N=16 256-coordinate reduction were reread. Conditional Carathéodory bound: at most 257 positive base atoms if exact membership is established. It is not an existence result.

## Run 102 — full-16D positive-coupling pricing round 4

Added a deterministic continuation that:
- pins all six earlier Arb-certified escape inputs/certificates (Runs 96–101);
- rebuilds a 12,000-atom pool over all 16 independent strictly-positive couplings;
- solves the full 256-coordinate Phase-I LP;
- prices 8,000 fresh atoms;
- uses 16 L-BFGS-B starts with a 180-iteration cap;
- uses a stratified sampler: 30% log-uniform, 20% uniform, 25% near \(k\pi/4\) rotation-angle landmarks, and 25% sparse/near-decoupled positive edge patterns. This targets the near-zero and near-special-angle structure seen in the six certified escape atoms; it remains a discovery heuristic, not a completeness argument.
- freezes the selected exact-decimal atom and functional for independent 512-bit Arb recomputation.

Discovery remains binary64 only. The workflow is intended to certify one frozen atom against the candidate functional; it does not prove global pricing or a primal ensemble.

### Provenance checks and repair

During authoring, a broad path substitution accidentally changed the newly added Run-101 parent input path to the round-4 output path and changed the expected Run-101 parent status to round 4. Before relying on the workflow, both defects were corrected:
- discovery parent now points to `n16_fullpath_dual_pricing_round3_input.json`;
- verifier requires `arb_certified_n16_fullpath_round3_physical_escape_of_candidate_dual`;
- the round-4 output uses the round-4 schema/status.

All six parent certificate status strings were re-read from the default branch and match the six expected statuses. The independent verifier will additionally hash-check each parent input/certificate pair at runtime.

Commits:
- discovery: [d9b0c97](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/d9b0c9705f4078d7a71c578e4b4e9ea080b33502)
- verifier: [49954f8](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/49954f8418ac1549b62f17bd13ab4d6e12f5381e)
- workflow: [e8ce81b](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/e8ce81bfa0f6ce96abc47d8e5098f7a4e6db4986)
- parent-path repair: [1f27741](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/1f277417e05a1849bf3cfe2467d3a6601120b5ad)
- parent-status repair: [485c691](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/485c691cde65db0ac96130dd79c1dcf889b29e33)
- structured sparse/special-angle sampler: [e61e0b7](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/e61e0b7ca794483be1df9102b2ce69d068d3502b)
- sampler rationale recorded: [65d5d4c](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/65d5d4c02ea621774ca62ccc0c7124de20e0ff49)

Workflow: [.github/workflows/eui-n16-fullpath-dual-pricing-round4.yml](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/.github/workflows/eui-n16-fullpath-dual-pricing-round4.yml). Its push trigger is configured on the discovery script, verifier, and workflow file. A final round-4 workflow result was not yet available when this audit was written.

## Manuscript, supplementary material, and other open-issue audit

- The current README describes the repository as code accompanying *Efficient Inversion of Unknown Unitary Operations with Structured Hamiltonians* and documents the file-scoped (not repository-wide) MIT license.
- Re-opened the public arXiv HTML v1 (dated 25 June 2025). Section VII describes an average-fidelity robustness result; Appendix B (HTML lines 294–313) defines the perturbation model and reports the five average-fidelity rows. The raw text samples both coefficient families independently from standard Gaussians while defining delta through their L1 ratio; the implementation's per-instance normalization discrepancy remains tracked in Issue #6. This audit does not claim the table has been regenerated in a full QuAIRKit environment. <https://arxiv.org/html/2506.20570v1>
- The default-branch root listing contains 808 entries. Searches for `documentclass`, bibliography commands, and supplementary-material terms return audit Markdown only; no editable `.tex`, `.bib`, PDF, or separately tracked supplementary source was found.
- Issue #3 remains open but its dependency-light classifier regression is green; its only stated remaining check is a QuAIRKit/Torch-backed comb-search runtime smoke test.
- Issue #5 remains open: its finite-pool minimax certificate is not a full-family converse, and its own history records continuous-family escapes. Issue #7 remains the current physical convex-hull/reachability track.

## What remains blocked

- N=16 exact positive ensemble or global physical-family separator.
- N=42 complete physical cycle-family membership/non-membership.
- A rigorous bridge from program-mass/moment discrepancy to Choi trace distance or channel diamond distance.
- Editable manuscript and supplementary source.

## Next action

Wait for the round-4 workflow's independent Arb result. If it certifies another escape, append it as the seventh certified column and continue only if the new cut materially changes the Phase-I geometry. In parallel, pivot from repeated one-column escapes to a primal-support search; the 257-base-atom bound is conditional and must not be reported as a constructed ensemble.

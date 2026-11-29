# EUI research audit — Run 98 (2026-11-30)

## Selection and repository state

Inspected the current main history through e12579a6a842eb6864a4713d1e2da859eb05c937, the latest Issue #7 discussion (Run 97), open Issues #7/#5/#6/#3, recent closed Issues, the README, the D16 coordinate theorem, both N=16 dual-escape inputs and their Arb certificates, and the existing N=16 discovery/verifier/workflow.

The formal manuscript and supplementary source are still not present in the repository: no editable .tex, .bib, .bbl, PDF manuscript, or supplement source was found. The README describes the code accompanying the paper, but it is not the manuscript. This run therefore advances the N=16 theory/evidence track rather than editing an unavailable paper source.

## Highest-leverage unresolved question

Issue #7 remains the active physical moment-body problem. N=16 has a complete exact D16 invariant basis of 256 nonconstant coordinates (7 pair, 51 quartic, 133 sixth, 65 eighth-order complement classes), plus normalization. Runs 96 and 97 independently certified two strictly-positive reflection-symmetric physical atoms that escape two successive finite-pool candidate functionals. Neither run proved N=16 membership or non-membership.

The next useful experiment is a third column-generation cut that includes both certified physical atoms, followed by actual continuous pricing rather than another random-only pricing pass.

## Changes committed

1. **discover_n16_path_pool_dual_escape_round3.py**
   - Reconstructs the deterministic 10,000-column pool (seed 2026112902).
   - Validates the input hashes/statuses of both prior 512-bit Arb certificates and appends both certified physical atoms.
   - Re-solves the Phase-I LP in all 256 coordinates.
   - Generates 5,000 fresh positive path candidates (seed 2026112935).
   - Runs six-start L-BFGS-B pricing over the seven positive path parameters in logarithmic coordinates.
   - Uses a complex-step gradient and checks it against a central-difference gradient before optimization.
   - Freezes the best candidate path and the rational-decimal dual/scales.

2. **verify_n16_path_pool_dual_escape_round3_arb.py**
   - Independently reconstructs all 256 D16 orbit features from the frozen rational-decimal path.
   - Rechecks the parent input/certificate hashes, strict positivity of all 16 cycle couplings, reflection symmetry, orthogonality, symmetry, involution, trace, determinant, and a non-monomial witness.
   - Uses 512-bit Arb to determine the exact sign of the new functional on the target and on the frozen atom.
   - Distinguishes a certified escape from a certified non-escape of this one priced atom.

3. **.github/workflows/eui-n16-path-pool-dual-escape-round3.yml**
   - Pins NumPy 2.3.5, SciPy 1.17.0, and python-flint 0.9.0.
   - Runs discovery, independent Arb verification, whitespace checks, evidence hashing, and artifact upload.

Commits:
- Discovery: eb1b85580415decc9a438c99d90b99e977b6f06a
- Arb verifier: f4fbeb159e0d1270c15a3c13630044f19373a2b9
- Workflow: 12eb0063b830e72a164315e04070e4d2bff95da6

## What is verified now

- The previous Run-96 and Run-97 input files are each pinned by their corresponding committed 512-bit Arb certificate hashes.
- The Run-97 input itself pins the Run-96 input hash.
- The new discovery, verifier, and workflow files are committed on the default branch.
- Static inspection confirms the new scripts use the frozen 256-coordinate basis and do not drop the self-complementary eighth-order layer.
- The formal manuscript/supplement source is absent from the inspected repository state.

## Pending / not claimed

At the time this audit was written, the new workflow's execution result and generated round-3 evidence were not yet observable through the available GitHub status interface. Therefore:
- no round-3 LP objective is claimed;
- no L-BFGS-B pricing result is claimed;
- no gradient-check result is claimed;
- no new Arb-certified escape or non-escape is claimed;
- no N=16 membership or global-separation conclusion is claimed.

A successful finite multistart search is still discovery, not a global optimization theorem. A negative priced atom only says that this one candidate does not escape; it does not prove a global separator.

## Next highest-value action

Inspect the round-3 workflow as soon as its run and evidence are available. If the Arb interval for the priced atom is strictly positive, append it as the third certified column and continue column generation. If it is strictly negative, preserve the exact certificate and broaden pricing beyond this six-start local search. If the Phase-I residual collapses to numerical zero, extract the sparse primal support and attempt an independent exact-real Arb reweighting; do not call a floating LP solution a positive ensemble.

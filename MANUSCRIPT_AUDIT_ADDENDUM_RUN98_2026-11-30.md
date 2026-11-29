# EUI research audit — Run 98 (2026-11-30)

## Selection and repository state

Inspected the current main history through e12579a6a842eb6864a4713d1e2da859eb05c937, the latest Issue #7 discussion (Run 97), open Issues #7/#5/#6/#3, recent closed Issues, the README, the D16 coordinate theorem, both prior N=16 dual-escape inputs and Arb certificates, and the existing N=16 discovery/verifier/workflow.

The formal manuscript and supplementary source are still not present in the repository: no editable .tex, .bib, .bbl, PDF manuscript, or supplement source was found. The README describes the code accompanying the paper, but it is not the manuscript. This run therefore advances the N=16 theory/evidence track rather than editing an unavailable paper source.

## Highest-leverage unresolved question

Issue #7 remains the active physical moment-body problem. N=16 has a complete exact D16 invariant basis of 256 nonconstant coordinates (7 pair, 51 quartic, 133 sixth, 65 eighth-order complement classes), plus normalization. Runs 96 and 97 independently certified two strictly-positive reflection-symmetric physical atoms that escape two successive finite-pool candidate functionals. Neither run proved N=16 membership or non-membership.

The selected action was a third column-generation cut including both certified atoms, with continuous multistart pricing rather than another random-only pricing pass.

## Changes committed

1. **discover_n16_path_pool_dual_escape_round3.py**
   - Reconstructs the deterministic 10,000-column pool (seed 2026112902).
   - Validates the input hashes/statuses of both prior 512-bit Arb certificates and appends both certified physical atoms.
   - Re-solves the Phase-I LP in all 256 coordinates.
   - Generates 5,000 fresh positive path candidates (seed 2026112935).
   - Runs six-start L-BFGS-B pricing over the seven positive path parameters in logarithmic coordinates.
   - Uses a complex-step gradient and checks it against a central-difference gradient before optimization.
   - Freezes the best candidate path and rational-decimal dual/scales.

2. **verify_n16_path_pool_dual_escape_round3_arb.py**
   - Independently reconstructs all 256 D16 orbit features from the frozen rational-decimal path.
   - Rechecks parent input/certificate hashes, strict positivity of all 16 cycle couplings, reflection symmetry, orthogonality, symmetry, involution, trace, determinant, and a non-monomial witness.
   - Uses 512-bit Arb to determine the exact sign of the new functional on the target and on the frozen atom.
   - Distinguishes a certified escape from a certified non-escape of this one priced atom.

3. **.github/workflows/eui-n16-path-pool-dual-escape-round3.yml**
   - Pins NumPy 2.3.5, SciPy 1.17.0, and python-flint 0.9.0.
   - Runs discovery, independent Arb verification, whitespace checks, evidence hashing, and artifact upload.

Code commits:
- Discovery: eb1b85580415decc9a438c99d90b99e977b6f06a
- Arb verifier: f4fbeb159e0d1270c15a3c13630044f19373a2b9
- Workflow: 12eb0063b830e72a164315e04070e4d2bff95da6

## Run-3 result: third candidate dual also escaped

The workflow generated and committed the frozen round-3 input and 512-bit Arb certificate in bot commit 864d6d81b050e374d3cba69bb7446eb4bd6c5955.

### Discovery diagnostics (binary64; not a proof)

- Pool: 10,000 deterministic random columns plus both prior Arb-certified physical atoms (10,002 total).
- Phase-I L1 residual: 0.06923018695426897 (round 2: 0.06971160095016675).
- Fresh random pricing: 5,000 positive paths, seed 2026112935; best score 0.5374030902427847.
- Six-start L-BFGS-B improved the best score to 1.0785818944318801.
- Complex-step versus central-difference gradient relative defect: 1.4880906507031e-9.
- Five optimizer starts hit the 45-iteration limit; one converged by relative function reduction. The best point is therefore a discovery candidate, not a certified optimizer or global maximum.
- The rounded dual's maximum score on its 10,002-column discovery pool is 1.4144241333724494e-13.

### Independent 512-bit Arb result

The exact-rationalized affine functional and exact-rational-decimal path atom were independently recomputed. The certificate reports:

\[
\Phi_3(\tau)\in
[0.0692301869542684151768670020\ldots\pm1.85\times10^{-152}],
\]

\[
\Phi_3(Q(c_*))\in
[1.0785818944319087870396770953\ldots\pm3.16\times10^{-150}],
\]

\[
\Phi_3(Q(c_*))-\Phi_3(\tau)\in
[1.0093517074776403718628100933\ldots\pm2.88\times10^{-150}].
\]

All three intervals have strictly positive lower endpoints. The 16 exact couplings are

\[
\begin{aligned}
(&10^{-6},\ 4.712390081035,\ 0.000107445100,\ 0.000100000000,\\
 &4.712390796725,\ 0.000100000000,\ 1.403350527161,\ 3.314895071550,\\
 &3.314895071550,\ 1.403350527161,\ 0.000100000000,\ 4.712390796725,\\
 &0.000100000000,\ 0.000107445100,\ 4.712390081035,\ 10^{-6}),
\end{aligned}
\]
where each displayed decimal is an exact rational decimal in the frozen input.

The certificate verifies:
- all 16 couplings are strictly positive and reflection symmetric;
- all 256 D16 invariant features were recomputed with Arb;
- det(R) and det(Q) enclose +1;
- tr(Q) encloses zero;
- all orthogonality, symmetry, and involution residual intervals contain zero;
- a row-0 off-diagonal entry of R is rigorously nonzero (approximately -4.6661e-13), so the atom is non-monomial.

**Conclusion:** after adding both prior certified atoms and re-solving the complete 256-coordinate Phase-I LP, the new candidate functional is again escaped by a strictly-positive physical cycle exponential. This is the third certified escape of a particular finite-pool candidate functional. It is not a global separation theorem and does not prove N=16 membership or non-membership.

## Evidence and reproducibility

- Round-3 input: evidence/n16_path_pool_dual_escape_round3_input.json
- Round-3 Arb certificate: evidence/n16_path_pool_dual_escape_round3_arb.json
- Input SHA-256 recorded by the verifier: b6ceb57d23748a1817f0bc5f1842907ca3286065153e85030d8f715c219ae6e0
- Evidence commit: 864d6d81b050e374d3cba69bb7446eb4bd6c5955
- Workflow definition: .github/workflows/eui-n16-path-pool-dual-escape-round3.yml

The bot-authored evidence commit demonstrates that the workflow reached its evidence-commit step after discovery, the independent Arb verifier, whitespace checking, and hash generation. The Actions run ID / final artifact-upload status was not exposed by the available GitHub status endpoint in this run, so no workflow run ID or final SUCCESS badge is asserted.

## Scope and next action

**Certified:** three successive finite-pool candidate functionals each have an exact-rational, strictly-positive, reflection-symmetric N=16 physical atom with a strictly positive 512-bit Arb score.

**Not proved:** N=16 full physical convex-hull membership or non-membership; a global continuous-family separator; an exact positive ensemble; a general-even-N construction; N=42 full-family membership/separation; or a Choi/diamond operational bound.

Next highest-value action: append the third certified atom to the same deterministic pool, re-solve Phase I in all 256 coordinates, and perform a fourth continuous pricing cut. In parallel, inspect whether the decreasing residual can be converted into a sparse primal support; if a candidate primal appears, certify the exact-real weights with an Arb moment matrix rather than treating floating LP weights as proof.

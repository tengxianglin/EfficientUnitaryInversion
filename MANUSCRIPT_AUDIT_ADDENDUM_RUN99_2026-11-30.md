# EUI research audit — Run 99 (2026-11-30)

## Selection

Continued Issue #7 after Run 98. The N=16 complete invariant basis remains 256 nonconstant D16 coordinates plus normalization. The Run-98 experiment used only the seven-parameter reflection-symmetric positive path slice. Since the physical model allows independent real cycle couplings, restricting discovery and pricing to that slice is not sufficient for a full-family argument and may unnecessarily restrict primal construction.

For a D16 orbit coordinate
\[
\bar f_{\mathcal O}(Q)=\frac1{|\mathcal O|}\sum_{I\in\mathcal O}\det Q_{I,I},
\]
the orbit average is invariant under the D16 action. Thus an arbitrary physical atom can be used as a base atom for its D16-symmetrized ensemble. The next decisive test was therefore to run the same full 256-coordinate Phase-I and pricing procedure over all 16 independent positive cycle couplings, without imposing reflection symmetry.

## Changes committed

1. **discover_n16_fullpath_dual_pricing.py**
   - Samples 10,000 independent 16-component positive coupling vectors.
   - Verifies the hashes/statuses of the three prior 512-bit Arb certificates and appends all three certified atoms.
   - Re-solves Phase I in the complete 256-coordinate D16 basis.
   - Prices 5,000 fresh 16-dimensional positive coupling vectors.
   - Runs four-start L-BFGS-B in the 16 logarithmic coupling variables.
   - Uses a complex-step gradient with an independent central-difference regression check.
   - Freezes the best 16-coupling atom and rational-decimal affine functional.

2. **verify_n16_fullpath_dual_pricing_arb.py**
   - Independently reconstructs the exact-rational physical exponential and all 256 D16 orbit features.
   - Verifies all 16 couplings are strictly positive, checks the parent certificate hashes, and certifies orthogonality, symmetry, involution, trace, determinant, and a non-monomial witness.
   - Uses 512-bit Arb to determine the sign of the functional on the target and the frozen physical atom.

3. **.github/workflows/eui-n16-fullpath-dual-pricing.yml**
   - Pins NumPy 2.3.5, SciPy 1.17.0, and python-flint 0.9.0.
   - Runs discovery, independent Arb verification, hash checks, evidence commit, and artifact upload.

Commits:
- Discovery: 9a7c3ca8d61b4fc9f7ec93600b6b6b4abad76d54
- Arb verifier: 19e6045e26923b246af2c8fe710a99a96721b56c
- Workflow: decc3db39ab67d4be46433e5b917fbd70d010ec9
- Evidence: 5d21433884485519d6ff436eaac475c8c7c5578f

## Run-99 result: full-16D positive physical atom escapes the new dual

### Discovery diagnostics (binary64 only)

- Initial pool: 10,000 independent 16-coupling positive atoms plus the three prior certified atoms (10,003 total).
- Phase-I L1 residual: 0.1607318042803418.
- Fresh random pricing: 5,000 full-16D positive atoms; best score 0.836379734469691.
- Four-start L-BFGS-B best score: 3.312246162836038.
- Complex-step versus central-difference gradient relative defect: 4.5704634521470666e-10.
- All four optimizer starts hit the 35-iteration limit; the best point is a discovery candidate, not a converged or global optimizer.
- Rounded dual maximum on its own pool: 5.5577653590432874e-11.

The phase-I objective is not directly comparable to Run 98 because the pool and feature scales are different.

### Independent 512-bit Arb result

The exact-rational-decimal 16-coupling atom and rationalized affine functional were independently recomputed over all 256 D16 coordinates:

\[
\Phi_{\mathrm{full}}(\tau)\in
[0.1607318042803173565096961422\ldots\pm4.46\times10^{-152}],
\]

\[
\Phi_{\mathrm{full}}(Q(c_*))\in
[3.3122461628360676976800237412\ldots\pm5.68\times10^{-150}],
\]

\[
\Phi_{\mathrm{full}}(Q(c_*))-\Phi_{\mathrm{full}}(\tau)
\in
[3.1515143585557503411703275990\ldots\pm5.22\times10^{-150}].
\]

Every lower endpoint is strictly positive. The frozen 16 exact decimal couplings are:

\[
\begin{aligned}
(&1.571248346201,\ 0.024667428855,\ 6.281525303936,\ 0.009079905154,\\
 &0.002565583666,\ 1.569386356203,\ 0.000100000000,\ 0.070725158611,\\
 &4.712796464012,\ 0.081519073581,\ 0.000100000000,\ 0.001990732020,\\
 &0.001977252270,\ 1.570310611358,\ 0.006689759201,\ 0.010713168593).
\end{aligned}
\]

The certificate verifies:
- all 16 couplings are strictly positive;
- the vector is not reflection symmetric;
- all 256 D16 invariant features were recomputed with Arb;
- det(R) and det(Q) enclose +1;
- tr(Q) encloses zero;
- all orthogonality, symmetry, and involution residual intervals contain zero;
- two entries in row 0 of R are rigorously nonzero, approximately -0.99999734961 and -0.0009512190201, so the atom is non-monomial.

**Conclusion:** the new finite-pool functional, generated using the full 16-dimensional positive-coupling family and including all three prior certified atoms, is also escaped by an exact-rational, strictly-positive, non-reflection-symmetric physical atom. This is a counterexample to this particular candidate separator, not a global feasibility or infeasibility theorem.

## Evidence

- Input: evidence/n16_fullpath_dual_pricing_input.json
- Arb certificate: evidence/n16_fullpath_dual_pricing_arb.json
- Input SHA-256 recorded by Arb: decde484b12efb9999d1592bebe49593a0af5f76f6668d7f571a6d1671508355
- Evidence commit: 5d21433884485519d6ff436eaac475c8c7c5578f

The evidence commit is authored by github-actions[bot], after the discovery, independent Arb verification, whitespace check, and hash-generation steps. The available status endpoint did not expose the workflow run ID/final artifact-upload status; no run ID or final SUCCESS badge is asserted.

## Scope and next action

**Certified:** the full-16D positive physical family contains an exact-rational non-reflection-symmetric atom escaping the newly generated candidate functional. All 256 D16 invariant coordinates are included.

**Not proved:** N=16 full physical convex-hull membership or non-membership; a global continuous-family separator; a complete positive ensemble; a general-even-N construction; N=42 full-family membership/separation; or a Choi/diamond operational bound.

Next highest-value action: append this full-16D atom to the same 10,000-column pool and re-solve Phase I, then price the new dual over all 16 positive couplings. If the finite pool approaches feasibility, extract a support of at most 257 atoms and attempt an independent Arb exact-real reweighting. If it remains far from feasibility, broaden the coupling domain to signed real values and use structured multistart/global bounds; positive-only pricing cannot certify a separator for the full real-coupling family.

# EUI research audit — Run 93 (2026-11-29)

## Repository state and issue selection

Inspected the current main head, the last 12 commits, the open issues, Issue #7's recent discussion, the N=12 construction and Arb certificate, the N=14 incidence reduction, the N=14 finite-pool dual escape, and the N=42 D42 Burnside/incidence audit.

Current initial head before this run's additions: c039558e72851866d55dbd334bb00cef7ce19e2a.

The N=12 full physical ensemble is already solved: 35 base atoms, 840 D12 images counting multiplicity, and a successful 512-bit Arb certificate. The N=14 full convex-hull problem remains open. The prior N=14 finite-pool candidate dual has already been refuted at one exact strictly-positive physical point. The highest-leverage follow-up is to quantify whether that escape is robust in the interior of the positive coupling domain.

## New theorem: a full-dimensional positive-domain escape region

For the frozen N=14 candidate dual y and exact rational coupling vector c*, the exact coefficient norm is
\[
\|y\|_1=4944330265138013/100000000000000,
\]
and min_j c_{*,j}=1/10000.

For delta=1/100000, every coupling in the open L-infinity box \|c-c*\|_infinity<delta is strictly positive. The generator perturbation satisfies
\[
\|A(c)-A(c_*)\|_2\le4\delta.
\]
Duhamel's identity for skew-symmetric generators gives
\[
\|e^{A(c)}-e^{A(c_*)}\|_2\le4\delta.
\]
For every selected principal-minor orbit feature of order at most six, determinant multilinearity and Hadamard's inequality give a feature perturbation at most 24 delta. Thus the candidate score changes by at most
\[
24\delta\|y\|_1
=14832990795414039/1250000000000000000
\approx0.01186639263633123.
\]

The prior 512-bit point certificate has score approximately -0.97917254624047817. The new 512-bit Arb verifier certifies that adding the exact Lipschitz allowance still leaves the score strictly negative throughout the box (upper bound approximately -0.96730615).

This proves that the particular candidate dual fails on a full-dimensional open subset of the strictly positive N=14 coupling domain. It does not prove a global separator, N=14 hull membership/non-membership, or an operational Choi/diamond bound.

## Changes

- Added THEORY_N14_DUAL_ESCAPE_OPEN_BOX.md.
- Added verify_n14_dual_escape_open_box_arb.py.
- Added .github/workflows/eui-n14-dual-escape-open-box.yml.
- The workflow regenerates the point certificate, certifies the open-box bound at 512-bit Arb, and commits the machine-readable certificate.

## Verification and remaining blockers

The analytic Lipschitz argument and exact rational constants were independently derived in this run. Hosted Arb verification is delegated to the new workflow; its final result and commit must be inspected before claiming success.

Still open:
- N=14 complete physical convex-hull membership/non-membership.
- N=42 complete physical convex-hull membership/global separation.
- A rigorous bridge from the moment/label-distribution statements to Choi trace distance or channel diamond distance.
- Formal manuscript and supplementary source are absent from the repository tree; this run updates theory and evidence, not the paper source.

## Next highest-value action

Continue N=14 positive-ensemble search in the frozen 85-equation system, but use continuous pricing after each finite-pool dual. Do not infer a global obstruction from finite-pool infeasibility or from this one rejected candidate dual.

# EUI research audit — Run 92 (2026-11-29)

## Repository state inspected

- Repository: `tengxianglin/EfficientUnitaryInversion`, default branch `main`.
- Initial HEAD: `36a90bbbe64bb40a42bf2518f108eca0b53afab9`.
- Recent commits include the exact N=12 positive physical ensemble (512-bit Arb), followed by the N=14 incidence theorem and N=42 D42 dimension audit.
- Open scientific Issues inspected: #7 (physical convex-hull question), #5 (finite-pool minimax obstruction), #6 (noise normalization), and #3 (Hamiltonian classification correctness).
- No editable manuscript/supplementary TeX source was found in the repository root or the inspected file tree; this run changes research notes and verification artifacts, not the formal manuscript.

## Highest-leverage result: reject an N=14 finite-pool candidate dual

A 30,000-column positive-coupling discovery pool in the 84 selected N=14 D14-invariant coordinates produced a floating-point infeasible primal LP. A candidate dual had target value about -0.0243279. Continuous L-BFGS-B pricing found a physical coupling vector with candidate-functional value about -0.979173.

The finite-pool LP and optimization are discovery only. The exact rational-decimal coefficients and couplings are frozen in `evidence/n14_finite_pool_dual_escape_input.json`. The new 512-bit Arb verifier certifies strict negativity on both the target and a genuine non-monomial physical cycle exponential. Thus this particular candidate dual is not a global physical-family separator.

This is a counterexample/scope correction, not an N=14 hull-membership or no-go theorem.

## N=12 repository correction

The live repository already contains a complete N=12 physical positive ensemble:
- 35 base atoms, all with positive rational-decimal couplings;
- 24-element D12 symmetrization, 840 labelled images counting multiplicity;
- 35-by-35 moment matrix determinant certified nonzero at 512-bit Arb;
- minimum exact-real weight interval strictly positive (approximately 3.02179e-4);
- all pair, quartic, and sixth D12 orbit moments audited, with incidence identities and complementarity recovering all 2,048 even subsets;
- GitHub Actions workflow 46255135184 completed successfully.

This supersedes the earlier Run-91 statement that N=12 full membership was unresolved. The matching-only separator remains valid only on its restricted matching subset.

## N=14 and N=42 structural audit

The exact N=14 incidence verifier establishes 84 selected nonconstant coordinates plus normalization, conditional Carathéodory support bound 85 base atoms. The general Boolean-lattice incidence lemma explains why the orbit-averaged one-step maps have full row rank below the middle layer.

The N=42 Burnside audit reports 3,204,236,778 residual D42 orbit coordinates after the first-incidence relations for even orders 2 through 20. This is an incidence-quotient count, not a minimal dimension of the physical moment variety and not a no-go theorem.

## Changed in this run

- Added a frozen exact-rational N=14 candidate-dual/physical-escape input.
- Added an independent 512-bit Arb verifier.
- Added a focused theory note and this run audit.
- Added a GitHub Actions workflow to regenerate the N=14/N=42 exact incidence evidence and certify the N=14 escape.

## Verification status

- Local floating discovery: 30,000-candidate LP infeasible; continuous pricing found a strict negative escape (discovery only).
- Exact N=14 Arb verification: GitHub Actions run [46259415666](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46259415666) completed **successfully** at 512 bits. The target functional interval is strictly negative (center about -0.02432790749937); the physical escape interval is strictly negative (center about -0.97917254624048); `det(R)` encloses 1; and row-0 entries 0 and 1 are both certified nonzero.
- N=12 exact positive ensemble: existing workflow 46255135184 is verified successful.
- N=42 dimension audit: formula and displayed counts independently recomputed in Python; sum is 3,204,236,778.

## Remaining blockers and next action

- N=14 complete physical convex-hull membership remains open.
- N=42 complete physical convex-hull membership/global separation remains open.
- The operational Choi/diamond bridge remains open.
- Next highest-value action: use the 85-equation N=14 coordinate system to search for a positive physical ensemble, while running continuous pricing against every candidate dual before interpreting finite-pool infeasibility.

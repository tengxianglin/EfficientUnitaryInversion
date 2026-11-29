# Manuscript audit addendum — Run 89 (2026-11-29)

## Selection and repository audit

- Repository: tengxianglin/EfficientUnitaryInversion; default branch main.
- Pre-run HEAD: 960194d638dbdfb346ab349a9aa7016005a542d0.
- Inspected the latest commits, open Issues #7, #5, #6 and #3, Issue #7 comments through Run 88, the Run-88 exact reachability theorem, its Python verifier, C++17 exhaustive deduplicator, machine evidence, and workflow.
- Issue #7 remains the highest-leverage scientific track: the N=42 global closed-convex-hull question is open, while the individual signed-matching atoms are now exactly classified.
- Repository code search found no editable TeX manuscript or supplementary source. The existing public manuscript remains arXiv:2506.20570v1; no formal manuscript text was edited.

## New exact small-N result

Issue #7 explicitly called for exact physical convex-hull tests at N=4,6,8. This run settles N=4 constructively.

Let theta=arccos(-1/3). For each of the four cycle edges E_j={j,j+1}, choose the physical coupling vector with c_j=theta/2 and all other couplings zero. The exponential is a single-edge rotation with cosine -1/3. Give the four translated atoms equal weight 1/4.

For every subset I, the atom's principal minor is -1/3 exactly when I contains one endpoint of E_j, and is 1 otherwise. For a two-subset:
- an adjacent pair is crossed by two of the four edges, giving average (2-2/3)/4=1/3;
- an opposite pair is crossed by all four edges, giving average -1/3.

The empty and full subsets have minor one. These are exactly all eight even subsets and all target orders 0,2,4 for N=4. The four weights are strictly positive.

This is an exact physical positive ensemble, not a floating-point fit. It uses non-monomial rotations, showing why the signed-perfect-matching reachability theorem alone cannot decide the physical convex hull.

## Reproducibility artifacts

- Theory: THEORY_N4_EXACT_PHYSICAL_CYCLE_ENSEMBLE.md
- Exact Fraction verifier: verify_n4_cycle_physical_balanced_slice_ensemble.py
- Frozen certificate: evidence/n4_cycle_physical_balanced_slice_ensemble.json
- CI: .github/workflows/eui-n4-physical-ensemble.yml

The verifier enumerates all eight even subsets and uses only Python's standard-library fractions.Fraction; no numerical matrix exponential or optimizer is involved.

## Scope and next action

Proved: exact complete even-principal-minor physical ensemble for N=4.

Not proved: physical convex-hull membership or non-membership for N=6, N=8, or N=42; no operational Choi/diamond statement follows.

Exact N=6 sub-result: the uniformly translated single-edge ansatz with a common cosine x cannot work. For a pair I, its averaged minor is 1-|∂I|(1-x)/6. Distances 2 and 3 both have |∂I|=4, so the ansatz predicts the same value for both, whereas the target is -1/5 at distance 2 and +1/5 at distance 3. This excludes only the common-angle single-edge ansatz.

Next highest-value action: search a richer six-cycle family, beginning with reflection-symmetric path-supported atoms or mixtures of two or more edge-rotation orbits.

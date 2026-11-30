# EUI research audit — Run 105 (2026-11-30)

## Repository and issue inspection

At the start of this run, the default branch was `main` at `e6479925297d2933a77dce6120e27b41a0c271b2`. The preceding commits added:
- an exact N=16 separator for the cycle-cut spin-reversal subfamily;
- an exhaustive exact verifier over all 65,535 nonempty cut patterns;
- a 512-bit Arb check showing that the Run-102 connected positive-coupling atom lies below that restricted functional's target score.

The latest open research issue is [#7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7). Other open tracks inspected include #5 (finite-pool versus full-family EUI gap), #6 (Appendix B per-instance L1 normalization), and #3 (type-1.2 Hamiltonian classification). The repository tree contains 1,599 paths and no `.tex`, `.bib`, `.bbl`, PDF, or separate supplementary source.

Recent reproducibility checks re-read:
- Run 104 exact restricted-subfamily verifier: [46347217546 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46347217546), job 141612243991;
- connected positive atom versus the Run-104 functional: [46347112818 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46347112818), job 141611896616;
- Run-102 full-16D pricing certificate: [46330571107 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46330571107), job 141560008909;
- exact N=4 single-atom ensemble: [46342954552 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46342954552).

## Highest-leverage unresolved issue selected

The exact Run-104 functional is a valid separator only for the 65,535-atom cycle-cut spin-reversal subfamily. The already certified Run-102 connected atom violates its inequality and lies below the target scalar score. I closed a remaining boundary ambiguity: the opposite side of the scalar target can also be attained by a **strictly-positive** cycle coupling vector, and both endpoints can be joined inside the positive orthant.

## New Run-105 result: a certified positive-coupling path crosses the restricted-dual target

Let (L) be the Run-104 rational D16-invariant functional and (L(\tau)=-8383/281151). Define:
- (c^-=(10^{-6},\ldots,10^{-6}));
- (c^+) as the exact-rational Run-102 connected atom, pinned by input SHA-256 `5af457f885bd9044ac37a3481ff52279d04c78384a707d0bcc5080351bc64a80) and parent Arb-certificate SHA-256 `e9f5947409c013a2a69528259c338076a0a0dbce439883beaf08bf5d55cb059f);
- (c(t)=(1-t)c^-+tc^+).

Every path coordinate is at least (10^{-6}). The independent 512-bit Arb verifier recomputes all 15 orbit terms and certifies:
- (L(Q(c^-))-L(\tau)=0.6011858396345787139295330855803465\ldots\pm7.75\times10^{-153}>0);
- (L(Q(c^+))-L(\tau)=-0.0579400448618612659732451400297774\ldots\pm4.28\times10^{-151}<0).

After 32 sign-certified bisection steps, the exact rational bracket is
[
t_- = 3982779497/4294967296,\qquad
t_+ = 1991389749/2147483648,
]
with width (2^{-32}). The endpoint differences remain strictly positive/negative:
- (f(t_-)=1.15291647106685758\ldots\times10^{-11}\pm3.35\times10^{-151});
- (f(t_+)=-2.47416073400638644\ldots\times10^{-10}\pm9.24\times10^{-152}).

Continuity of the matrix exponential, principal minors, and finite orbit functional plus the intermediate value theorem proves existence of at least one (t_*in(t_-,t_+)) with (L(Q(c(t_*)))=L(\tau)). No uniqueness or monotonicity is claimed.

This establishes a strictly-positive physical atom on the Run-104 target hyperplane. It is only a one-dimensional scalar projection result: it does not match the 256 invariant coordinates, prove full N=16 convex-hull membership, or exclude other global separators.

## Files and reproducibility

Added:
- `verify_n16_cycle_cut_dual_positive_path_crossing_arb.py`;
- `.github/workflows/eui-n16-cycle-cut-positive-path-crossing.yml`;
- `evidence/n16_cycle_cut_dual_positive_path_crossing_arb.json`;
- `THEORY_N16_POSITIVE_PATH_CROSSING_RESTRICTED_DUAL.md`.

Workflow [46348425854 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46348425854), job 141616110978, completed compilation, 512-bit endpoint/path verification, evidence validation, commit, and artifact upload. Artifact 15344763088.

Commits:
- verifier: `e8a0b1e34902be8dc81cae9476894367addda7d0`;
- workflow: `52034caa0004e23ea1a4a71337e13bee938497e3`;
- evidence: `afd8933e4a47e0d7bacd6ae9eca4eb2e9ae9295d`;
- theorem note: `9877d2d2221f3058ff57122ebfa23dfeea217830`.

## Updated small-size frontier

The current repository documents complete physical constructions for even sizes N=4, 6, 8, 10, 12, and 14. N=4 has a one-atom exact (\mathbb Q(\sqrt2)) construction; N=6 has exact physical constructions; N=8 has a 37-distinct-atom ensemble; N=10, 12, and 14 have positive physical ensembles. The N=16 cycle-cut spin-reversal ansatz is now exactly excluded, but the full 16-parameter family remains unresolved.

## Next highest-value action

Use the certified (t_*)-bracket as a reproducible seed for a constrained primal search on the scalar level set (L(v(Q(c)))=L(\tau)). Generate multiple strictly-positive 16D atoms on that level set, then solve for a convex combination matching the remaining 255 independent coordinates. Any candidate must be frozen as exact rational couplings and independently certified with exact-real weights, nonsingularity, and all 256 Arb moment checks. This is a search strategy, not a membership claim.

## Final status

- **Changed:** added a 512-bit Arb path-crossing verifier, CI workflow, machine evidence, and theorem note.
- **Verified:** strict endpoint signs, strict positivity along the path, a (2^{-32})-wide sign-changing rational bracket, and the IVT existence statement.
- **Blocked:** full N=16 moment-vector membership or a global full-family separator; N=42 full physical membership; operational Choi/diamond-distance bridge; formal manuscript/supplementary source.
- **Next:** exploit the certified scalar-level-set point to seed a 255-coordinate constrained primal search.

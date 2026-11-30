# EUI research audit — Run 106 (2026-11-30)

## Repository state inspected

- Repository: tengxianglin/EfficientUnitaryInversion
- Default branch: main
- HEAD at inspection: 2c58ce2cca8ff3e9d51822502fe578fc328bd5c5
- Repository tree: 1,604 paths.
- Latest commits at inspection: Run-105 positive-path theorem/evidence and notation corrections.
- Open research issues inspected: #7 (physical reachability of the SO(42) perfect-matching balanced-slice ensemble), #5 (finite-pool minimax versus full-family gap), #6 (Appendix B noise normalization), and #3 (type-1.2 classifier regression).
- The latest #7 comment records Run 105, an N=16 scalar-level-set crossing. The issue's central open question remains N=42 physical-family moment membership.
- README and the repository tree were inspected. The repository still contains no editable .tex/.bib/.bbl manuscript or separate supplementary source; the public manuscript remains arXiv:2506.20570v1.

## Highest-leverage issue selected

Issue #7 remains the central unresolved physical-reachability question. The existing N=42 theorem classified the signed perfect-matching atoms for N=42. This run generalizes that exact atom classification to every cycle size N=4m+2, gives a closed-form count, and makes the restricted matching-only moment obstruction explicit for the entire congruence class.

This is deliberately not presented as a solution to the full continuous cycle-exponential convex-hull problem.

## New general theorem

For N=2n with odd n>=3, a signed perfect-matching atom P_M D is an exponential of a real skew generator supported on the cycle if and only if M is a cyclic block-reflection matching: choose a nonempty cut set contained in one parity class, split the cycle into even paths, and reverse each path.

The full-support fixed-point-free cycle automorphisms are edge-axis reflections and the half-turn. Edge-axis reflections are included in the block-reflection class. The half-turn is excluded by a trace obstruction: the commuting-generator equations produce a real symmetric n-by-n matrix C with trace zero and eigenvalues -pi/2+2pi k_j, forcing sum k_j=n/4, impossible for odd n.

The Krawtchouk perfect-state-transfer chain gives the constructive converse on every even path block. Its use is based on Christandl et al., Phys. Rev. Lett. 92, 187902 (2004), arXiv:quant-ph/0309131; no novelty is claimed for the underlying perfect-transfer chain.

The number of distinct reachable matching atoms is
\[
|\mathcal B_{2n}|=n+\sum_{k=3}^{n}2\binom nk
=2^{n+1}-n^2-2.
\]

For N=42 (n=21), this is 4,193,861 of 41!! = 13,113,070,457,687,988,603,440,625, a fraction 12,227 / 38,230,526,115,708,421,584,375, approximately 3.1982295935435966e-19.

Every reachable matching is bipartite. For a same-parity pair, every reachable matching atom has zero 2x2 principal minor, whereas the target coordinate is -1/(2n-1). Thus a measure supported only on reachable matching atoms has a second-order coordinate gap 1/(2n-1); its total-variation distance from the uniform matching-index measure is at least 1/[2(2n-1)].

## Verification

Added a dependency-free exact enumerator for n=3,5,7,9,11 (N=6,10,14,18,22). It checks:
- the one-cut and two-cut sets generate the same n edge-axis reflections;
- for each k>=3, the 2*binom(n,k) same-parity cut sets produce distinct matchings;
- different k strata do not overlap;
- every generated matching pairs opposite parities;
- the exact count equals 2^(n+1)-n^2-2.

The N=42 count and fraction are computed exactly using integers and Fraction. The general theorem is analytic; the finite enumeration is a consistency check only.

## Scope and blockers

- Proved: exact individual reachability classification of signed perfect-matching atoms for all N=4m+2.
- Proved: exact count and matching-only second-order obstruction.
- Not proved: whether the balanced-slice target is in the convex hull or closed convex hull of all non-monomial cycle exponentials.
- Not proved: a global separating functional for the full continuous physical family.
- Not proved: a moment/program-mass to Choi trace-distance or channel diamond-distance bridge.
- Blocked: editable manuscript and supplementary source are absent from the repository.

## Next highest-value action

Do not expand the matching-only classification further. The decisive next step is to derive a cycle-family inequality or a positive measure supported on genuinely non-monomial cycle exponentials, using the full even-principal-minor target. Any finite-pool result must remain explicitly finite-pool until a continuum proof is supplied.


## CI closeout and exact-integer serialization repair

The first workflow run (46355825602) compiled successfully but failed the evidence comparison before artifact upload. Inspection of the committed JSON showed that JavaScript had serialized the 42-cycle total number of perfect matchings as a binary64 floating-point number, losing integer precision above 2^53. This was an evidence-serialization defect, not a failure of the enumeration or theorem.

The verifier was corrected to store the large total as a decimal string, and the evidence file was updated accordingly:
- verifier commit: f33e894511a168421122dae28ef3a5347ca5a74e;
- exact evidence commit: 32f9dab10d4b9b48e15f10520a82185ab61750eb.

The corrected workflow [46355910838 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46355910838) completed compilation, exact recomputation, whitespace checks, and artifact upload. Its log states:
- “PASS: committed evidence exactly matches dependency-free recomputation”;
- N=42 count: 4,193,861;
- exact fraction: 12,227 / 38,230,526,115,708,421,584,375.
Artifact 15348127802 has SHA-256 28c3e135aa67b0bab59197022368fe274116c702d57561e7503f6080baf1f9a9.

The corrected run is the reproducibility result to cite; the earlier failed run is retained in the audit trail rather than hidden.

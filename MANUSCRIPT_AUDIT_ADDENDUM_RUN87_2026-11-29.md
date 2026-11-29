# Manuscript audit addendum — Run 87 (2026-11-29)

## Selected issue

Continued Issue #7, the physical closed-convex-hull question. Rather than adding another period-two quartic coordinate, this run strengthened the exact reachability audit of the unrestricted perfect-matching benchmark.

## New theorem: block-reflection necessity

If a signed perfect-matching atom \(R_M=P_MD\) equals \(e^{A(c)}\) for a real skew generator supported on the 42-cycle, then \(A(c)\) commutes with \(R_M\). Conjugation by the signed matching permutation therefore preserves the nonzero-edge support graph of \(A\). Since \(e^A=R_M\) is block diagonal across support components, the matching involution must preserve each component individually.

- If the support is proper, its components are paths. A fixed-point-free path automorphism must be reversal of an even-vertex path.
- If the support is the full cycle, the matching is a fixed-point-free involutive dihedral automorphism: one of 21 edge reflections or the half-turn.

Thus every reachable matching is a cyclic block-reflection matching or a full-cycle involution.

## Exact N=42 counting bound

There are \(2^{20}=1,048,576\) ordered compositions of 21. Choosing one of 42 cycle cuts and a composition determines at most one matching by reversing each even block. The 21 full-cycle edge reflections are already included in the one-block cases; the half-turn adds one. Hence
\[
\#\{M:R_M=e^{A(c)}\text{ for some }c\}
\le42\cdot2^{20}+1=44,040,193.
\]

Since \(41!!=13,113,070,457,687,988,603,440,625\), the reachable fraction inside the uniform perfect-matching support is at most
\[
\frac{44,040,193}{41!!}
=\frac{1,914,791}{570,133,498,160,347,330,584,375}
<3.359\times10^{-18}.
\]
This is approximately \(1.1601\times10^{12}\) times sharper than the previous \(21!/41!!\) parity-only upper bound.

## Verification

A dependency-free exact verifier:
- enumerates the block-reflection candidates for N=4,6,8,10;
- checks their exact rational cycle-commutant ranks;
- reproduces candidate counts 3, 6, 15, 38;
- recomputes \(2^{20}\), \(41!!\), the exact reduced fraction, and the N=42 upper bound.

Artifacts:
- [Theory](THEORY_CYCLE_MATCHING_BLOCK_REFLECTION_BOUND_N42.md)
- [Verifier](verify_cycle_matching_block_reflection_bound.py)
- [Machine evidence](evidence/cycle_matching_block_reflection_bound_n42.json)
- [Workflow](.github/workflows/eui-cycle-matching-block-reflection-bound.yml)

## Scope and next action

This is a much stronger restriction on the atoms in the particular uniform perfect-matching representation. It is **not** a global separator and does not imply that the balanced-slice target is outside the closed convex hull of all \(e^{A(c)}\). Another physical positive measure with non-permutation atoms remains possible. No Choi or diamond-distance claim follows.

The next highest-value task remains the original Issue #7 question: either construct a positive measure over general cycle exponentials matching the complete even-minor hierarchy, or find a global separating functional valid for every real cycle coupling vector. The matching-atom bound should be used as a benchmark, not mistaken for that result.

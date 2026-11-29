# Manuscript / repository audit — Run 90 (2026-11-29)

## Repository state and issue selection

- Repository: \`tengxianglin/EfficientUnitaryInversion\`, default branch \`main\`.
- Pre-run HEAD: \`698c5d137dc4c0c7ecd47326bd86d15aec938b55\`.
- Inspected the latest 12 commits, repository metadata, open Issues #7, #5, #6, and #3, the latest Issue #7 discussion, the N=4/N=6 notes and certificates, and the existing N=8/N=10 physical-ensemble notes and verifiers.
- Selected Issue #7: exact physical closed-convex-hull membership remains the central unresolved question.
- Important audit correction: N=8 and N=10 complete physical constructions already exist in the repository. The N=8 result is a 37-distinct-atom exact rational ensemble; the N=10 result is a 13-base-atom, 260-labelled-image ensemble with a 512-bit Arb positivity certificate. Thus the previous Run-89 suggestion to make N=8 the next test was stale. N=12 is the next even size not already solved by a complete physical construction.

## Public manuscript audit

The public preprint remains Yin Mo, Tengxiang Lin, and Xin Wang, *Efficient Inversion of Unknown Unitary Operations with Structured Hamiltonians*, arXiv:2506.20570v1 (25 June 2025): https://arxiv.org/abs/2506.20570. Its abstract concerns structured-Hamiltonian unitary inversion and resource/query reductions. GitHub code search and the repository's prior audits did not surface an editable TeX/BibTeX manuscript or independent supplementary source. No formal manuscript text was modified.

## New exact N=12 result

Added an exact D12-invariant moment-coordinate reduction for the N=12 cycle family.

- Raw even-subset orbit counts at orders 0,2,4,6,8,10,12: 1,6,29,50,29,6,1.
- Pair identity fixes one of six pair orbits, leaving five.
- The 12-by-29 triple/quartic incidence matrix has exact rational rank 12; the selected pivot determinant is 768, leaving 17 free quartic coordinates.
- Sixth-order complementarity reduces 50 raw orbits to 35 complement classes (20 fixed, 15 paired).
- The 38-by-35 quintic/sixth incidence matrix has exact rational rank 23; its selected pivot determinant is -576, leaving 12 free sixth-order coordinates.
- Orders 8,10,12 follow by complementary minors.
- Therefore the full D12-invariant even-minor hierarchy has 34 nonconstant coordinates plus normalization. If feasible, Carathéodory gives a witness with at most 35 D12-symmetrized base physical atoms.

The result is an exact reduction theorem, not an N=12 physical ensemble and not a global obstruction.

## Reproducibility artifacts

- \`THEORY_N12_DIHEDRAL_MOMENT_INCIDENCE_REDUCTION.md\`
- \`verify_n12_moment_incidence_reduction.py\`
- \`evidence/n12_moment_incidence_reduction.json\`
- \`.github/workflows/eui-n12-moment-incidence-reduction.yml\`

The verifier is dependency-free and uses exact rational elimination and Bareiss determinants. The workflow reruns it and checks byte-for-byte evidence reproducibility.

## Remaining blockers and next action

- N=12 physical convex-hull membership is still open.
- N=42 physical convex-hull membership / global separation remains open.
- No Choi/diamond operational bridge follows from these moment reductions.
- Next: use the 35-coordinate system to discover a support of at most 35 strictly positive physical base atoms, then define the exact-real weights by the selected square moment system and certify nonsingularity/positivity independently. Any finite-pool failure must be followed by continuous pricing before a global no-go is claimed.

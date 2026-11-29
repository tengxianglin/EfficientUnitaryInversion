# Run 85 same-support reweighting obstruction (2026-11-29)

## Statement

Freeze the 48 period-two coupling orbits from Run 85, with each orbit represented by the pair of physical atoms ((a_j,b_j)) and ((b_j,a_j)). Let (Minmathbb R^{48	imes48}) be the exact-real defining-moment matrix used by the Run-85 Arb verifier:

- 30 independent pair-feature rows;
- 11 complete quartic (D_{42})-orbit representative rows;
- 6 degree-eight harmonic probe rows;
- one normalization row.

Let (b) be the corresponding target vector. The verifier certifies (det M
e0), so the 48 defining equations (Mx=b) have a unique real solution (x=w). The same verifier certifies (w_j>0).

For the next quartic representative
[
I_{12}=(0,4,12,32),qquad |mathcal O_{D_{42}}(I_{12})|=84,
]
the exact-real residual at this unique vector is
[
sum_{j=1}^{48}w_j,rac{
det Q(a_j,b_j)_{I_{12},I_{12}}+
det Q(b_j,a_j)_{I_{12},I_{12}}
}{2}
-rac1{533}
e0.
]
The independent Arb verifier encloses this residual in an interval disjoint from zero.

**Theorem (same-support no-reweighting).** No real reweighting of these 48 translation-paired atom orbits can preserve all 48 Run-85 defining constraints and also match the twelfth quartic target. In particular, no nonnegative reweighting and no deletion of atoms from this frozen support can do so.

Proof: nonsingularity makes (w) the unique solution of the defining system. Its twelfth-quartic residual is certified nonzero. Any other real weight vector satisfying the first 48 equations must equal (w), and therefore has the same nonzero residual. This argument does not rely on positivity of the alternative weights.

A measure supported on the 96 labelled atoms that matched the full translation-invariant target could first be averaged with its one-site translate. The support is closed under that translation, which exchanges ((a_j,b_j)) and ((b_j,a_j)); the averaged law is therefore represented by the 48 paired orbit masses. The 30 pair rows are necessary target equations, while the quartic and degree-eight rows are explicitly paired averages. Hence the same-support obstruction applies to any full-target law confined to these 96 labels.

## Certified evidence

The verifier imports the frozen Run-85 reconstruction, independently recomputes the 48-by-48 Arb matrix and its determinant, reconstructs the unique exact-real weights, and evaluates the next quartic residual from both physical orientations.

Machine certificate:
`evidence/n42_run85_same_support_reweighting_no_go_arb.json`.

Reproducer:
`verify_n42_run85_same_support_reweighting_no_go_arb.py`.

## Scope

This is a finite-support exclusion. It does **not** exclude:

- a different 48-orbit or larger period-two support;
- a non-period-two cycle-coupling ensemble;
- either holonomy sector outside the positive period-two subfamily;
- the full continuous real cycle-exponential family.

The result makes the next search requirement precise: at least one genuinely new period-two orbit (or a different support) is necessary; simply re-solving the 48 existing weights cannot add (I_{12}).

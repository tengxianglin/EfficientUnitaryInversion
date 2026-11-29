# Manuscript audit addendum — Run 89 N=6 continuation (2026-11-29)

## New exact physical construction

The N=4 exact construction has now been extended to N=6.

A base physical coupling vector has the form
\[
c=(0,x/2,y/2,y/2,x/2,0).
\]
Its support is a five-site path plus one isolated site. Let \(s=\sqrt{x^2+2y^2}\). The pair-orbit averages of the base exponential are
\[
m_1=
\frac{
\cos x\cos s(x^2+3y^2)
+\cos x(2x^2+3y^2)
+\cos s(2x^2+y^2)
+\sin x\sin s\,xs+x^2+5y^2
}{6(x^2+2y^2)},
\]
\[
m_2=\frac{\cos x\cos s+\cos x+\cos s}{3}.
\]
A 256-bit Arb Krawczyk certificate proves that \(m_1=1/5\), \(m_2=-1/5\) has a unique solution in the frozen rational box centered at
\[
(-1.734255961719231,\ 0.862550007372614)
\]
with radius \(10^{-10}\) in each coordinate.

Average the six cyclic translates of this base atom with weights \(1/6\). The distance-1 and distance-2 pair moments are then \(1/5\) and \(-1/5\). The generator spectrum is \(0,0,\pm ix,\pm is\), so
\[
e_2(R)=3+4(\cos x\cos s+\cos x+\cos s)=3+12m_2.
\]
Counting the 6, 6, and 3 pairs at cyclic distances 1, 2, and 3 gives
\[
6m_1+6m_2+3m_3=e_2(R),
\]
hence \(m_3=1+2m_2-2m_1=1/5\). All pair moments match. Jacobi's complementary-minor identity for \(SO(6)\), together with complement symmetry of the target, gives all quartic moments; determinant one gives order six. Thus the complete even-principal-minor hierarchy matches for N=6.

## Evidence and verification

- Theory: THEORY_N6_EXACT_PHYSICAL_CYCLE_ENSEMBLE.md
- 256-bit Arb Krawczyk verifier: verify_n6_cycle_physical_balanced_slice_ensemble_arb.py
- Machine certificate: evidence/n6_cycle_physical_balanced_slice_ensemble_arb.json
- CI: .github/workflows/eui-n6-physical-ensemble-arb.yml

This is an exact existence proof based on interval Newton/Krawczyk inclusion, not a floating-point root claim. The six ensemble weights are exactly \(1/6>0\).

## Scope

Proved: complete physical even-principal-minor convex-hull membership for N=4 and N=6.

Still open: N=8 and, most importantly, N=42. The N=6 construction is path-supported and uses unrestricted real couplings; a sign-restricted control model requires separate analysis. No Choi/diamond operational statement follows.

# N=42 positive period-two ensemble matching six degree-eight harmonic orbits

Date: 2026-11-29. Run 80. Related: Issue #7, Runs 70–79.

## Main result

A new strictly-positive physical ensemble is now certified for the N=42 cycle family. It simultaneously matches:

1. all 861 second-order principal-minor coordinates;
2. six complete fourth-order translation orbits, containing 231 distinct quartets;
3. six distinct degree-eight balanced-slice harmonic D42-orbits, containing 294 distinct eight-sets.

The ensemble has 44 period-two base atoms. Each base atom
\[
c^{(\ell)}=(a_\ell,b_\ell,a_\ell,b_\ell,\ldots,a_\ell,b_\ell),
\qquad a_\ell,b_\ell>0,
\]
is averaged with its one-site translate
\[
T c^{(\ell)}=(b_\ell,a_\ell,b_\ell,a_\ell,\ldots,b_\ell,a_\ell).
\]
Thus the physical support has 88 atoms. The equal two-point orbit average is D42-invariant: translation by two fixes each pattern, translation by one exchanges the two patterns, and a cycle reflection also exchanges them.

This is a stronger partial construction than the Run 79 one-coordinate cancellation. The Run 79 opposite-sign atom is retained with exact mass 1/10000, while the other 43 positive weights are re-solved so that all previous pair and six-quartic constraints remain exact and six independent degree-eight harmonic orbit coordinates vanish simultaneously.

## Moment constraints

Write
\[
Q(c)=e^{A(c)}D,\qquad
D=\operatorname{diag}(1,-1,\ldots,1,-1).
\]
For every real cycle coupling vector, Q is a real symmetric involution with signature (21,21). The balanced-slice target moments are
\[
\mu_2=-\frac1{41},\qquad
\mu_4=\frac1{533},\qquad
\mu_6=-\frac5{19721},\qquad
\mu_8=\frac1{19721}.
\]

The exact-real weights \(w_\ell\) satisfy
\[
w_\ell>0,\qquad \sum_{\ell=1}^{44}w_\ell=1,
\]
and the physical ensemble is
\[
\mathbb P=\sum_{\ell=1}^{44}\frac{w_\ell}{2}
\left(\delta_{c^{(\ell)}}+\delta_{Tc^{(\ell)}}\right).
\]

### All pair coordinates

For every two-set I,
\[
\mathbb E_{\mathbb P}\det Q(c)_{I,I}=-\frac1{41}.
\]
The independent 43-by-43 solve uses 30 independent period-two pair equations; the remaining pair constraints follow from the involution row-norm identity and are also checked directly. The Arb verifier checks all
\[
\binom{42}{2}=861
\]
unordered pairs.

### Six complete quartic translation orbits

The representatives are
\[
\begin{aligned}
&(0,1,2,3),\quad (0,3,10,15),\quad (0,2,4,6),\\
&(0,10,20,30),\quad (0,2,21,23),\quad (6,13,14,30).
\end{aligned}
\]
Their orbit sizes are \(42,42,42,42,21,42\), respectively. The six orbits are disjoint, so the verifier checks 231 distinct quartic coordinates, all equal to \(1/533\).

### Six degree-eight harmonic D42-orbits

For an eight-set S, define the local harmonic coordinate
\[
\begin{aligned}
W_{S,8}(Q)={}&\det Q_{S,S}
+\frac1{29}\sum_{\substack{K\subset S\\|K|=6}}\det Q_{K,K}\\
&+\frac3{899}\sum_{\substack{K\subset S\\|K|=4}}\det Q_{K,K}
+\frac5{9889}\sum_{\substack{K\subset S\\|K|=2}}\det Q_{K,K}
+\frac1{9889}.
\end{aligned}
\]
Run 79 proves that this is exactly one coordinate of the degree-eight harmonic projection on the balanced slice, for every real symmetric involution with signature (21,21). Its target expectation is exactly zero. It requires only 128 local terms rather than all \(\binom{42}{8}=118,030,185\) eighth-order coordinates.

The six representatives used here are
\[
\begin{aligned}
&(0,1,2,3,4,5,6,7),\\
&(0,2,4,6,8,10,12,14),\\
&(0,1,8,9,16,17,24,25),\\
&(0,5,10,15,20,25,30,35),\\
&(0,1,2,3,20,21,22,23),\\
&(0,2,5,9,14,20,27,35).
\end{aligned}
\]
Their D42 orbit sizes are \(42,42,42,42,42,84\), so they represent 294 distinct degree-eight harmonic coordinates. The exact-real ensemble satisfies
\[
\mathbb E_{\mathbb P}W_{S,8}(Q(c))=0
\]
for each representative. Since the ensemble is D42-invariant and the local harmonic coordinates transform covariantly, the equality extends to every eight-set in each of these six D42-orbits.

These are harmonic-projection coordinates, not raw eighth-order principal-minor constraints. The result does not claim that all 294 raw eighth-order moments equal the target.

## Exact-real weight certificate

The frozen decimal couplings are interpreted as exact rational numbers. The last base atom is the Run 79 opposite-sign atom
\[
(a_{44},b_{44})=(39.15034445617456,177.0312735932429)
\]
and is assigned the exact mass
\[
w_{44}=\frac1{10000}.
\]

The remaining 43 weights are the unique solution of a 43-by-43 exact-real moment system consisting of:

- 30 independent pair equations;
- six quartic-orbit equations;
- six degree-eight harmonic equations;
- one normalization equation.

At 256-bit Arb precision, the determinant of the free moment matrix is enclosed by
\[
[-5.03166583979142718289179477559872244840804279438005030164827268278\times10^{-58}
\ \pm 7.39\times10^{-124}],
\]
which excludes zero. The exact-real free weights are all strictly larger than \(1/10000\). The smallest free-weight interval is
\[
[0.00014174816113733346845438228285752690541441395805272692906203420103152
\ \pm 5.31\times10^{-72}].
\]
The largest weight interval is
\[
[0.08529055724521695779436859622091898017729673950856169800865202103871414
\ \pm 4.34\times10^{-72}].
\]
The total-weight interval contains one:
\[
[1\pm2.20\times10^{-70}].
\]
Every one of the 44 base atoms has \(a_\ell,b_\ell>0\), hence all 88 physical atoms have strictly positive cycle couplings.

The pair verifier checks all 861 coordinates; the quartic verifier checks all 231 translated coordinates; the degree-eight verifier checks all six harmonic expectations with intervals containing zero. The largest pair-residual enclosure radius is below \(9\times10^{-72}\). These are outward-rounded Arb certificates, not binary64 residual claims.

## Discovery versus proof

The support was discovered by a HiGHS feasibility LP over 20,000 independently log-uniform positive period-two candidates:
\[
a,b\in[10^{-2},10^{2.7}],
\]
using NumPy 2.3.5, SciPy 1.17.0, and seed 2026112901. The discovery pool was augmented by the Run 77 37-atom support and the frozen Run 79 opposite-sign atom, whose mass was constrained to be at least 1/10000. The binary64 scaled equality residual was \(5.91\times10^{-14}\).

That LP is discovery only. The proof does not use its approximate weights. The Arb verifier reconstructs the unique exact-real weights from the frozen decimal couplings, proves the 43-by-43 matrix invertible, and independently checks positivity and every claimed moment coordinate.

The frozen atom input SHA-256 is
9c0c79eb6e0155f7cf5cb0d482e2d3b09a99c3acb80f7251d0fda0a86430cf81.

## Reproducibility

- Frozen 44-atom support: evidence/n42_period_two_six_quartic_six_degree8_atoms.json
- Deterministic discovery script: discover_n42_period_two_six_quartic_six_degree8_ensemble.py
- Reproduced discovery transcript: evidence/n42_period_two_six_quartic_six_degree8_discovery.json
- Independent 256-bit Arb verifier: verify_n42_period_two_six_quartic_six_degree8_ensemble_arb.py
- Machine certificate: evidence/n42_period_two_six_quartic_six_degree8_ensemble_arb.json
- Local harmonic identity regression: verify_harmonic_coordinate_pricing.py
- CI workflow: .github/workflows/eui-n42-period-two-six-degree8-ensemble.yml
- Initial Arb verification: [46172703132 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46172703132)
- Final discovery-plus-Arb verification: [46173122763 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46173122763)
- Final evidence commit: ae65abbdb525c7cf56825ccb739ffbd6c0663a63

The one-probe intermediate design is also retained at
evidence/n42_period_two_six_quartic_degree8_ensemble_arb.json; the six-probe construction above is the stronger Run 80 result.

## Scope and remaining blockers

This is an exact positive physical partial ensemble, not a complete solution of Issue #7. It does not match all 1,440 quartic D42-orbits, all degree-eight harmonic orbits, or all even-moment orders. It proves neither full physical convex-hull membership nor a global separator. It also gives no Choi trace-distance or diamond-norm guarantee.

Next highest-value action: use this 44-atom exact ensemble as the warm start for column generation over the remaining quartic D42-orbits, while adding higher even harmonic pricing coordinates (degrees 10, 12, ..., 20). Any extension must preserve strict positivity and be independently Arb-certified. The operational bridge to Choi/diamond error remains a separate theorem problem.

## Literature boundary

The balanced-slice harmonic decomposition, down-operator characterization, and Johnson-scheme representation theory are established mathematics, not claimed as new. Relevant references include Filmus–Mossel, *Harmonicity and Invariance on Slices of the Boolean Cube*, CCC 2016, DOI 10.4230/LIPIcs.CCC.2016.16, and Filmus–Kindler–Mossel–Wimmer, *Invariance Principle on the Slice*, DOI 10.1145/3186590. The EUI-specific contribution is the compact principal-minor pricing identity for the cycle involution and the certified positive physical ensemble satisfying the stated multi-order partial moment constraints.

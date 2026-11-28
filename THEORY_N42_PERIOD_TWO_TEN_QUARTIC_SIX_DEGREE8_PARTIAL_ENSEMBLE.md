# N=42 positive period-two ensemble matching ten quartic D42 orbits and six degree-eight harmonic probes

## Statement and scope

Let \(A(c)\) be the real skew-symmetric nearest-neighbour generator on the 42-cycle used by the EUI implementation, with edge couplings \(c_j\), and let
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q(c)=e^{A(c)}D.
\]
For a period-two coupling vector write \(c_{2k}=a\), \(c_{2k+1}=b\), \(k=0,\ldots,20\). Denote this atom by \(Q(a,b)\); its one-site translate is \(Q(b,a)\).

The frozen support contains 47 strictly-positive base parameter pairs \((a_j,b_j)\) and exact-real weights \(w_j\). Define the one-site-symmetrized probability measure
\[
\mu_{10}=\sum_{j=1}^{47}\frac{w_j}{2}
\left(\delta_{Q(a_j,b_j)}+\delta_{Q(b_j,a_j)}\right).
\]
The two labels in each pair are counted with multiplicity; all 94 displayed physical couplings are strictly positive.

**Certified partial-moment theorem.** There exists such a strictly-positive period-two measure \(\mu_{10}\) for which:

1. every one of the \(\binom{42}{2}=861\) unordered pair principal-minor coordinates has expectation \(-1/41\);
2. every coordinate in the following ten complete quartic \(D_{42}\)-orbits has expectation \(1/533\), covering 609 four-subsets;
3. each of the six frozen degree-eight harmonic probe expectations listed below is zero.

The claim is an exact-real existence statement for this finite list of moments, not a complete even-moment design.

## Ten defining quartic orbit representatives

\[
\begin{aligned}
&(0,1,2,3), &&(0,3,10,15), &&(0,2,4,6),\\
&(0,10,20,30), &&(0,2,21,23), &&(6,13,14,30),\\
&(0,1,8,12), &&(0,6,17,31), &&(0,6,13,30),\\
&(0,1,10,12).
\end{aligned}
\]
Their \(D_{42}\)-orbit sizes sum to 609. The target is constant on each orbit because the measure is \(D_{42}\)-invariant.

## Six degree-eight harmonic probes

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
These are six selected harmonic probes, not all degree-eight coordinates.

## Certification route

The 47 defining equations consist of 30 independent pair-feature rows, ten quartic rows, six degree-eight harmonic rows, and normalization. The frozen decimal couplings define exact rational inputs to the interval reconstruction. At 512-bit Arb precision:

- the \(47\times47\) moment matrix determinant interval excludes zero;
- the unique reconstructed exact-real weights are all strictly positive;
- the weight-sum interval contains one;
- all 861 pair coordinates, 609 defining quartic coordinates, and six degree-eight probe expectations pass interval verification.

The discovery stage screened three deterministic 50,000-column log-uniform pools and used a finite-difference log-coupling sensitivity diagnostic to choose a support. Those floating-point diagnostics are not part of the proof. The proof is the independent Arb reconstruction from the frozen decimal couplings.

## Complete quartic audit of this particular measure

A separate 512-bit Arb pass enumerated all 1,440 \(D_{42}\) quartic orbits, whose sizes sum to all 111,930 four-subsets. Exactly ten residual intervals contain zero (the ten defining orbits); the other 1,430 intervals strictly exclude zero, with no nondefining interval ambiguity.

- Closest strict mismatch: representative \((0,6,14,32)\), orbit size 84,
  \[
  \mathbb E_{\mu_{10}}\det Q_{I,I}-\frac1{533}
  \in[-1.9183453637181496\ldots\times10^{-7}\ \pm 8.40\times10^{-131}].
  \]
- Largest strict mismatch: representative \((0,1,12,13)\), orbit size 42,
  \[
  \mathbb E_{\mu_{10}}\det Q_{I,I}-\frac1{533}
  \in[0.0050589839136268860\ldots\ \pm 9.15\times10^{-131}].
  \]

Thus this measure is a rigorously certified partial ensemble, and the full quartic audit rigorously shows that this particular measure does not match the other 1,430 quartic orbits.

## What this does not prove

It does **not** establish that the complete quartic target is impossible for another period-two measure, nor that it is impossible for the full real 42-cycle exponential family. It does not match all degree-eight coordinates or all even orders. It provides no Choi- or diamond-norm guarantee and does not by itself establish the intended operational inversion claim.

## Reproduction

- [Frozen 47-atom support](evidence/n42_period_two_ten_quartic_six_degree8_atoms.json)
- [Discovery diagnostics](evidence/n42_period_two_ten_quartic_six_degree8_discovery.json)
- [512-bit Arb defining-moment certificate](evidence/n42_period_two_ten_quartic_six_degree8_ensemble_arb.json)
- [512-bit full quartic audit](evidence/n42_period_two_ten_quartic_six_degree8_all_quartics_arb.json)
- [Discovery script](discover_n42_period_two_ten_quartic_six_degree8_ensemble.py)
- [Arb verifier](verify_n42_period_two_ten_quartic_six_degree8_ensemble_arb.py)
- [Full-orbit verifier](verify_n42_period_two_ten_quartic_six_degree8_all_quartics_arb.py)
- [CI workflow](.github/workflows/eui-n42-ten-quartic-full-audit.yml)

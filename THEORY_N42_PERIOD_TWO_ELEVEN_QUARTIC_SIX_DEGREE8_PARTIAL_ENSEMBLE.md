# N=42 positive period-two ensemble matching eleven quartic D42 orbits and six degree-eight harmonic probes

## Statement and scope

Let \(A(c)\) be the real skew-symmetric nearest-neighbour generator on the 42-cycle used by the EUI implementation, and let
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q(c)=e^{A(c)}D.
\]
For a period-two coupling vector write
\[
c_{2k}=a,\qquad c_{2k+1}=b,\qquad k=0,\ldots,20.
\]
The one-site translate exchanges \(a\) and \(b\).

The frozen support contains 48 strictly positive base pairs \((a_j,b_j)\), with exact-real weights \(w_j\). Define
\[
\mu_{11}=\sum_{j=1}^{48}\frac{w_j}{2}
\left(\delta_{Q(a_j,b_j)}+\delta_{Q(b_j,a_j)}\right).
\]
The two labels are retained with multiplicity. Every coupling in all 96 displayed physical labels is strictly positive.

**Certified partial-moment theorem.** There exists such a strictly-positive period-two measure \(\mu_{11}\) for which:

1. all \(\binom{42}{2}=861\) unordered pair principal-minor coordinates have expectation \(-1/41\);
2. all coordinates in the following eleven complete quartic \(D_{42}\)-orbits have expectation \(1/533\), covering 693 four-subsets;
3. each of the six degree-eight harmonic probe expectations listed below is zero.

This is an exact-real existence statement for the listed finite set of moments. It is not a complete quartic, degree-eight, or all-even-moment design.

## Eleven defining quartic orbit representatives

\[
\begin{aligned}
&(0,1,2,3), &&(0,3,10,15), &&(0,2,4,6),\\
&(0,10,20,30), &&(0,2,21,23), &&(6,13,14,30),\\
&(0,1,8,12), &&(0,6,17,31), &&(0,6,13,30),\\
&(0,1,10,12), &&(0,6,14,32).
\end{aligned}
\]
Their \(D_{42}\)-orbit sizes sum to 693.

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

## Exact-real certification

The 48 defining equations consist of 30 independent pair-feature rows, eleven quartic rows, six degree-eight harmonic rows, and normalization. The frozen decimal coupling strings are treated as exact rational inputs. At 512-bit Arb precision, the independent verifier reconstructs the exact-real moment matrix and its unique weight vector.

The certificate establishes:

- the \(48\times48\) moment-matrix determinant interval excludes zero:
  \[
  [2.07206247548376579750581144924082580857\ldots\times10^{-67}
  \ \pm 2.58\times10^{-201}];
  \]
- the minimum exact-real weight is strictly positive:
  \[
  [0.0004851465945328534867748339469465701264\ldots
  \ \pm 6.07\times10^{-135}]>0;
  \]
- the maximum weight is approximately \(0.0674882199827365\);
- the weight-sum interval contains one;
- all 861 pair coordinates, all 693 coordinates in the eleven quartic orbits, and all six degree-eight harmonic probe expectations pass interval verification;
- all 96 physical coupling labels are strictly positive.

The discovery stage used three deterministic pools of 50,000 log-uniform candidates each, with NumPy 2.3.5 and SciPy 1.17.0, and selected seed 2026112932. The candidate search and its finite-difference sensitivity score are discovery diagnostics only. The proof is the independent Arb reconstruction from the frozen decimal couplings.

## Complete quartic audit of this particular measure

A separate 512-bit Arb pass enumerated all 1,440 \(D_{42}\) quartic orbits, covering all 111,930 four-subsets.

- Exactly eleven residual intervals contain zero: the eleven defining quartic orbits.
- The other 1,429 orbit residuals strictly exclude zero.
- There are zero nondefining intervals inconclusive at 512 bits.

The closest strict mismatch is
\[
I=(0,4,12,32),\qquad |\mathcal O_{D_{42}}(I)|=84,
\]
with
\[
\mathbb E_{\mu_{11}}\det Q_{I,I}-\frac1{533}
\in[-2.9385872957820168940960508536729786\ldots\times10^{-7}
\ \pm 6.48\times10^{-130}].
\]
The largest strict mismatch is represented by \((0,2,20,24)\), with residual approximately \(+0.00480763992567603\).

This is a complete quartic audit of the frozen measure. The 1,429 strict mismatches do not rule out a different period-two measure, a measure with more support, or a measure in the full real cycle-exponential family.

## Reproduction

- [Frozen 48-atom support](evidence/n42_period_two_eleven_quartic_six_degree8_atoms.json)
- [Deterministic discovery diagnostics](evidence/n42_period_two_eleven_quartic_six_degree8_discovery.json)
- [512-bit exact-real Arb certificate](evidence/n42_period_two_eleven_quartic_six_degree8_ensemble_arb.json)
- [Complete 1,440-orbit quartic audit](evidence/n42_period_two_eleven_quartic_six_degree8_all_quartics_arb.json)
- [Discovery script](discover_n42_period_two_eleven_quartic_six_degree8_ensemble.py)
- [Defining-moment verifier](verify_n42_period_two_eleven_quartic_six_degree8_ensemble_arb.py)
- [Full quartic audit verifier](verify_n42_period_two_eleven_quartic_six_degree8_all_quartics_arb.py)
- [CI workflow](.github/workflows/eui-n42-eleven-quartic-full-audit.yml)
- [Successful workflow 46197867063](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46197867063)
- Evidence commit: 4a1d33b7dcf951c943c8792c78fb6bca98f07e73

## What remains open

This result does not establish complete quartic feasibility for the period-two family, much less for all real cycle couplings. It does not match all degree-eight coordinates or all even orders. It gives no Choi- or diamond-norm guarantee. The central Issue #7 convex-hull question remains open.

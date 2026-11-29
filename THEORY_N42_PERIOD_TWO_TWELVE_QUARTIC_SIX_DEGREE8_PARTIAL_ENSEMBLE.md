# N=42 strictly-positive period-two ensemble: twelve quartic D42 orbits

## Statement and scope

Let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j
\]
on the 42-cycle (indices modulo 42), with all other entries zero, and set
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q(c)=e^{A(c)}D.
\]
For period-two couplings, write (c_{2k}=a), (c_{2k+1}=b), (k=0,\ldots,20). A one-site translation exchanges ((a,b)) and ((b,a)).

The frozen Run-86 support has 49 strictly-positive base pairs ((a_j,b_j)), with exact-real weights (w_j), and defines
\[
\mu_{12}=\sum_{j=1}^{49}\frac{w_j}{2}
\left(\delta_{Q(a_j,b_j)}+\delta_{Q(b_j,a_j)}\right).
\]
Thus there are 98 labelled physical atoms, all with strictly-positive couplings.

**Certified partial-moment theorem.** The exact-real probability measure (mu_{12}) satisfies:
1. all 861 unordered pair principal-minor coordinates have expectation (-1/41);
2. every coordinate in the following twelve complete quartic (D_{42})-orbits has expectation (1/533), covering 777 four-subsets;
3. the six degree-eight harmonic probe expectations listed below are zero.

This is not a complete quartic, degree-eight, or all-even-moment design.

## Twelve defining quartic orbit representatives

\[
\begin{aligned}
&(0,1,2,3),\quad (0,3,10,15),\quad (0,2,4,6),\\
&(0,10,20,30),\quad (0,2,21,23),\quad (6,13,14,30),\\
&(0,1,8,12),\quad (0,6,17,31),\quad (0,6,13,30),\\
&(0,1,10,12),\quad (0,6,14,32),\quad (0,4,12,32).
\end{aligned}
\]
The (D_{42})-orbit sizes sum to 777.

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

## Exact-real Arb certification

The 49 defining equations consist of 30 independent pair-feature rows, twelve quartic rows, six degree-eight harmonic rows, and normalization. The 49 frozen coupling pairs are interpreted as exact rational numbers through their decimal strings. At 512-bit Arb precision, the independent verifier certifies:

- the (49\times49) determinant interval
  \[
  [-3.0452885955599315763873686565399844\ldots\times10^{-66}
  \ \pm2.45\times10^{-200}]
  \]
  excludes zero;
- the minimum exact-real weight interval is
  \[
  [7.9433610604210728548484633492154489\ldots\times10^{-7}
  \ \pm5.79\times10^{-135}]>0;
  \]
- the weight-sum interval contains one;
- all 861 pair coordinates, all 777 coordinates in the twelve quartic orbits, and all six harmonic probes pass interval verification;
- all 98 labelled physical coupling vectors are strictly positive.

The discovery stage screened three deterministic 50,000-column log-uniform pools (NumPy 2.3.5, SciPy 1.17.0), with seeds 2026112940, 2026112941, and 2026112942. All three produced positive full-rank supports. The selected seed was 2026112940. Its binary64 scaled residual was (4.16\times10^{-17}), its discovery minimum weight was (7.94\times10^{-7}), and its 2-norm condition number was approximately 78,452. These are discovery diagnostics only; the proof is the independent Arb reconstruction.

## Complete quartic audit of this particular measure

A separate 512-bit Arb pass enumerated all 1,440 (D_{42}) quartic orbits covering all 111,930 four-subsets.

- Exactly twelve residual intervals contain zero: the twelve defining orbits.
- The remaining 1,428 orbit residuals strictly exclude zero.
- There are zero nondefining intervals inconclusive at 512 bits.

The closest strict mismatch is
\[
I_{13}=(0,3,8,30),\qquad |\mathcal O_{D_{42}}(I_{13})|=84,
\]
with residual interval
\[
[2.9358286353147556635060888140724978615\ldots\times10^{-7}
\ \pm3.25\times10^{-129}].
\]
The largest strict mismatch is represented by ((0,2,20,24)), orbit size 42, with residual approximately (+0.0056210913468554862).

This is a complete quartic audit of the frozen measure only. The 1,428 strict mismatches do not rule out another period-two support, a larger support, or the full real cycle-exponential family.

## Reproduction

- Frozen support: `evidence/n42_period_two_twelve_quartic_six_degree8_atoms.json`
- Discovery diagnostics: `evidence/n42_period_two_twelve_quartic_six_degree8_discovery.json`
- 512-bit exact-real certificate: `evidence/n42_period_two_twelve_quartic_six_degree8_ensemble_arb.json`
- Full quartic audit: `evidence/n42_period_two_twelve_quartic_six_degree8_all_quartics_arb.json`
- Discovery script: `discover_n42_period_two_twelve_quartic_six_degree8_ensemble.py`
- Defining-moment verifier: `verify_n42_period_two_twelve_quartic_six_degree8_ensemble_arb.py`
- Full quartic verifier: `verify_n42_period_two_twelve_quartic_six_degree8_all_quartics_arb.py`
- Workflow 46207637318: SUCCESS.

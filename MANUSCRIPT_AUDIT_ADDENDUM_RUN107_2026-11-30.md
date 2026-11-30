# EUI research audit — Run 107 (2026-11-30)

## Highest-leverage issue

Issue #7 remains the central unresolved reachability question: whether the balanced-slice target lies in the convex hull of the full continuous nearest-neighbour cycle-exponential family. The latest exact theorem classifies the individually reachable signed perfect-matching atoms for every (N=4m+2), but explicitly leaves non-monomial exponentials open.

## New result

The exact count from Run 106 yields an asymptotic scarcity theorem. For (N=2n), odd (n\ge3), the individually reachable matching fraction is

\[
f_n=\frac{2^{n+1}-n^2-2}{(2n-1)!!}
<2\left(\frac{4}{n+1}\right)^n.
\]

The proof is elementary once the Run-106 classification is established: ((2n-1)!!=(n+1)\cdots(2n)/2^n\ge((n+1)/2)^n), while the numerator is (<2^{n+1}). Hence (f_n^{1/n}\to0). This makes precise that the matching-only obstruction becomes superexponentially sparse in the half-size (n).

For (N=42) ((n=21)), exact arithmetic gives

\[
B_{21}=4,193,861,
\qquad
f_{21}=\frac{12,227}{38,230,526,115,708,421,584,375}
\approx3.1982295935435966\times10^{-19},
\]

and the analytic envelope is (f_{21}<2(2/11)^{21}), represented exactly in the certificate.

## Verification

Added `verify_cycle_matching_asymptotic_fraction.py`, which uses only Python integers and `fractions.Fraction` to check the envelope for every odd (n=3,5,\ldots,101), and to reproduce the exact (N=42) fraction. The generated JSON is `evidence/cycle_matching_asymptotic_fraction.json`. The theorem note is `THEORY_CYCLE_MATCHING_ASYMPTOTIC_FRACTION.md`.

Local checks passed:

```text
python -m py_compile verify_cycle_matching_asymptotic_fraction.py
python verify_cycle_matching_asymptotic_fraction.py
status: exact_integer_fraction_and_envelope_verified
checked odd sizes: 50 (n=3,...,101)
```

## Scope and blockers

**Proved:** the explicit asymptotic envelope and exact N=42 matching fraction, conditional only on the already proved Run-106 reachability classification.

**Not proved:** exclusion from the convex hull or closed convex hull of all non-monomial cycle exponentials; a global continuous-family separator; a scalable positive physical ensemble; or a Choi trace-distance/diamond-distance bound.

An attempted 5,000-column finite path-pool phase-I search was not promoted to evidence: it reached a binary64 residual of about (0.1129), but finite-pool failure is not a continuum theorem, and the larger 50,000-column attempt exceeded the available runtime memory. The existing audited 12,000-column and full-16D results remain the authoritative finite-pool records.

## Next action

Use the N=16 scalar-level-set bracket from Run 105 to seed a constrained 256-coordinate primal search, while keeping every finite-pool outcome explicitly separate from a continuum proof.

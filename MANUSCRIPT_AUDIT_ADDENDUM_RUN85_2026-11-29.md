# Manuscript audit addendum — Run 85 (2026-11-29)

## Selected issue

Continued Issue #7: test whether the exact balanced-slice target can be approached by strictly positive physical cycle exponentials. Run 84's complete quartic audit identified the next closest strict mismatch \((0,6,14,32)\). This run added that full \(D_{42}\) orbit and independently audited the resulting measure against every quartic orbit.

## Discovery

The warm start was the frozen Run-84 47-base-atom / ten-quartic support, together with its successful 512-bit full-quartic audit. Three deterministic pools of 50,000 log-uniform positive period-two coupling candidates were screened.

- NumPy 2.3.5; SciPy 1.17.0.
- Seeds: 2026112930, 2026112931, 2026112932.
- Search box: \(a,b\) independently log-uniform on \([10^{-2},10^{2.7}]\).
- All three seeds produced full-rank 48-column supports.
- The selected seed was 2026112932, minimizing the maximum finite-difference sensitivity score among the three screened supports, with minimum floating weight \(4.851465945343883\times10^{-4}\), maximum weight \(0.0674882199827318\), and 2-norm condition number \(58662.589530233396\).
- Maximum scaled binary64 equality residual: \(2.0816681711721685\times10^{-17}\).

These are discovery diagnostics only and are not used as proof.

## Exact-real defining-moment certification

The independent 512-bit Arb verifier reconstructed the exact-real weights from the frozen decimal couplings.

- 48 base atoms; 96 labelled physical atoms after one-site symmetrization; all couplings strictly positive.
- The \(48\times48\) determinant interval is
  \[
  [2.0720624754837657975058114492408258085728\ldots\times10^{-67}
  \ \pm2.58\times10^{-201}],
  \]
  which excludes zero.
- The minimum exact-real weight interval is
  \[
  [0.0004851465945328534867748339469465701264569\ldots
  \ \pm6.07\times10^{-135}]>0.
  \]
- The weight-sum interval contains one.
- All 861 pair coordinates equal \(-1/41\).
- Eleven complete quartic \(D_{42}\)-orbits, covering 693 coordinates, equal \(1/533\).
- Six selected degree-eight harmonic probe expectations contain zero.

## Complete quartic audit

At 512-bit Arb precision, all 1,440 quartic \(D_{42}\)-orbits covering all 111,930 four-subsets were checked.

- Exactly 11 residual intervals contain zero: the eleven defining orbits.
- 1,429 other orbit residuals strictly exclude zero.
- Zero nondefining intervals are inconclusive.

Closest strict mismatch:
\[
I=(0,4,12,32),\quad |\mathcal O(I)|=84,
\]
\[
\mathbb E\det Q_{I,I}-1/533
\in[-2.9385872957820168940960508536729786219\ldots\times10^{-7}
\ \pm6.48\times10^{-130}].
\]

Largest strict mismatch: representative \((0,2,20,24)\), orbit size 42, residual approximately \(+0.0048076399256760326\).

This is a complete audit of the frozen measure, not a global obstruction for the period-two family or the full real cycle-exponential family.

## Reproducibility and repository changes

Added:
- deterministic eleven-quartic discovery script;
- 512-bit Arb exact-real verifier;
- full 1,440-orbit Arb audit;
- independent GitHub Actions workflow.

The first CI attempt, workflow 46197799199, stopped before discovery because the Git-blob hash helper encoded the header separator as a literal backslash-zero rather than the required NUL byte. The helper was corrected in commit 8c6d392efec1292639f7b8a5c8ea7252ab362b6a. The corrected workflow 46197867063 completed successfully and committed the frozen support and certificates.

Evidence:
- [Frozen 48-atom support](evidence/n42_period_two_eleven_quartic_six_degree8_atoms.json)
- [Discovery record](evidence/n42_period_two_eleven_quartic_six_degree8_discovery.json)
- [512-bit Arb certificate](evidence/n42_period_two_eleven_quartic_six_degree8_ensemble_arb.json)
- [Full quartic audit certificate](evidence/n42_period_two_eleven_quartic_six_degree8_all_quartics_arb.json)
- [Workflow 46197867063 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46197867063)
- Evidence commit: 4a1d33b7dcf951c943c8792c78fb6bca98f07e73

## Scope and next action

The result is an exact-real positive **partial** ensemble in the period-two subfamily. It still misses 1,429 quartic orbits. It does not establish complete quartic or all-even-moment feasibility, does not exclude other period-two or general real-cycle measures, and gives no Choi/diamond guarantee.

The next orbit to impose is the newly certified closest miss \((0,4,12,32)\). The next run should use the eleven-quartic ensemble as a frozen warm start, add that full orbit, and search for a 49-base-atom positive support. If a candidate is found, freeze it and independently certify the exact-real weights before performing the full 1,440-orbit audit.

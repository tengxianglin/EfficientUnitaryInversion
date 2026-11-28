# Manuscript audit addendum — Run 80 (2026-11-29)

## Selected scientific issue

Continue Issue #7: determine whether the balanced-slice even-principal-minor target admits a positive measure over the fixed N=42 nearest-neighbour cycle-exponential family. Run 79 supplied a candidate-independent degree-eight local pricing formula and a strictly-positive atom with the opposite sign on one harmonic probe. The decisive next test was to reweight a larger physical support while preserving all already-matched lower-order constraints.

## New result — exact positive partial ensemble with six degree-eight harmonic orbits

A 20,000-candidate log-uniform period-two discovery LP found a 44-base-atom support. The Run 79 opposite-sign atom
\[
(a,b)=(39.15034445617456,177.0312735932429)
\]
was forced to have exact mass 1/10000. The other 43 weights were re-solved.

Each base atom \((a_\ell,b_\ell)\), with both entries strictly positive, is averaged equally with its one-site translate \((b_\ell,a_\ell)\). The resulting 88-atom physical ensemble is D42-invariant.

The exact-real Arb certificate establishes all of the following simultaneously:

- all 861 pair principal-minor coordinates equal \(-1/41\);
- six complete quartic translation orbits, 231 distinct coordinates in total, equal \(1/533\);
- six distinct degree-eight harmonic D42-orbits have zero expectation, covering 294 distinct eight-sets;
- all 43 free weights are strictly greater than 1/10000, the fixed escape weight is exactly 1/10000, and all 44 weights sum to one;
- every one of the 88 physical coupling vectors has all 42 couplings strictly positive.

The six quartic representatives and their orbit sizes are:
\[
\begin{array}{c|c}
(0,1,2,3)&42\\
(0,3,10,15)&42\\
(0,2,4,6)&42\\
(0,10,20,30)&42\\
(0,2,21,23)&21\\
(6,13,14,30)&42
\end{array}
\]

The six degree-eight harmonic representatives and D42 orbit sizes are:
\[
\begin{array}{c|c}
(0,1,2,3,4,5,6,7)&42\\
(0,2,4,6,8,10,12,14)&42\\
(0,1,8,9,16,17,24,25)&42\\
(0,5,10,15,20,25,30,35)&42\\
(0,1,2,3,20,21,22,23)&42\\
(0,2,5,9,14,20,27,35)&84
\end{array}
\]
The local witness \(W_{S,8}\) is a pure degree-eight balanced-slice harmonic coordinate, not a raw eighth-order minor. D42 invariance extends each zero expectation from the representative to its entire orbit.

## Exact-real certificate

The 43 free weights are defined by a 43-by-43 system with 30 independent pair equations, six quartic-orbit equations, six degree-eight harmonic equations, and normalization after fixing the final atom's mass.

At 256-bit Arb precision:
\[
\det M_{\rm free}\in
[-5.03166583979142718289179477559872244840804279438005030164827268278\times10^{-58}
\pm7.39\times10^{-124}],
\]
so the free moment matrix is rigorously invertible.

The smallest free-weight interval is
\[
[0.00014174816113733346845438228285752690541441395805272692906203420103152
\pm5.31\times10^{-72}],
\]
strictly above 1/10000. The largest weight is enclosed near 0.08529055724521696. The weight-sum interval contains one with radius \(2.20\times10^{-70}\).

The verifier directly checks every pair and every member of all six quartic translation orbits. The six degree-eight harmonic expectation intervals are centered at zero with radii between \(1.11\times10^{-74}\) and \(6.40\times10^{-74}\). The maximum pair-residual enclosure radius is below \(9\times10^{-72}\).

The frozen coupling input SHA-256 is
9c0c79eb6e0155f7cf5cb0d482e2d3b09a99c3acb80f7251d0fda0a86430cf81.

## Discovery and reproducibility

Discovery used NumPy 2.3.5 / SciPy 1.17.0, seed 2026112901, and 20,000 independent log-uniform candidates with \(a,b\in[10^{-2},10^{2.7}]\). The floating LP's maximum scaled equality residual was \(5.906386491005833\times10^{-14}\). This is discovery evidence only; the exact-real weights are independently reconstructed and certified by Arb.

Artifacts:
- Frozen support: evidence/n42_period_two_six_quartic_six_degree8_atoms.json
- Discovery script: discover_n42_period_two_six_quartic_six_degree8_ensemble.py
- Reproduced discovery record: evidence/n42_period_two_six_quartic_six_degree8_discovery.json
- Arb verifier: verify_n42_period_two_six_quartic_six_degree8_ensemble_arb.py
- Arb certificate: evidence/n42_period_two_six_quartic_six_degree8_ensemble_arb.json
- Theory: THEORY_N42_PERIOD_TWO_SIX_QUARTIC_SIX_DEGREE8_ENSEMBLE.md
- Final CI: workflow 46173122763, SUCCESS
- Evidence commit: ae65abbdb525c7cf56825ccb739ffbd6c0663a63

The final workflow reruns the pinned discovery support reproduction, exact harmonic-pricing regression, and 256-bit Arb certification. It passed all steps and committed both deterministic discovery and Arb evidence.

## Repository and manuscript audit

At run start, main was at 46898c2ccc9ebcbf0c689e9519583172b228acdb (Run 79 final audit). The open scientific threads were Issues #7 (physical reachability), #5 (finite-pool/full-family gap and operational bridge), #6 (Appendix B normalization description), and #3 (Hamiltonian classifier correctness). Issue #7's latest comments were Runs 77–79; this run advances that same issue rather than opening a duplicate.

The repository tree contains no editable TeX, BibTeX, or standalone supplementary source. This run therefore updates theory, frozen evidence, verifiers, discovery reproduction, CI, and the Issue discussion; it does not claim to edit the formal manuscript.

## Interpretation and remaining blockers

This is a stronger exact positive physical partial ensemble, but it does not solve Issue #7. The construction still leaves:
- the remaining 1,440-quartic D42 orbit coordinates;
- the other degree-eight harmonic orbits;
- higher even harmonic levels 10, 12, ..., 20;
- full all-even-moment convex-hull membership or a global separator;
- the operational bridge from program-label/moment discrepancy to Choi trace distance or channel diamond norm.

The next highest-value action is to use this exact 44-base / 88-atom ensemble as a warm start for D42-invariant column generation over the remaining quartic orbits, adding higher even harmonic pricing coordinates while preserving strict positivity. A partial moment certificate must not be presented as a complete EUI solution.

## Literature boundary

The slice-harmonic decomposition and Johnson-scheme machinery are established mathematics; the Run 79 note records the Filmus–Mossel and Filmus–Kindler–Mossel–Wimmer references. The new EUI-specific progress is the exact-real physical partial ensemble and its simultaneous control of six degree-eight harmonic D42-orbits.

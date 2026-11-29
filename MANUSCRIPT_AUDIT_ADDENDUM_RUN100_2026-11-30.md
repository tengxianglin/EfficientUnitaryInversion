# EUI research audit — Run 100 (2026-11-30)

## Selected issue

Continued Issue #7, the physical convex-hull membership problem. The current N=16 full-16D positive-coupling experiment had completed discovery but its first workflow attempt failed in the independent verifier because the coordinate-certificate path constant was omitted. The repair was committed at 714eadc8, and the rerun is now complete.

## Run 100: independently certified fifth N=16 candidate-dual escape

Workflow [46297237586](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46297237586) completed SUCCESS. The final job reports success for compilation, discovery, 512-bit Arb verification, hash checks, evidence commit, and artifact upload. Job ID: 141453871276. Artifact ID: 15324482317, name: eui-n16-full-16d-positive-coupling-pricing-round2.

The workflow rebuilt a 10,000-column pool of strictly-positive 16-coupling atoms and appended all four prior Arb-certified atoms (Runs 96–99), then re-solved the full 256-coordinate Phase-I LP. It priced the new functional on 5,000 fresh positive atoms and eight L-BFGS-B starts in 16 logarithmic variables.

### Discovery diagnostics — binary64 only

- Initial-pool seed: 2026113003; pool size: 10,000; four prior certified atoms appended.
- Pricing seed: 2026113004; fresh pricing pool: 5,000.
- Phase-I L1 residual / target score: 0.20124821286724554 / 0.2012482128672456.
- Best random pricing score: 1.2786818772376585.
- Best L-BFGS-B score: 5.04589899229905.
- Complex-step versus central-difference gradient relative defect: 7.239709387540927e-10.
- All eight optimizer starts hit the 70-iteration cap. This is not a global optimization certificate.

### Independent 512-bit Arb result

Frozen input SHA-256:
e0d6510845da186438c8ec84d3cfb8664767ea08e8a1cf60bdd349b177c08f89.

The independent verifier recomputed all 256 D16 invariant features from the exact-rational 16-coupling vector. It certified:

\[
\Phi_{100}(\tau)\in
[0.2012482128672455367996303561547899633738791965082467160865050778024899629743830448924358452147021787349992022244828342283959163234882766324292164009772
\pm5.99\times10^{-152}],
\]

\[
\Phi_{100}(Q(c_*))\in
[5.04589899229741896694108504763088620396601936994146458716917075835565238584014279974128337704453142299003331792982446797675961417343853695422232796556
\pm7.34\times10^{-150}],
\]

\[
\Phi_{100}(Q(c_*))-\Phi_{100}(\tau)\in
[4.84465077943017343014145469147609624059214017343321787108266568055316242286575975484884753182982924425503411570534163374836369784995026032179311156458
\pm4.51\times10^{-150}].
\]

The lower endpoint of the last interval is strictly positive. All 16 couplings are exact positive rationals (the input decimal strings are rationalized by the verifier); the atom is not reflection symmetric. The verifier also certifies det(R)=det(Q)=+1, tr(Q)=0, orthogonality, Q symmetry, Q^2=I, and a non-monomial witness.

The evidence certificate is evidence/n16_fullpath_dual_pricing_round2_arb.json, blob SHA 4a7e93ff1660692a8aab307491dd99435ac837cd. The input is evidence/n16_fullpath_dual_pricing_round2_input.json, blob SHA c8b7abb53a6a5c25b3ddc889d65a6cc827dec743. Evidence commit: [cfd3c2f4fbe5539266bd235c4aeeb9c0ba0ec253](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/cfd3c2f4fbe5539266bd235c4aeeb9c0ba0ec253).

**Conclusion:** the particular Run-100 finite-pool candidate functional is not a global separator for the continuous positive physical family. This is the fifth Arb-certified escape in the sequence Runs 96–100. It proves neither N=16 membership nor non-membership.

## New structural correction — positive-coupling symmetrization is valid after gauge

The raw reflection action reverses all oriented cycle edges, so its signed coupling vector is negative. However, for every even cycle, with D=diag((-1)^j),
\[
D A(c)D=-A(c),\qquad Q(-c)=D Q(c)D.
\]
Every principal minor is invariant under this diagonal conjugation. Therefore a reflected negative coupling vector can be replaced by its global negative, which is a permutation of the original strictly-positive couplings, without changing the relevant even-minor vector.

Thus the positive orthant is preserved by a gauge-corrected dihedral edge action. This strengthens the N=16 symmetry theorem: if a target is in the convex hull of positive-coupling invariant features, it can be symmetrized into a complete raw-moment ensemble whose every coupling vector remains strictly positive. The raw signed action itself still does not preserve the orthant; the gauge is essential. The positive moment body is not thereby proved equal to the full-real moment body.

The exact all-even-N proof and integer verifier are recorded in:
- THEORY_EVEN_CYCLE_POSITIVE_GAUGE_SYMMETRIZATION.md
- verify_even_cycle_positive_gauge_symmetrization.py
- evidence/even_cycle_positive_gauge_symmetrization.json

The exact integer workflow [46308412354](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46308412354) completed SUCCESS. It committed the machine-readable result at [6750cfc0](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/6750cfc0f2d12886e9ee4f97894e771d99948088); evidence blob SHA: 00a852c608d174e0d8aaf784f37a801b0b58c390. The verifier checked N=4,6,...,42 using exact Python integers: 26,480 generator-conjugation checks, 26,480 bipartite-gauge checks, and 1,707,520 edge-group composition checks. Artifact 15328717569 was uploaded successfully.

The N=14 exact-real ensemble workflow was rerun after the final positive-gauge wording/formatting changes: [46308562625](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46308562625), SUCCESS. Its independent Arb ensemble verification and exact incidence checks both passed.

## Scope and next action

**Proved by Run 100:** one exact-rational, strictly-positive, non-reflection-symmetric N=16 physical atom escapes the specific rationalized candidate functional, with a strict Arb margin.

**Proved algebraically:** the even-cycle positive-coupling feature family admits gauge-corrected dihedral symmetrization; see the theorem note and exact integer verifier.

**Not proved:** N=16 positive or full-real convex-hull membership/non-membership; a global separator; a general-even-N ensemble; N=42 membership; or a Choi/diamond-distance bound.

Next highest-value action: append the Run-100 atom to the deterministic full-16D pool, re-solve Phase I, and price the new dual. In parallel, if a positive primal support appears, the gauge theorem now permits its exact D16 symmetrization without leaving the strict positive orthant.

# Run-80 full-quartic audit and seventh-orbit exact reweighting

Date: 2026-11-29. Run 81. Physical family: the N=42 nearest-neighbour cycle exponential, restricted here to strictly-positive period-two couplings.

## 1. Scope and symmetry

The frozen Run-80 support consists of 44 period-two base coupling pairs (a_l,b_l), each with a_l,b_l>0. Each base atom is mixed with its one-site translate (b_l,a_l) at equal conditional mass, giving 88 physical atoms.

For N=42, a one-site shift swaps the two period-two couplings. The reflection action on edge couplings also swaps the two entries. By the D42 equivariance of the even-principal-minor feature map, the equal two-atom orbit measure is D42-invariant. Thus one representative per D42 orbit is sufficient for auditing an orbit-invariant target.

The complete quartic coordinate family has 111,930 four-subsets and exactly 1,440 D42 orbits.

## 2. Complete quartic audit of the original Run-80 weights

The original Run-80 exact-real weights were reconstructed from the frozen rational-decimal couplings at 256-bit Arb precision. The all-orbit audit found:

- 1,440 quartic D42 orbits enumerated;
- orbit sizes sum to 111,930;
- exactly six orbit residual intervals contain zero, namely the six defining quartic orbits;
- 1,434 orbit residual intervals strictly exclude zero.

The closest strict mismatch by interval midpoint is representative (0,1,8,12), orbit size 84:
\[
\mathbb E\det Q_{I,I}-\frac1{533}
\in
[1.5923818900276079251475051935986823611\times10^{-8}
\ \pm 5.07\times10^{-73}].
\]

The largest strict mismatch by interval midpoint is representative (0,1,4,5), orbit size 42:
\[
\mathbb E\det Q_{I,I}-\frac1{533}
\in
[0.00589114129473714084185941245401458913
\ \pm 2.95\times10^{-72}].
\]

For this original candidate law only, the single bounded sign-character witness gives
\[
\operatorname{TV}(q,u)>
0.002945570647368570420929706227\ldots,
\]
and Cauchy--Schwarz gives
\[
\chi^2(q\Vert u)>
3.470554575455719614248719352\times10^{-5}.
\]
These are program-label distribution bounds for this frozen candidate, not Choi trace-distance or channel diamond-norm bounds.

## 3. Exact 44-by-44 reweighting with a seventh quartic orbit

We added the closest strict quartic mismatch (0,1,8,12) as a seventh quartic constraint while keeping the same 44 physical period-two base atoms. The enlarged square system has:

- 30 independent pair-orbit equations, target -1/41;
- seven quartic D42-orbit equations, target 1/533;
- six degree-eight harmonic D42-orbit equations, target zero;
- one normalization equation.

This is a 44-by-44 exact-real linear system. At 512-bit Arb precision its determinant is enclosed by
\[
[-8.20101864025072759634809826947660009377\times10^{-62}
\ \pm 5.75\times10^{-196}],
\]
which excludes zero. Hence the solution is unique for this frozen support.

All 44 exact-real weights are strictly positive. The smallest weight is
\[
[0.0001976992482449651510655275099417873269
\ \pm 3.75\times10^{-137}]>0.
\]

The verifier independently checks:
- all 861 unordered pair principal-minor coordinates;
- all 399 quartic coordinates in the seven complete D42 orbits;
- all six degree-eight harmonic expectations;
- all 44 defining equations.

Thus the same 88 strictly-positive physical atoms, with reweighted probabilities, now form an exact-real positive partial ensemble matching seven quartic D42 orbits (399 quartic coordinates) and six degree-eight harmonic D42 orbits (294 eight-sets).

## 4. What this does and does not establish

**Established:** a 512-bit Arb-certified positive reweighting exists on the frozen 44-base-atom support for the stated 44 equations.

**Not established:** the reweighted ensemble has not yet been audited on all remaining 1,433 quartic orbits; no claim is made that they match. No complete quartic, complete degree-eight, or all-even-moment ensemble is known. This does not prove full period-two or full real-cycle convex-hull membership. It gives no Choi or diamond guarantee.

The original Run-80 all-quartic certificate applies to the original Run-80 weights, not to the new seventh-orbit reweighted weights.

## 5. Reproducibility

- Frozen 44-base support: evidence/n42_period_two_six_quartic_six_degree8_atoms.json
- Original Run-80 verifier: verify_n42_period_two_six_quartic_six_degree8_ensemble_arb.py
- Full quartic audit: verify_n42_period_two_six_quartic_six_degree8_all_quartics_arb.py
- Original full quartic certificate: evidence/n42_period_two_six_quartic_six_degree8_all_quartics_arb.json
- Seventh-orbit reweighting verifier: verify_n42_run80_seventh_quartic_reweighting_arb.py
- Reweighting certificate: evidence/n42_run80_seventh_quartic_reweighting_arb.json
- Full-audit workflow: 46177146406, SUCCESS.
- Reweighting workflow: 46177390108, SUCCESS.
- Evidence commit: dea1674529c7eec5762ad5ec1ed84e7bb265d99b.

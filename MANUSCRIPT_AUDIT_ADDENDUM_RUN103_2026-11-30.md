# EUI research audit — Run 103 (2026-11-30)

## Repository and issue selection

- Repository: tengxianglin/EfficientUnitaryInversion, default branch main.
- Rechecked the current open research issues (#7 physical reachability, #5 finite-pool/full-family gap, #6 Appendix B noise normalization, #3 classifier correctness), recent commits, the N=16 round-4 code/evidence, the Run-102 audit, and the public arXiv v1 manuscript.
- Issue #7 remains the highest-leverage scientific track. Its small-N reachability audit explicitly asks for exact N=4,6,8 tests; the N=4 result below resolves the first of those tests constructively.

## Run 102 closeout — seventh N=16 candidate-dual escape

The previously launched full-16D round-4 experiment is now represented by evidence commit
[077e8e32](https://github.com/tengxianglin/EfficientUnitaryInversion/commit/077e8e32cfb23db4adab8acbabe6f85a7d77f196),
which adds both frozen input and the independent Arb certificate.

The machine certificate reports:

- schema: eui-n16-fullpath-dual-pricing-round4-arb-v1
- status: arb_certified_n16_fullpath_round4_physical_escape_of_candidate_dual
- all 16 exact rational couplings are strictly positive;
- all 256 D16 invariant features were recomputed with 512-bit Arb;
- all six parent input/certificate hash pairs were checked;
- the atom is not reflection-symmetric;
- orthogonality, symmetry/involution, trace and determinant checks pass.

The certified intervals are
\[
\Phi_{102}(\tau)\in
[0.2136545836525151818497\ldots\pm6.05\times10^{-152}],
\]
\[
\Phi_{102}(Q(c_*))\in
[2.7251897818675076428525\ldots\pm3.30\times10^{-149}],
\]
and
\[
\Phi_{102}(Q(c_*))-\Phi_{102}(\tau)
\in[2.5115351982149924610028\ldots\pm9.05\times10^{-150}]>0.
\]

Thus the round-4 candidate functional is not a global separator of the strictly-positive 16D physical family. This is the seventh certified escape in Runs 96–102. It proves neither N=16 membership nor non-membership. The 12,000-column LP, 8,000-sample pricing and 16-start L-BFGS-B are discovery procedures; several starts hit the iteration cap, and no global pricing optimum is claimed.

The round-4 workflow [46330571107](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46330571107), job 141560008909, completed SUCCESS. The independent 512-bit Arb verifier, hash checks, evidence commit, and artifact upload all passed. Artifact 15338615883 (9,512 bytes; SHA-256 50f44273a98c2b19c264ae09f0c460ee3b831bf0bd5f532b63e00f34cb2525da) is available from the run.

Evidence:
- [Round-4 frozen input](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n16_fullpath_dual_pricing_round4_input.json)
- [Round-4 Arb certificate](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n16_fullpath_dual_pricing_round4_arb.json)
- [Round-4 discovery](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/discover_n16_fullpath_dual_pricing_round4.py)
- [Round-4 independent verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n16_fullpath_dual_pricing_round4_arb.py)

## New exact result — N=4 target is physically reachable with one positive cycle atom

A closed-form construction resolves the N=4 case of Issue #7.

Let
\[
K=\begin{pmatrix}
0&1&0&-1\\-1&0&1&0\\0&-1&0&1\\1&0&-1&0
\end{pmatrix},
\qquad A(t,t,t,t)=2tK.
\]
Let \(F\) project onto the span of \((1,1,1,1)\) and \((1,-1,1,-1)\). Then
\[
F^2=F,\quad FK=KF=0,\quad K^2=-4(I-F),
\]
so
\[
e^{2tK}=F+\cos(4t)(I-F)+\tfrac12\sin(4t)K.
\]
Choose \(t=\tfrac14\arccos(-1/3)>0\). The resulting exact matrix is
\[
R=\frac13\begin{pmatrix}
1&\sqrt2&2&-\sqrt2\\
-\sqrt2&1&\sqrt2&2\\
2&-\sqrt2&1&\sqrt2\\
\sqrt2&2&-\sqrt2&1
\end{pmatrix}.
\]

For the N=4 target
\[
\tau_I=(-1)^{\sum_{i\in I}i+|I|/2}
\frac{\binom{2}{|I|/2}}{\binom{4}{|I|}},
\]
the four adjacent pair minors equal \(+1/3\), the two opposite pair minors equal \(-1/3\), the full determinant equals \(1\), and the empty minor equals \(1\). These are all eight even subsets, so a single strictly-positive cycle atom realizes the complete target exactly.

I independently checked the projector identities, \(R^TR=I\), \(\det R=1\), and all eight even-subset minors using exact rational arithmetic in \(\mathbb Q(\sqrt2)\), with no floating-point operations.

New repository artifacts:
- [Exact theorem](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/THEORY_N4_UNIFORM_CYCLE_EXACT_ENSEMBLE.md)
- [Exact verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n4_uniform_cycle_exact_ensemble.py)
- [Reproducible workflow](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/.github/workflows/eui-n4-uniform-cycle-exact-ensemble.yml)

The N=4 exact workflow [46342954552](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46342954552), job 141598616496, completed SUCCESS. It passed compilation, exact verification, JSON parsing, whitespace checks, evidence commit, and artifact upload. Artifact 15342837208 (714 bytes; SHA-256 fedb39a1f789e2b782013e669aa6c55751f18706d02c1aa53eb703df4d216f29) is available. An earlier concurrent attempt (run 46342940319) failed only at push because main advanced concurrently; a serialized rerun succeeded.

## Interpretation and scope

The existing exact commutant screen says none of the three N=4 perfect-matching signed-permutation atoms passes its necessary reachability test. The construction above nevertheless realizes the same complete target using a different, non-monomial cycle exponential. This is a concrete warning: excluding every atom in one proposed finite representation does not exclude the target from the physical convex hull.

The N=4 construction does not imply N=6, N=8, N=16 or N=42 feasibility. In particular:
- N=16 still has no exact positive ensemble and no global physical-family separator.
- N=42 complete cycle-family membership/non-membership remains open.
- No Choi trace-distance or channel diamond-distance conclusion follows from these moment identities alone.
- The editable manuscript and supplementary source remain absent from the repository; the public arXiv v1 remains the manuscript reference.

## Next highest-value action

1. Confirm the N=4 exact-verifier workflow and preserve its machine-readable certificate.
2. Attack N=6 next, starting with a symmetry-reduced analytic ansatz and then a complete even-minor check; failure of a uniform-coupling ansatz alone is not a no-go.
3. For N=16, stop treating a growing count of one-column escapes as the main endpoint. Re-solve Phase-I after appending the seventh atom only if the same frozen pool/scales show a material residual change, then prioritize a primal-support construction or a genuinely global pricing theorem.
4. Keep the N=42 perfect-matching reachability result separate from the convex-hull question: individual atom exclusion is only a necessary-condition screen, not a target-level converse.

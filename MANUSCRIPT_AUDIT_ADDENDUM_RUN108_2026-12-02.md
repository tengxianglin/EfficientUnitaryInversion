# EUI research audit — Run 108 (2026-12-02)

## Issue and literature check

Issue #7 remains the highest-leverage open problem. It asks whether the balanced-slice target belongs to the closed convex hull of the full continuous nearest-neighbour cycle-exponential family. The latest repository result is the exact matching-atom scarcity theorem from Run 107. That theorem does not control non-monomial exponentials.

Two recent external results were checked against the current frontier. Odake, Yoshida, and Murao prove a $d^2$ lower bound for exact inversion of an unknown $d$-dimensional unitary, including partially known subgroups and logarithmic-depth families. Their differentiation framework concerns query complexity and does not provide a convex-hull separator for the cycle moment map. [Physical Review Letters 135, 230603 (2025)](https://doi.org/10.1103/drp2-rzzw)

Lai, Jing, Huang, and Wang study structure-aware exact inversion for hidden Hamiltonian parameters. Their one-parameter fixed-eigenbasis results and symmetry-sector composition are relevant resource-theory context, but the 16-parameter nearest-neighbour cycle family in Issue #7 has a different obstruction. The present repository's moment-membership question remains open. [arXiv:2607.29382](https://arxiv.org/abs/2607.29382)

## New result

The Run-105 positive scalar crossing was used as a constraint instead of a discarded dual witness. `discover_n16_levelset_primal.py` loads seven distinct strictly positive N=16 atoms already certified by Arb, perturbs them with a pinned log-scale sampler, and bisects each accepted affine path from a $10^{-6}$ coupling to the Run-104 scalar level.

The deterministic run accepted 2,400 level-set atoms after 15,610 trials. A binary64 minimax LP over all 256 invariant coordinates found a 26-atom support with

\[
\|Xp-\tau\|_\infty=0.0181327655030415,
\qquad
\|Xp-\tau\|_2=0.149326265656145.
\]

The exact rationalized support weights sum to one. The sampled feature matrix has augmented rank 256 and difference rank 255, which is the maximal rank compatible with one scalar affine constraint at this numerical precision.

## Independent audit

`verify_n16_levelset_primal_screen.py` recomputes the 26 support atoms with 256-bit Arb intervals. It checks strict positivity, $R^TR=I$, $Q^T=Q$, $Q^2=I$, and both determinants. It certifies every atom's scalar residual is below $10^{-7}$, and every one of the 256 weighted coordinate residuals is below $0.021713$. The weighted scalar residual interval is

\[
[1.30471923910364\times10^{-11}\pm5.84\times10^{-74}].
\]

The machine evidence is `evidence/n16_levelset_primal_screen.json` and `evidence/n16_levelset_primal_screen_arb.json`. The theory note is `THEORY_N16_LEVELSET_PRIMAL_SCREEN.md`.

## Scope

The residual is positive, so the support is not an exact target ensemble. The finite-pool minimax value is an upper bound on the error achieved by this sampled support, not a lower bound for the full physical family. The result does not prove N=16 convex-hull membership or non-membership, and it does not produce a Choi trace-distance or channel diamond-distance bound.

The rank and residual statements are discovery diagnostics backed by the independent finite-support interval audit. A global result still requires either a convergent constrained primal construction with exact or arbitrarily tight moment control, or a separating inequality proved for every real coupling vector.

## Verification performed

```text
python -m py_compile discover_n16_levelset_primal.py verify_n16_levelset_primal_screen.py
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python discover_n16_levelset_primal.py
PYTHONDONTWRITEBYTECODE=1 python verify_n16_levelset_primal_screen.py
```

The repository's dependency-light test suite passed its available tests. The optional robustness test remains unavailable in this environment because PyTorch is not installed.

## Next action

Use the 26 audited atoms as initial support for a constrained nonlinear refinement. Keep the Run-104 scalar equality explicit, optimize the remaining 255 independent moment directions, and rerun the Arb audit after every support or weight change. Treat any residual reduction as finite-family evidence until a full-family argument is supplied.

# N=16 scalar-level-set primal screen

Date: 2026-12-02. Related to [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7) and the Arb-certified positive path in [THEORY_N16_POSITIVE_PATH_CROSSING_RESTRICTED_DUAL.md](THEORY_N16_POSITIVE_PATH_CROSSING_RESTRICTED_DUAL.md).

## Question

The Run-105 path certificate proves that the exact Run-104 scalar functional has a target-level crossing inside the strictly positive 16-cycle family. This note tests whether that level set contains enough variation to reproduce the remaining invariant moment coordinates.

For a positive coupling vector $c$, let $v(c)\in\mathbb R^{256}$ be the frozen D16 invariant feature vector with 7 pair, 51 quartic, 133 sixth-order, and 65 eighth/complement coordinates. The target vector is

\[
\tau=(-1/15)^{\,7}\oplus(1/65)^{\,51}
\oplus(-1/143)^{\,133}\oplus(7/1287)^{\,65}.
\]

Let $L$ be the exact 15-orbit Run-104 functional and $L(\tau)=-8383/281151$. Each sampled atom was required to satisfy the scalar constraint

\[
L(v(c))\approx L(\tau).
\]

## Deterministic level-set pool

`discover_n16_levelset_primal.py` loads the seven distinct strictly positive N=16 atoms already certified by the repository's Arb pricing certificates. It uses the common endpoint $c^-=(10^{-6},\ldots,10^{-6})$, whose scalar residual is positive. An anchor is perturbed multiplicatively with one of nine fixed log-scale widths. Perturbations with negative scalar residual are joined to $c^-$ by an affine segment, and 32 binary64 bisection steps produce one level-set point.

The run accepted 2,400 roots after 15,610 trials. Every stored coupling is strictly positive. The roots are a finite discovery pool. The bisection and exponential evaluations are binary64 calculations.

The feature matrix $X\in\mathbb R^{256\times2400}$ has binary64 augmented rank 256 and difference rank 255. The latter is the maximum expected rank after imposing one independent affine scalar constraint. This is evidence that the sampled level set is not numerically collapsing into a lower-dimensional feature subspace. It is not a rank theorem for the continuous family.

## Minimax result

The script solves

\[
\min_{p,t}\ t
\quad\text{subject to}\quad
p\ge0,\quad \mathbf 1^Tp=1,\quad
-t\mathbf 1\le Xp-\tau\le t\mathbf 1.
\]

The binary64 optimum uses 26 positive support atoms:

| quantity | value |
|---|---:|
| accepted level-set atoms | 2,400 |
| support atoms | 26 |
| raw \(\ell_\infty\) residual | 0.0181327655030415 |
| raw \(\ell_2\) residual | 0.149326265656145 |
| weighted scalar residual | \(1.30496670421\times10^{-11}) |

The exact rationalized support weights sum to one. The support and all sampler metadata are frozen in `evidence/n16_levelset_primal_screen.json`.

## Independent interval audit

`verify_n16_levelset_primal_screen.py` recomputes all 256 features for the 26 support atoms using 256-bit Arb intervals. It checks strict positivity of all 16 couplings, $R^TR=I$, $Q^T=Q$, $Q^2=I$, and $\det R=\det Q=1$. It certifies

\[
|L(v(c_a))-L(\tau)|<10^{-7}
\]

for every support atom and

\[
| (\sum_a p_a v(c_a))_j-\tau_j|<0.021713
\qquad (j=1,\ldots,256).
\]

The weighted scalar residual interval is

\[
[1.30471923910364\times10^{-11}\pm5.84\times10^{-74}].
\]

The machine-readable interval output is `evidence/n16_levelset_primal_screen_arb.json`.

## Interpretation

The level-set pool gives a substantially tighter finite moment approximation than the unconditioned exploratory screen recorded in Run 107, although the objectives and pools are different and no cross-run optimality comparison is claimed. The result supplies a reproducible 26-atom seed for a constrained primal refinement.

This is not an exact target ensemble. The residual is strictly positive, and the finite pool does not represent the full continuous family. No convex-hull or closed-convex-hull membership result follows. The interval audit certifies the stated finite residual and scalar constraint only.

The highest-value continuation is to use the 26 audited atoms as initialization for a constrained nonlinear refinement. The scalar equality can be imposed with one coupling coordinate per atom, while the remaining 255 feature directions are optimized against the target. Any exact or arbitrarily accurate candidate still needs an independent exact-real or interval certificate.

## Reproduction

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python discover_n16_levelset_primal.py
python -m pip install "python-flint==0.9.0"
PYTHONDONTWRITEBYTECODE=1 python verify_n16_levelset_primal_screen.py
```

The discovery output is deterministic with the pinned NumPy/SciPy versions used by the repository workflows. The Arb verifier is independent of the binary64 LP and reads only the frozen JSON support.

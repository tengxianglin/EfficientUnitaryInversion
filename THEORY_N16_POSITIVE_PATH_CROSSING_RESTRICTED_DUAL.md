# N=16 strictly-positive physical path crosses the Run-104 restricted-dual target

Date: 2026-11-30. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), [the exact cycle-cut block-reversal subfamily obstruction](THEORY_N16_CYCLE_CUT_BLOCK_REVERSAL_SUBFAMILY_NO_GO.md), and the Run-102 full-16D Arb input.

## Proposition

Let $N=16$, with
$$
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j
$$
(indices modulo 16), $R(c)=\exp(A(c))$, $D=\operatorname{diag}(1,-1,\ldots,1,-1)$, and $Q(c)=R(c)D$. Let $L$ be the exact rational D16-invariant functional in the Run-104 restricted-subfamily theorem, normalized by raw-coordinate $\ell_1$-norm one. Its target value is
$$
L(\tau)=-\frac{8383}{281151}.
$$

There exists a strictly-positive coupling vector $c_*\in(0,\infty)^{16}$ such that
$$
L(v(Q(c_*)))=L(\tau).
$$
More precisely, $c_*$ lies on the line segment between the two exact-rational endpoints below, with interpolation parameter in a certified rational interval of width $2^{-32}$.

This is a scalar-projection statement only. It is not a 256-coordinate moment representation.

## Exact path and endpoint certificates

The low endpoint is
$$
c^-=(10^{-6},\ldots,10^{-6}).
$$
The high endpoint is the frozen Run-102 coupling vector
$$
\begin{aligned}
c^+=(&0.380252499533,10.98715009521,0.066320155407,7.854282142012,\\
&10^{-4},10^{-4},3.924042873628,7.081268672914,\\
&5.185180386175,2.002889679222,5.184879300118,7.081443767017,\\
&3.924134247147,10^{-4},0.004127158303,4.715824612774).
\end{aligned}
$$
Every displayed decimal is interpreted as an exact rational decimal, not a binary floating-point approximation. The high endpoint input SHA-256 is
`5af457f885bd9044ac37a3481ff52279d04c78384a707d0bcc5080351bc64a80`, and its parent 512-bit Arb certificate SHA-256 is
`e9f5947409c013a2a69528259c338076a0a0dbce439883beaf08bf5d55cb059f`.

Define
$$
c(t)=(1-t)c^-+tc^+,\qquad t\in[0,1],
$$
and
$$
f(t)=L(v(Q(c(t))))-L(\tau).
$$
Both endpoints have every coordinate at least $10^{-6}$, so
$$
c_j(t)\ge10^{-6}>0
\quad (j=0,\ldots,15;\ t\in[0,1]).
$$
The map $c\mapsto\exp(A(c))$ is analytic, principal minors are polynomial in matrix entries, and $L$ is a finite linear combination of principal-minor orbit averages. Hence $f$ is continuous.

The independent verifier recomputes all 15 orbit terms at 512-bit Arb and certifies:
$$
f(0)\in
[0.6011858396345787139295330855803465\ldots
\ \pm7.75\times10^{-153}]>0,
$$
$$
f(1)\in
[-0.0579400448618612659732451400297774\ldots
\ \pm4.28\times10^{-151}]<0.
$$
After 32 sign-certified bisection steps, it obtains
$$
t_- = \frac{3982779497}{4294967296},\qquad
t_+ = \frac{1991389749}{2147483648},
\qquad t_+-t_-=\frac1{4294967296}.
$$
At the bracket endpoints:
$$
f(t_-)\in
[1.15291647106685758303293736345972\ldots\times10^{-11}
\ \pm3.35\times10^{-151}]>0,
$$
$$
f(t_+)\in
[-2.47416073400638644252234712027751\ldots\times10^{-10}
\ \pm9.24\times10^{-152}]<0.
$$

The intermediate value theorem therefore gives at least one $t_*\in(t_-,t_+)$ with $f(t_*)=0$. No uniqueness or monotonicity is asserted.

## Interpretation

The Run-104 functional separates the target from every cycle-cut spin-reversal block atom, but the connected Run-102 atom lies strictly below the target's scalar score. The positive low endpoint lies strictly above it. The certified path shows that the target scalar score is attained by a strictly-positive connected-cycle physical atom.

This makes the boundary distinction explicit: the crossing does not rely on taking a zero-coupling cut atom as an endpoint. It also supplies a reproducible point on the target hyperplane for subsequent constrained primal searches.

**Not proved:** the full N=16 invariant moment vector is not matched; no convex-hull membership follows; other global separating functionals are not excluded; and no Choi trace-distance or channel diamond-distance statement follows.

## Reproduction

From the repository root:

    python -m pip install "python-flint==0.9.0"
    python -m py_compile verify_n16_cycle_cut_dual_positive_path_crossing_arb.py
    python verify_n16_cycle_cut_dual_positive_path_crossing_arb.py

Files:
- [Verifier](verify_n16_cycle_cut_dual_positive_path_crossing_arb.py)
- [Machine certificate](evidence/n16_cycle_cut_dual_positive_path_crossing_arb.json)
- [Workflow](.github/workflows/eui-n16-cycle-cut-positive-path-crossing.yml)
- [Run 46348425854 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46348425854)
- Job 141616110978; artifact 15344763088.
- Code commits: `e8a0b1e`, `52034ca`; evidence commit: `afd8933`.

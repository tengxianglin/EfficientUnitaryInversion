# N=14 candidate-dual escape persists on a full-dimensional positive-coupling box

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), the [pointwise N=14 Arb escape](THEORY_N14_FINITE_POOL_DUAL_ESCAPE.md), and its [frozen exact input](evidence/n14_finite_pool_dual_escape_input.json).

## Theorem

Let \(y\in\mathbb Q^{84}\) and \(c_*\in\mathbb Q_{>0}^{14}\) be the exact rational-decimal coefficients and couplings frozen in the N=14 input JSON. Let \(f(c)\in\mathbb R^{84}\) be the frozen D14-invariant feature vector consisting of six pair, 31 quartic, and 47 sixth-order orbit averages of principal minors of
\[
Q(c)=e^{A(c)}D,\qquad
A(c)_{j,j+1}=2c_j,\quad A(c)_{j+1,j}=-2c_j,
\]
with cyclic indices and \(D=\operatorname{diag}(1,-1,\ldots,1,-1)\).

The exact coefficient norm and minimum coupling are
\[
\|y\|_1=\frac{4944330265138013}{100000000000000},
\qquad
\min_j c_{*,j}=\frac1{10000}.
\]
Set
\[
\delta=\frac1{100000}.
\]
Then every \(c\) in the open box
\[
\mathcal B=\{c\in\mathbb R^{14}:\|c-c_*\|_\infty<\delta\}
\]
has strictly positive coordinates, and the frozen candidate functional obeys
\[
\boxed{y\cdot f(c)<0\qquad(c\in\mathcal B).}
\]

The pointwise 512-bit Arb certificate gives
\[
y\cdot f(c_*)=
-0.9791725462404781666769732932903\ldots<0.
\]
The new independent 512-bit Arb verifier certifies the uniform box upper bound
\[
y\cdot f(c)\le y\cdot f(c_*)+
\frac{14832990795414039}{1250000000000000000}
<0
\]
throughout \(\mathcal B\). The numerical upper endpoint is approximately \(-0.96730615\); the machine-readable interval is in the new evidence JSON.

## Proof of the uniform Lipschitz bound

For \(c\in\mathcal B\), each row and each column of \(A(c)-A(c_*)\) has absolute sum at most \(4\delta\). Therefore
\[
\|A(c)-A(c_*)\|_2
\le\sqrt{\|A(c)-A(c_*)\|_1\|A(c)-A(c_*)\|_\infty}
\le4\delta.
\]
Both generators are real skew-symmetric. Duhamel's identity and orthogonality of their exponentials imply
\[
\|e^{A(c)}-e^{A(c_*)}\|_2
\le\|A(c)-A(c_*)\|_2
\le4\delta.
\]

For an order-\(k\) principal submatrix of an orthogonal matrix, its operator norm is at most one. Telescoping the determinant column by column and applying Hadamard's inequality gives
\[
|\det R(c)_{I,I}-\det R(c_*)_{I,I}|
\le k\|R(c)-R(c_*)\|_2.
\]
All selected features have \(k\le6\), and orbit averaging preserves the bound. Hence
\[
\|f(c)-f(c_*)\|_\infty\le24\delta,
\]
and
\[
|y\cdot(f(c)-f(c_*))|
\le24\delta\|y\|_1
=\frac{14832990795414039}{1250000000000000000}
\approx0.01186639263633123.
\]
The certified base score is below \(-0.97917\), so the whole box remains strictly negative. Finally,
\[
c_j>c_{*,j}-\delta\ge\frac1{10000}-\frac1{100000}
=\frac9{100000}>0.
\]
This proves the theorem.

## Interpretation and scope

This is stronger than a pointwise counterexample: the candidate dual fails on a 14-dimensional open region entirely inside the strictly positive coupling domain. The escape does not rely on setting a coupling to zero or changing its sign.

It still rejects only the particular finite-pool candidate functional. It is **not** a global converse, does not prove N=14 physical convex-hull membership or non-membership, and does not imply a Choi trace-distance or diamond-distance bound.

## Reproduction

~~~bash
python -m pip install "python-flint==0.9.0"
python -m py_compile verify_n14_finite_pool_dual_escape_arb.py verify_n14_dual_escape_open_box_arb.py
python verify_n14_finite_pool_dual_escape_arb.py
python verify_n14_dual_escape_open_box_arb.py
~~~

The new verifier recomputes the exponential and selected 84 features from the frozen exact-rational input, checks the existing point-certificate hash, recomputes the exact rational L1 norm, and certifies the strict Arb upper bound after adding the analytic Lipschitz allowance.

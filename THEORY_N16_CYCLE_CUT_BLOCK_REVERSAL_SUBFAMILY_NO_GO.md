# Exact N=16 obstruction for the cycle-cut spin-reversal subfamily

Date: 2026-11-30. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), the exact N=8 block-reversal ensemble, and the N=16 full-family pricing certificates.

## Theorem

This note gives an **exact no-go theorem for a restricted, explicitly defined subfamily** of the N=16 physical cycle exponentials. It is not a no-go theorem for the full 16-parameter cycle family.

Let vertices be \(\mathbb Z_{16}\), with edge \(j\) joining \(j\) to \(j+1\). Choose any nonempty cut set \(C\subseteq\mathbb Z_{16}\). Removing the cut edges partitions the cycle into contiguous path blocks \(B=(s,L)\), where \(s\) is the first vertex after a cut and \(L\) is the block length.

On each block choose the spin-reversal couplings
\[
c_{s+r}=\frac{\pi}{4}\sqrt{(r+1)(L-r-1)},\qquad r=0,\ldots,L-2,
\]
and set every cut-edge coupling to zero. The resulting cycle generator is a direct sum of path generators. Its exponential reverses each block, with the standard spin-rotation signs. Write
\[
R_C=e^{A(c(C))},\qquad D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad Q_C=R_CD.
\]

For every even subset \(I\), let \(\mathcal O(I)\) be its dihedral orbit and define
\[
\bar m_{\mathcal O}(Q)=\frac1{|\mathcal O|}\sum_{J\in\mathcal O}\det Q_{J,J}.
\]
The balanced-slice target in Q coordinates is
\[
\tau_I=(-1)^{|I|/2}\frac{\binom{8}{|I|/2}}{\binom{16}{|I|}}.
\]

There is a rational D16-invariant linear functional \(L\), supported on only 15 subset orbits, such that
\[
\boxed{L(Q_C)\ge 0\quad\text{for every nonempty cut set }C,}
\qquad
\boxed{L(\tau)=-\frac{8383}{281151}<0.}
\]
Its raw-coordinate coefficient vector has \(\ell_1\)-norm exactly one. Consequently every probability measure \(\mu\) supported entirely on this cycle-cut spin-reversal subfamily obeys
\[
\boxed{
\left\|\mathbb E_\mu v(Q_C)-\tau\right\|_\infty
\ge \frac{8383}{281151}
\approx 0.0298167177068550.
}
\]
Thus no mixture of these block-perfect-transfer atoms can reproduce the N=16 target, regardless of support size or reweighting.

## 1. Exact dual functional

The table gives one representative \(I\) for each of the 15 D16 subset orbits in the support of \(L\). The coefficient assigned to the orbit average is \(a_I/2403\).

| Representative \(I\) | Orbit size | \(a_I\) |
|---|---:|---:|
| \(\varnothing\) | 1 | -114 |
| \(\{0,2,4,6,8,10,12,14\}\) | 2 | -41 |
| \(\{0,2\}\) | 16 | -288 |
| \(\{0,1,2,3,4,5,6,7\}\) | 16 | 280 |
| \(\{0,1,2,8,9,10\}\) | 8 | -8 |
| \(\{0,1,7,8\}\) | 16 | 288 |
| \(\{0,2,3,5,8,10,11,13\}\) | 8 | 16 |
| \(\{0,2,4,10\}\) | 16 | -8 |
| \(\{0,1,2,3,4,5,6,7,8,9\}\) | 16 | -64 |
| \(\{0,5\}\) | 16 | 32 |
| \(\{0,1,5,6\}\) | 16 | 272 |
| \(\{0,1,2,3,4,5,6,7,8,9,10,13\}\) | 16 | 360 |
| \(\{0,1,2,3\}\) | 16 | 592 |
| \(\{0,2,4,6,7,9,11,13\}\) | 16 | 16 |
| \(\{0,1,2,4,5,6\}\) | 16 | -24 |

The coefficient normalization is exact:
\[
\|L\|_1=\frac1{2403}\sum_I|a_I|=1.
\]
Direct substitution of the balanced-slice coordinates gives
\[
L(\tau)=-\frac{8383}{281151}.
\]

To convert this orbit-average functional into a raw-coordinate functional, assign coefficient \(a_I/(2403|\mathcal O(I)|)\) to every coordinate in \(\mathcal O(I)\). Its raw \(\ell_1\)-norm is still one.

## 2. Why the atom inequality is exact

For a block \(B=(s,L)\), use the local basis \(r=0,\ldots,L-1\) and let \(j=(L-1)/2\). The spin-\(j\) matrix \(J_y\) has adjacent off-diagonal magnitudes
\[
\frac12\sqrt{(r+1)(L-r-1)}.
\]
With the repository's orientation \(A_{r,r+1}>0\), the block generator is exactly \(A_B=\pi(-iJ_y)\). The spin-\(j\) rotation identity
\[
e^{-i\pi J_y}|r\rangle=(-1)^{L-1-r}|L-1-r\rangle
\]
therefore gives the signed reversal. Returning to global vertices and multiplying by \(D\),
\[
Q_C e_{s+r}=(-1)^{s+L-1}e_{s+L-1-r}.
\]
Thus the Q-column sign is constant on each block.

A principal minor is zero unless the selected subset is invariant under every block reversal. If it is invariant, write \(k_B=|I\cap B|\). The restricted reversal has \(\lfloor k_B/2\rfloor\) transpositions (and, when \(k_B\) is odd, one selected central fixed point). Hence the exact determinant is
\[
\det(Q_C)_{I,I}
=(-1)^{\sum_B(s_B+L_B-1)k_B+\sum_B\lfloor k_B/2\rfloor}.
\]
This formula is the integer sign rule implemented by the verifier.

The verifier implements this determinant rule using integer bit masks and exact Fraction arithmetic. It then checks every nonempty cut set, not a random sample and not merely one representative per cut orbit:
\[
2^{16}-1=65,535\quad\text{cut patterns}.
\]
For each cut pattern it evaluates all 15 orbit averages in the dual functional and verifies \(L(Q_C)\ge0\) exactly.

The exhaustive result is:
- cut patterns checked: 65,535;
- D16 orbits of cut patterns: 2,249;
- minimum atom score: \(0\);
- minimum strictly positive atom score: \(1/2403\);
- maximum atom score: \(1373/2403\);
- zero-score cut patterns: 440.

The target score is strictly negative. By linearity, the same inequality holds for every probability mixture over the subfamily. Hölder's inequality and \(\|L\|_1=1\) give the stated \(\ell_\infty\) discrepancy lower bound.

## 3. Scope and scientific interpretation

**Proved:** the N=16 balanced-slice target is separated, with an exact rational margin, from the convex hull of all cycle-cut spin-reversal block atoms defined above. The enumeration covers every nonempty set of cut edges and every resulting contiguous path-block partition.

**Not proved:** separation from the full family \(\{e^{A(c)}:c\in\mathbb R^{16}\}\). A fully connected cycle exponential, or a non-perfect-transfer path-block exponential, is outside this restricted atom set and may evade this functional. In particular, the result does not conflict with the N=10, N=12, or N=14 positive ensembles, which use general non-monomial exponentials.

The result rules out a tempting direct N=8-to-N=16 extension based solely on mixtures of contiguous spin-reversal blocks. Any N=16 exact construction must use atoms outside this restricted family. This is useful guidance for the still-open full N=16 primal problem; it is not its resolution.

No Choi trace-distance or channel diamond-distance conclusion follows from this moment-space statement.

## Reproduction

Run the standard-library verifier:
- python -m py_compile verify_n16_cycle_cut_block_reversal_subfamily_no_go.py
- python verify_n16_cycle_cut_block_reversal_subfamily_no_go.py

It writes the machine-readable exact certificate to evidence/n16_cycle_cut_block_reversal_subfamily_no_go.json. The hosted workflow reruns the exhaustive check and uploads the certificate.


## 4. The same dual is crossed by a connected, strictly-positive physical atom

The N=16 full-16D Run-102 search already contains a frozen physical atom with all 16 couplings strictly positive and a certified non-monomial witness. We independently priced that exact atom against the 15-orbit functional above using 512-bit Arb; all 15 orbit averages were recomputed from the exact rational coupling input.

The certified intervals are
\[
L(Q_{102})=
-0.0877567625687163011678558652272692\ldots
\pm4.27\times10^{-151},
\]
and
\[
L(Q_{102})-L(\tau)=
-0.0579400448618612659732451400297775\ldots
\pm4.28\times10^{-151}.
\]
Thus
\[
\boxed{L(Q_{102})<L(\tau)<0\le L(Q_C)}
\]
for every cycle-cut spin-reversal block atom \(Q_C\).

This is stronger than merely observing that the functional can become negative outside the restricted family: a connected strictly-positive physical atom lies strictly **below the target value**. Hence the Run-104 functional cannot be a global separating functional for the full N=16 physical family, even after allowing a threshold at \(L(\tau)\). The scalar projection of the target lies between two physical atom scores.

This still does **not** prove full moment-vector membership: matching one scalar functional value is not matching all 256 invariant coordinates. It only proves that the exact restricted-family separator cannot be promoted to a full-family separator.

Reproduction:
- [Independent 512-bit Arb verifier](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/verify_n16_cycle_cut_block_reversal_dual_fullpath_escape_arb.py)
- [Machine certificate](https://github.com/tengxianglin/EfficientUnitaryInversion/blob/main/evidence/n16_cycle_cut_block_reversal_dual_fullpath_escape_arb.json)
- [Workflow 46347112818](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46347112818), SUCCESS
- Artifact 15344283275, SHA-256 a941b0122951f9ba3bd5e2d24d446c23ffe41d668c55c7a91370a1a626e3cc2e

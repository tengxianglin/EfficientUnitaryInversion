# Exact N=4 positive-coupling realization of the balanced-slice moments

## Theorem

For the four-cycle generator
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j
\quad (j\ {\rm mod}\ 4),
\]
there is a **single strictly-positive coupling vector** \(c=(t,t,t,t)\) whose exponential \(R=e^{A(c)}\) matches every even principal-minor coordinate of the balanced-slice target
\[
\tau_I=(-1)^{\sum_{i\in I}i+|I|/2}
\frac{\binom{2}{|I|/2}}{\binom{4}{|I|}},
\qquad |I|\in\{0,2,4\}.
\]
One may take
\[
t=\frac14\arccos(-1/3)>0.
\]
Thus the N=4 target belongs to the physical cycle family's (nonclosed) convex hull with support size one.

## Proof

Let
\[
K=\begin{pmatrix}
0&1&0&-1\\
-1&0&1&0\\
0&-1&0&1\\
1&0&-1&0
\end{pmatrix},
\qquad A(t,t,t,t)=2tK.
\]
Let \(F\) be the orthogonal projector onto
\(\operatorname{span}\{(1,1,1,1),(1,-1,1,-1)\}\). Explicitly,
\(F_{ij}=1/2\) when \(i,j\) have the same parity and is zero otherwise.
Direct multiplication gives
\[
F^2=F,\quad FK=KF=0,\quad K^2=-4(I-F).
\]
Consequently, the exponential power series separates into the kernel of
\(K\) and its orthogonal complement:
\[
e^{2tK}=F+\cos(4t)(I-F)+\frac{\sin(4t)}2K.
\]
Set \(\theta=4t=\arccos(-1/3)\). Then
\(\cos\theta=-1/3\) and \(\sin\theta=2\sqrt2/3\), so
\[
R=e^{2tK}=
\frac13\begin{pmatrix}
1&\sqrt2&2&-\sqrt2\\
-\sqrt2&1&\sqrt2&2\\
2&-\sqrt2&1&\sqrt2\\
\sqrt2&2&-\sqrt2&1
\end{pmatrix}.
\]
This is an exact expression over \(\mathbb Q(\sqrt2)\). Since \(A\) is
real skew-symmetric and traceless, \(R\in SO(4)\).

For a pair \(I=\{i,j\}\), the principal minor is
\(R_{ii}R_{jj}-R_{ij}R_{ji}\). The four adjacent pairs have
\[
\det R_{I,I}=\frac19+\frac29=\frac13,
\]
whereas the two opposite pairs have
\[
\det R_{I,I}=\frac19-\frac49=-\frac13.
\]
For adjacent pairs, \(\sum I\) is odd, so the target is \(+1/3\).
For opposite pairs, \(\sum I\) is even, so the target is \(-1/3\).
Finally, the full principal minor is \(\det R=1=\tau_{[4]}\);
the empty minor is \(1=\tau_\varnothing\). These are all even subsets
of a four-element set, proving the claim.

## Why this matters for the reachability audit

The exact small-N commutant audit in
\`verify_perfect_matching_atom_cycle_unreachability.py\` reports that
none of the three N=4 perfect-matching signed-permutation atoms passes
the necessary nonzero-commutant test. The theorem above nevertheless
realizes the same complete target with a non-monomial cycle exponential.
Therefore, excluding every atom in one proposed finite representation
does **not** exclude the target from the physical convex hull. A different
physical representation can exist.

## Exact verification

\`verify_n4_uniform_cycle_exact_ensemble.py\` checks, using rational
arithmetic in \(\mathbb Q(\sqrt2)\) and no floating-point operations:

- the projector and skew-generator identities used in the exponential formula;
- \(R^TR=I\) and \(\det R=1\);
- all six pair principal minors against the exact target formula;
- the empty and full principal minors.

The workflow writes the machine-readable result to
\`evidence/n4_uniform_cycle_exact_ensemble.json\`.

## Scope

This proves exact physical reachability for N=4 only. It does not establish
N=6, N=8, N=16, or N=42 membership, and it gives no channel-level
Choi/diamond-distance statement. In particular, it is not evidence that
the N=16 or N=42 targets are feasible.

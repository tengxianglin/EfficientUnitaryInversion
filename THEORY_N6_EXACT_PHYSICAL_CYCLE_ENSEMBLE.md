# Exact N=6 physical cycle ensemble for the complete balanced-slice even-minor target

Date: 2026-11-29 (Run 89 continuation).

## Result

The N=4 construction extends to N=6, but the six-cycle needs a nontrivial path-supported atom. There is a strictly positive six-atom physical ensemble matching every even principal minor, at orders \(0,2,4,6\).

Take a base coupling vector
\[
c=(0,b,d,d,b,0),\qquad x=2b,\quad y=2d,\quad s=\sqrt{x^2+2y^2}.
\]
Let \(R(c)=e^{A(c)}\), and let \(R^{(k)}\) be its six cyclic translates. The ensemble is
\[
\mu_6=\frac16\sum_{k=0}^{5}\delta_{R^{(k)}}.
\]

The real numbers \(x,y\) are defined as the unique solution in the rational box certified by the Krawczyk/Arb verifier:
\[
x_0=-\frac{1734255961719231}{10^{15}},\qquad
y_0=\frac{862550007372614}{10^{15}},\qquad
|x-x_0|<10^{-10},\quad |y-y_0|<10^{-10}.
\]
Numerically, the root is approximately
\[
x\approx-1.7342559617192310,\qquad
y\approx0.8625500073726137.
\]
The interval certificate, not these decimal approximations, defines the exact parameters.

## Reduction to two scalar equations

The zero couplings \(c_0=c_5=0\) leave site 0 isolated and a five-site path on sites 1 through 5. In the bipartite ordering (even sites \(2,4\) followed by odd sites \(1,3,5\)), its off-diagonal block is
\[
B=\begin{pmatrix}-x&y&0\\0&-y&x\end{pmatrix},
\qquad
BB^T=
\begin{pmatrix}x^2+y^2&-y^2\\-y^2&x^2+y^2\end{pmatrix}.
\]
The two nonzero singular frequencies are \(x\) (with its sign retained in the sine terms) and \(s=\sqrt{x^2+2y^2}\). Thus the full six-dimensional generator has eigenvalues
\[
0,0,\quad \pm ix,\quad \pm is,
\]
and \(R(c)\) has eigenvalues \(1,1,e^{\pm ix},e^{\pm is}\).

Let \(m_d\) denote the average of the base atom's principal \(2\times2\) minors over all unordered pairs at cyclic distance \(d\). Write
\[
C_1=\cos x,\ S_1=\sin x,\quad C_2=\cos s,\ S_2=\sin s.
\]
Direct evaluation from the above \(2\times3\) singular-value decomposition gives
\[
m_1=
\frac{
C_1C_2(x^2+3y^2)
+C_1(2x^2+3y^2)
+C_2(2x^2+y^2)
+S_1S_2xs+x^2+5y^2
}{6(x^2+2y^2)},
\]
\[
m_2=\frac{C_1C_2+C_1+C_2}{3}.
\]
The Krawczyk certificate proves that the system
\[
m_1(x,y)=\frac15,\qquad m_2(x,y)=-\frac15
\]
has a unique real solution in the stated box.

## Why the third pair orbit also matches

For every \(R\in SO(6)\), the sum of its principal \(2\times2\) minors is the second elementary symmetric polynomial of its eigenvalues. Here
\[
e_2(R)=3+4(C_1C_2+C_1+C_2)=3+12m_2.
\]
Averaging over the six cyclic translates makes the pair expectation constant on the three cyclic-distance classes. There are 6 pairs at distance 1, 6 at distance 2, and 3 at distance 3, so
\[
6m_1+6m_2+3m_3=e_2(R)=3+12m_2.
\]
Consequently
\[
m_3=1+2m_2-2m_1=\frac15.
\]
The three pair-orbit expectations are therefore exactly
\[
m_1=\frac15,\qquad m_2=-\frac15,\qquad m_3=\frac15,
\]
which are the N=6 balanced-slice targets: adjacent and opposite pairs have target \(+1/5\), while distance-two pairs have target \(-1/5\).

## All even orders follow

For every \(R\in SO(6)\), Jacobi's complementary-minor identity gives
\[
\det R_{I,I}=\det R_{I^c,I^c}.
\]
The balanced-slice target has the same complement symmetry. Hence matching all pair moments implies matching every four-subset principal minor. The empty minor is 1 and \(\det R=1\), so orders 0, 2, 4, and 6 all match exactly.

The six translated atoms each have weight \(1/6>0\). Thus this is an exact positive physical ensemble for the complete N=6 even-principal-minor target.

## Interval existence certificate

The verifier uses 256-bit Arb interval automatic differentiation for the two equations and their Jacobian. With the rational preconditioner
\[
C=\begin{pmatrix}
2.34919498947705933904&-0.57149005647406520309\\
4.26783520368169649782&-6.20235948863735738023
\end{pmatrix},
\]
it evaluates the Krawczyk operator
\[
K(X)=x_0-CF(x_0)+(I-CJ(X))(X-x_0)
\]
on the rational box \(X=x_0+[-10^{-10},10^{-10}]^2\). The verifier checks exact nonsingularity of \(C\) and strict interval inclusion \(K(X)\subset\operatorname{int}X\), proving a unique root in the box. The machine evidence records the Arb images and Jacobian enclosure.

## Reproducibility and scope

- verify_n6_cycle_physical_balanced_slice_ensemble_arb.py performs the interval-Newton/Krawczyk proof and writes the machine certificate.
- evidence/n6_cycle_physical_balanced_slice_ensemble_arb.json records the certified root box, Krawczyk inclusion, and exact ensemble specification.
- .github/workflows/eui-n6-physical-ensemble-arb.yml installs pinned python-flint 0.8.0 and regenerates the evidence.

This proves complete physical convex-hull membership for N=6 under unrestricted real cycle couplings. It does not settle N=42, does not imply a Choi- or diamond-distance bound, and does not establish a scalable construction for general even N.

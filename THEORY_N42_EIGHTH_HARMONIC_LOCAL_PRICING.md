# Degree-eight local harmonic pricing for the N=42 cycle involution

Date: 2026-11-29. Run 79.

## Result and scope

This note specializes the general even-order local-pricing identity to degree eight. It gives a candidate-independent formula that evaluates one degree-eight balanced-slice harmonic coordinate of an arbitrary physical 42-cycle atom from only 128 principal minors on a fixed eight-site set, instead of summing over all \(\binom{42}{8}=118,030,185\) eight-subsets.

The algebraic identity applies to every real coupling vector, including both \(\mathbb Z_2\) holonomy sectors. The numerical certificate evaluates six fixed, pairwise distinct \(D_{42}\)-orbits on the frozen 37-base/74-labelled positive period-two ensemble. That evaluation is a candidate-specific diagnostic, not a full-family separator or a complete moment construction.

## Physical involution and target moments

Let
\[
A(c)_{j,j+1}=2c_j,\qquad A(c)_{j+1,j}=-2c_j
\]
on the 42-cycle, and set
\[
D=\operatorname{diag}(1,-1,\ldots,1,-1),\qquad
Q(c)=e^{A(c)}D.
\]
Bipartiteness gives \(DAD=-A\), hence
\[
Q(c)^T=Q(c),\qquad Q(c)^2=I.
\]
To establish the signature, reorder the basis by the two sublattices and write
\[
A=\begin{pmatrix}0&B\\-B^T&0\end{pmatrix},\qquad
D=\begin{pmatrix}I_{21}&0\\0&-I_{21}\end{pmatrix},
\]
where \(B\) is square. The diagonal blocks of \(e^A\) are
\(\cos\sqrt{BB^T}\) and \(\cos\sqrt{B^TB}\). Since \(BB^T\) and \(B^TB\) have the same eigenvalues,
\[
\operatorname{tr}Q
=\operatorname{tr}\cos\sqrt{BB^T}
-\operatorname{tr}\cos\sqrt{B^TB}=0.
\]
A symmetric involution has only eigenvalues \(\pm1\); trace zero therefore gives exactly 21 of each sign:
\[
\operatorname{spec}(Q)=\{+1^{(21)},-1^{(21)}\}.
\]
Consequently
\[
\det(I+zQ)=(1-z^2)^{21}.
\]

For the uniform balanced-slice law \(u\) on 21-subsets of 42 sites, the character moments are
\[
\mu_{2r}=\mathbb E_u\chi_I
=(-1)^r\frac{\binom{21}{r}}{\binom{42}{2r}},
\qquad |I|=2r.
\]
In particular,
\[
\mu_2=-\frac1{41},\quad
\mu_4=\frac1{533},\quad
\mu_6=-\frac5{19721},\quad
\mu_8=\frac1{19721}.
\]

## Theorem: one-coordinate degree-eight pricing identity

Let \(D_8:C_8\to C_7\) be the down operator
\[
(D_8a)_K=\sum_{i\notin K}a_{K\cup\{i\}},
\]
and let \(\mathcal H_8=\ker D_8\). For a fixed eight-set \(S\), let
\[
a^{(S)}=P_8e_S,
\]
where \(P_8\) is the orthogonal projector onto \(\mathcal H_8\). If \(t=|J\cap S|\), then
\[
a^{(S)}_J=p_t,\qquad
p_t=\frac{27}{35}\frac{(-1)^{8-t}}{\binom{34}{8-t}},
\qquad t=0,\ldots,8.
\]
In particular,
\[
\|a^{(S)}\|_2^2=a^{(S)}_S=\frac{27}{35}.
\]

For every real symmetric involution \(Q\) on 42 dimensions with signature \((21,21)\) (in particular, every physical \(Q(c)\)), define
\[
\boxed{
\begin{aligned}
W_{S,8}(Q(c))={}&\det Q_{S,S}
+\frac1{29}\sum_{\substack{K\subset S\\|K|=6}}\det Q_{K,K}\\
&+\frac3{899}\sum_{\substack{K\subset S\\|K|=4}}\det Q_{K,K}
+\frac5{9889}\sum_{\substack{K\subset S\\|K|=2}}\det Q_{K,K}
+\frac1{9889}.
\end{aligned}
}
\]
Then
\[
\boxed{
W_{S,8}(Q)=\sum_{|J|=8}a^{(S)}_J\det Q_{J,J}.
}
\]
Thus \(W_{S,8}\) is a pure degree-eight harmonic coordinate. It is centered under the balanced-slice target:
\[
\mu_8+\frac{28}{29}\mu_6
+\frac{210}{899}\mu_4
+\frac{140}{9889}\mu_2
+\frac1{9889}=0.
\]
The expression uses exactly
\[
1+\binom82+\binom84+\binom86+\binom88=128
\]
local terms, including the constant, rather than all 118,030,185 degree-eight coordinates.

### Variance and chi-square consequence

The balanced-slice Gram operator acts on \(\mathcal H_8\) with eigenvalue
\[
\lambda_8
=4^8\frac{\binom{26}{13}}{\binom{42}{21}}
=\frac{740884480}{585062907}.
\]
Consequently
\[
\mathbb E_u W_{S,8}^2
=\lambda_8\frac{27}{35}
=\frac{190513152}{195020969}.
\]
For every probability law \(q\) on the balanced slice,
\[
\boxed{
\chi^2(q\Vert u)
\ge
\frac{195020969}{190513152}
\left(\mathbb E_q W_{S,8}\right)^2.
}
\]
This follows directly from Cauchy--Schwarz. It applies, in particular, to laws induced by physical cycle ensembles.

There is also a direct total-variation consequence. For each balanced sign vector \(x\in\{\pm1\}^{42}\), take the diagonal symmetric involution \(Q_x=\operatorname{diag}(x)\). Then \(\det(Q_x)_{J,J}=\chi_J(x)\), so the same local identity is the pointwise harmonic observable on the balanced slice. Every character \(\chi_L(x)\) has absolute value one, and the compact expression gives
\[
|W_{S,8}(x)|\le
1+\frac{28\cdot5}{9889}
+\frac{70\cdot3}{899}
+\frac{28}{29}
+\frac1{9889}
=\frac{21888}{9889}.
\]
Hence
\[
\boxed{
\operatorname{TV}(q,u)
\ge \frac{9889}{43776}
\left|\mathbb E_q W_{S,8}\right|.
}
\]
This is a program-label total-variation statement. It is not a Choi trace-distance or diamond-norm bound.

Both inequalities are one-coordinate, candidate-specific bounds when evaluated on a particular ensemble; they become uniform family bounds only if a nonzero expectation is established uniformly over the family.

## Proof sketch

The stabilizer of \(S\) acts transitively on eight-subsets with fixed intersection size \(t\). The equation \(D_8a=0\) gives
\[
(8-t)p_{t+1}+(27+t)p_t=0.
\]
The diagonal of the projector is
\[
(P_8)_{S,S}
=\frac{\dim\mathcal H_8}{\binom{42}{8}}
=1-\frac{\binom{42}{7}}{\binom{42}{8}}
=\frac{27}{35},
\]
which yields the stated \(p_t\). Its Newton coefficients are
\[
p_t=\sum_{k=0}^t\binom tk\alpha_k,
\qquad
\alpha_k=\frac{(-1)^k}{\binom{35-k}{8-k}}.
\]

For \(K\subseteq[42]\), the principal-minor generating identity is
\[
\sum_{J\supseteq K}z^{|J|}\det Q_{J,J}
=\det(I+zQ)\,
\det\!\left[zQ(I+zQ)^{-1}\right]_{K,K}.
\]
Since \(Q^2=I\),
\[
zQ(I+zQ)^{-1}=\frac{z(Q-zI)}{1-z^2}.
\]
Taking the coefficient of \(z^8\), expanding \(\det(Q_{K,K}-zI)\), and collecting the terms indexed by \(L\subseteq S\) gives, for even \(\ell=2r\),
\[
\beta_{\ell}
=(-1)^{4-r}\sum_{k=\ell}^{8}
\frac{(-1)^k\binom{8-\ell}{k-\ell}
\binom{21-k}{4-k+r}}
{\binom{35-k}{8-k}},
\]
where a binomial coefficient is zero when its lower argument is outside its usual range. Evaluating this finite rational sum gives
\[
(\beta_0,\beta_2,\beta_4,\beta_6,\beta_8)
=\left(\frac1{9889},\frac5{9889},\frac3{899},\frac1{29},1\right).
\]
The centered target mean follows by substituting the balanced-slice moments. The Johnson-scheme Gram operator is scalar on \(\mathcal H_8\), with eigenvalue
\[
\lambda_8=\sum_{r=0}^{8}(-1)^r\binom8r\mu_{2r}
=4^8\frac{\binom{26}{13}}{\binom{42}{21}}.
\]
Thus the variance is \(\lambda_8\|P_8e_S\|^2\), with \(\|P_8e_S\|^2=27/35\).

## Opposite-sign positive-cycle escape for the strongest probe

For the strongest frozen-candidate probe \(S=(0,5,10,15,20,25,30,35)\), the Arb verifier also certifies a new strictly-positive period-two atom with the opposite sign:
\[
a=39.15034445617456,\qquad b=177.0312735932429.
\]
The two physical atoms \((a,b)\) and its one-site translate \((b,a)\) have witness intervals
\[
W_{S,8}(Q(a,b))\in[-0.00352300406350795596091714045798519\pm2.30\times10^{-74}],
\]
\[
W_{S,8}(Q(b,a))\in[-0.00389590904533430998911052894998766\pm5.99\times10^{-74}].
\]
Their equal-weight orbit average is strictly negative:
\[
\bar W_{\rm esc}\in[-0.00370945655442113297501383470398643\pm4.14\times10^{-74}].
\]
Mixing this two-atom orbit with the frozen candidate law cancels this one harmonic coordinate at the exact real weight
\[
\lambda=\frac{\mathbb E_qW_{S,8}}{\mathbb E_qW_{S,8}-\bar W_{\rm esc}}
\in[0.07470347459272997647773746445660\pm5.66\times10^{-71}]\subset(0,1).
\]
This proves that the selected degree-eight coordinate takes both signs on the strictly-positive physical family. The resulting two-component mixture cancels only this coordinate; it does not preserve the other pair/quartic/higher moments and is not a full EUI solution. It is a direct warning against treating one local harmonic coordinate as a global separator.

## Exact and interval verification

- The dependency-free rational regression now checks the direct \(\binom{N}{8}\)-minor sum against the compact local formula at \((N,m)=(16,8)\) and \((18,8)\), in addition to the earlier lower-order cases.
- It checks the N=42 degree-eight coefficients, target centering, Gram eigenvalue, projector norm, and variance exactly.
- The Arb script evaluates the 128-minor formula on six fixed, distinct \(D_{42}\)-orbits of the frozen 37-base/74-labelled ensemble. It records interval enclosures and the resulting candidate-specific chi-square lower bound. The exact decimals of the frozen atom and weight inputs are hash-pinned in the machine certificate.

See `evidence/n42_eighth_harmonic_local_pricing_arb.json` for the generated intervals and hashes.

## Relation to prior harmonic-analysis literature

The harmonic decomposition of functions on fixed Hamming-weight slices, the down-operator characterization, and the associated Johnson-scheme representation theory are established tools; see Yuval Filmus and Elchanan Mossel, *Harmonicity and Invariance on Slices of the Boolean Cube*, CCC 2016, DOI [10.4230/LIPIcs.CCC.2016.16](https://doi.org/10.4230/LIPIcs.CCC.2016.16), and Filmus, Kindler, Mossel, and Wimmer, *Invariance Principle on the Slice*, DOI [10.1145/3186590](https://doi.org/10.1145/3186590). We do not claim the underlying slice-harmonic decomposition as new. The EUI-specific calculation is the resolvent/principal-minor reduction that prices one harmonic coordinate using only the even minors contained in a fixed set \(S\), followed by its exact N=42 specialization and physical-cycle evaluation.

## Scope limitations

This result does not prove or disprove full physical convex-hull membership. A nonzero degree-eight coordinate for one candidate only certifies that candidate's discrepancy; it does not give a uniform separator over all couplings. Conversely, vanishing on the six probes would not imply a full degree-eight design. No Choi trace-distance or diamond-norm conclusion follows without a separate operational bridge.

The balanced-slice harmonic decomposition is established prior mathematics. The EUI-specific contribution here is the explicit compact degree-eight pricing formula for the cycle involution and its certified evaluation on a frozen physical candidate.

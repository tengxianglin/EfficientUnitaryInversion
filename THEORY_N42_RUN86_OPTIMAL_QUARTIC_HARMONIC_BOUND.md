# Run-86 optimal fourth-harmonic lower bound for the 49-base period-two ensemble

## Result and scope

The Run-86 49-base / 98-labelled strictly-positive period-two ensemble matches all 861 pair moments, so its fourth-order character residual lies in the balanced-slice harmonic subspace (ker D_4). The exact balanced-slice Gram kernel acts on this subspace as the scalar
[
lambda_4=rac{21888}{19721}.
]
Consequently the exact optimal Cauchy--Schwarz chi-square lower bound obtainable from the **entire fourth-order character vector** is
[
chi^2(qVert u)ge rac{|delta_4|_2^2}{lambda_4}
=rac{19721}{21888}sum_{mathcal Oin D_{42}ackslashinom{[42]}4}
|mathcal O|,delta_{mathcal O}^2.
]
This is the optimum over all fourth-order character witnesses, not the full chi-square unless every higher harmonic discrepancy also vanishes.

For the frozen Run-86 measure, a fresh 512-bit Arb run certifies
[
|delta_4|_2^2
in[0.0826285897322392235289827237597407220ldots
pm7.47	imes10^{-127}],
]
and therefore
[
oxed{
chi^2(qVert u)ge
[0.0744480271431601666308053862968679998ldots
pm7.65	imes10^{-127}].
}
]
The same certificate yields the complement-folded Plucker frame-potential lower bound
[
operatorname{FP}ge
[7.98463396944082924826708002036577135ldots
pm3.95	imes10^{-138}].
]

A single largest quartic character residual is represented by (I=(0,2,20,24)), with orbit size 42:
[
delta_Iin[0.00562109134685548618619613891934967910ldots
pm5.00	imes10^{-129}].
]
Since each character takes values in ([-1,1]), this gives the candidate-specific program-label bound
[
operatorname{TV}(q,u)ge |delta_I|/2
in[0.00281054567342774309309806945967483955ldots
pm2.51	imes10^{-129}].
]
This is a bound on the complement-folded program-label distribution only; it is not a Choi trace-distance or channel diamond-distance bound.

## Why the fourth-order residual is harmonic

Let (Omega_{42}={xin{-1,1}^{42}:sum_i x_i=0}) with uniform law (u), and (f_I(x)=prod_{iin I}x_i). The projection/minor identity identifies
[
mathbb E_q f_I=mathbb E_mudet Q_{I,I},qquad
mathbb E_u f_I=1/533quad (|I|=4).
]
Write (delta_I=mathbb E_qf_I-mathbb E_uf_I).

For a triple (J), the balanced-sign identity
[
sum_{i
otin J}f_{Jcup{i}}(x)
=-sum_{jin J}f_{Jsetminus{j}}(x)
]
implies, after subtracting expectations, that
[
(D_4delta)_J=sum_{i
otin J}delta_{Jcup{i}}=0,
]
because every pair residual vanishes exactly. The 512-bit verifier checks all (inom{42}{3}=11,480) down relations directly from the full quartic residual intervals.

The balanced-slice Gram matrix is
[
K_{I,J}=mathbb E_u[f_If_J]=mu_{8-2|Icap J|},
]
where
[
(mu_0,mu_2,mu_4,mu_6,mu_8)
=(1,-1/41,1/533,-5/19721,1/19721).
]
A finite-difference/binomial-basis calculation gives
[
K a=lambda_4aquad	ext{for every }ainker D_4,
qquad
lambda_4=sum_{r=0}^4(-1)^rinom4rmu_{2r}
=rac{21888}{19721}.
]
For any coefficient vector (a), Cauchy--Schwarz gives
[
chi^2(qVert u)gerac{(a^mathsf Tdelta)^2}{a^mathsf TKa}.
]
Since (deltainker D_4), the supremum over all fourth-order coefficient vectors is attained at (a=delta), giving exactly (|delta|_2^2/lambda_4). D42 invariance turns the squared norm into the orbit-size-weighted sum above.

This is the same exact Johnson-scheme/finite-difference theorem established in the repository's general quartic analysis; the Run-86 contribution is its independently certified application to the new 49-base support.

## Complete input audit and reproducibility

The verifier independently:
1. reconstructs the 49x49 exact-real weights and checks all 861 pair coordinates;
2. re-enumerates all 1,440 quartic D42 orbits / 111,930 four-subsets at 512-bit Arb;
3. checks all 11,480 down relations;
4. evaluates the exact eigenvalue hierarchy through degree eight;
5. computes the orbit-weighted quartic residual norm, optimal chi-square bound, TV witness, and frame-potential bound.

Machine certificate:
`evidence/n42_run86_optimal_quartic_chi_square_arb.json`.

Reproducer:
`verify_n42_run86_optimal_quartic_chi_square_arb.py`.

CI:
[Workflow 46207861543 — SUCCESS](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46207861543).

## Scope limitations

All numerical bounds above are candidate-specific for the frozen 49-base / 98-labelled period-two ensemble. They do not exclude a different period-two measure, a larger support, non-period-two cycle couplings, or the full continuous real cycle-exponential family. The quartic-only chi-square bound is not the full chi-square, and the program-label TV bound is not a channel-level operational bound.

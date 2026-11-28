# Finite-pool obstruction after adding the negative-holonomy variants (Run 78)

Date: 2026-11-28. Related: Issue #7, Runs 74–77.

## Question

Run 77 proved that the real-coupling family has two full-support gauge sectors. Run 74 supplied 30 frozen positive-holonomy seed orbits, matching all 21 cyclic pair-distance moments and nine selected quartic translation-orbit moments, but missing two additional quartic witnesses.

The smallest direct test of the missing sector is to append, for every frozen Run 74 seed
\[
c=(c_0,\ldots,c_{41}),
\]
the canonical negative-holonomy variant
\[
c^-=(c_0,\ldots,c_{40},-c_{41}).
\]
This gives a frozen 60-column pool: 30 positive-holonomy and 30 negative-holonomy cyclic-orbit measures.

## Feature projection

Use the 26-dimensional projection consisting of:

1. the 21 cyclic pair-distance moments
\[
p_d(c)=\frac1{42}\sum_{s=0}^{41}
\det Q(c)_{\{s,s+d\},\{s,s+d\}},\quad 1\le d<21,
\]
and
\[
p_{21}(c)=\frac1{21}\sum_{s=0}^{20}
\det Q(c)_{\{s,s+21\},\{s,s+21\}};
\]
2. five quartic translation-orbit moments for
\[
\begin{aligned}
I_1&=(0,2,4,6),\\
I_2&=(0,10,20,30),\\
I_3&=(0,2,21,23),\\
I_4&=(0,3,18,21),\\
I_5&=(0,1,6,7),
\end{aligned}
\]
where
\[
m_I(c)=\frac1{42}\sum_{s=0}^{41}\det Q(c)_{I+s,I+s}.
\]

Each of these five quartic cyclic orbits is also a full D42 orbit (the verifier checks this combinatorially). Thus these five projected coordinates are legitimate D42-orbit coordinates. The pair-distance coordinates are likewise D42 invariant.

The target vector is
\[
t=\left((-1/41)^{\times21},(1/533)^{\times5}\right).
\]

## Exact rational finite-pool dual

In the above feature order, let \(z\in\mathbb Q^{26}\) be the frozen coefficient vector in the machine certificate. Its entries are exact terminating decimals with denominator dividing \(10^{12}\), and
\[
\boxed{\|z\|_1=1}
\]
exactly.

The discovery LP found
\[
\min_{j=1,\ldots,60} z\cdot(\Phi_j-t)
\approx 0.0017237296082753.
\]
The independent Arb verifier reconstructs every seed feature from the exact rational-decimal couplings and certifies the stronger rational inequality
\[
\boxed{
z\cdot(\Phi_j-t)>\frac{17}{10000}
\quad\text{for every one of the 60 columns.}
}
\]

Consequently, for every probability vector \(w\in\mathbb R_{\ge0}^{60}\) with \(\sum_jw_j=1\),
\[
z\cdot\left(\sum_jw_j\Phi_j-t\right)>\frac{17}{10000}.
\]
By Hölder's inequality and \(\|z\|_1=1\),
\[
\boxed{
\left\|\sum_jw_j\Phi_j-t\right\|_\infty>\frac{17}{10000}.
}
\]

This is a rigorous finite-pool minimax obstruction for the 60 frozen seed-orbit columns, including the 30 negative-holonomy seam-flipped variants. It proves that simply adjoining those variants does not repair the two quartic misses while retaining the selected pair/quartic target coordinates.

## Scope

**Proved by the finite Arb certificate:** no probability mixture supported on these 60 frozen cyclic seed-orbit measures can match even this 26-coordinate projection of the target; its maximum coordinate error is strictly greater than \(0.0017\).

**Not proved:** no obstruction is established for other coupling magnitudes, other negative-holonomy seeds, the continuous negative-holonomy orthant, or the full real-coupling family. This is not a global separator and does not settle Issue #7.

The negative-holonomy sector remains essential in any full-family search. The present result only rejects the first natural finite augmentation of Run 74.

## Reproducibility

- Frozen inputs: \`evidence/n42_mixed_cycle_nine_quartic_atoms.json\`.
- Verifier: \`verify_n42_mixed_holonomy_60_seed_dual_arb.py\`.
- Certificate: \`evidence/n42_mixed_holonomy_60_seed_dual_arb.json\`.
- Workflow: \`.github/workflows/eui-n42-mixed-holonomy-60-seed-dual.yml\`.
- Precision: 128-bit Arb; all coupling inputs and dual coefficients are exact rationals.


## Continuous-family pricing of the finite-pool dual

The rational dual above is deliberately only a finite-pool certificate. A deterministic binary64 search over 240 samples per holonomy sector found a point in each continuous sector with a negative dual score. The exact-decimal coupling vectors are frozen in \`evidence/n42_mixed_holonomy_dual_escape_witnesses.json\`.

The independent Arb verifier reconstructs each \(Q(c)\) from its exact decimal couplings and certifies
\[
z\cdot(\Phi(c_+)-t)<-\frac1{1000},
\qquad
z\cdot(\Phi(c_-)-t)<-\frac1{1000},
\]
where \(c_+\) has all couplings positive and \(c_-\) has the canonical final negative seam. Both witnesses are primitive-period-42 coupling vectors.

Thus the finite-pool dual is explicitly **not** a global separator on either holonomy sector. This is useful negative evidence: any attempted global converse must price new continuous points, not just the 60 frozen columns. The two witnesses do not prove target feasibility; they only invalidate this particular dual as a full-family separator.

The exact interval scores are recorded in the updated machine certificate \`evidence/n42_mixed_holonomy_60_seed_dual_arb.json\`. The workflow reconstructs the 60 finite-pool columns and both continuous witnesses at 128-bit Arb precision.

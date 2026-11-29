# N=14: a continuous physical escape from a finite-pool candidate dual

Date: 2026-11-29. Related: [Issue #7](https://github.com/tengxianglin/EfficientUnitaryInversion/issues/7), [N=14/N=42 incidence reduction](THEORY_DIHEDRAL_INCIDENCE_RANKS_N14_N42.md), and the [N=12 exact physical ensemble](THEORY_PHYSICAL_CYCLE_ENSEMBLE_N12.md).

## Result and scope

The N=14 D14-invariant balanced-slice hierarchy has 84 selected nonconstant coordinates (six pair, 31 quartic, 47 sixth-order) plus normalization, as established by the exact incidence-rank note. A 30,000-column positive-coupling discovery pool produced an infeasible floating-point HiGHS primal LP and a candidate dual vector. Continuous L-BFGS-B pricing then found a physical cycle coupling vector violating that candidate functional.

The finite-pool infeasibility and the dual optimization are **discovery only**. They do not prove a finite-pool exact separator, and certainly do not prove a global no-go.

The frozen input [evidence/n14_finite_pool_dual_escape_input.json](evidence/n14_finite_pool_dual_escape_input.json) interprets every decimal string as an exact rational number. The independent 512-bit Arb verifier [verify_n14_finite_pool_dual_escape_arb.py](verify_n14_finite_pool_dual_escape_arb.py) certifies both:
[
ycdot	au_{14}<0,
qquad
ycdot f(Q(c_*))<0,
]
where (f) is the 84-coordinate D14-invariant feature vector in the exact mask ordering used by the incidence verifier, and
[
Q(c_*)=e^{A(c_*)}D
]
is a genuine physical atom. It also certifies two nonzero entries in one row of (R(c_*)), so the atom is not monomial.

Consequently, the frozen candidate inequality (ycdot fge0) is **not valid on the continuous physical family**. This is a rigorous counterexample to promoting a finite-pool dual to a global separator.

## Frozen witness

The 14 exact rational-decimal couplings are
[
c_*=(3.82175445699,,3.70043182371,,4.3269894612,,3.19614656997,,
0.0001,,0.0001,,4.71223766188,,0.0355994488767,,
1.5708468327,,0.0001,,0.0001,,5.6424189579,,
2.87643398113,,5.31523097098).
]
The 84 rational-decimal coefficients of (y), and the precise coordinate ordering, are frozen in the input JSON rather than duplicated here.

Discovery metadata (NumPy 2.3.5 / SciPy 1.17.0): 30,000 candidates, seed 20261130 with a 9,100-sample RNG-stream offset, finite-pool primal status infeasible, candidate-dual target value approximately (-0.0243279075), and continuous-pricing value approximately (-0.9791725462). These binary64 numbers are not proof data.

## Exact verification

Run:
```bash
python -m pip install python-flint==0.9.0
python verify_dihedral_involution_incidence_ranks_n14_n42.py
python -m py_compile verify_n14_finite_pool_dual_escape_arb.py
python verify_n14_finite_pool_dual_escape_arb.py
```

The Arb certificate treats all input decimals as exact rationals, computes the 14-by-14 matrix exponential with outward-rounded ball arithmetic, evaluates the 84 orbit averages, and proves strict negativity of both displayed functional values. At 512 bits it returns\n\n- target: `[-0.024327907499373776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776223776224 +/- 8.89e-154]`;\n- physical escape: `[-0.97917254624047816667697329329030309228626666797506233694942214138902081423193986635908953789446906995300495458722490686559489880993022870112551675379 +/- 2.06e-150]`.\n\nBoth upper endpoints are strictly negative. The same run encloses `det(R)` around one and certifies row-0 entries 0 and 1 as nonzero. [GitHub Actions run 46259415666](https://github.com/tengxianglin/EfficientUnitaryInversion/actions/runs/46259415666) succeeded and committed the machine certificates at `32db9eaa35c40d1928c460890f1580d6db828c79`. The incidence verifier separately certifies the exact N=14 coordinate ordering and the N=42 Burnside audit.

## What is and is not proved

**Proved by the Arb run:** the frozen rational (c_*) generates a physical (SO(14)) cycle exponential; the resulting atom is non-monomial; and it violates the frozen candidate dual inequality while the target value of that functional is negative.

**Not proved:** N=14 physical convex-hull membership, N=14 non-membership, or a global separator. The result only rejects this particular candidate dual as a global converse.

**Next decisive step:** search for a strictly positive N=14 ensemble using the 85-equation system, or continue continuous pricing against a genuinely certified global dual candidate. A finite candidate pool alone is insufficient.

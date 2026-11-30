# EUI research audit — Run 104 (2026-11-30)

## Current repository state

- Default branch: main.
- Latest inspected HEAD before this run: 1bf84cea119b236d608c6beeeedb4f38ee26fd5d.
- Recent commits include the N=16 full-16D round-4 Arb certificate and exact N=4 single-atom construction.
- Open Issue #7 remains the main physical-reachability track. Its latest Run-103 comment's suggested N=6/N=8 work is now stale: the repository contains exact N=6 and N=8 constructions, in addition to N=4, N=10, N=12, and N=14 results.
- No .tex, .bib, .bbl, or PDF manuscript/supplementary source is present in the recursive repository tree.

## Verified results incorporated into the frontier

1. **N=16 Run 102:** workflow 46330571107 completed successfully. The round-4 certificate records the seventh strictly-positive full-16D candidate-dual escape, with all 256 invariant features recomputed at 512-bit Arb. This is a finite candidate-functional counterexample, not a full-family no-go or primal ensemble.
2. **N=4:** workflow 46342954552 completed successfully. One strictly-positive equal-coupling physical cycle exponential matches all eight even-subset coordinates exactly over Q(sqrt(2)).
3. **N=6:** the repository has an alternating-coupling single-atom construction and a separate 256-bit Krawczyk-certified six-translate construction. The exact symbolic verifier covers every even principal minor.
4. **N=8:** the exact 37-distinct-atom positive cycle ensemble covers all 128 even subsets; its standard-library verifier uses integer/Fraction arithmetic.
5. **N=10,12,14:** the repository records strictly-positive physical ensembles with independent exact-real/Arb certificates.

These results make the next useful N=16 question more specific than simply asking whether the full target is feasible.

## New Run-104 result: exact obstruction for a natural N=16 restricted ansatz

I derived a sparse rational D16-invariant dual functional supported on 15 subset orbits. It is nonnegative on every N=16 cycle-cut spin-reversal atom, where an arbitrary nonempty set of cycle edges is cut and each remaining path block is set to its exact spin-perfect-transfer couplings.

The dependency-free verifier exhausts all 65,535 nonempty cut patterns. Exact results:
- 2,249 dihedral cut-pattern orbits;
- dual l1 norm 1;
- minimum atom score 0;
- minimum positive atom score 1/2403;
- target score -8383/281151.

Therefore every probability measure supported entirely on this block-reversal subfamily has full raw even-minor l-infinity discrepancy at least
8383/281151, approximately 0.0298167177068550.

This is a genuine exact restricted-subfamily no-go. It does not separate the full 16-parameter cycle-exponential family. In particular, it does not conflict with the N=10/12/14 constructions, which use general non-monomial atoms.

## Files added

- THEORY_N16_CYCLE_CUT_BLOCK_REVERSAL_SUBFAMILY_NO_GO.md
- verify_n16_cycle_cut_block_reversal_subfamily_no_go.py
- .github/workflows/eui-n16-cycle-cut-block-reversal-no-go.yml
- Generated exact evidence: evidence/n16_cycle_cut_block_reversal_subfamily_no_go.json

## Next highest-value action

Keep the N=16 full-family membership question open. The exact restricted no-go says not to spend further effort on mixtures of contiguous spin-reversal blocks. The next primal search should use genuinely connected-cycle or otherwise non-monomial atoms, and should be paired with a global pricing proof only if one can be established. Do not infer full-family infeasibility from this restricted separator.


## Run-104 follow-up: the restricted dual is crossed by a connected atom

The exact Run-102 full-16D positive-coupling atom was independently priced against the new 15-orbit Run-104 functional at 512-bit Arb. All 15 orbit averages were recomputed from the exact rational coupling input. The result is
\[
L(Q_{102})=-0.0877567625687163011678558652272692\ldots
\pm4.27\times10^{-151},
\]
while
\[
L(\tau)=-8383/281151\approx-0.0298167177068550.
\]
The difference interval is strictly negative:
\[
L(Q_{102})-L(\tau)
=-0.0579400448618612659732451400297775\ldots
\pm4.28\times10^{-151}<0.
\]
All 16 couplings of this atom are strictly positive, and its rotation is certified non-monomial.

Together with the exact Run-104 inequality \(L(Q_C)\ge0\) for every cycle-cut spin-reversal atom, this gives physical atoms on both sides of the target scalar score:
\[
L(Q_{102})<L(\tau)<0\le L(Q_C).
\]
Therefore this particular functional cannot be extended to a global full-family separator, even with threshold \(L(\tau)\). This does not establish N=16 full-vector membership or rule out other global separating functionals.

Independent verification: workflow 46347112818 SUCCESS; artifact 15344283275; SHA-256 a941b0122951f9ba3bd5e2d24d446c23ffe41d668c55c7a91370a1a626e3cc2e.

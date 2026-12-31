# A proposed lower bound of 3.363 for knotted folded ribbons

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

**Claim.** For [problem 22g](https://github.com/teorth/optimizationproblems/blob/7ae97081fe22dddf0032de7b07a399c08e6e44ae/constants/22g.md), each finite flat folded ribbon with pairwise disjoint projected fold segments, layer conditions (L1)–(L3) and nontrivial polygonal core knot has core length divided by full width at least \(3363/1000\).

* [Annuli](Annulus.md). Starting from the [3.361 annular proof](../annulus/Annulus.md), retain two actual ruling lengths in the disjointness and signed rim estimates. This gives a simultaneous price for the three signed shear deviations. Two supporting planes finish the comparison.
* [Möbius strips](Mobius.md). Starting from the [3.36 Möbius proof](../clearance/Mobius.md), sharpen the minimum altitude at fixed enclosing radius and diameter bound. This improves the two-wall estimate where separate lower bounds for the two shorter sides lose too much. A new cover by lists of unit-disk centers bounds every pair of perpendicular widths.

Both arguments rely on the [earlier geometric and topological reductions](../lower/README.md). In particular a concentric restriction to a smaller positive width preserves the centerline and its crossing orders. Given a proposed counterexample, choose the smaller width to put its normalized length in the last \(10^{-5}\) below the target. This step is per competitor. The estimates therefore pass to an infimum even when the knot type, parity and number of folds all vary. There is no symmetry assumption. The [upper construction](../upper_trefoil/) and the [local result](../local/Visits.md) leave the exact global value open.

## Reproduction

Use Python 3.10 or later with assertions enabled. Only the standard library and the files here are needed to replay the new finite calculations. Run from this directory.

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB annular/replay.py
python3 -IB mobius/replay.py
```

The [annular run](annular/output.txt) uses two implementations, including a separate computation of derivatives by interval automatic differentiation. The two plane lower bounds exceed .257 and .077 against .115 and .063 respectively. The controls perturb the length target, a signed weight, the available budget and the derivative calculation.

The [Möbius run](mobius/output.txt) covers 15 consecutive bands with 1,745 integer-interval and 795 Decimal subdivision nodes. In 34 charge cells the two methods check 408 centers with 252,202 rectangle nodes and 56,914 section nodes. The directional lower bounds in millionths are 389063 and 389112, each exceeding the required 387800 in this part of the cover. The controls impose a truncated search, an excessive width, an excessive center ordinate and an empty list of centers. Failed or interrupted runs are inconclusive.

## Credit and scope of verification

Andrew Adams Schoen directed the work and authorized automated submission. OpenAI Codex developed the arguments and ran the checks. A separate Codex mathematics review contributed the annular two-length comparison, the extended shear estimates and the first scalar program. The earlier contributions of Grok Bot are described in the [lower-bound guide](../lower/README.md). The alternative implementations share the mathematical reductions and input data. Their successful runs concern the finite inequalities. The proofs, including the layer and cutting arguments, await independent review. No human confirmation or formal verification is claimed.

The new notes and programs are supplied under the [Apache License 2.0](LICENSE). Earlier sources retain their existing terms.

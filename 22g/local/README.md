# Local sharpness of the eight-fold trefoil limit

Andrew Adams Schoen · 31 December 2026 · Proposed result for [problem 22g](https://github.com/teorth/optimizationproblems/blob/main/constants/22g.md) · Unrefereed (*)

Use the disjoint projected fold model with layer rules (L1)–(L3). Work at full width one. Let $s=\sqrt{2}$ and take the eight cyclic vertices, here in **doubled coordinates**,
$$
   (1,1),\ (1+s,1),\ (s,0),\ (s/2,s/2),\
   (s,0),\ (1+s,1),\ (1,1),\ (1,0).
$$
Their polygon has length $H=2+2\sqrt2$ in original units. It is a degenerate limit with overlapping folds.

**Ordered visits theorem.** There are $\eta,\kappa>0$ with the following property. Suppose a knotted centerline visits the eight $\eta$-disks about these points in the indicated cyclic order, after one plane isometry. Its length is strictly greater than H. More precisely it is at least $H+\kappa d$, where d is the infimum of the maximum visit error over such placements and visits, measured in doubled coordinates. The visits may be in the middle of edges. There is no restriction on subdivision, parity, layer order or knot type.

**Additional conclusions when there are eight long edges.** There exists $\eta>0$ with the following property. Choose eight directed core edges of a knotted folded ribbon in cyclic order. After one plane isometry their initial and final points must be within $\eta$ of the corresponding initial and final points of the polygon above, and the total length of all the other edges must be below $\eta$, all measured in doubled coordinates. Then the ribbon is annular, its knot is a trefoil up to reflection, and its length in original units is strictly greater than $H$. There is no bound on the finite number of additional folds, no assumed order or symmetry and no fixed knot type.

The [eight-fold examples](../upper_trefoil/REPORT.md) approach H from above in every such neighborhood. Thus the infimum in a sufficiently small neighborhood is exactly H. With exactly eight folds the excess is at least a positive constant times the displacement after rigid normalization. We give no numerical size of the neighborhood. The theorem leaves the **global lower bound** open. The visit condition rules out a shorter sequence converging uniformly to this parametrized polygon, even if every long edge is split into many parts. Other limiting shapes remain possible.

## Proof in reading order

1. [Local](Local.md) gives a first-variation identity for two independently moving traversals. Six clearance inequalities and the eight short rim advances give a strictly positive linear certificate for one stack.
2. [All orders](AllOrders.md) reduces the knot to three pages, forces a circular order on the spine and treats the two other stack classes. Section 5 identifies the surviving knot type.
3. [Extra folds](Packets.md) uses alternating sums of crease endpoints, transfers the comparisons to actual outer creases and pays for their inward displacements. The estimates do not accumulate errors proportional to the fold count.

4. [Ordered visits](Visits.md) treats arbitrary subdivisions. A two-endpoint disjointness inequality pays for backward short-rim motion. The last section gives the linear stability consequence.

The fold convention and the earlier limiting value are discussed in the [problem entry](https://github.com/teorth/optimizationproblems/blob/main/constants/22g.md). See Hyungkee Yoo, [pp. 1–2](https://arxiv.org/pdf/2601.10278v1#page=1), and Maksym Yaromych, [§5 on layer order](https://hexagonmath.org/pdf/2612.10171v1) and [the earlier eight-crease limit](https://hexagonmath.org/2612.09149v1). The explicit nearby family and its credit are in the [upper certificate](../upper_trefoil/REPORT.md).

## Arithmetic replay

Run from this directory with Python 3.10 or later and assertions enabled. Only the standard library is used.

    shasum -a 256 -c SHA256SUMS
    python3 -IB check.py
    python3 -IB visits.py
    python3 -IB dual.py

Compare with the [original output](expected.txt) and [extension output](visits.txt). The proof can be read without running the scripts.

* [book.py](book.py) enumerates all 40,320 permutations. Exactly 2,832 pass the within-page tests and 16 of these pass both required crossing counts with page B. The resulting set equals the predicted 16 and has three symmetry classes.
* [linear.py](linear.py) differentiates the actual reflected crease formula in the 16 original vertex coordinates over the field of rational numbers extended by $\sqrt2$. This checks the final linear identities without using the intervening symbolic elimination. The matrix of the 14 terms has rank 13 in every case, and all prices are positive. For each single-term deletion a nonzero row and its strictly positive weight witness an incorrect identity.
* [check.py](check.py) checks the extra nesting and rank comparisons, the normal components and the positivity margins after the losses. The old coarse estimate giving unit price to one of the affected advances would leave a negative coefficient. The extra comparisons are essential to this particular certificate.

* [visits.py](visits.py) differentiates the reflected endpoints, reconstructs the 36 quadratic pieces and tests all internal minima. Deleting the compensation gives a negative price in the indicated control.
* [dual.py](dual.py) uses signed widths, checks the 16 ordinary coefficients again for the modified gaps and bounds all the prices by a separate Bernstein calculation. The two methods share the field arithmetic and the geometric reduction.

These checks do not automate the topology, compactness, limiting inequalities or proof of the error estimates. They are an internal cross-check, with no independent human review or formal verification. Andrew Adams Schoen directed the work and authorized submission. OpenAI Codex developed the proofs, prepared the software, performed the automated checks and drafted the text. Files in this directory are available under [Apache 2.0](LICENSE).

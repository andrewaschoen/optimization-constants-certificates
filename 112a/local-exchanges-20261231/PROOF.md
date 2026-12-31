# An improved upper bound for the planar random Steiner tree constant

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

**Theorem.** Let $s_G$ be the actual expected total saving of Gupta's whole-plane dominant-corner rule per unit area at intensity 1. The following comparison does not require a numerical estimate of either tree constant:
$$
 C_{112a}\le C_{109a}-s_G-0.00013839 .
$$
In particular, conditional on the same two inputs as [the merged transfer](https://github.com/teorth/optimizationproblems/pull/1727),
$$
 s_{\rm new}>0.0072697+0.00013839=0.00740809,
 \qquad
 C_{112a}\le0.656894-0.00740809=\boxed{0.64948591}.
$$
The whole-edge modifications alone give **0.64949202**. They already beat the saving of 0.0073627 reported separately by Gupta's stronger program, even though only the weaker 0.0072697 is used. No estimate from a different spanning-tree procedure is substituted. Both upstream numerical claims remain unverified here. See [source and competition checks](SOURCES.md).

## A local exchange on five points

Take a point o with nearest distance $r<1$. In the radius $3.54r$ disc put just four other points, with radii in $[r,1.04r]$. Starting after the unique largest gap, take consecutive angular gaps in $(66,69),(62,64),(66,69)$ degrees. Each spoke is an incoming nearest-neighbor edge. The three possible positive internal corners form a conflict path. The middle wins under the original rule, but the two outer pairs together improve its saving by more than $0.11r$ and share no edge.

The key outside check is that a corner of an MST with legs $a\le b$ saves at most
$$
 (1-\sqrt3/2)a+b-\sqrt{b^2-a^2/4}.
$$
Thus even a distant point choosing an interior leaf as nearest neighbor cannot produce a better conflicting replacement. [STAR.md](STAR.md) proves each inequality, simultaneous compatibility and a Palm increment above $6\cdot10^{-15}$, including a deterministic observation radius of 3.54. This is a one-for-two exchange using only Gupta's original eligible corners. [FIVE.md](FIVE.md) gives a separate original-candidate improvement above $5.1\cdot10^{-10}$.

The larger numerical theorem uses the full MST cut property and permits a second shortening on the residual network. Its proof is modular below. No credit from either of the preceding examples is needed.

## Proof of the larger comparison

Nearest-neighbor edges and unique shortest edges leaving finite sets are forced by cuts. For every retained corner the three old terminals remain connected by the replacing network. First keep the actual whole-plane accepted family, not the union-bound integrand from either certificate. The latter was clipped separately on cells. Subtracting a duplicate rejection from that integrand without checking the cells would not justify an additive improvement.

### A. Changes on whole original edges

Take a three-point component of the distance graph immediately below the length r of its shortest exit BC. The endpoint B lies inside. There are two ways of choosing its short incident edge AB on the triple. The middle case can require undoing an accepted internal corner, whose full gain is accounted for. The endpoint case leaves the short leg free after screening adverse incoming directions.

1. The [endpoint geometry](BRIDGE.md) and [middle geometry](CENTER.md) prove the chord tests, the gain inequalities and the angular moment formulas. Only their local geometry and angular bounds enter the next step. Their preliminary five-point void estimates are superseded.
2. [TRIPLES.md](TRIPLES.md) proves that the triple alone forces the exit. The far endpoint needs one to four closer witnesses in specified sectors. No void around each witness is needed. This is the main increase in frequency. The Poisson calculation divides the full n-tuple by $n!$, and separates cases by exact n. A pair of opposing claims on the same exit is settled by keeping the larger increment, which pays half of both. The lower bound is **0.00011870** per point.
3. [ACUTE.md](ACUTE.md) shows that an acute owner angle prevents reciprocal claims, so the missing half can be restored on that subevent. An additional one-neighbor direction permits a trade against the possible far-end accepted corner. The extra bound is **0.00001358**.

Consequently the improvement on whole original edges is greater than **0.00013228**. The new corners are MST corners and may be absent from Gupta's eligibility list. This is already a strict improvement independent of all four-point estimates.

### B. Changes on four-point components

[RESULT.md](RESULT.md) proves an increment greater than **0.00000601** for two mutual pairs proposing across the same exit. Either direction of bending is allowed. A protected residual corner can still shorten the network after the accepted pair has been paid. Its proof controls the competing effects of the shortened lengths and the changed angle. [PATH.md](PATH.md) gives three symmetric lower calculations for a zigzag. Use only the two cases with an outer edge longest. They contribute greater than **0.00000010**. The center-longest case overlaps the mutual-pair calculation and is excluded. The split in PATH replaces lengths $b/4$ and $3b/4$ of the same edge after a single subdivision.

### C. Common probability inequality

For all the bridge and mutual-pair estimates, [HALF.md](HALF.md) proves that at least half of a union U of unit discs remains outside any disc of radius $t>1$ containing none of their centers in its interior. This supplies a lower bound $\pi t^2+|U|/2$ on the void area for an incoming nearest-neighbor threat. Near sectors are excluded explicitly. Far threats cost a scale-integrated first moment. The mixed-derivative and Jensen steps are proved in [RESULT §§5–6](RESULT.md) and checked on the appropriate parameter ranges in [TRIPLES §4](TRIPLES.md). No independence between the original void and a rival's void is presumed.

### D. Simultaneous rule and the limit

Distinct owner triples cannot intersect by nesting of components of the distance graph. The same holds among four-point components. A four-point component cannot meet an owner triple at a smaller scale, since it would then fit inside a triple. At the exit scale or higher it would contain the triple, the far endpoint and a nearer witness, at least five points. The only possible shared exit of two owners is handled by the reciprocal comparison. An internal pair undone on a triple lies entirely in that triple. If an accepted far pair is undone in the one-neighbor trade, that pair itself forms a two-point component just below the exit, which joins at least three more points at the threshold. No other eligible component can contain any of these internal edges. The four-point changes can affect an exterior edge only in a previously accepted pair containing one of their internal edges. None of those pairs can be changed by the triple cases. These observations count each original MST edge once, including restorations, subdivisions and later shortening of a newly inserted segment.

The literal STAR exchange can be made in this same rule. At its outermost spoke length the star is a whole five-point component. Every nontrivial smaller component meeting it contains its center and some leaves, with the spokes as its unique tree. A four-point such component is not a path. A three-point one would next attach to a leaf whose nearest point is the center, so the far endpoint would have zero closer witnesses, which excludes all triple claims. At a larger threshold the entire star is already present. Its altered edges cannot be external legs of the other changes since the only accepted corner touching them is its internal winner. We omit the small numerical credit for this extra exchange.

In a square retain the whole-plane accepted triples inside it and perform extra changes only with the required named points inside. Unique nearest-neighbor and cut tests survive removal of unnamed points. Removed exterior tripods leave full unturned legs, covered by the residual estimate. There is no need for a finite-square dominance decision to match the whole-plane decision. For each fixed tuple, its permitted translation area divided by the area of the square tends to one. Mecke and Fatou give the summed lower bound on expected improvements per unit area. Equivalently [LOCAL.md](LOCAL.md) gives a bounded-radius screen for the incremental claims with loss below $10^{-12}$, within the rounding slack. Expected square lengths divided by area converge to the same constants as the uniform-square normalization by conditioning on the Poisson count. This proves the theorem.

## What was checked

The [arithmetic notes](AUDIT.md) give counterexamples to shortcuts and describe the independent calculations. See the [verification instructions](README.md) for the exact rational checks and [source notes](SOURCES.md) for the computational estimates used as inputs.

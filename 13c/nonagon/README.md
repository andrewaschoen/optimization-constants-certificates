# A rational nonagon for Moser’s convex worm problem with reflections

Andrew Adams Schoen · 31 December 2026 · Computer-assisted proposal, unrefereed

For [13c](https://github.com/teorth/optimizationproblems/blob/main/constants/13c.md), let $Q$ be the intersection of the nine closed half-planes in `shape.txt`. The first line gives the number of sides. A row `X Y H` means

$$
Xx+Yy\le H/100.
$$

**Claim.** Every rectifiable plane curve of length at most one admits an isometric copy in $Q$, allowing a reflection. The area is strictly below $0.243696575697$. Its exact value is

```text
1078138859806585633692200196191543092243504897608627982406774023
divided by
4424103443913277179163443252617973811502617215275476401523200000
```

This is a separate reproducible certificate for a modification of [Junhui Choi’s nonagon](https://doi.org/10.5281/zenodo.25560179). The [13c notes](https://github.com/teorth/optimizationproblems/blob/main/constants/13c.md#additional-comments-and-links) mention smaller reported covers. No priority or record is claimed. The proof below uses the finite hull, antipodal edge and cut arguments of the cover literature, in particular [Joost de Winter’s work on the orientation-preserving problem](https://github.com/JoostdeWinter/moser-worm-cover/tree/09fc254907539ae87712e818f818b82c758f740e). The trials here can have either determinant. This particular certificate has no claimed Lean formalization.

## Reproduction

Use Python 3.10 or later with its standard library. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB check.py
python3 -IB controls.py
```

The last command is optional. It tests four deliberately damaged copies and needs about 100 MB of temporary disk space. The checker refuses optimized mode because it uses assertions. The certificate is a gzip-compressed text tree. The check uses unbounded integers and rational arithmetic, with no tolerance or fixed precision.

The [replay log](replay.txt) records 48 polygons, 27,357 direct and 23,945 reflected trials, 9,408 order splits, 350,074 leaves and 36,507,535 tested cuts. The search heuristics and the program generating the tree are unnecessary for checking it.

## From curves to a polygonal visiting path

Suppose a curve has no placement in $Q$. Fix one point of its image. Motions taking that point into $Q$ are parametrized by the compact set $O(2)\times Q$. For each other point the condition that it land in $Q$ is closed. The finite intersection property gives a finite subset with no placement. Its convex hull $P$ also has no placement. Collinear sets of diameter at most one fit because $Q$ contains a segment longer than one. Thus $P$ has at least three extreme vertices.

The vertices can be visited in curve order by a polygonal path of length at most one. Choose a shortest open Hamiltonian path on them. Its nonadjacent edges cannot cross. Uncrossing a proper crossing by reversing the intervening subpath strictly shortens it. The vertices are in strictly convex position, so no three lie on one line.

Every nonempty proper prefix of the path consists of a cyclic interval on the boundary. Otherwise there are four vertices alternating between the prefix and suffix. The two disjoint subpaths connecting the respective pairs in the convex disk would have to meet. Equivalently, a chord of one path separating two vertices of the other would force a crossing.

### The three distinguished vertices

Rotate a generic pair of opposite support directions through a half-turn. At the start and end the two maximizing vertices exchange roles, so the sign of the difference of their visit ranks changes. The vertices change only at supporting edges. If two changes coincide, make the two support choices one at a time at that same angle. Both old and new choices are supported there. The opposite faces are disjoint. At some change, the fixed opposite vertex therefore lies strictly between the two ends of the changing edge in visit order.

Rotate the changing edge to the bottom, with left end $p_0$ and right end $p_1$. Write $p_2$ for the opposite top vertex, reversing the path if necessary so their visit order is $0,2,1$. The normalization preserves non-placement. The checker uses outward normals $(0,-1),(0,-1),(0,1)$ respectively and $x_1-x_0\ge0$.

## Translating a trial polygon

The checker finds all feasible pair intersections of the side lines of $Q$ and of each trial polygon $F$. Pairwise nonparallel normals and a strictly positive dependence of three give boundedness. Having as many distinct feasible vertices as sides, here at least three, gives a full-dimensional polygon. Every vertex of $F$ is checked in $Q$. For $Q$ the checker triangulates from the vertex average, and checks the diameter using vertex pairs.

For an `R` node, the bit mask selects corner indices in increasing cyclic order. An adjacent selected pair $i,j$ indexes row $9i+j$ of `CHORDS`. The rows specify $F$ under the same half-plane convention. Only $F\subseteq Q$ is needed. Apply the orthogonal matrix

$$
M=\frac{1}{a^2+b^2}
\begin{pmatrix} b^2-a^2&-2ab\\ 2ab&b^2-a^2\end{pmatrix}
\operatorname{diag}(1,\varepsilon),\qquad \varepsilon\in\{-1,1\}.
$$

If $P$ fit inside a translate of $MF$, applying the inverse would place it inside $Q$. Hence each trial fails, even if successive trials have different signs. Each trial tests the same fixed $P$.

For a side $i$ set $n_i=M(X_i,Y_i)^T/10^4$, $h_i=H_i/10^6$ and $s_i=\max_{p\in P} n_i\cdot p$. A translation $t$ works precisely if $n_i\cdot t\ge s_i-h_i$ for every side. By Farkas' lemma, failure gives nonnegative weights with zero weighted normal sum and strictly positive weighted sum of $s_i-h_i$. Normalize the weights to sum to one and maximize that last sum at an extreme point. The three scalar equality constraints give support size at most three. Nonzero pairwise nonparallel normals rule out one and two.

Thus a balanced triple fails. Its positive weights are proportional to the absolute cyclic determinants of the other two normals. Applying $M$ changes all determinant signs together, preserving the weights. `family` enumerates the triples in lexicographic order of positions in the cyclic side list. Each trial must list a permutation of all of them. Follow the child for the first failing triple in that permutation. Earlier triples have weighted support sum at most the weighted offset sum.

## Inequalities at a leaf

For each trial direction choose a maximizing vertex, resolving a tie by a fixed rule. The label for chord $i$ at zero-based trial depth $e$ is $3+512e+i$. A node `O a b` checks both orders of the visit ranks of two labels. Choose a true weak order, either if equal. A prefix containing the later label must contain the earlier one.

An `L` node names the trials whose chosen triples supply the active labels, augmented by order endpoints and the distinguished vertices. Each subsequent row has seven integers `kind i j u v w m` and positive multiplier $m$. Each row below is used with that multiplier.

- Kind 0 gives $n_i\cdot(p_i-p_j)\ge0$ from the support property, using label indices for the directions.
- Kind 1 gives $x_1-x_0\ge0$.
- Kind 2 uses the chosen failing triple of trial $i$. Its weighted sum of $n_k\cdot p_k$ is strictly larger than the weighted sum of $h_k$.
- Kind 3 uses triple $j$ earlier in trial $i$. Replacing its three support vertices by any three active points $p_u,p_v,p_w$ can only decrease that sum. Negate the resulting weak upper inequality.

Triple weights are divided by their third component. Clearing positive denominators, `leaf` obtains

$$
\sum_i g_i\cdot p_i>B>0,\qquad \sum_i g_i=0.
$$

It checks the zero sum exactly and requires a strict row. The second equality also follows from balance and the difference rows.

## Why the cuts suffice

In counterclockwise boundary order the labels appear as $0,1,R,2,L$, where $R$ is the right chain from the right bottom to the top and $L$ the left chain from the top to the left bottom. Each chain is sorted by increasing normal slope $y/x$ within its open half-plane. This follows by rotating a supporting line around a convex polygon. The checker excludes vertical trial directions and coincident directions on each chain among active labels. Several labels may select one vertex. They always enter a path prefix together, so repetitions create no missing cases.

Before visiting label 0, a nonempty labelled prefix lies in $L$ because it must reach 0 without meeting 1 or 2. Between 0 and 2 it is 0 plus a suffix of $L$. Between 2 and 1 the unvisited labels are 1 plus a prefix of $R$. After 1 all unvisited labels are in $R$. These statements follow from the cyclic interval property applied to both sides of each path cut. In the first case one can also take the last prefix just before 0 and use nesting, and similarly just after 1 in the last case. Consequently `cuts` need only check

1. intervals of $L$,
2. label 0 with a suffix of $L$,
3. complements of label 1 with a prefix of $R$,
4. complements of intervals of $R$.

The checker skips only cuts contradicting an order already imposed. Complementation reverses the sum of the vectors and preserves its norm. Empty and full cuts have zero sum. For each remaining possibility the squared norm of the prefix sum is strictly below $B^2$.

Finally, write the path vertices as $v_1,\ldots,v_N$ in visit order and $G_j$ for the sum of $g_i$ over labels visited by step $j$. Summation by parts gives

$$
\sum_i g_i\cdot p_i=\sum_{j=1}^{N-1}G_j\cdot(v_j-v_{j+1})
\le B\sum_{j=1}^{N-1}\|v_j-v_{j+1}\|\le B.
$$

This contradicts the strict leaf inequality. Every hypothetical counterexample would select a branch at every trial and comparison, and every branch terminates in a checked leaf.

## Earlier version

The [previous polygon and certificate](https://github.com/andrewaschoen/optimization-constants-certificates/tree/4691ae79c4e12a8a7cbc022ac9c36157110da555/13c/nonagon) prove the weaker bound $0.243711744844$. The new polygon keeps all nine normals and changes the offsets. The checker uses the same proof and arithmetic, with updated area and tree counts.

## Provenance

Andrew Adams Schoen directed the research. Grok produced the candidate and proof tree. OpenAI Codex wrote this argument and the separate exact Python checker, performed the replay and ran the four mutation tests. The argument and software remain open to independent review.

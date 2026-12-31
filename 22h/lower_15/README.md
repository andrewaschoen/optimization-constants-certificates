# Fifteen pearls are necessary for a nontrivial knot

Andrew Adams Schoen · 31 December 2026 · proposed computer-assisted proof, awaiting independent verification

**Claim.** Let a closed polygon in Euclidean three-space have all edges of length one and all pairs of distinct vertices at distance at least one. If its knot type is nontrivial, it has at least fifteen vertices. Consequently the pearl number of the trefoil, of either chirality, is **15**.

Extra contacts are permitted. No condition is imposed on the distances between interior points of edges. The upper bound is classical, due to [Maehara and Oshiro](https://www.sciencedirect.com/science/article/pii/S0195669898902797). See also the FCC polygons of [Janse van Rensburg and Rechnitzer](https://arxiv.org/abs/1107.2162). An explicit coordinate check of attainment is given below.

## How the exclusion works

The [earlier fourteen-pearl lower bound](https://github.com/andrewaschoen/optimization-constants-certificates/tree/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14), also awaiting independent verification, excludes at most thirteen vertices. We use it as part of this proof. We consider **exactly fourteen vertices** here. There is no assumption that feasible counts form a terminal interval.

Take an essential alternating quadrisecant, with line order $a,b,c,d$ and polygon order $a,c,b,d$ up to orientations. The exterior path from $c$ via $a,d$ to $b$ has $N$ internal vertices $V_1,\ldots,V_N$. The direct path from $c$ to $b$ has $l=14-N$ internal vertices. Let $Q=V_1$, $P=V_N$ and let $F,E$ be the first and last direct vertices. Put $b=P+x(E-P)$, $c=Q+y(F-Q)$, $s=|c-b|$, $e=(c-b)/s$. The exterior and direct lengths are $N-1+x+y$ and $l+1-x-y$.

1. [Counting and clipping](Counts.md) gives $3\le l\le5$. For $l=3$ a first essential prefix of the direct arc has a piercing point on the part between $a$ and $d$. [Three direct vertices](Three.md) uses the two approaches to its supporting edge to exclude this case. This chapter also defines the two-radius angle bound $J$ used throughout.
2. [Four steps](Four.md), with a [cylindrical comparison](Cylinder.md), proves that any essential vertex arc of four steps has endpoint distance **strictly greater than $3/2$**. Otherwise a piercing edge forces four shorter essential secants. At least one spans four steps again, violating minimality among a finite set.
3. For $l=5$, [nine exterior vertices](Nine.md) must form two four-step paths to one common vertex. The two approaches have incompatible upper bounds on their projections along the quadrisecant. The proof uses both the vertex separation and the four-step lemma.
4. For $l=4$, [ten exterior vertices](Ten.md) leave room for a unit edge between the two paths. Its endpoints are coupled by two applications of the four-step lemma. In the hardest range, a [second piercing argument](Piercing.md) locates an essential trisecant middle on that very edge, limiting how far it can point along the quadrisecant. The exact comparisons in [Verification](Verification.md) exclude every remaining parameter box.

This exhausts the index choices. The argument uses the three-dimensional geometry of the actual polygon. It requires no criticality, contact pattern, thickness of an interpolating curve, or quadrisecant multiplicity assumption.

## Topology, limits and transitions

Here and throughout, references to essential arcs, essential secants and their borderline cases have the conventions of [Sections 1 and 2 of the earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md). We summarize the points needed to read the new argument.

* Use [Denne, Theorem 26](https://arxiv.org/pdf/math/0510561#page=30) on arbitrarily close **generic polygonal approximants** with the same vertex count. In particular $bc$ is an essential secant, meaning both arcs are essential. A shortest essential prefix of any essential arc is borderline essential. By [Denne and Sullivan, Theorem 1.1](https://arxiv.org/pdf/math/0409438#page=2), a borderline arc has a point of its complement in the open chord, giving two essential subsecants. The same result is [Denne, Diao and Sullivan, Theorem 7.1](https://arxiv.org/pdf/math/0408026#page=15).
* The original polygon is embedded. Linear interpolation of squared distances gives distance at least $1/\sqrt2$ between points of disjoint edges, and consecutive rays at a vertex have angle at least $60^\circ$. Small perturbations preserve the knot, including at straight vertices. The clean triangle argument in Section 1 of the earlier proof excludes essential secants supported on a single side or two incident sides on all sufficiently close approximants. It uses a strict gap between $1/\sqrt2$ and $\sqrt3/2$ for every corner triangle and distant edge, followed by [Denne and Sullivan, Lemma 2.3](https://arxiv.org/pdf/math/0409438#page=3).
* Fix an approximating sequence. Select subsequences to fix all discrete support choices and take limits of the edge parameters. Choose supporting edges and count vertices before taking limits. On a vertex use the incident edge traversed by the arc, allowing zero length for a terminal piece. The exclusion for incident sides applies to either choice. The three successive line gaps are bounded below by $1/\sqrt2$ in the limit. The limit retains the line order. Radii, step lengths and angles in this proof are those of the limit. An essential arc or secant in the argument is required to occur on a subsequence of approximants. We never infer essentiality from convergence to a limiting chord.
* For parameters $X,Y$ on two disjoint unit edges with corresponding points $b',c'$, the **excess**

$$
 \Delta(X,Y)=|b'-c'|^2-1+X(1-X)+Y(1-Y)
$$

is the bilinear interpolation of the four squared endpoint distances minus one. It is nonnegative. At a vertex the correction for that point is zero, so the formula is continuous across changes of side. Put $h_X^2=1/2+(X-1/2)^2$. At a limiting borderline transition, disjointness for both essential subsecants gives distances at least $h_X,h_Y$ from the middle point to the respective endpoints. Hence

$$
 |b'-c'|\ge h_X+h_Y,\qquad
 \Delta(X,Y)\ge 1/2+2h_Xh_Y\ge3/2.
$$

At a pair of vertices the length threshold is $\sqrt3$. The inequalities are necessary also when the complementary orientation is the one that changes.
* Every slide is a continuous motion on the approximants, obtained by using the indicated sides and fractional parameters there. The two endpoints stay distinct. If an essential arc becomes inessential, take the infimum of the bad times on that fixed polygon. For a secant allow either arc to fail. Both arcs are essential at the infimum in the secant case, by closedness or the initial hypothesis if the infimum is zero. Take a sequence of bad times converging to the infimum, choosing a fixed failing orientation on a subsequence. This gives a borderline arc on that polygon. The general borderline theorem gives both essential subsecants. Now, for infinitely many failing approximants, take a further subsequence fixing the orientation, moving piece and three supporting edges, and pass to limits of the parameters. There is no need to track a piercing point continuously. Thus strict upper bounds below the transition threshold, everywhere on the limiting slide, preserve essentiality on all sufficiently late approximants in the selected subsequence. The same reasoning applied to either orientation preserves an essential secant. This argument includes transitions at endpoints of slides, partial steps of length zero and multiple equalities in the separation conditions. A finite list of resulting essential secants may be used simultaneously by discarding finitely many indices.

The basic angular estimates used in [Counts](Counts.md) are (1)–(3) of the earlier proof. In particular a limiting essential arc has length at least $2.498$, and an essential three-step vertex arc has chord at least $5/3$. Every terminating decimal in an inequality is an exact rational number.

## Checking attainment

Take these consecutive sites, including the closing step to the first, and divide all coordinates by $\sqrt2$.
```
(0,0,0)    (1,-1,0)   (1,-2,-1)  (1,-1,-2)  (0,0,-2)
(0,1,-1)   (-1,1,0)   (-2,0,0)   (-1,-1,0)  (0,-1,-1)
(1,0,-1)   (1,1,-2)   (0,1,-3)   (-1,1,-2)  (-1,0,-1)
```
All sites are distinct, have even coordinate sum, and each step changes two coordinates by one in absolute value. This proves the distance conditions. For the diagram use the projection $(x,y,z)\mapsto(17x-11z,17y-13z)$ with kernel generated by $v=(11,13,17)$. In unscaled units the complete crossing data are as follows. Edges have zero-based indices and start at their like-numbered sites.

| Edges | First fraction | Second fraction | First point minus second |
| --- | --- | --- | --- |
| 0, 8 | $15/41$ | $34/41$ | $2v/41$ |
| 3, 10 | $22/41$ | $7/41$ | $-2v/41$ |
| 5, 13 | $19/41$ | $26/41$ | $2v/41$ |

[upper.py](upper.py) checks all segment pairs by two-by-two determinants, excludes projected vertices on other edges, overlapping segments and triple points, and verifies the table. The crossing sequence is $ABCABC$, alternately over and under. This is the three-crossing trefoil diagram. For another way to see nontriviality, give the three arcs between successive underpasses three different colors modulo 3. Each crossing has all three colors, so twice the over-color equals the sum of the two under-colors. This nonconstant Fox coloring precludes the unknot, and the only nontrivial knot of crossing number at most three is the trefoil up to mirror image. A reflection gives the other chirality.

## Reproduction and credit

Run the commands in [Verification](Verification.md). They use standard-library Python and an additional C++17 replay. [checks.txt](checks.txt) gives the output. This directory is distributed under the [Apache License 2.0](LICENSE). The linked earlier proof and outside publications are separate sources.

Andrew Adams Schoen directed the investigation and authorized submission. OpenAI Codex developed the proof and verification programs, ran the checks and prepared the text. Gemini contributed preliminary local geometry, including the barycentric variance approach. Grok Bot investigated near-optimal configurations separately. Additional Codex review arranged through the project coordinator checked parts of the slide, reflection and piercing arguments. No numerical search, local algebraic identification or provider assertion is an input to the exclusion. The witness here was obtained by a short independent search over cyclic permutations of five FCC steps, using the prior FCC result for context. The [Klotz proposal](https://github.com/teorth/optimizationproblems/pull/1722) and [numerical near-miss](https://arxiv.org/abs/2608.19441) concern the same normalization after rescaling. Neither a human review nor independent third-party verification of the new proof or its checks is claimed. The alternative implementations are internal cross-checks and share the mathematical reductions.

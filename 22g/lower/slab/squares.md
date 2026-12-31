# The square-grid obstruction for a knotted Möbius core

**Theorem under review.** Suppose a unit-width finite folded ribbon has Möbius material, nontrivial core, consistent layers, and no transverse intersection of relative interiors of projected crease segments. Then its length is at least \(\pi/\sqrt2\), about 2.22144.

The result applies in particular to the strict disjoint-crease model. The last geometric hypothesis matters. The layer axioms (L1)–(L3) alone might allow transverse projected creases. For this broader class retain the [six-crossing bound](honeycomb.md) or its larger-hexagon refinement. The present theorem uses a different decomposition when there are six intersections with a grid.

## Model and claim about one grid

Use the embedded PL model and foliation of [the honeycomb argument](honeycomb.md). In particular projected rulings span the width w of the trimmed material. The spatial boundary K, with projected length p, is a satellite of index at least two about the core. For nontrivial core this gives bridge number at least four by [Schubert's theorem](https://arxiv.org/abs/math/0111032). The paired endpoints of the rulings parametrize K by a circle of length two, in such a way that opposite labels \(t,t+1\) give the two ends of one ruling. This parameter is not claimed to be arclength.

Take a generic translated, rotated square grid of side a with \(a\sqrt2<w\), and extend each cell vertically to a prism. No closed cell contains a full ruling. Assume first the strict model with an exact embedded lift and disjoint projected creases. We will only use that between consecutive creases the boundary edges are opposite sides of a strip of width w and that the images of distinct creases are disjoint. The extension to endpoint contacts and parallel overlaps by trimming is given below.

Write n for the number of interface crossings of K, counting preimages. The cell adjacency graph is bipartite by checkerboard coloring, so n is even. A single cell cannot contain K since that would contain a full ruling. I claim

    n ≥ 8.

As in [the honeycomb proof](honeycomb.md), each cell containing one or two arcs gives a trivial tangle, or the core is already unknotted. That proof used convexity and the absence of a full ruling, with no special property of a hexagon. The cases n≤4 follow at once by the same argument. It remains to treat n=6.

## When every cell has one or two arcs

Represent each occupied cell by a vertex, each crossing by an edge. This is a connected planar multigraph with no loops before any vertices are removed. To see the planar structure explicitly, move the crossing points into the same horizontal plane by an ambient isotopy preserving all faces, keeping crossings on each face pairwise distinct. In each one-arc cell replace that arc by a planar arc in the cell, since it is boundary parallel. A small inward bow works for ends on the same face. Shrink the two-arc tangle balls into their cells, giving only short planar extensions to their four marked ends. Keeping all tangle information in these balls leaves a planar system of connectors between them.

A cell visited twice has degree four. There cannot be three such cells since the two color classes each have degree sum six. With none the knot is planar. With one, its complement has two disjoint planar arcs in a disk and is a trivial tangle. Thus b(K)≤2.

With two such cells, suppress the one-arc cells. There are four paths between the two remaining balls, or two connecting paths and one loop at each ball. In the first case the planar connector system is four disjoint arcs joining the two boundary circles in an annulus on the compactified projection sphere. They can be made product arcs by a homeomorphism of the annulus, allowing motion of the marked points. For example cut along one such arc and use the three disjoint connecting arcs to divide the resulting rectangle into disks. Straighten on those disks and glue. This homeomorphism extends over collars and the end balls, so the tangle of either ball remains trivial. The sphere separating the balls is a two-bridge sphere. In the second case the planar loop edges can be placed in separate disks, with the connecting paths running outside the disks. Indeed each loop's side away from the other vertex is empty by planarity. A separating circle meeting each connector exactly once exhibits a connected sum of the two local closures. Each closure has a two-bridge sphere from its tangle ball and planar exterior arcs. Joining a maximum of one closure to a minimum of the other gives at most three bridges. Both cases contradict b(K)≥4.

## A cell visited three times

If a prism P contains three arcs of K, all six crossings are incident with P. Hence the boundary itinerary alternates between P and three visits to neighboring cells. Denote the three compact label intervals inside P by \(I_1,I_2,I_3\), and the intervening open intervals outside it by \(J_1,J_2,J_3\), indexed cyclically with \(J_i\) after \(I_i\). Each closed exterior arc lies in one closed neighboring cell. None of these six intervals, including their ends, contains two opposite labels since no cell contains a full ruling. In particular every one has length strictly less than one in the label circle.

The three translated intervals \(I_i+1\) are disjoint from the three I intervals. Each open J interval contains exactly one translated I. Otherwise a J contains none, so join its two neighboring I intervals across this gap. This preserves exclusion of opposite labels, since the gap has length less than one and meets no translated I. The result consists of at most two compact intervals without opposite labels. As in the honeycomb proof it lies in an open semicircle. The original three I would then leave an exterior gap of length greater than one, a contradiction.

Consequently the I and translated I alternate in cyclic order. Translation by one interchanges opposite members of the six-interval list. Thus the list, up to renaming the cyclic I intervals, is

    I₁, I₃+1, I₂, I₁+1, I₃, I₂+1.

A gap between two successive members of this list corresponds to rulings with both endpoints in the exterior visits, one on each of two different visits. The six gaps pair by translation into three switches, one for each unordered pair of exterior visits. The three neighboring cells must therefore be distinct, since otherwise one such ruling would have both endpoints in the same cell. Call them \(Q_1,Q_2,Q_3\) after their respective visits.

**Each switch contains an actual crease.** At the two ends of a switch the endpoint lying on the interface of P belongs to opposite sides of the material, because the adjacent members in the six-interval list are one I and one translated I. Their projected positions both belong to the closed square P, so their distance is at most \(a\sqrt2<w\). If no crease occurred between them, these two points would be on opposite boundary edges of a single flat panel. Their distance would be at least w. Take the grid generic to exclude crease endpoints on interfaces, so the crease lies in the open switch.

## A three-crease representative

Choose one such crease for each switch. Its endpoints lie in the interiors of the corresponding two neighboring squares. Join the two chosen endpoints inside each \(Q_i\) by the subarc of K in that single visit. This gives one simple closed curve on the band and it is a core. Indeed, in the six-interval ordering above, each chosen crease switches to the opposite endpoint precisely between successive exterior visits. On following the chosen boundary subarcs, the parameter modulo one moves once round the base, with pauses at the three creases. An arbitrarily small adjustment at the pauses gives a section. One can also first push the edges of this representative off the material boundary into the interior in product coordinates.

Here is the square-specific observation. The chord between interior points of any two different neighbors of P misses both other neighbors. For a neighbor in the +x direction, for example, the other three neighbors have interiors in the strict half-plane x below the right side of P. Apply convexity and repeat for the other directions.

Thus the chosen representative meets each \(Q_i\) only in the K subarc and the two incident portions of the chosen creases. This proper arc is boundary parallel in the prism. Sweep the K subarc toward the opposite endpoints along its rulings, stopping at first exit from \(Q_i\). The opposite endpoints are outside the closed square. The exit points vary continuously and give an arc on the sphere. The two end rulings are part of the arc to be straightened, so the entire sweep is the required disk, including those two end segments. There is no competing part of the representative within the prism.

Replace each proper arc by an inward planar connecting arc relative to the sphere of the prism, lifting its vertical coordinate to the prescribed endpoints. These replacements are supported in disjoint prism interiors. Their projections are simple, and the three remaining connector segments are disjoint in projection since they are parts of actual creases. We obtain a simple planar projection of a core, contradicting nontriviality. This finishes the count.

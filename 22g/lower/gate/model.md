# Admissibility, strict nonattainment and bounded-fold limits

## The chosen convention

We normalize width to one and minimize the core length over either a flat annulus or a flat Möbius strip. A *finite strict folding* is an isometric sheet on each of finitely many consecutive straight-edged material panels. Each crease joins the opposite rims, adjacent panels reflect across it, and the creases are disjoint as closed segments in the plane. The lengths of both longitudinal sides of each trapezoid are positive. The centerline has a regular polygonal diagram with prescribed knot type. On the space of ordered pairs of **distinct** material points with the same image, including rim and crease points, there is a continuous sign in \(\{-1,+1\}\), reversed on swapping a pair and transitive on a fiber. It must induce the stated diagram. We impose no global order between disjoint panels. Collinear subdivisions without a reflection are omitted.

The continuous sign is the crossing information of [Denne, Kamp, Terry and Zhu, Definitions 2.2 and 2.7](https://arxiv.org/pdf/1602.08084#page=3). [Denne, Haden, Larsen and Meehan, Definition 8](https://arxiv.org/pdf/2010.04188#page=6) specifies disjoint folds. We state the precise reading because a requirement on the images of the closed creases can be stronger than disjointness on the material strip. The first paper explicitly allows nonregular diagrams. We use a regular diagram for the construction to meet the more restrictive reading too. The parity rule follows simply because each reflection reverses the transverse coordinate of the strip, and the core has closed with the same longitudinal direction.

Area with multiplicity equals the core length, because each panel is a trapezoid of width one and signed longitudinal lengths \(l_i^-,l_i^+>0\) with mean equal to its core length. The area of the union without multiplicity need not do so.

## Openness theorem

**Claim.** For any such finite folding one can increase the width strictly while keeping the same diagram, folding information and knot type. The claim also holds if disjointness is required only in the material strip, provided comparison on all distinct preimages is retained.

**Proof.** Let \(P_i\) denote the closed image of panel \(i\). At fixed polygon, increasing the width a little extends the folds along the same supporting lines and extends the panels along the same strips. The two side lengths remain positive by continuity. Closed planar creases, if disjoint originally, stay disjoint by compactness. All these sets vary continuously in Hausdorff distance.

For every pair of distinct panels that meet, comparison has a single sign wherever the two preimages are distinct. For nonneighbors this follows from convexity of the intersection. For neighbors the glued crease must be removed from this intersection, but the two panels lie in the same half-plane at it and their intersection off it is convex and nonempty. This gives a fixed sign for neighbors as well. A nontrivial knot has more than three panels, so there are no double neighbor identifications of two panels. Alternatively one may insert transverse auxiliary crosscuts and work with a longer cyclic list.

For each pair or triple of panels that does not have a common point, the same holds after a sufficiently small increase of width. This follows from compactness and finiteness by passing to convergent subsequences of any proposed new common points. Apply this also to every initially empty intersection of a crease with a third panel, and to pairs of creases. Thus every new incidence of any of the indicated types already occurred somewhere at the old width.

Use the old pair signs on meeting panels. To see that comparisons are well defined even at an identification of the two preimages on a crease, consider each crease and any third panel meeting it. The old signs towards that panel agree, because they are signs against a single material point on the crease. No three distinct panels can represent a single point of the material strip, by disjointness there. The same consistency holds when two creases meet by applying this argument twice. For each triple with common image, the old signs form a transitive tournament. At an old common point this follows either from the original transitivity, or, when two preimages coincide, from agreement of both comparisons with the third. Hence there is no three-cycle on any enlarged fiber. The comparison is continuous since products of closed panels give a finite relatively closed cover of the space of distinct pairs with common image, and the constant signs on these pieces agree on all overlaps. The original core and all its comparisons are unchanged. ∎

Consequently **no strict finite trefoil folding is a minimizer**, independently of the value of the infimum. Increasing the width by a factor \(1+\eta\) then rescaling multiplies the length by \(1/(1+\eta)\). Every larger positive ratio than a realizable one is realized by decreasing the width. Hence the set of strict ratios is an open ray. This also means that once a strict ratio less than \(3\sqrt3\) is available, a strict trefoil of ratio exactly \(3\sqrt3\) exists, although this is different from asserting strict admissibility of the literal equilateral stack.

This mechanism is related to the extension argument known to the separate review project. The proof here is included to make the exact boundary assumption and its consequences checkable.

## Simple control on crease length

Take developed coordinates \((s,t)\), \(t\in[-1/2,1/2]\), and length \(L\). Write a crease in one lift as \((s_i+p_it,t)\); its straight planar length is \(\sqrt{1+p_i^2}\). The folding is 1-Lipschitz for intrinsic distance, by subdivision of a developed straight chord at the creases. Hence the crease itself is distance minimizing between its endpoints, even against paths passing through the seam.

In an annulus we can reduce \(p_i\) modulo \(L\) for a competing chord, giving \(|p_i|\le L/2\). In a Möbius band the two one-period translates of the other endpoint have the same transverse coordinate as the first. Using the closer gives
\[
  \sqrt{1+p_i^2}\le\big||p_i|-L\big|,\qquad
  |p_i|\le\frac{L^2-1}{2L}.
\]
The same inequalities hold for any straight ruling in a panel connecting the two rims. The eight-fold and nine-fold examples need no unbounded crease lengths.

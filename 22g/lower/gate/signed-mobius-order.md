# Both spatial signs in every open Möbius period

Use the finite strict folded Möbius model of [model](model.md), including the continuous transitive comparisons of distinct material preimages and disjoint **closed projected actual creases**. Fix any station of a continuous gate foliation as 0, and label its two ends either way. Use \(A(s),B(s)\) on the development \([0,L]\), with spatial height from an exact PL lift. For distinct material points write \(u\succ v\) if they have equal projection and u is strictly higher.

**Theorem.** For a nontrivial core, at least one of the following holds.

1. \(A(a)\succ B(b)\) for \(0<a<b<L\).
2. For \(0<a<k<b<L\), with k an actual crease directed from \(A(k)\) to \(B(k)\), there are two points \(z,w\) in that order along its **open** segment such that
   \[
                        z\succ B(b),\qquad A(a)\succ w .
   \]
   The two points are distinct.

The conclusion also holds with **both** comparisons reversed. Both assertions hold on the same period with A and B exchanged. Thus there are four signed order requirements, without any assumption about the exposure of the seam, or the absence of coincident projected rim portions.

This strengthens [Möbius order](mobius-order.md). The key is to change actual lift heights while preserving all the comparisons. Then the two arms in the level argument give a height function with a single maximum and minimum, even if neither arm is simple in projection.

## 1. Vertex inequalities

Assume both displayed alternatives fail for the chosen sign and labels. Split the strip at the chosen seam G, whether an actual crease or an interior ruling. Write \(P_1,\ldots,P_n\) for the successive charts and \(A_i,B_i\) for their two closed rim edges. The internal creases \(G_i\) join panels i and \(i+1\). Put
\[
             e=A(0)=B(L),\qquad x=B(0)=A(L)
\]
in the material. Keep identified material points identified, including both copies of G. We will prescribe a new lift height h, initially only at vertices.

Take one finite planar triangulation of the projected arrangement with all chart boundaries as subcomplexes, refining also the planar subdivisions of the given PL lift on each chart. Lift its triangles back to the charts. Each planar vertex has a finite totally ordered fiber of material points. We want h strictly increasing in this order. In particular it is allowed to take different values on the different preimages of a vertex.

At vertices impose
\[
            h(A_i)<i,\qquad h(B_i)>i,\qquad 1<h(G)<n.       \tag{1}
\]
Here and below a bound on an edge concerns the material vertices on it. Omit only the A and B bounds at the specified material point e, retaining its seam bounds. At x retain the usual B bound for 1 and A bound for n. All other visitors over either point still carry their own bounds. A vertex shared by consecutive rim edges carries both bounds.

On a directed internal crease \(G_i\) mark vertices with either of the following requirements. Comparisons in this marking include equality of the material points.

* A vertex is forced low if some \(A_j\), \(j\le i\), is at or above it in its fiber with the bound in (1).
* A vertex is forced high if some \(B_l\), \(l\ge i+1\), is at or below it in its fiber with the bound in (1).

The A endpoint is forced low and the B endpoint forced high. No vertex has both requirements. Otherwise the two rim witnesses would give alternative 1, since \(j<l\) and the two rim occurrences are distinct in the material. In detail, e is omitted and the occurrences at x could only have the opposite index order. Times of such a pair satisfy \(a<b\), since their panels occur in that order and the two ends of any one ruling are distinct in projection.

No forced high vertex precedes a forced low vertex. In a violation the B witness on the earlier vertex could not be the crease's B end, and the A witness on the later vertex could not be its A end. Thus their times satisfy \(0<a<k<b<L\), and both height comparisons are strict. This gives alternative 2 if both vertices are interior. If the earlier vertex is the A end then \(A(k)\succ B(b)\) directly, and if the later one is the B end then \(A(a)\succ B(k)\) directly. Either is alternative 1.

Fill in the unmarked vertices with low and high labels so that exactly one edge on each \(G_i\) goes from low to high. Impose the extra bounds
\[
             h<i\text{ at low vertices of }G_i,\qquad
             h>i+1\text{ at high vertices of }G_i .             \tag{2}
\]

## 2. Compatibility in every fiber

It suffices that every lower bound at a material point be strictly below every upper bound at that point or any higher point of the same fiber. Indeed take the running maximum of the lower bounds from bottom to top, starting at a number smaller than all bounds, and add sufficiently small positive strictly increasing errors.

Here is the full check.

* A B lower bound \(l\) below or at an A upper bound j satisfies \(l<j\). Equality is impossible by the injective chart \(P_j\). The reverse strict index order gives alternative 1 exactly as in §1.
* The seam bounds are compatible with the rim bounds. The only problematic indices would be 1 on A or n on B. Either such rim edge meets G in projection only at e by the isometry of its own end panel, and its bound there was omitted.
* If \(G_i\) is low at the vertex, a B bound at or below that vertex has index \(<i\). Indeed indices \(>i\) would force high, while \(B_i\) meets \(G_i\) only at its B endpoint, already high. Likewise if the vertex is high, any A bound at or above it has index \(>i+1\). This checks (2) against all the rim bounds.
* A seam bound can conflict with (2) only for \(G_1\) or \(G_{n-1}\). Each is disjoint from G in projection by the injectivity of its end panel. At most one internal crease occurs at any projected vertex because the projected actual creases are disjoint. Thus (2) creates no further comparisons.

This includes a seam overlapping a middle crease and either exceptional germ overlapping any other projected piece. In particular there is no requirement that h be a single scalar on the projection.

Choose compatible h at the vertices and interpolate affinely on the triangulated charts. This is an exact embedded PL lift with the original order. To check strict comparisons in an open projected simplex, restrict to two charts covering it. The prescribed order agrees at each vertex where their material points are distinct, and the heights agree at identified vertices. If the preimages are distinct in the open simplex, at least one vertex is distinct in the material, since all identifications here are along whole edges or at vertices of the compatible subdivisions. Thus the linear interpolations are strictly ordered there. Equivalently compare the affine differences for the original and new lifts on this simplex. Straight interpolation between the two lifts keeps all these comparisons and gives an isotopy.

## 3. One maximum and one minimum

Choose \(f_i\) sufficiently close to i, still strictly increasing, avoiding all assigned vertex heights and preserving the strict inequalities (1)–(2) with the corresponding levels. Along \(G_i\) the height crosses the band \([f_i,f_{i+1}]\) exactly once, strictly increasingly, inside its one low-to-high edge. On the first A edge the height at e is above \(f_1\) and every other vertex is below \(f_1\). Hence there is one crossing on its first elementary edge, with strict descent away from e. On the last B edge there is similarly one crossing of \(f_n\) with strict ascent away from e. Both statements hold even for coincident projected germs. Along G the height stays strictly between \(f_1\) and \(f_n\).

In chart \(P_i\) the level \(h=f_i\) has exactly two boundary points and no vertices. Its simple arc between these points exists by the PL level decomposition of a disk. Join the successive arcs by the indicated band portions on the intervening creases. The resulting arm ascends in actual height, with a single pause at each of the distinct levels \(f_i\). Close it by the two short rim pieces through e. On this return arm height is strictly descending.

This embedded circuit is a core. In the opened material disk it runs from one copy of e to the other, meeting the material boundary only along the two short end pieces. Push those pieces into the disk except for the two ends and shift the two copies of e to corresponding nearby interior seam points. This is a collar isotopy after regluing. The resulting proper arc can be straightened relative to its ends in the cut disk, yielding a longitudinal section with the Möbius end identification.

Finally perturb the heights of the finitely many vertices of this PL circuit arbitrarily little to make the ascent strict as well. This is an isotopy by stability of a finite embedded polygon, and the descending arm can retain strict descent. Now every interior height cuts the knot in two points. The straight horizontal segments between these points span a disk. Explicitly the midpoint and unit direction of the segment vary continuously with height and the direction has limits at both extremes by linearity on the end edges. Translate each horizontal plane to center the midpoint and rotate to make this direction fixed, extending continuously above and below the two extremes. This is an ambient isotopy by using a continuous angle lift and interpolating the translations and angles. The resulting knot is planar. This contradicts the nontrivial core, proving the theorem. Height reflection and exchanging labels give the remaining assertions.

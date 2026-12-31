# A good cut and four crossings in the perpendicular direction

We work in the [strict model](model.md), with a nontrivial Möbius core. A good x cut is a generic line \(x=0\) crossing the rim twice, with both x depths below one. Reflect to have the longer side in station labels on the right. A horizontal test line has both y depths below one. Translate to make it \(y=0\). As in [moving cuts](../slab/moving-cuts.md), use generic choices of both offsets so all events occur at distinct stations in panel interiors and the corner is on no actual projected crease. This suffices for all coarea applications.

Let I be the closed active interval of the x cut, i.e. the stations for which both rim endpoints lie on the right or on the wall. On I both x coordinates lie in \([0,w]\), \(w<1\), so the upper and lower rim ends B and A respectively are well-defined and \(B_y-A_y\ge\sqrt{1-w^2}\). Orient I from \(X=A(0)\) on the wall to \(Y=B(1)\) on the wall. This uses Möbius exchange. In rim order we encounter A on I, an exterior arm from \(A(1)\) to \(B(0)\) entirely on the right, B on I, and the short arc from Y to X on the left. Over this complementary base interval precisely one end is on each side of \(x=0\), except at its terminals.

**Claim.** If a whole ruling of I is strictly above \(y=0\) and another strictly below, then the horizontal line has at least **six** rim crossings.

In particular, writing \(F=\min_I B_y,\ H=\max_I A_y\) in untranslated coordinates, every generic height in
\[
               (F,H)\cap(y_{\max}-1,y_{\min}+1)
\]
costs at least three in the coarea integral for \(t_y\). Thus if \(t_y=2+\epsilon\), the length of this intersection is at most \(\epsilon\). This uses the [two-crossing exclusion](rectangle-tilt.md) on the rest of the central interval.

## 1. Words and events

Write H for an episode of both ends strictly above, L for both below, and C for straddling. Here the letters H and L describe the two right-hand cells. Take closures of the open intervals in using their terminal events. No whole episode is possible outside I. Let E count all H and L episodes including repeats, and q count endpoints of I that are not C. The number of horizontal events on the two active traces is exactly \(2E-q\), since each episode terminal off the ends of I is adjacent to a straddling interval and conversely. With no more than four crossings, \(E\le3\). In the mixed case \(E\ge2\).

* If \(E=3\), then \(q=2\) and no exterior y events remain. In particular X and Y have the same sign. The mixed word is H C L C H or its reflection.
* If \(E=2\) and \(q=2\), the two cells occur once each with one C interval between them.
* If \(E=2\) and \(q=1\), arrange that the terminal end is C by reversing the base orientation and reflecting y together if needed. The words are H C L C and L C H C. Each has precisely one exterior y crossing, by parity and the three interior crossings.
* If \(E=2\) and \(q=0\), the active traces already use all four crossings. But the two arms \(A(1)\to B(0)\) and \(Y\to X\) must each cross, impossible.

## 2. Sections in the two cells

Over every C interval take the unique intersection of each ruling with \(y=0\). Similarly use the x wall along the external interval unless a terminal adjustment is made below. These are simple arcs in their respective vertical planes. Their lifts have no intersections in space since a section visits distinct material labels. Pauses on terminal rulings are allowed and can be removed in material collars.

An episode alone in a cell is boundary parallel as a proper arc between its two boundary events, when there is no connector in its cell. Here and below cells can be enlarged slightly on the far faces to a square of side \(a<1\) still strictly larger than all depths. The signs of the two coordinate differences of a ruling are fixed in each episode, since neither difference can vanish. After reflecting the cell to make both positive, every ruling meets \(x+y=a\) in its relative interior, since its change in that sum is at least one and both ends are in the square. Use the simple planar arc through these marks with two terminal legs along the terminal rulings. It straightens in the diagonal plane. A closing arc outside the square can have simple projection on the outside, so the closed diagram has at most one crossing, between the terminal legs. Generic perturbations of the attachments and legs may be made as in [one episode](../slab/one-episode.md). The proper arc is boundary parallel by the elementary disk argument there. In particular an episode with both events on the bottom of H or top of L can be pushed arbitrarily close to the corresponding face along any chosen simple arc in the open half-plane \(y=0,\ x>0\) connecting those ends. The choice is relative to any other exposed wall arcs as described below.

If two C arcs and one isolated L episode together have to be replaced by a single y-wall arc, choose a simple connecting arc in that open half-plane avoiding the interiors of the two C arcs. This is possible since two disjoint compact simple arcs in an open plane do not disconnect it. Detach into the L side during the isotopy, then place the resulting arc exactly in the plane. The same operation with a single C arc, or with a C arc going to the corner, also works. In the corner case a simple slit from the edge of a half-plane to an interior point does not disconnect its interior. All statements about moving isolated proper arcs can be made in a large closed rectangular prism containing them, with no competing interior strands.

## 3. The words with two occupied ends

For two episodes occurring once each, use the sections of §2. Each is the only arc in its open cell. Push it toward a boundary arc with a simple projected path in its own cell. The intervening C arc and the x-wall arc straighten separately on their planes, with the C arc strictly in \(x>0\). The resulting projection is simple after a small adjustment to separate any coincident attachments on one wall.

For H C L C H, compress L as in §2. The remaining two upper episodes have wall events \(X=(0,\xi),(\eta,0)\) at the lower ends and \((u,0),Y=(0,V)\) at the lower and upper ends respectively. They have positive and negative slopes since each episode keeps the signs of the components and X, Y are at its left wall. Their closures are a single simple x-wall arc and a single simple y-wall arc, each available for a small outward push into its open neighbor. This is precisely the two-episode setting of [moving cuts, §2](../slab/moving-cuts.md), followed by [rectangle tilt](rectangle-tilt.md). Those arguments require only simple exterior caps on these faces, with no interior competitors. For clarity, the negative episode must contain an actual crease by the parallel-line separation argument. If the positive one contains none, use its straight lower edge and the negative diagonal section as in moving cuts, §2. Otherwise the two lists of actual creases obey the determinant, order and noninterleaving comparisons of rectangle tilt, which give a diagram with at most two crossings. This excludes the mixed three-episode case.

## 4. The words ending with a partial interval

At the end of I, \(Y=(0,V)\) is at the upper endpoint with \(V>0\), and \(A(1)\) is strictly in the lower right. Continue the terminal C section along \(y=0\) beyond the end of I for as long as the point is strictly in \(x>0\) and we have not reached the sole exterior y event. The other end of each ruling just after Y is in the upper left. The wall intersection lies at positive height, initially V, until the section reaches the corner. If the corner is reached, switch there to following \(x=0\) to X without any additional connector.

For L C H C, the exterior y crossing is on the left arc from Y to X. At that event the other end is strictly in the lower right and the x-wall height is strictly negative. Thus the corner switch always works. The upper episode has two y-wall ends and can be compressed as in §2. Only one lower episode remains between the two wall arcs, so its boundary parallelism gives an unknot. One can first straighten both wall arcs to simple projections connecting at the corner, since the open y-wall arc has \(x>0\) and no other arc meets either wall away from the designated attachments.

For H C L C, the exterior y crossing is on the right arc \(A(1)\to B(0)\). If the corner switch occurs before that event we finish by the same argument with the two cells interchanged. Otherwise the x-wall height stays positive up to the y event. There is an actual crease c strictly between the two events at Y and at the y crossing. Indeed they involve opposite rim ends. In a single panel their common direction of travel e would satisfy \(e_x<0,\ e_y>0\), and with events \((0,V),(u,0)\) their supporting lines would be separated by
\[
                      |{-e_x V}-e_yu|<1,
\]
impossible. This is the adjacent-side argument of [enlarged squares](../slab/enlarged-squares.md).

Use c as the switch from the y plane to the x plane. The segment between the two plane contacts lies in the upper right cell, has negative slope, and is strictly on the \(x+y<a\) side of its diagonal. Indeed its two axis intercepts are positive and less than a. Compress L, so only the initial H episode and this connector remain in the upper right cell, with two simple exterior arcs on the two planes. The open x-wall arc following c can move to a simple projected cap in the left neighbor, and the y-wall arc to a simple projected cap below. This leaves exactly the configuration excluded in [one episode, “A core represented using three straight segments” and “Incompatible panel widths”](../slab/one-episode.md). Its argument applies to c because it is an actual crease with disjoint projection from each actual crease of the H episode. The terminal ruling legs of H approach the diagonal from below it, and the diagonal section straightens without touching c. A nontrivial diagram requires the two legs to meet each other first and then to meet c. The incident flat rim lines and their width would then force the ordinate of the meeting point to exceed its abscissa and vice versa.

Here all straightening motions are taken on the knot representative only, after choosing the section from the ribbon. The x-wall arc may be moved first into \(x<0\) if it passes through \(y=0\) before straightening, because all other open pieces are strictly in \(x>0\) except for the corner attachment when present. The resulting diagram contradictions prove the claim.

## 5. Full overlap cost and oblique version

In fact **\(H-F\le t_y-2\)**. Throughout the open overlap interval, even outside the band, four crossings are automatic from the four alternating heights \(A(s_H),A(s_F),B(s_H),B(s_F)\), read in cyclic order or with the two roles interchanged according to station order. Outside the band this already costs one more than the baseline. Within the band §4 costs one more than the baseline of two. If the band is empty, even the baseline of one over the range has integral at least two. This observation is due to the reviewer of §§1–4.

In physical coordinates keep the vertical x cut fixed. For \(\lambda\) with \(w\sqrt{1+\lambda^2}<1\) and with the short-side depth times \(\sqrt{1+\lambda^2}\) also below one, use the horizontal test coordinate \(z=y+\lambda x\). In the unit oblique basis with vectors
\((1,-\lambda)/\sqrt{1+\lambda^2}\) and \((0,1)\), the coefficients are \(x\sqrt{1+\lambda^2}\) and z. The ordering on I has not changed since \(B_y-A_y\ge d>|\lambda|w\). All preceding proofs apply unchanged in coefficient coordinates with the Euclidean width checks of [the oblique argument, §1](oblique-cuts.md). Specifically a whole ruling's change in the diagonal coordinate in its oriented square is at least one by the triangle inequality. The adjacent-side panel determinant is below one since each coefficient of the unit tangent times the sine of the basis angle is at most one in magnitude. The one-episode incompatible-width proof and the two-episode exclusion are exactly those of the oblique argument. Therefore
\[
        \max_{i,j\in I}\bigl(A_y(i)-B_y(j)+\lambda(A_x(i)-B_x(j))\bigr)
               \ \le\ t(e_y+\lambda e_x)-2 .                 \tag{1}
\]
Here t is homogeneous of degree one. This gives the translated containment
\[
 \bigl(\operatorname{conv}A(I)-\operatorname{conv}B(I)\bigr)+2 e_y
       \ \subseteq\ \bigcap_\lambda\{v:v_y+\lambda v_x\le t(e_y+\lambda e_x)\}
\]
over the stated range of slopes. If a sequence has \(t(e_y)\to2\) and the limiting support function of t has derivative zero there, any converging pair of extremizers has a **common** limiting projected point. Use (1) first for fixed slopes of both signs and then let their sizes go to zero. For this last conclusion the permitted slopes must have a common open neighborhood of zero, for example if both x depths stay uniformly below one.

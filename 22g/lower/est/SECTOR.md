# Two perpendicular center widths from the same rim

Use the [diameter argument](VECTOR.md), [height split](HEIGHT.md), [minimum-width lemma](../gate/center-minimum.md), and [directional estimates](../README.md). All points here are in the projected plane. The target T, fixed diameter bound D, radius split, and rational comparisons are in the accompanying checker. Let R be the least enclosing radius of the true projected rim K. Let U be the intersection of closed unit disks about its points, and \(v_n\) its width in the unit direction n. It contains the concentric disk of radius \(1-R\), so it is the closure of the open set of centers. The [three-ray argument](../gate/three-rays.md) gives at least six crossings of the rim at almost every level in the projection of U. Write \(t_n\) for half the total variation of the rim in direction n.

## Four points in their physical order

Take any four occurrences on the physical rim in cyclic order. The closed four-edge polygon joining them in this order has no more crossings on any generic level than the true rim. On the projection of U it has at most four, so the half-variation of K exceeds the corresponding polygonal half-variation by at least \(v_n\). This remains true for repeated projected points and self-crossing polygons. In particular if all \(v_n\ge v\), integration over a half-turn gives
\[
          \operatorname{perimeter}(\text{polygon})+\pi v\le 2L .
\]
Every edge of length d contributes d to the integral of its absolute projection divided by two. The count is always by preimages. In any direction the full rim width by itself contributes twice to variation, leaving at least four extra crossings on the center projection.

In the range of sufficiently small R, the minimum-width lemma gives the desired joint width immediately. For larger R, work on one radius interval \(R_0\le R\le R_1\), where \(D<2R_0\). There must be three rim contacts A,B,C surrounding the center of the least disk. For any two points at distance d write \(q(d)=\sqrt{(d^2-1)_+}\). Apply the [three-gap inequality](../gate/radial-floor.md) to any triple. Its three q values sum to at most T.

Choose A opposite a shortest side and let \(P\ge\sqrt{D^2-1}\). The checker certifies a lower bound p for the second largest q. In fact if the second largest were at most p, the three q values in decreasing order would be weakly majorized by
\[
                  (P,p,T-P-p),\qquad P\ge p\ge T-P-p\ge0 .
\]
For the increasing convex function \(f(x)=\arcsin(\sqrt{1+x^2}/(2R_0))\), its sum would be bounded by that of this latter triple. One direct proof uses the sums of \((x-h)_+\) for \(h\ge0\), which are maxima of the partial sums minus the corresponding multiples of h. Integrate against \(f''(h)\) and include the constant and linear terms. The comparison triangle with sides \(\sqrt{1+x^2}\) for these three comparison values is acute and has circumradius less than \(R_0\), by the squared area comparison in the checker. The three comparison angles f therefore sum to less than \(\pi\). The actual half central angles sum to \(\pi\) and are bounded above by the corresponding f values, a contradiction. Thus \(q(AB),q(AC)\ge p\), including when sides tie.

## Locating a fourth point

Place A at \((-R,0)\), B above the axis, C below. The other two contacts must be on opposite sides of the axis since they surround the center and no pair is diametrically opposite on the circle. Write
\[
       B=(b_x,b_y),\qquad C=(c_x,-c_y).
\]
Both positive abscissae lie in \([l,h]\) and both positive ordinate magnitudes in \([j,k]\), using
\[
 l\le(1+p^2)/(2R_1)-R_1,\quad h\ge D^2/(2R_0)-R_0,\quad
 j\le\sqrt{R_0^2-h^2},\quad k\ge\sqrt{R_1^2-l^2}.
\]
This follows by squaring the distances from A. The comparisons ensure \(l>R_1/\sqrt2\) and \(h<R_0\), hence \(c_x+c_y\ge h+j\) by decreasing \(x+\sqrt{R_0^2-x^2}\) on this interval.

For a fourth occurrence \(Q=(x,y)\), by reflection and interchange of B,C we can assume \(y\ge0\). Write \(A',B',C'\) for the respective distances from Q. Always
\[
 |Q|\le R_1,\qquad \max(A',B',C')\le D,\qquad q(A')+q(C')+p\le T.
\]
For the last inequality apply the three-gap estimate to A,C,Q, not the original triple. The checker uses both a rectangular lower bound on \(C'\) and
\[
        C'^2=R^2+|Q|^2-2xc_x+2yc_y .
\]

The rim arcs AB and AC omitting the third contact have length at most \(T-p\). Indeed the shorter rim distance has this property by the [intrinsic chord comparison](../gate/mobius-diameter.md). The detour via the other contact is longer than \(T-p\) since \(\sqrt{1+p^2}+2j>T-p\). Thus if
\[
                     A'+\min(B',C')>T-p
\]
the point Q belongs to the remaining BC arc, in rim order A,B,Q,C up to reversal. In that case
\[
 \begin{aligned}
       B'+C'+2\sqrt{1+p^2}+\pi v&\le2T,\\
       R_0+l+h+j-x+y&\le c .
 \end{aligned}
\]
Here v is a lower bound on every center width in this radius interval and c bounds \(\max_n(t_n+t_{n^\perp})-3v\). The first comparison uses the four-edge perimeter. For the second take alternating signs on the four horizontal increments. The half-variation is at least \(R+b_x+c_x-x+v\). The vertical rim width is at least \(y+c_y\), so half-variation vertically is at least \(y+c_y+2v\). Adding and using \(c_x+c_y\ge h+j\) proves the claim. There is no assumed order of projected contacts around a self-crossing physical rim.

## The width and angular conclusions

The row parameter v is the width bound given by the minimum-width lemma at the upper radius of that row. For the perimeter test we may use v directly. For the cap and the final sum of clipped widths we use the larger of v and the global floor .171300 from the diameter iteration. In particular the last row uses .171242 for the perimeter and .171300 for those two other tests. The earlier angular floor with twice that larger width gives the cap before the joint estimate is applied.

For each radius interval the program covers the half-box \(|x|\le R_1,\ 0\le y\le R_1\). It proves that every Q satisfying the preceding inequalities obeys
\[
                     (x-a)^2+(y+b)^2\le 1
\]
for the stated positive a,b. Reflection shows that both \((a,b)\) and \((a,-b)\) belong to U. This use of one reflected coordinate does not impose any symmetry on K.

Of two orthogonal unit directions, choose one with \(s=|n_x|\le1/\sqrt2\). The two points and the inner disk give
\[
 v_n\ge\max\{2b\sqrt{1-s^2},\ as+b\sqrt{1-s^2}+1-R_1\}.
\]
Use the first term through \(s=1/4\), then the minimum at the endpoints of the second concave term on \([1/4,1/\sqrt2]\). With \(w_n=\min(v_n,.2)\), the result is a uniform lower bound J on \(w_n+w_{n^\perp}\). This is a joint bound. It gives no right to use \(J/2\) for each individual width.

The [one-wall estimate §5](../gate/one-wall-rays.md) gives \(t_n+t_{n^\perp}\ge F=3+\sqrt3/2+J\) in the single-wall and nested cases. For two nonnested walls use [the two-wall calculation](../gate/radial-two-wall.md) with the global width floor. Its strict slack over this new F is checked separately. Without a good cut in either direction the sum is at least \(4+J\). In applying slab selection one may argue by contradiction below F. The other direction costs at least two plus the global width floor, so the good direction has a limiting active width strictly below one as required.

In every generic perpendicular pair at least one direction satisfies \(t_n-w_n\ge2\) by the perpendicular exclusion. Extend the maximum inequality and the sum floor by continuity. The continuous difference of the two values of \(t-w\) changes sign on rotating by a quarter-turn. At a zero both are at least two, giving a peak of the sum of half-variations at least \(4+J\). This uses the same individual widths in the subtraction and in recovering the sum. Integrating the supporting cosine on the arc of radius \(1/4\) around a global maximum gives
\[
 L\ge (4+J)\sin(1/4)+F(\pi/4-1/4)>T.
\]
The support and integral identities are those of [the diameter iteration](FEEDBACK.md). Only the perpendicular case of the cutting estimate is needed in this argument.

# Moving two cuts in a Möbius ribbon

**Proposed theorem.** A unit-width folded Möbius ribbon with nontrivial core has
\[
             L\ge \sqrt2\left(1+\frac2{\sqrt5}\right)>2.6791
\]
if transverse intersections of relative interiors of projected creases are excluded. This is an improvement of the [one-episode bound](one-episode.md) in the same model. The proof also gives a pointwise restriction on two scalar total variations. This new argument is under review.

Use the normalized preliminary trim, ruling labels, and exact PL or vanishing-wall lift of [squares.md](squares.md). All geometric measurements below are on the flat normalized trim. Pass to the limit of trims at the end. The projected boundary K has length twice the normalized core length l. For an orthogonal pair of unit axes x,y write \(T_x,T_y\) for the variations of these coordinates around K, and \(W_x,W_y\) for the widths. Each width is at least one since the directed ruling changes sign over the base period and therefore takes a direction parallel to each axis. In particular \(T_x,T_y\ge2\).

## 1. A pair of cuts

A good x cut is a generic vertical line with exactly two boundary crossings and both side depths strictly less than one. Define good y cuts in the same way. For now take just one of each kind. Position all cuts generically as in [enlarged-squares.md](enlarged-squares.md). In particular all four events occur at distinct stations, off actual creases. The two cuts may be taken as coordinate lines of a square grid of side strictly between the greatest of their four side depths and one. No other grid line is reached. This has \(n=4\). Hence, by the [no-episode](enlarged-squares.md) and [one-episode](one-episode.md) exclusions, there must be at least two full-containment episodes.

Use the boundary parameter circle of length two with opposite labels \(t,t+1\) corresponding to the same station on the base circle of length one. Each cut separates the boundary into two intervals, one of label length less than one. Call that the short side, irrespective of its geometric depth. Write \(C_x,C_y\) for the **closed** arcs in the base circle corresponding to the two short intervals. An interval of length less than one maps injectively to its base arc. At a station in its interior, just one end is strictly on the short side. At the two terminal stations one endpoint is on the cut and the other is strictly on the long side. Elsewhere both are strictly on the long side.

Thus the only cell in which a whole ruling can occur is the common long-side cell H. Its episodes are the closures of the complementary intervals of \(C_x\cup C_y\). Since the four events are distinct, two episodes require **disjoint base arcs** \(C_x,C_y\). In particular, on each short excursion the opposite endpoint stays in H. The excursions are confined to the two neighbors of H across the cuts.

Reflect axes if necessary, put the cuts at zero with H in the positive quadrant, and use \(H=[0,a]^2,\ a<1\), for the full square. Denote the left and bottom neighbors by Q and R. Within each episode both components of the directed ruling are nonzero, since either vanishing would give projected length at most \(a<1\). During the Q excursion its horizontal component also stays nonzero, since both endpoints lie in the same horizontal row of height a. Similarly the vertical component stays nonzero during the R excursion. The two components must each reverse sign over a period. Hence between the two episodes the horizontal component changes sign during R and the vertical component changes sign during Q. The episodes have opposite diagonal signs. One has positive-slope rulings and both terminal events on the lower-left endpoint, the other has negative-slope rulings and events at opposite endpoints.

## 2. Each episode contains an actual crease

In the negative-slope episode, orient the traversal from the R event \(U=(u,0)\) to the Q event \(V=(0,v)\), where \(0<u,v<a\). If there is no actual crease the two opposed material edges have a common unit direction e with \(e_y>0,e_x<0\). Their line separation is \(|e_xv+e_yu|\le a<1\), impossible.

Suppose the positive-slope episode has no crease. Its two events \(X=(0,\xi),Y=(\eta,0)\) are then joined by a straight rim edge XY in H. Use that edge and the two exterior boundary arcs in Q and R as part of a representative of the core. For the negative-slope episode every ruling crosses the plane \(P=\{x=y\}\) in a single interior point. Indeed its difference in \(x-y\) exceeds a in absolute value, since the sum of the absolute component changes is at least one. The intermediate intersections form a simple arc on P. Complete the core by joining U and V to its two ends along their terminal rulings. This is a core by the section construction of [one-episode.md](one-episode.md). It traverses the base once with pauses along the terminal subrulings. In each of Q and R the exterior arc is boundary parallel by the disk swept up to first exits along the rulings. The opposite endpoints are inside H and the two terminal sweep intervals shrink to points. Thus replace those exterior arcs by arcs having simple projection strictly inside Q and R except at their prescribed ends. These statements hold also in the wall lift, using sufficiently small offsets to preserve all four events and the two episodes.

The plane P now contains the simple middle arc and a single further point Z on XY. These are disjoint in space. In each open half-space the remaining strand consists of a portion of XY, a simple cap in the assigned exterior cell and a straight terminal connector. Each strand is a boundary-parallel proper arc in its closed half-space. In fact its closure by a simple arc on P can have a diagram with at most one crossing. The two straight pieces in H give at most one crossing, and the closing arc can be a straight segment in P with projection on \(x=y\). In case of projected coincidences one can perturb its endpoint slightly within P, preserving the strict projected sides in the interiors of the adjacent pieces. The terminal line can be varied by moving the opposite endpoint of the terminal ruling along the opposite rim of its panel, as in [one-episode.md](one-episode.md). Alternatively make a small horizontal perturbation of the endpoint on P and taper it linearly down the straight connector. A one-crossing closure is unknotted. A proper arc in a ball with unknotted closure by a boundary arc is boundary parallel, as seen by cutting a spanning disk along the sphere and removing innermost circles after pushing the closing arc slightly outside. Equivalently perform a one-crossing loop removal in the open half-plane, since the loop between the crossing's two occurrences is on the proper strand itself.

Move the two proper arcs to P on their respective sides. The target arcs can be chosen to complete a simple closed curve with the middle arc and Z, because an arc on the plane does not disconnect it. A boundary-parallel arc may be moved to a small inward push of any prescribed simple boundary arc between its two ends in the compactified half-space. The moves use disjoint interiors of the two half-spaces and leave P fixed. This gives an unknot, a contradiction.

Thus **each of the two complementary intervals contains an actual crease in its interior**. The count of such creases refers to the flat trimmed strip. Wall offsets can be taken sufficiently small for the argument as they do not alter the station order of any of the interface events relative to actual creases.

## 3. Use all cuts at once

Fix finite nonempty collections of good x and good y cuts with all events generic, including across pairs. The base arcs of the x cuts all contain in their interiors any fixed station at which the ruling is horizontal. Its horizontal span is at least one and each side of each cut has strictly smaller depth, so it straddles every x cut. Likewise the base arcs of the y cuts share a vertical station. Since every x arc is disjoint from every y arc by section 1, their respective unions are two disjoint closed arcs \(C_x^*, C_y^*\) in the base circle.

Each of the two open complementary intervals is also a complementary interval for **some pair of the selected cuts**. Choose the x cut and y cut furnishing its two terminal events. Their arcs cannot enter this interval. The other ends of these arcs can be farther away without changing that interval. Thus by section 2 each of the two intervals contains an actual crease. The two creases have opposite slopes. Indeed take any one pair, for which the two intervals lie in the two different episodes, and use section 1.

These two creases lie in the rectangle bounded by the extreme coordinates of K and all the long-side half-planes of the selected cuts. Write w,h for the side lengths of this rectangle. The lengths are less than one. The disjoint-crease obstruction now gives
\[
                   \max\{w^2+h^2/4,\ h^2+w^2/4\}\ \ge\ 1.       \tag{1}
\]
To prove this, shorten the creases to length one about their midpoints. Write their displacement vectors as \((a,c),(b,-d)\) with all four components positive. If Z is the difference of midpoints, then \(2|Z_x|\le 2w-a-b,\ 2|Z_y|\le 2h-c-d\). The two segments cannot meet in their relative interiors. By the supporting-line test, after interchanging them and reflecting if needed,
\[
 ad+bc\le 2|\det((a,c),Z)|\le a(2h-c-d)+c(2w-a-b).
\]
In other words
\[
                   \frac{w-b}{a}+\frac{h-d}{c}\ge1.
\]
For fixed a,c the left side is convex in \(b\in[\sqrt{1-h^2},w]\) because \(d=\sqrt{1-b^2}\). At an endpoint either \(w\ge a+\sqrt{1-h^2}\ge2\sqrt{1-h^2}\) or \(h\ge c+\sqrt{1-w^2}\ge2\sqrt{1-w^2}\). This proves (1).

## 4. Scalar variations

Assume first that \(T_x,T_y<4\). Translate coordinates so the horizontal range is \([0,W_x]\). The candidate interval for a good x cut is \((W_x-1,1)\). Its measure is \(2-W_x\), since \(1\le W_x\le T_x/2<2\). If \(g_x\) is the measure of the subset with exactly two crossings, variation by integration of the crossing count gives
\[
 T_x\ge 2W_x+2(2-W_x-g_x)=4-2g_x.
\]
In particular \(g_x\ge2-T_x/2>0\). Similarly \(g_y\ge2-T_y/2>0\).

Choose finite generic x cuts with mesh tending to zero in this good set, taking cuts arbitrarily near every component end, and similarly for y. The remaining width w of the common long-side rectangle satisfies
\[
                    \limsup w\le1-g_x\le T_x/2-1.              \tag{2}
\]
Indeed, if all the selected short sides are on the left, the width is \(W_x-\max t\), where t ranges over the selected cuts. This is at most one minus their span. The reflected case is identical. If both short-side orientations occur, take the greatest left short cut and the least right short cut. The open gap between them contains no selected cut, and w equals this gap. In the limit its length is at most \(2-W_x-g_x\le1-g_x\), since the good set is a finite union of intervals with finitely many exceptional points removed. The same argument works along any subsequence. The good set has this form by finiteness of the projected polygon along with the generic cut exclusions of [enlarged-squares.md](enlarged-squares.md). The finite collections may be chosen pairwise generic by avoiding finitely many conflicting label events at each step. Thus (2) and its y counterpart can be used simultaneously.

Put \(z_x=T_x/2-1,\ z_y=T_y/2-1\), both nonnegative. Substituting (2) into (1) gives
\[
           \boxed{\ \max(z_x^2+z_y^2/4,\ z_y^2+z_x^2/4)\ge1.\ } \tag{3}
\]
If either variation is at least four the same inequality is automatic. By continuity it extends to all orthogonal pairs of directions, including any exceptions to genericity.

Choose a pair with \(T_x=T_y\), possible since a quarter turn exchanges the two continuous variations. Then \(z_x=z_y\ge2/\sqrt5\). On the other hand \(T_x+T_y\le 2\sqrt2\,l\) by the total projected boundary length, since the sum of the two absolute components of a unit vector is at most \(\sqrt2\). Rearranging gives the proposed lower bound. The preliminary trim can tend to zero as before.


## 5. A second pair at 45 degrees

The same pointwise bound improves the conclusion to
\[
 L\ \ge\
 \sqrt{\frac{S_0^2+(3\sqrt2-S_0)^2}{2}}
       \ >\ 2.69827,\qquad S_0=2+\frac4{\sqrt5}.
\]
Indeed (3) implies \(z_x+z_y\ge1\) for every pair. At the balanced pair write \(S=(T_x+T_y)/2\ge S_0\). At axes \(u,v\) obtained by a 45 degree rotation, put \(R=(T_u+T_v)/2\ge3\). For an element of the core of length ds let \(a,b\ge0\) be the absolute components of its unit direction along x,y. On each panel both rims have the same direction, with total length twice the core's. Thus
\[
 \int(a+b)\,ds=S,\qquad
 \int|a-b|\,ds=\sqrt2 R-S.
\]
Here \(|e_u|+|e_v|=\sqrt2\max(a,b)\) for the panel direction e. Integrating the vector \((a+b,|a-b|)\) of constant norm \(\sqrt2\) gives
\[
 2l^2\ge S^2+(\sqrt2 R-S)^2\ge S^2+(3\sqrt2-S)_+^2 .
\]
The last expression is increasing for \(S\ge S_0\), proving the improvement.

The independent track 04 model read sections 1–4 and reported no substantive issue. We obtained section 5 independently while exchanging that review. This is model review, not formal verification.

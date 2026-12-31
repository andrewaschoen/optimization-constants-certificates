# A two-intersection line and the active part of the strip

These lemmas assume the trimmed embedded PL model of [honeycomb.md](honeycomb.md), with width normalized to one. They do not require disjointness of projected creases. A ruling means one of the continuously paired transverse chords of length at least one in projection. The results are necessary tests, not a sharp lower bound.

## Scalar cuts

For a unit planar direction \(e\) let \(W_e\) be the width of the projected boundary K and \(T_e\) its total variation in that coordinate. Then \(W_e\ge1\). The transverse vector changes sign after one period and must be parallel to e at some point by continuity. For generic lines normal to e, their intersections with K have positive even count in the interior of its range and integrate to \(T_e\).

For any \(T_e/4<b<1\) there is a line perpendicular to e cutting K just twice, with the depths of both sides less than b. Indeed \(W_e\le T_e/2<2b\). The interval of positions giving depths less than b has length \(2b-W_e\), lies between the two extreme positions since \(W_e\ge1\), and if its lines generically had four or more crossings then
\[
 T_e\ge 2W_e+2(2b-W_e)=4b.
\]
All cuts can be made generic. A unit-width length \(L<\pi\) gives such directions since the mean of \(T_e\) equals \(4L/\pi<4\), using projected boundary length at most \(2L\). In the trimmed rescaling replace L by the corresponding normalized length in this last sentence.

## The episode and its hulls

Consider one such line or any line with two transverse crossings and no simultaneous crossing by opposite ruling endpoints. In the label circle of period two there is one short open interval of length less than one on one side, the other interval on the other side. Use coordinates so the long interval is in \(x\ge0\). The ruling labels where both endpoints are in this half-plane form a single closed interval I on the base. Its two terminal events are at opposite material endpoints. Elsewhere each ruling crosses \(x=0\), and the intersections trace a simple arc on the vertical plane. Call the terminal events X,Y. The crossings are transverse so the opposite endpoints at X,Y lie in the open half-plane.

Track the two planar endpoint curves on I as A,B with \(A(0)=X,\ B(1)=Y\), rescaling I to [0,1]. If the core is nontrivial, then
\[
                    \operatorname{conv}A\cap\operatorname{conv}B
                     \ne\varnothing .                         \tag{1}
\]
Otherwise the two compact convex hulls admit a strictly separating line. Follow the intersections of the rulings of I with the vertical plane over that line. They lie in \(x>0\), form a simple arc and are connected to X,Y by the two corresponding terminal subrulings. This proper arc in \(x\ge0\) is boundary parallel. The middle part can be straightened in its own plane, since that plane's intersection with \(x>0\) is a half-plane or the whole plane. Only the connectors meet it at their ends. The connectors are on opposite sides of the separating plane. After a small adjustment to avoid coincident projected ends of the middle segment, this gives a simple projected proper arc, so a vertical curtain to the top face is a witnessing disk. The projection coincidence can also be avoided at the outset by choosing a generic strict separator. If the two terminal projections are collinear, the separator may meet them at the same point, but then a small motion of one attachment in the plane, tapering on the corresponding connector, separates them while preserving the two strict side assignments.

Closing by the arc on \(x=0\) gives an unknot and a section of the Möbius material after smoothing the two base pauses. This proves (1).

## Metric charges

Let \(a_0,b_0\) be the projected lengths of A,B, and let \(z\) be any point in their common convex hulls. Then
\[
\begin{split}
 a_0&\ge |X-z|+|z-A(1)|,\\
 b_0&\ge |B(0)-z|+|z-Y|.
\end{split}
\]
For the first inequality every point on the curve satisfies the ellipse bound by splitting its length there. Convexity of the ellipse gives the bound also at z. The same proof with any seminorm, including an absolute scalar variation, works in both inequalities. Consequently
\[
 a_0+b_0\ge |X-B(0)|+|Y-A(1)|\ge2.                     \tag{2}
\]
Both the vector and scalar versions hold for every generic two-crossing cut, without the depth condition.

With the depth \(b<1\) on the side \(x>0\) the y differences \(B_y-A_y\) keep one strict sign. Choose positive orientation so all are at least \(\delta=\sqrt{1-b^2}\). Equation (1) forces \(\max A_y\ge\min B_y\). The y-variation of A and B together is then at least \(2\delta\), by the scalar ellipse argument. The complementary two arcs of K, from \(Y\) to \(X\) and from \(A(1)\) to \(B(0)\), also have combined y-variation at least \(2\delta\) by the triangle inequality for absolute differences. Thus \(T_y\ge4\delta\). If the depth on the \(x<0\) side is d, the arc from Y to X pays at least \(2d\) of x-variation. Combining (2) and the Euclidean triangle inequality gives
\[
        2L\ge 2+2\sqrt{d^2+\delta^2}
\]
in normalized coordinates. These inequalities alone do not reach the strongest square count.

## Open extension

Straight separators in **two different** material subintervals cannot automatically be used to unknot the core. Their lifted arcs may wind around each other on the line where their two vertical planes meet. The proof above has no competing interior arc, since the complement of I uses the wall \(x=0\). Determining a better lower bound from (1), repeated over simple cutting lines, remains open.

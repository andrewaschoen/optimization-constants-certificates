# Rotating the moving cuts

**Proposed improvement.** Under the hypotheses of [moving-cuts.md](moving-cuts.md),
\[
 S_* = 3+\frac{\sqrt3}{2},\qquad
 L \ \ge\ \sqrt{\frac{S_*^2+(3\sqrt2-S_*)^2}{2}} .
\]
The new ingredient is that the two disjoint creases selected inside the moving rectangle have a consistent angular classification until the sum of the two side lengths is sufficiently large. One quarter turn must interchange the classes.

## 1. A disjoint pair inside a rectangle

Let w,h be the side lengths of an axis-parallel rectangle, both strictly less than one. Put \(u=\arccos w,\ v=\arccos h\). Take two opposite-slope unit segments inside the rectangle, with no transverse intersection of relative interiors. By horizontal or vertical reflection write their vectors as \(U=(a,c), V=(b,-d)\) with positive components, and set
\[
      a=\cos\alpha,\quad c=\sin\alpha,\quad
      b=\cos\beta,\quad d=\sin\beta.
\]
Each angle belongs to \([u,\pi/2-v]\). Call the pair horizontal if \(\alpha+\beta\le\pi/2\). We claim that in this case
\[
                h\ \ge\ c+a\tan u,\qquad
                h\ \ge\ d+b\tan u .                           \tag{1}
\]
Consequently \(w^2+h^2/4\ge1\). For the opposite class, interchange the axes, obtaining \(h^2+w^2/4\ge1\).

As in [moving cuts, §3](moving-cuts.md), the two alternatives from the supporting lines are
\[
 F=\frac{w-b}{a}+\frac{h-d}{c}\ \ge1,\qquad
 G=\frac{w-a}{b}+\frac{h-c}{d}\ \ge1 ,
\]
at least one of which holds. Fix \(\alpha\) and use \(u\le\beta\le\min(\pi/2-\alpha,\pi/2-v)\). Each function is convex in \(\beta\), by the nonnegative coefficients of \(-\cos,-\sin\) in F and of \(\sec,\csc\) in G.

At \(\beta=\pi/2-\alpha\) both are smaller than one. Indeed
\[
 \frac{1-c}a+\frac{1-a}c=\frac{a}{1+c}+\frac{c}{1+a}<1
\]
since \(a^2+c^2=1\) and \(ac>0\). When the other endpoint \(\pi/2-v\) cuts this interval shorter, \(b=\sin v>c\), \(d=h<a\). There \(F=(w-b)/a<1\) by \(a+b>a+c>1\). For G, the necessary condition \(w\ge a+bc/h\) fails since \(a+bc/h>a+c^2/a=1/a\).

Thus at the lower endpoint \(\beta=u\) at least one of F,G must be at least one. The resulting conditions are \(h\ge c+\sin u\) or \(h\ge c+a\tan u\), the former implying the latter since \(a\le w\). Interchanging the two segments gives (1). Since \(\alpha+u\le\pi/2\),
\[
               h\ge \sin(\alpha+u)/w\ge \sin(2u)/w=2\sin u,
\]
as asserted. Equality \(\alpha+\beta=\pi/2\) is impossible by the strict upper endpoint test. Therefore the two classes use strict angle inequalities.

## 2. Incompatible pairs in a small rectangle

Consider any family of such segments having both signs of slope and pairwise no transverse interior intersections. If two pairs have different classes, some segment belongs to two pairs of different classes. This follows by using the complete bipartite graph between slope signs. We claim that the presence of those pairs forces
\[
                           w+h\ge1+\sqrt3/2.                   \tag{2}
\]
Suppose the common segment makes an absolute angle \(\alpha\in(0,\pi/2)\) with the x axis. Apply (1) to it in each pair, interchanging axes for the vertical pair. This gives
\[
                \sin(\alpha+u)\le wh,\qquad
                \cos(\alpha-v)\le wh .
\]
The horizontal partner makes \(\alpha+u\le\pi/2\), the vertical partner makes \(\alpha\ge v\). With \(\delta=\arccos(wh)\) and \(s=u+v\), these conditions yield
\[
                        s+2\delta\le\pi/2 .
\]
Also \(\delta\ge\max(u,v)\ge s/2\), so \(s\le\pi/4\).

If \(s\le\pi/6\), concavity gives \(\cos u+\cos v\ge1+\cos s\ge1+\sqrt3/2\). If \(\pi/6\le s\le\pi/4\), use \(wh\ge g=\cos(\pi/4-s/2)\). Put \(C=\cos s\). Then
\[
 (w+h)^2=(1+C)(1+2wh-C)\ge(1+C)(1+2g-C).
\]
The right side is increasing from its value \((1+\sqrt3/2)^2\) at \(\pi/6\). Its derivative is \(2\sin s(C-g)+(1+C)\sin(\pi/4-s/2)>0\), using \(C>.707,\ g<.925,\ \sin s<.708,\ \sin(\pi/4-s/2)>.38\). This proves (2).

## 3. A locally constant class

Return to the normalized flat trim of a knotted Möbius ribbon. For each orthogonal pair of axes use \(z_x=T_x/2-1,\ z_y=T_y/2-1\). Suppose for contradiction that throughout the rotation
\[
                    z_x+z_y<1+\sqrt3/2.                       \tag{3}
\]
We produce a locally constant class for the pair of axes.

First consider directions with \(z_x,z_y<1\), hence both have good cuts. Use a finite collection of good x and good y cuts as in [moving cuts, §§3–4](moving-cuts.md), with the remaining rectangle so small that \(w+h<1+\sqrt3/2\). Both angles and cuts can be taken in this argument at the specified orientation, including orientations where a panel happens to move perpendicular to its own ruling. The latter detail is explained below. The two remaining base intervals contain actual creases of opposite slope. By §2 their pair's class is independent of the choice of creases inside those intervals. The same applies to the actual creases if longer than one by shortening around their centers.

The class is independent of the finite cut collections as well. Given two such collections with all crossings generic together, take their union. The two new complementary intervals lie respectively inside the old ones for each collection, because the two disjoint base unions grow, one at either end of either interval. Actual creases inside the new intervals therefore realize the old class for each collection. If needed the cut positions may first be perturbed a little to make the two collections generic together. The four-event order, memberships of actual creases, and strict bound on \(w+h\) all persist. This argument only uses finitely many events at a time.

Now fix a collection and a realizing pair. Rotate the axes a little, keeping cut offsets in the rotating coordinates. The finite generic arrangement, the chosen pair and the strict sum bound all persist, as does the strict classification. This gives local constancy within \(z_x,z_y<1\). Passing to limiting collections with widths bounded as in [moving cuts, §4](moving-cuts.md), we see that
\[
 \begin{array}{ll}
    \text{horizontal class implies}& z_x^2+z_y^2/4\ge1,\\
    \text{vertical class implies}& z_y^2+z_x^2/4\ge1 .
 \end{array}                                                     \tag{4}
\]

**Generic cuts at a specified orientation.** For a fixed orientation take regular two-crossing levels away from all projected vertices of the rims and all constant-coordinate portions. If their two crossings occurred on opposite ends of the same ruling, then every other ruling would have its ends on strict opposite sides of this line. Indeed the two intervals of boundary labels on the two sides would each have length exactly one. This is impossible for a nontrivial core. In the exact lift, choosing the intersection on each actual crease and joining consecutive choices in the panels gives a core in one vertical plane. For wall lifts all actual creases still strictly straddle after sufficiently small offsets, and so do the walls, giving the same plane section. This rules out even the exceptional simultaneous labels at a single cut. Between different cuts one avoids any finite set of conflicting station labels by successively avoiding finitely many cut positions. Avoid also the finitely many corner-on-crease incidences for the crossing at the intersection of each pair of cuts. If a crease is parallel to an axis, first avoid the corresponding fixed coordinate. The outer grid lines are away from K. Thus all needed generic conditions for [one episode](one-episode.md) are available. Small changes of the axes or offsets preserve them locally.

If \(z_x\ge1\), assign the horizontal class. Then \(z_y<\sqrt3/2\) by (3). Near a point with \(z_x=1\), the vertical test in (4) fails strictly, so this extends the class locally constantly across the interface. The assignment for \(z_y\ge1\) is symmetric and the two regions cannot overlap. Hence the resulting class is locally constant everywhere on the circle of directions. A quarter turn interchanges the coordinates and takes each class to the other by definition, which is impossible. This disproves (3).

## 4. Quantitative conclusion

For some orthogonal pair \(S=(T_x+T_y)/2\ge3+\sqrt3/2=S_*\). Use its 45-degree pair exactly as in [moving cuts, §5](moving-cuts.md). This gives \(2l^2\ge S_*^2+(3\sqrt2-S_*)^2\) for the normalized trim and hence the stated bound in the limit.

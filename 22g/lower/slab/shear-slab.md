# Change of shear in the narrow slab

**Proposed theorem.** In the normalized trimmed Möbius model of [thin slab](thin-slab.md), suppose \(l\le2.84\) and the core is nontrivial. In every unit direction x the projected boundary K has
\[
                            t_x=\tfrac12\operatorname{Var}_K x\ge1.31 .
\]
No condition on projected crease intersections is used. We retain the notation and preliminary trim of that proof.

## 1. Two ways to pay for a narrow slab

Suppose instead that \(t_x<1+h\) for \(h=.31\). We describe this step also for any \(0<h<1\). Write \(d=\sqrt{1-h^2}\). Take the slab of [thin slab, §1](thin-slab.md) with width \(w<h\), so all portions of K inside it have total x variation less than \(4h\). Choose the associated closed interval I of stations. In the single cut or nested case take the active interval of the larger short base arc. In the nonnested case use the common interval I of §2 there. In either case both A and B lie inside the slab on I. Label the lower end A and the upper B, reflecting y if needed. At a station with signed longitudinal shear p from A to B write
\[
        v=B_y-A_y,\quad u(s)=\sqrt{d^2+s^2},\qquad
                       v\ge u(|p|)\ge d .
\]
The following alternatives suffice.

* **Overlapping ranges.** There are two stations \(i,j\in I\) with \(A_y(i)\ge B_y(j)\). Then the y variation of the two paths on the interval between them is at least \(v_i+v_j\). In the single cut or nested case this alternative always holds by [the hull argument](slab.md).
* **Peak.** In the nonnested case the A path on I joins the two walls. If \(\max_I A_y<\min_I B_y\), then there is a point of maximum on A with a station \(s_*\) strictly interior to I. Denote the endpoint stations by \(i=1,2\). There are \(t_1,t_2\ge0,\ t_1+t_2=1\) such that
\[
                   A_y(s_*)-A_y(i)\ge t_i v_i .                 \tag{1}
\]
At this maximum \(|p_*|\le h\).

Here is a proof of the second alternative. Use [thin slab, §3](thin-slab.md) with a horizontal plane at any generic height q between the two ranges. The two terminal connectors from A's wall events to that plane must meet in projection. Otherwise the straightened core has at most two crossings. This necessity did not use the small-variation hypothesis of that section, which was used only to rule out the meeting. In a wall lift if the flat projected connectors are disjoint, they stay disjoint at small offsets, likewise yielding an unknot. Thus the meeting is necessary already in the flat projection.

Let q tend down to \(\max_I A_y\), retaining a limiting meeting by compactness. In coordinates \([0,w]\) the terminal rulings start at opposite walls and their other ends are strictly inside the slab. If the meeting has abscissa x, both \(0<x<w\) and its rises from the two starting heights are at least \(xv_1/w\) and \((w-x)v_2/w\), counting from the left and right walls respectively. This proves (1), and the maximum is strictly above both ends. The rim speeds on a finite positive trim have positive magnitude on all incident panels. For the directed vector \(Q=B-A\) the common unit tangent has
\[
                      e_y=(pv\pm Q_x)/(1+p^2).
\]
If \(|p|>h\), then \(|p|v\ge |p|\sqrt{d^2+p^2}>h\ge |Q_x|\), so both one-sided velocities have strict common sign in the y coordinate. This excludes an interior maximum, proving the shear claim. At a flat maximum interval the same argument applies.

## 2. A price for changing the shear

Continue with \(h=.31\) and \(P=1.25\). The Möbius bound of [thin slab, §1](thin-slab.md) gives \(|p|\le(l-1/l)/2<P\). On any station subinterval of I use \(M=\max |p|\le P\) there, and denote the endpoint absolute shears by \(z_1,z_2\). Write \(V_x,V_y\) for the sums of the x or y variations on both rims of this subinterval. Then
\[
 V_x\ \ge\ \gamma_M\big[V_y+G_M(z_1)+G_M(z_2)\big],\qquad
 \gamma_M=\frac{d^2}{M+h u(M)},\qquad
 G_M(z)=\int_{\min(z,M)}^M\frac{M-s}{u(s)}\,ds .                 \tag{2}
\]
Indeed [thin slab, (2)](thin-slab.md) at a point with \(s=|p|\) gives slope ratio at least \(\gamma_s\). Thus
\[
 |e_x|-\gamma_M|e_y|\ \ge\
 \frac{d^2-\gamma_M(s+h u(s))}{u(s)+hs}
 \ \ge\ \gamma_M\frac{M-s}{u(s)} .
\]
The first fraction uses \((u(s)+hs)^2=d^4+(s+h u(s))^2\). The second inequality follows from convexity \(u(M)-u(s)\ge (M-s)s/u(s)\). The sum of the two rim arclength elements dominates \(|dp|\) by the definition of longitudinal shear. Integrate on either side of a maximum of \(|p|\) to obtain (2).

The following elementary estimates apply, using \(d>.95,\ u(P)<1.571\):
\[
\begin{split}
 G_M(z)&\ge (M-z)_+^2/(2u(P)),\\
 u(z)+G_M(z)&\ge d+\frac{M^2}{4u(P)}\ge d+.159 M^2,\\
 G_M(h)&\ge .648^2(M-h)_+^2.                               \tag{3}
\end{split}
\]
For the second line use \(u(z)\ge d+z^2/(2u(P))\) for \(0\le z\le P\) and minimize \(z^2+(M-z)_+^2\). For the last, when \(M>h\) average with weights proportional to \(M-s\) on \([h,M]\). By convexity u lies below its secant there, so its weighted mean is at most \((2u(h)+u(M))/3\). The mean reciprocal is at least the reciprocal of the mean. Thus the coefficient in this bound is at least \(3/(2(2+u(P)))>.648^2\), since \(u(h)=1\).

## 3. Elementary scalar checks

For \(0\le M\le P\) the following three bounds hold, with \(c=4h=1.24,\ r=(M-h)_+\):
\[
 \begin{split}
     2d+.318 M^2&\ge c/\gamma_M,\\
     2d+.159 M^2+.648^2r^2&\ge c/\gamma_M,\\
     (\sqrt d+.648 r)^2&\ge c/\gamma_M .                       \tag{4}
 \end{split}
\]
Indeed \(c/\gamma_M\le (1.24/.9039)(.62+1.19r)\), since by the secant bound \(u(M)\le1+.61r\). For \(M<h\) the comparisons follow from \(d>.95\). In the first two lines when \(M\ge h\), subtract this upper bound from the displayed left sides with \(d\) replaced by .95. The differences are decreasing on \([h,P]\) by differentiation, and at P exceed .011 and .13, respectively. In the third line use \(\sqrt d>.974\), then subtract the same upper bound. This quadratic has positive leading coefficient and discriminant below \(-.027\).

## 4. Conclusion in either case

For overlapping ranges take the subinterval between the two given stations. Then \(V_y\ge u(z_1)+u(z_2)\), so (2), (3) and the first test in (4) give \(V_x\ge c\), a contradiction.

For the peak, on each of the two subintervals from i to \(s_*\), set \(t=t_i,\ v=v_i,\ z=|p_i|\) and take M separately there. The rise of A is at least \(tv\), and the rise of B from i toward the maximum of A is at least \(tv+d-v\), which can have either sign. Hence
\[
  V_x\ge\gamma_M\big[tv+\max(0,tv+d-v)+G_M(z)+G_M(h)\big]\ge ct .
\]
For the last inequality both sides are piecewise linear in t, so it suffices to check \(0,1,1-d/v\). Zero is immediate. At one the bracket is at least \(d+u(z)+G_M(z)+G_M(h)\), which suffices by the second test in (4). At the remaining value use the last line of (4) and
\[
    \frac{c}{\gamma_M}(1-d/v)-(v-d)
       \le \big(\sqrt{c/\gamma_M}-\sqrt d\big)_+^2\qquad (v\ge d).
\]
This inequality follows by maximizing over v or by the arithmetic-geometric mean. The right side is at most \(G_M(h)\) by (3) and (4), proving the claim. Summing now gives \(V_x\ge c\), again impossible. This completes the proposed proof.

# A lower bound in every planar direction

**Proposed theorem for review.** Suppose l is the normalized length of a width-one trimmed folded Möbius ribbon with knotted core and \(l\le2.79\). Write \(T_x\) for variation of x on the projected boundary K. Then in every unit direction
\[
                         t=T_x/2\ \ge\ 1.25.                  \tag{1}
\]
The proof of (1) needs the embedded lift, but does not require noncrossing of projected creases. In conjunction with [the rotating-cut estimate](rotating-cuts.md), which does require that extra hypothesis, this yields **\(L>2.78057\)** for the original unit-width knotted Möbius ribbon in that model.

## 1. Geometry of a thin slab

At each station use the directed width vector Q with length \(r=\sqrt{1+p^2}\), where p is the signed material longitudinal shear. Both arcs of K joining the ends of this station have lengths \(l\pm p\), by the reversing seam. Hence \(r+|p|\le l\) and
\[
                  |p|\le(l-1/l)/2<1.22=:P .
\]
On either rim the common unit velocity e on a flat part satisfies \(|\det(e,Q)|=1\). On an interval where \(|Q_x|\le h<1\),
\[
     |Q_y|\ge\sqrt{1-h^2},\qquad
     |e_x|\ge \gamma(h)|e_y|,\qquad
     \gamma(h)=\frac{1-h^2}{P+h\sqrt{1+P^2-h^2}} .
                                                            \tag{2}
\]
Indeed with \(z=|Q_x|\), the angle of Q to the y axis has acute magnitude \(\arcsin(z/r)\), and the acute angle between Q and e is \(\arcsin(1/r)\). Their difference is positive, bounding the acute angle of e to the y axis from below. The tangent of this difference is \((1-z^2)/(|p|+z\sqrt{1+p^2-z^2})\), with infinite value allowed. This is nonincreasing in z and in \(|p|\).

The following numerical bounds suffice:
\[
                 \gamma(.25)>.582,\qquad
                 \gamma(h)\ge .76(1-h)\quad(0\le h\le1).
                                                            \tag{3}
\]
For the latter use \(\sqrt{1+P^2-h^2}+h/3\le\sqrt{(1+P^2)10/9}<1.664\) and
\[
       (25/19)(1+h)-1.22-1.664h+h^2/3>0 ,
\]
a positive quadratic with negative discriminant.

Take \(t<1.25\) for contradiction, range of K in x equal to \([0,W]\), and \(\epsilon=t-1<.25\). As in [moving cuts, §4](moving-cuts.md), \(1\le W\le t\), and the good cuts are x levels in \((W-1,1)\) with exactly two crossings, taken generically. Their total measure is at least \(2-t\). Each cut has one short side, defined by the interval of boundary labels there having length less than one. The case of equal labels on the base is impossible as in [rotating cuts, §3](rotating-cuts.md). Refer to the side \(x<q\) of a cut \(x=q\) as left and the side \(x>q\) as right.

We can find a closed slab \([b_0,b_1]\) of width \(w=b_1-b_0<.25\) as follows.

* If all short sides are left, take \(b_0\) a good cut sufficiently near their supremum, and \(b_1=W\). This works because the supremum is at least \(W-1+(2-t)\). Reflect if all short sides are right.
* Otherwise take \(b_0\) close to the supremum of the cuts with left short side, \(b_1\) close to the infimum of those with right short side. Each left short cut is less than every right short cut. Otherwise the two closed short intervals, of combined length less than two, cover the entire label circle of length two. Thus the limiting gap contains no good levels and its length is at most \(2-W-(2-t)=t-W\). Choose generic cuts sufficiently close that \(w<.25\) and \(W+w<1.25\).

The total x variation of K on all portions in this slab is at most
\[
                           2w+2(t-W)<1.                       \tag{4}
\]
Indeed the variation at x levels outside the slab is at least twice their total length. All these measurements concern the flat projection before the insertion of any thin walls.

## 2. Positions of the short intervals

The closed short boundary interval of a cut projects to an arc in the base circle of stations. Its complement, with endpoints restored, is the active interval of [slab.md](slab.md) on which both ends lie on the long side. Both endpoint paths on that interval must have intersecting planar convex hulls. In particular, if the long side has depth \(h<1\), the y difference between the two endpoints has constant sign and magnitude at least \(\sqrt{1-h^2}\). Each endpoint's y range must therefore be at least \(\sqrt{1-h^2}\). Indeed call the lower and upper paths A and B. Then \(\min B_y\le\max A_y\), whereas \(\min B_y\ge\min A_y+\sqrt{1-h^2}\) and \(\max B_y\ge\max A_y+\sqrt{1-h^2}\). This also works with a smaller h whenever both endpoint paths remain in a narrower slab.

In the one-cut case the active interval has both ends confined to our slab. The same holds with two cuts if the two short base arcs are nested, using the active interval complementary to the larger. Then (2) gives x variation in the slab at least
\[
                  2\gamma(w)\sqrt{1-w^2}>1,
\]
contradicting (4).

In the remaining case the short base arcs of \(b_0,b_1\) meet in their interiors at any horizontal ruling, since both side depths of both cuts are less than one. Their union misses every vertical ruling. Hence, after possibly reflecting x and choosing a lift of the stations, the cyclic order of the four terminal events is
\[
                l_0<r_0<l_1<r_1<l_0+1 ,
\]
where \([l_0,l_1]\) is the left short arc of \(b_0\) and \([r_0,r_1]\) the right short arc of \(b_1\). No two ends coincide by genericity. The active intervals are
\[
 I_l=[l_1,l_0+1],\quad I_r=[r_1,r_0+1],\quad
 I=I_l\cap I_r=[r_1,l_0+1],\quad J=I_l\cup I_r.
\]
Label the rightmost endpoint on the overlap of the two short arcs A and the leftmost B, then continue these labels. By Möbius exchange A runs from the right wall to the left wall on I and B stays in our slab on all of J. Indeed A is the exterior end during \((l_1,r_1)\), and becomes the exterior end again on \((l_0+1,r_0+1)\). Both endpoints are in the slab on I. In particular \(B_y-A_y\) has one strict sign on J, since on each active interval the two x coordinates lie within a depth less than one. Reflect y to make B the upper end.

## 3. Travel forced on A

We claim
\[
                  \operatorname{Var}_I A_y\ge d=\sqrt{1-w^2}.   \tag{5}
\]
Translate slab coordinates to \([0,w]\). The two ends of the A path on I have projections \(X=(0,\xi)\), \(Y=(w,\eta)\). Suppose the variation in (5) were smaller than d. Then \(\max_I A_y<\min_I B_y\) by the paired height separation, and \(2\max_I A_y-\xi-\eta<d\). Choose a height q in the common gap such that \(2q-\xi-\eta<d\). Also avoid the height of a selected horizontal ruling c in the interior overlap of the short arcs. That ruling has one end outside each wall.

There is now a representative of the core using the following pieces.

1. On I, pass along the terminal rulings from X and Y to \(y=q\). Join their ends by the simple arc obtained by taking intersections of all intermediate rulings with this plane.
2. Follow the ruling intersections with \(x=0\) over the left short base arc between its incident end of I and c. Use \(x=w\) in the same way on the right. These are simple arcs on the two wall planes. Across c use its portion between the two walls.

This traverses the base once, with pauses on the terminal rulings and on c. It is a core by the same argument as in [one-episode.md](one-episode.md). On both walls the rest of the curve lies strictly inside the slab except for the prescribed attachments. Hence both wall arcs can be straightened in their planes. The arc on \(y=q\) can also be straightened. It lies in the interior strip of this plane, with no other strands meeting the plane in that strip except for the two attachments. In particular c is horizontal at a different height.

The projected terminal connectors from X and Y cannot meet. If they met at \((x,y)\) then \(y\le q\), and the two full terminal rulings each have y span at least d and x span at most w. Thus
\[
           y-\xi\ge dx/w,\qquad y-\eta\ge d(w-x)/w,
\]
contradicting \(2q-\xi-\eta<d\). The only possible projected crossings are between c and the two connectors, at most one apiece. Coincidence of an end of c in projection with X or Y is avoided by moving c up or down a little as a straight projected segment, moving the wall attachments with it. This is an arbitrarily small perturbation of an embedded PL curve and leaves c on its original side of \(y=q\). The wall arcs have simple projections on the two walls and no competitors. A knot with at most two projected crossings is trivial, proving (5).

For the wall model, insert sufficiently thin walls in this argument as in [one-episode.md](one-episode.md). The cut events are in the unchanged portions of the flat panels. Their order persists. The strict height inequalities persist on the corresponding I by convergence of all interpolated rulings and by compactness. A horizontal ruling c remains available between the cuts. If the original selected c is in a flat panel choose the corresponding matching on that truncated panel, with projected slope converging to zero. If it is a crease, use a middle wall ruling with its direction unchanged. Its part in the slab stays disjoint from the plane at height q. The same crossing and straightening argument works for this slightly oblique c by taking offsets small enough. The strict inequality excluding a meeting of the two terminal connectors persists as well.

## 4. Travel forced on B

Put \(h_l=W-b_0,\ h_r=b_1\), the two active depths before translating the slab. Their sum is \(W+w<1.25\). Increase them to \(H_l,H_r\le1\) with \(H_l+H_r=1.25\). This is possible, and both H are at least .25. Put \(\lambda_i=.76(1-H_i)\) for \(i=l,r\). By (3), \(\lambda_i\le\gamma(h_i)\). Moreover \(\lambda_l+\lambda_r=.57<\gamma(w)\). We can therefore charge both intervals even on their overlap I:
\[
 \operatorname{Var}_{J} B_x
 \ \ge\ \lambda_l\operatorname{Var}_{I_l} B_y
        +\lambda_r\operatorname{Var}_{I_r} B_y
 \ \ge\ .76\sum_{i=l,r}(1-H_i)\sqrt{1-H_i^2}.                  \tag{6}
\]
The second inequality uses the hull test in section 2 on each individual active interval.

The function \(F(h)=(1-h)\sqrt{1-h^2}\) on \([.25,1]\) is above its tangent at \(h=5/8\). Its second derivative has the sign of \(2h^2+2h-1\). Thus it suffices to check the left endpoint in addition to the convex interval containing \(5/8\), and \(F(.25)>.726\) while the indicated tangent there is below .700. Consequently (6) exceeds
\[
                      .4449 < .76\,(.75)\sqrt{1-(5/8)^2}.
\]
Meanwhile (2) and (5) give \(\operatorname{Var}_I A_x\ge\gamma(w)d>.582\sqrt{1-.25^2}>.5635\). The two charged rim arcs are disjoint and are both confined to the slab, contradicting (4). This proves (1).

## 5. Applying the rotating-cut bound

When no transverse projected crease intersections are permitted, take the orthogonal pair from [rotating cuts](rotating-cuts.md) with \(S=(T_x+T_y)/2\ge S_*=3+\sqrt3/2\). At the axes rotated by 45 degrees, let \(R=(T_u+T_v)/2\). By (1) both z values, defined as \(T_i/2-1\), are at least \(1/4\). By (3) of [moving cuts](moving-cuts.md), their sum is at least \(1/4+\sqrt{1-1/64}\). To see this, order them \(z\le Z\). For \(z\le2/\sqrt5\), use the increasing function \(z+\sqrt{1-z^2/4}\). Otherwise \(z+Z\ge4/\sqrt5\). Thus \(R\ge R_*=2+1/4+\sqrt{1-1/64}\). The two-axis estimate of [moving cuts, §5](moving-cuts.md) gives
\[
                 2l^2\ge S_*^2+(\sqrt2 R_*-S_*)^2 .
\]
Taking the normalized trim to the limit proves \(L>2.78057\), since this estimate was needed only when \(l\le2.79\).

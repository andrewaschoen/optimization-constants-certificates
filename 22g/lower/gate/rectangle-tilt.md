# A knotted Möbius strip has no perpendicular pair of good cuts

Use the [strict finite model](model.md), normalized to width one. Call a generic line **good** if the projected single rim crosses it exactly twice and both depths of the picture on its two sides are strictly less than one. Crossings count material occurrences, including coincidences. Genericity here includes avoiding the vertices, not running along an edge, and the distinct-event conditions of [moving cuts](../slab/moving-cuts.md). When using two perpendicular cuts these extra conditions are available by independent small changes of the cut positions within their good intervals, or by the preliminary trim and generic choices in that argument.

**Theorem.** If the core is nontrivial, no pair of perpendicular good cuts is possible. In particular, writing \(t(\theta)\) for half the variation of the single rim projected on the axis at angle \(\theta\),
\[
               \max\{t(\theta),t(\theta+\pi/2)\}\ge2           \tag{1}
\]
for every \(\theta\). In some pair **both** terms are at least two.

This proof replaces the hypothesis \(w^2+h^2/4<1\) of [rectangle order](rectangle-order.md) by a choice of a tilted line. The key points are the transmission of an angle inequality through entire panels and a common line meeting only the **actual creases** in the two episodes. The slopes of the interpolated terminal rulings need not follow the same angle restrictions.

## 1. One class for every pair

Assume for contradiction that we have a good perpendicular pair. We use just the two-episode conclusion of [moving cuts, §§1–2](../slab/moving-cuts.md), including existence of an actual crease in each. The notation is as in [rectangle order, §1](rectangle-order.md). There are exterior arcs in the left and bottom neighbors, and two episodes inside \(R=[0,w]\times[0,h]\), with \(w,h<1\). The positive episode has terminal events \((0,X),(\eta,0)\), the negative one \((u,0),(0,V)\). The two bottom events, and the left event of the positive episode, occur on lower rim ends. V is on the upper rim end. Here upper and lower are assigned by the order in y within the episode.

Take upward **actual** crease vectors \(P=(a,c)\), \(N=(-b,f)\) in the two respective episodes and write \(\alpha=\arctan(a/c),\ \beta=\arctan(b/f)\). By [rectangle order, (3)](rectangle-order.md), which did not use any bound on the rectangle beyond both sides being below one,
\[
      |P||N|\sin(\alpha+\beta)=af+bc<1.                         \tag{2}
\]
Indeed the doubled midpoint vector and the nonintersection criterion give \(af+bc\le ah+cw-ac<1\) or \(af+bc\le bh+fw-bf<1\). Since \(|P|,|N|\ge1\), the sum \(\alpha+\beta\) is strictly on one side of \(\pi/2\).

Every flat panel of a positive episode, including either terminal fragment, has an actual positive end crease. Its upward unit normal to the two parallel rim lines is \(n=(\sin\lambda,\cos\lambda)\) with \(0<\lambda<\pi/2\). Indeed its dot product with the upward crease is one. As each component of this crease is in \((0,1)\), both normal components must be positive. For the same reason the upward unit normal of a negative panel is \((-\sin\psi,\cos\psi)\) with \(0<\psi<\pi/2\).

For **every** actual N, every actual P and either positive panel incident with P in the episode, one has
\[
       \cos(\lambda-\alpha)=1/|P|>\sin(\alpha+\beta),
       \qquad |\lambda-\alpha|<|\pi/2-\alpha-\beta|.            \tag{3}
\]
Thus \(\lambda\) and \(\alpha\) lie strictly on the same side of \(\pi/2-\beta\). Two consecutive actual positive creases share a panel and hence satisfy the same strict comparison against the given N. The same argument with \(\psi,\beta\) applies on the negative list against any fixed actual P. Both lists are nonempty and connected by their consecutive panels. It follows that all pairs have the same strict sign of \(\pi/2-\alpha-\beta\).

Interchange the two coordinates of the rectangle if necessary. This retains the two signs of the slopes and replaces the two angles by their complements. Thus we can and will assume
\[
        A=\max\alpha,\quad B=\max\beta,\qquad A+B<\pi/2 .
\]
Every positive panel has \(\lambda+B<\pi/2\), every negative one \(\psi+A<\pi/2\). These two statements concern the normals, and include the terminal fragments.

## 2. The upper left event

Put \(C=\cos A,\ S=\sin A,\ q=\tan(A/2)=(1-C)/S=S/(1+C)\). The lower mate of the event \((0,V)\) is in R and lies on the opposite rim line of the terminal negative panel. Taking the dot product with its unit normal gives
\[
     V\ge \sec\psi-w\tan\psi
       >\sec\psi-\tan\psi=\tan(\pi/4-\psi/2)>q.                 \tag{4}
\]
Only the mate's nonnegative y coordinate and x coordinate at most \(w<1\) were used. We will keep this event strictly above our cutting line.

## 3. One line meeting all actual creases

We seek \(H=y+\rho x\) and a level m. Every actual lower endpoint in both episodes and both bottom events are to be strictly below m, every actual upper endpoint and \((0,V)\) strictly above. We require no particular side for \((0,X)\), and avoid its height by a small change of m.

**First case, \(A\le\pi/4\).** Use \(\rho=-k,\ k=\tan(B/2)\). We have
\[
           k<(1-S)/C\le 2C-1 ,
\]
the first inequality by \(B<\pi/2-A\), the second by
\(C(2C-1)-(1-S)=(C-S)(C+S-1)\ge0\).
For P the lower end has \(H\le h-c<1-C\) and the upper end \(H\ge c-kw>C-k>1-C\). For N the increase in H between ends is \(f+kb\ge\cos\beta+k\sin\beta\ge1\), since \(k\ge\tan(\beta/2)\). Thus its lower end has \(H\le h-1<0\), its upper end \(H\ge1-kw>1-C\). Both bottom events have nonpositive H and \(V>q>1-C\) by (4). Use m slightly above \(1-C\).

**Second case, \(A\ge\pi/4\).** Use \(\rho=k=q+S-1\), so \(0<k<q\). Indeed \(q+S\) increases with A and is already greater than one at \(\pi/4\). For N the lower end satisfies \(H\le h-f+kw<1-S+k=q\), and the upper end \(H\ge f\ge\cos B>S>q\). For P the H increase satisfies
\[
   c+ka\ \ge\ \cos\alpha+k\sin\alpha
       \ \ge\ \min(1,C+kS)=S+(1-S)^2>S>q .
\]
The minimum is at an endpoint of \([0,A]\) by concavity, and \(C+qS=1\). Thus the upper end has \(H>q\). The lower end has
\[
      H\le h+kw-C-kS <1-C+k(1-S)=qS+k(1-S)<q.
\]
The two bottom events have \(H\le kw<q\) and \(V>q\). Use m slightly above q.

In either case the endpoints are strictly separated for each of the two finite lists, so the desired tilted line exists. Its x coordinate orders the marks on it.

## 4. Pairwise order and two separate intervals

For any fixed opposite-slope pair, \(c+f\ge\cos\alpha+\cos\beta>1>h\) by \(\alpha+\beta<\pi/2\). Their vertical intervals have an open overlap. The left-to-right order of their marks on \(H=m\) is the same as on any horizontal line in this overlap. Indeed interpolate the affine form \(H-m\) to \(y-y_0\) for such a line. The signs on both ends of each segment persist. At all times the line is a graph over x, and no two marks can coincide by disjointness. This also proves strict order at the common endpoint heights of the overlap by continuity and disjointness.

Thus the bottom order test [rectangle order, §2](rectangle-order.md) applies unchanged to their marks on the tilted line. In particular for the two actual end creases P and N adjacent to the bottom events,
\[
                    \eta\le u\quad\Longrightarrow\quad x_P<x_N .    \tag{5}
\]
Indeed with the notation there the lower vertices are \((\eta-k_0 y,y)\) and \((u+j_0 z,z)\) with \(k_0>b/f,\ j_0>a/c\) from the panel-normal comparisons in (3). At height \(\max(y,z)\) the first point lies strictly left of the second, even if the bottom events have the same abscissa, since \(y,z>0\).

The x hulls of the two lists on the tilted line are disjoint. Otherwise a mark of one sign lies strictly between two marks of the other. Reflect x within the rectangle for this calculation if necessary, making that single mark negative, and take two consecutive actual positive creases straddling it. This reflection preserves the vertical class and exchanges the signs of the two lists. The left-right comparisons against N hold also on their respective common horizontal intervals, as just proved. The argument of [rectangle order, §5](rectangle-order.md) now applies through its (8) without any need for the three creases to have a common horizontal level. Explicitly let \((x,y)=B_1-A_2\) use the upper end of the left positive crease and the lower end of the right one. The two vertices belong to the opposite rim lines of one panel, with \(\sin\lambda\, x+\cos\lambda\,y=1\). At the lower of the tops of the left crease and N, the left crease is still strictly to the left. At the higher of the bottoms of N and the right crease, N is still strictly to the left. The horizontal costs of extending these comparisons to their two tops and two bottoms are bounded by the unused vertical margins. Those of N are multiplied by at most \(f/b\) by the vertical class, and those of the positive ends by \(b/f\). Consequently
\[
                x+b <(h-y)b/f+(h-f)f/b .
\]
But \((h-f)f/b<b\), since \(hf<1\le b^2+f^2\), and by (3),
\[
 x-(h-y)b/f \ \ge\ x-(h-y)\cot\lambda
                   =\frac{1-h\cos\lambda}{\sin\lambda}>0 .
\]
This is the contradiction. Only the **two** pairwise horizontal comparisons were used.

## 5. Unknot and variation consequence

As in [rectangle order, §3](rectangle-order.md), follow the tilted marks in each episode using straight joins in the panels, join the first and last marks to the respective wall events by straight terminal legs and close with the two short exterior rim arcs. This is an embedded core. Sweep the exterior arcs to the walls in their own neighbor cells and give each a simple projection there. The middle plane now means the vertical plane over \(H=m\). Its portion over the open rectangle has the two middle arcs in disjoint open x strips, with no other intersections there except their prescribed attachments. Each straightens independently in its strip. An episode with one actual crease has one mark in place of its middle arc. The small generic corner changes described in the cited proof may be taken with these side assignments, preserving the strict pairwise orders. If two projected bottom starts initially coincide, (5) still puts the positive mark strictly to the left, which suffices regardless of how the ties are resolved. The exterior arc in the bottom neighbor may first be straightened at the wall and its endpoints separated slightly before pushing it back off the wall.

If \(X>m\) there are two terminal legs on each side of the tilted line, hence at most two crossings after straightening. Otherwise \(X<m<V\). In the portion of R below the line, the entire bottom edge is below, and the left boundary runs from the corner up to height m. Thus the three lower starts have the order from the left edge through the bottom edge, and the three ends are ordered by increasing x on the tilted cut. Three crossings would require reversal, by the alternating-endpoint rule for chords of a convex polygon. Because the left start is positive and the two middle intervals are disjoint, this requires the negative mark left of both positives and its bottom start rightmost. That contradicts (5), including its strict form at a tie. The other side contributes no crossings. In either case at most two crossings prove triviality, contrary to hypothesis.

Finally, if \(t_x,t_y<2\), both coordinates admit good cuts of positive measure. Indeed \(1\le W_x\le t_x\) for the x width by Möbius exchange. In the band of length \(2-W_x\) where both depths are below one, the projected boundary count is at least four almost everywhere except on the set of two-crossing cuts of measure \(g_x\). The variation integral gives \(2t_x\ge2W_x+2(2-W_x-g_x)\), hence \(g_x\ge2-t_x>0\). Apply the same argument to y and choose a generic pair to obtain the contradiction above. This proves (1). The continuous difference \(t(\theta)-t(\theta+\pi/2)\) changes sign after a quarter turn, yielding the assertion about both values at a common pair.

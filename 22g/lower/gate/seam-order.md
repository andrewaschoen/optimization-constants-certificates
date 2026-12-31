# A single directed crease segment in every annular cut test

Work in the finite strict annular convention. Use either rim labeling, either traversal direction, and **any** actual seam \(G_0\). Number the successive panels \(P_1,\ldots,P_n\), with \(G_k\) the crease after \(P_k\), \(G_n=G_0\). Direct each crease from A to B. Scale station time monotonically to give the kth crease time k. The two copies of the seam have times zero and n.

## 1. Statement

For a nontrivial core at least one of the following holds.

1. **Ordinary contact.** There are \(A(a)=B(b)\) with \(a<b\).
2. **Internal crease.** For some \(0<k<n\) there are \(a<k<b\) such that on \(G_k\), in the direction from A to B, one encounters \(B(b)\) strictly before \(A(a)\).
3. **Seam.** On \(G_0\) one encounters first a B point of an open panel \(P_j\), then an A point of an open panel \(P_i\), with \(i\le j\). Here open panel means strictly between its bounding creases. The two marked positions on \(G_0\) are distinct.

Thus in the last two alternatives the straight segment from the B mark to the A mark is on **one actual crease**, in its positive direction. For an internal crease it lies between the two times. The seam case allows one flat panel crossing the seam counter to its own transverse orientation. This criterion does not require a global ranking of all the panels.

## 2. Choice of times

Suppose all three alternatives fail. On the closed disk before the two copies of the seam are identified start with PL time s as in ordered caps. Use a diagonal in each trapezoid so s interpolates the assigned crease times and is affine on the rim edges. The ordering of rim occurrences in different panels, or on actual creases, agrees with that for any usual ruling interpolation. Opposite rims within a single panel are disjoint in projection.

A visitor to the seam, as in seam, has times on its entire intersection interval with \(G_0\) in the **open** time interval of its own panel, by disjointness of projected creases. Replace s by \(\tau=\psi(s)\) using a nondecreasing PL map fixing all integer times, carrying \((i-1,i)\) into itself, and equal to \(i-1/2\) on a compact subinterval containing all times of the visitor's intersection with the seam. Interpolate linearly near the ends of each panel interval. Projection remains injective on each time fiber since even the constant regions lie in single flat panels. The order at common A and B points is preserved since those occurrences cannot belong to one panel.


## 3. The function on the projection

We construct a PL h with the following properties.

* \(h\circ F<\tau\) on A and \(h\circ F>\tau\) on B.
* h is strictly increasing on \(G_0\).
* On each \(G_k\), \(0<k<n\), \(h-k\) is negative then positive with one interior zero, with nonzero slopes immediately on both sides of that zero.

At each point of the planar arrangement of the rim paths the rim constraints are compatible by failure of ordinary contact and projection injectivity on each time fiber, just as in ordered contact. On the seam all additional rim occurrences are in visitor panels. No visitor rim edge can have a positive-length overlap with the seam, because its ends are on its own disjoint creases and it would have to contain the entire seam. Its A or B edge would then meet \(B(n)\) or \(A(0)\) respectively, giving an ordinary contact. There are therefore only finitely many seam marks. At a B mark the lower bound is one of the values \(j-1/2\), at an A mark the upper bound is \(i-1/2\), except for the seam's own ends where one needs \(h(A(0))<0,\ h(B(n))>n\). The latter end conditions cannot be contradicted by additional occurrences because ordinary contact fails. At each mark every preceding or coincident lower bound is strictly below its upper bounds by failure of alternatives 1 and 3. A strictly increasing choice is possible. For example, use the running maximum of all lower bounds including an artificial sufficiently small bound and add a strictly increasing sequence of sufficiently small positive errors. Interpolate linearly.

On \(G_k\), all A occurrences of times at most k require \(h<k\), and all B occurrences of times at least k require \(h>k\). These two compact sets are nonempty, contain the respective ends and appear strictly in that order. Indeed equality of their positions would give ordinary contact. An inversion cannot involve the crease's own endpoints, and would otherwise give alternative 2. Pick a mark strictly between the two sets, require \(h=k\) there, and impose the corresponding strict comparisons with k at all other arrangement vertices along that crease. This is compatible with all simultaneous rim inequalities. Subdivide also at the chosen mark and at the breakpoints of every rim time. Interpolation is compatible even on collinear overlaps because all inequalities to be tested there are affine on each subdivision edge. The creases are pairwise disjoint, so none of these additional prescriptions compete. Extend from this finite planar graph by triangulation of a large rectangle.


## 4. Crossing order of the section

Take a sufficiently small regular level c of \(h\circ F-\tau\) on the disk. It misses the two rims, has exactly one point on each copy of \(G_0\) and has exactly one point on every other crease. For the latter property use the local nonzero slopes and compact separation everywhere else. The level contains a proper arc joining the two seam marks. Since every other crease separates the two ends of the disk, this arc visits all creases in order, once each. In particular it makes just one passage through each panel. Its planar projection is injective by the time-fiber condition.

Close by the intervening seam segment as in seam §1. This gives a core. The endpoints are in order on \(G_0\), having h values c and \(n+c\). A crossing of the arc with the seam segment in panel \(P_i\) must be at
\[
                        h|_{G_0}=i-1/2+c .
\]
This is the reason for the constant intervals in §2. There is at most one such mark in each visitor. The crossings are consequently encountered in increasing panel order both on the arc and on the **positively oriented** seam. One may ensure transversality by subdividing the projection and material also at the seam and avoiding the finitely many additional vertex values.

In the closed circuit the seam is traversed negatively. Thus the double-occurrence word has the form \(1,2,\ldots,m,m,\ldots,2,1\), independent of crossing information. Such a diagram is unknotted. Indeed two consecutive occurrences of one crossing give a simple projected loop, and the remaining open arc of the diagram misses that loop and is connected. On the projection sphere the side disjoint from the rest gives a Reidemeister I deletion. Induct on m. This proves the claim.


## 5. Internal inversions cost length

In alternative 2 use true midpoint time (undo the rescaling), and write \(d=b-a\). Let \(Q_i=B_i-A_i\), \(r_i=|Q_i|=\sqrt{1+p_i^2}\). Put \(e=Q_k/r_k\), where k now stands for the actual internal station, \(A_a=A_k+u e,\ B_b=B_k-v e\). Thus \(0<u,v<r_k\) on failure of ordinary contact and \(\lambda=u+v-r_k=|A_a-B_b|>0\). Then
\[
 \boxed{\quad d\ge\lambda+\frac{r_a+r_b}{2}
            +\frac{|r_k+p_k-r_a-p_a|+|r_k+p_k-r_b-p_b|}{2} .\quad}      \tag{4}
\]
Indeed on \([a,k]\) the A length is \(k-a+(p_a-p_k)/2\ge u\), and the B length \(k-a+(p_k-p_a)/2\) is at least
\[
                 |Q_a-(r_k-u)e|\ \ge\ r_a-r_k+u .
\]
Taking the maximum of the resulting bounds on \(k-a\) gives \(u+(r_a-r_k)/2+|r_k+p_k-r_a-p_a|/2\). On \([k,b]\) we have B length \(b-k+(p_b-p_k)/2\ge v\), and A length \(b-k+(p_k-p_b)/2\ge r_b-r_k+v\). Add the resulting estimates. In a strict strip the A chord with endpoints on the crease line cannot be followed straight right up to the crease, since the rim edge and crease in their common flat panel are nonparallel. The same is true for the B chord on the other side. The vector estimates preceding the scalar ones can be retained in (4).

For ordinary contact the identical lower bound \(d\ge(r_a+r_b)/2+|r_a+p_a-r_b-p_b|/2\) follows by the two rim chords. Thus the internal-crease alternative pays at least this amount **plus** its projected inversion length, regardless of the direction of the transverse axes. The seam alternative does not have the same time order through k.

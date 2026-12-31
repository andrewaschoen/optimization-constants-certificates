# A short rim loop or directed closure through every Möbius boundary point

This extends the exposed-point lemma of track 03 to arbitrary rim points, allowing one directed segment on an intermediate actual crease. Use the finite strict Möbius model, in particular disjoint projected closed actual creases. Write \(A(s),B(s)\) for paired endpoints, lifted by \(A(s+L)=B(s)\) to the station circle of period \(2L\). Put \(Q=B-A,\ r=|Q|=\sqrt{1+p^2}\).

## 1. Statement

Cut open at **any** station, denoted 0, and take the chosen boundary occurrence \(e=A(0)=B(L)\). The seam is the actual or interpolated ruling there. If the core is nontrivial, then one of the following holds.

1. \(A(a)=B(b)\), \(0\le a<b\le L\), with \((a,b)\ne(0,L)\).
2. For some \(0\le a<k<b\le L\) the actual crease at k, directed from A to B, contains the distinct marks \(B(b),A(a)\) in that order.

In case 2 use a straight segment of length \(\lambda=|A(a)-B(b)|\) to close the projected rim subpath from \(B(b)\) through e to \(A(a)\). In case 1 use \(\lambda=0\). **In either case this is a closed planar path of length less than L**, and the rim subpath uses at most \(L-1\) in station time. It need not be simple. See §4.

## 2. Panel levels

Suppose both alternatives fail. On the open development take the panels in order \(P_1,\ldots,P_n\), splitting the original panel at the seam if it was interior. Write \(G_i\) for the internal crease from \(P_i\) to \(P_{i+1}\), and G for the seam. Use \(A_i,B_i\) for the closed rim edges in panel i. Distinct internal creases are disjoint in projection. G itself may intersect them. Use increasing levels \(f_i=i\).

There is no additional rim occurrence at e. Any additional B occurrence pairs with \(A(0)\) and any additional A occurrence with \(B(L)\), giving alternative 1. The two short consecutive rim germs at e are distinct and disjoint except at e, possibly on the two opposite rays of a line. Choose small closed initial and terminal pieces on \(A_1,B_n\) running from e out to points X and Y respectively. Take them small enough that in a neighborhood there are no other rim occurrences, and no internal crease except possibly one \(G_j\) containing e. If \(e\in G_j\) it is strictly interior to that crease, since an end would be another rim occurrence. If one of the two germs lies along \(G_j\), its direction is prescribed. The \(A_1\) germ points from e toward the A end, and the \(B_n\) germ toward the B end. Otherwise the wrong germ and e itself, used as an opposite rim mark at time L or 0, would give alternative 2. Shrink the pieces so the only possible meetings with \(G_j\) are these overlaps or the common point e.

Construct a PL scalar h on the projected diagram. Require
\[
 \begin{split}
      h|_{A_i}<f_i<h|_{B_i}&\quad\text{off the two exceptional pieces},\\
                   f_1<h|_G<f_n,&\\
  h\text{ increasing from X to e to Y},\qquad
                    h(X)<f_1,&\quad h(Y)>f_n .                  \tag{1}
 \end{split}
\]
The increase on the pieces is strict. Choose \(h(e)\in(f_1,f_n)\), avoiding all panel levels, and lying in \((f_j,f_{j+1})\) if \(e\in G_j\). The pieces except e miss G by flatness of the terminal panels. Require also that along every \(G_i\), h pass through the band \([f_i,f_{i+1}]\) strictly increasingly from A to B, only once.


The rim comparisons alone away from the exceptions are compatible, since opposite rim occurrences in one panel cannot coincide and a contrary ordering in distinct panels would give alternative 1. On G they are also compatible with \(f_1<h<f_n\). Indeed only e on G could belong to the first A edge or last B edge. The other seam end belongs to the first B edge and last A edge, which is consistent.

For \(G_i\) missing e the following compact subsets must occur strictly in the indicated order along that directed segment.

* A occurrences in panels \(1,\ldots,i\), including the A end of the crease.
* B occurrences in panels \(i+1,\ldots,n\), including its B end.

Indeed a reversed pair with distinct positions gives alternative 2, since an occurrence exactly at the crease's own time on its own rim cannot take part in such a reversal. Equality of positions gives alternative 1. There are no exceptional germs on this crease. In its interior no rim edge of \(P_i,P_{i+1}\) can occur, by the isometry on each closed panel. Choose a small closed subsegment strictly between the two indicated sets. Prescribe h on it linearly increasing from \(f_i-\delta\) to \(f_{i+1}+\delta\), with \(0<\delta<1/4\). This is compatible with all rim values there, since any B occurrence there has index below i and any A occurrence index above \(i+1\). The only creases where the seam condition could prevent these choices are \(i=1,n-1\), and those miss G by flatness of the terminal panels. Before the chosen subsegment add the requirement \(h<f_i\), and after it \(h>f_{i+1}\). These are compatible with the rim bounds by the same ordering and with the seam bounds by the same exception check.

If \(e\in G_j\), the respective two sets, apart from the exceptional germs, lie strictly before and strictly after e by using the opposite occurrences \(B(L), A(0)\) in alternative 2. Take the prescribed transition on this crease in the clean neighborhood of e, strictly increasing through the chosen \(h(e)\). If either germ lies on this line, arrange the transition to agree with that germ up to and including the band. For example take the germ linear from \(h(e)\) down to \(f_1-1\) or up to \(f_n+1\), and use the part on which its values are in \([f_j-\delta,f_{j+1}+\delta]\). Complete the other half of the transition in the neighborhood when the other germ is not along this line. All other inequalities before and after the band are compatible as above. In this case \(1<j<n-1\). The auxiliary G could share a subsegment with \(G_j\). In a collinear case use the seam bounds on that subsegment, observing that the exceptional rim germs leave its line, as both are transverse to G.

These assignments extend on a common planar subdivision at all marks, intersections, overlap ends and breakpoints, and then on a triangulation by affine interpolation. Pointwise compatibility at vertices suffices. Each required comparison on an open edge is an affine inequality with valid endpoint conditions. All strict band and boundary requirements persist for a sufficiently small change of the levels \(f_i\). Take them distinct, in their original order and avoiding every subdivision vertex value.


## 3. The core and its two arms

In each flat chart take a simple projected arc at the level \(f_i\) joining the two boundary points at that level. This is possible by PL regularity. On a middle panel the only two ends of the level are on the two actual creases. At the first panel they are on the exceptional A germ and on \(G_1\), since \(h>f_1\) along G. At the last panel they are on \(G_{n-1}\) and the exceptional B germ. Join the successive arcs by the corresponding intervals on the internal creases. Along this arm h ascends strictly, except for its successive pauses at the distinct \(f_i\). The arm has simple projection. Close by descending strictly in h on the rim pieces through e, giving a second arm, also with simple projection.

This circuit is a core in the lifted sheet. It is simple in the material, and it becomes a once-around interior section after straightening each arc in its panel relative to its ends, pushing the boundary portion slightly inward and spreading the contacts along the creases over small collars. Equivalently cut at G, move the crossing of G at e slightly into G, and straighten the resulting proper disk arc relative to the two copies of that point. Such moves inside the embedded sheet preserve knot type. The sheet lift can be taken PL by triangulating the projected panel arrangement and assigning ordered heights at the vertices to the distinct preimages, equal for the copies identified in the material. Affine interpolation respects all required orders and keeps distinct preimages apart, since the arrangement includes the projected creases and the preimage charts are affine on each triangle.

To handle possible collinearities, each common projected point of the two arms is indexed by its h value, with only one point of the descending arm at that value. The common set is a finite union of point and closed arc components. The shared endpoints of the circuit arms are isolated in this set since the extreme pauses are at constant levels and the other arm is strictly descending. They are not crossings. For each remaining component take a small closed polygonal disk neighborhood meeting just the two subarcs involved, with four distinct boundary intersections. Such neighborhoods exist by using a small disk at a point component and a thin regular neighborhood of an arc component, with short disjoint end germs. At an arc component the two heights are in a fixed strict order by embedding. After shrinking the disk, the two strands are separated in height by a continuous graph over the disk, by extending the midpoint heights on the common trace first. Within the two sides of this graph, straighten the projected proper simple arcs relative to their ends, retaining the prescribed boundary heights and meeting in at most one transverse crossing. This gives an isotopy, since proper simple planar arcs straighten relative to their ends, and each lifted arc can be moved vertically on its side of the separating graph. Use disjoint disks for distinct components.

The two arms encounter these neighborhoods in opposite orders, so after regularization the double-occurrence word is a list followed by its reversal. The diagram is unknotted by the successive deletions in [seam order §4](seam-order.md). This proves §1.


## 4. Two lengths of the loop

Write \(d=b-a,\ u(s)=s-p(s)/2,\ v(s)=s+p(s)/2,\ g=v(b)-u(a)\). The rim interval is \([b-L,a]\) in the real A lift. Its station span is \(L-d\), and its length is \(L-g\) by \(u(b-L)=v(b)-L\). In the ordinary case choose any actual crease k strictly between a and b, which exists since a single flat chart keeps its opposite edges apart. In the directed case use the indicated k. Then
\[
 \begin{split}
 g-p_k&=\operatorname{len}A[a,k]+\operatorname{len}B[k,b]\\
      &\ge |A(a)-A(k)|+|B(b)-B(k)|\ge r_k+\lambda .
 \end{split}                                                        \tag{2}
\]
The last inequality is the triangle inequality in the ordinary case, and equality by the directed order in the other case. By the [Möbius chord bound](model.md), \(r_k+p_k\ge1/L\). Hence **the loop perimeter is at most \(L-1/L\)**. The bound (2) holds simultaneously for every intervening crease in the ordinary case.

Also, by [seam order §5](seam-order.md), in both cases
\[
       d\ \ge\ \lambda+\frac{r_a+r_b}{2}
                   +\frac{|r_a+p_a-r_b-p_b|}{2}\ \ge\ 1+\lambda .    \tag{3}
\]
For the directed alternative the stronger bound with the difference term split through k holds. It works also for a mark at an end of the crease, by exactly the same chord inequalities with nonnegative distances. Equality \(d=1+\lambda\) is impossible here. It would give \(p_a=p_b=p_k=0\) and equality in the two length-to-chord estimates of (2), whereas the incident edge on either side at k makes a nonzero angle to its crease. For ordinary contact use window equality. In particular the station span plus the closure length is **strictly below \(L-1\)**.

For a fixed strict folded strip these estimates describe a covering of the entire single boundary circle by closed intervals. The point e can be an endpoint in the assertion as proved. No assertion of uniform overlap or of any particular knot type of an individual loop is needed.

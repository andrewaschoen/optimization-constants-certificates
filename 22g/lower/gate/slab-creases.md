# Extending the connectors of a clipped Möbius ribbon

I use the setup of [thin slab, §§1–3](../slab/thin-slab.md) and [shear slab](../slab/shear-slab.md) in the exact strict lift. In the nonnested case the projected convex hulls of \(A(I)\) and \(B(J)\) must meet. This first assertion does not use disjointness of planar creases. With disjoint projected creases it suffices to keep B only until the first actual crease on each exterior arm for the **horizontal range** test. In particular one can replace the factor \(2\sqrt2-1\) in [the two-path angular estimate](../slab/two-root-two.md) by 2.

## 1. Notation and intervals

Use two generic two-crossing cuts and translate the slab to \(0\le x\le w\) with \(w<1\). Write L and R for the walls on the left and right. The two long sides have depths below one. As in thin slab, the short arcs project to \([l_0,l_1]\), \([r_0,r_1]\) in base labels, where
\[
 l_0<r_0<l_1<r_1<l_0+1,\quad
 I=[r_1,l_0+1],\quad J=[l_1,r_0+1] .
\]
These are station labels in units of one lap. On I the rim A runs from R to L, remaining strictly between them otherwise. On J the rim B runs from L to R and is strictly between them otherwise. The exterior intervals \(J\setminus I\) have A beyond one wall, R for the initial interval and L for the final interval. On the complementary arc \(D=[r_0+1,l_1+1]\) both walls cut every ruling. At the first station of D the R contact is the terminal B point of J. The last L contact is the initial B point of the next copy of J, with the material labels exchanged. Reflect y to have \(B_y>A_y\) on J. This is possible since \(|Q_x|<1\) throughout J.

## 2. Extending the middle cut

Let f be affine, strictly negative on \(A(I)\), strictly positive on \(B(I)\). On I its zero line intersects each ruling at a single interior point in the open slab. In extending I along either exterior arm assume that B stays strictly positive up to a specified station. At each such station consider the point of contact with the corresponding wall. Initially it is on A and negative. Up to the first zero of this wall value, the middle cut has a unique point on the ruling strictly between the wall and B. If the first zero is reached, the middle cut joins that wall without a connector. Otherwise, at the specified station join the wall point to the middle cut by the intervening subsegment of that ruling. The connector lies in \(f\le0\), in the open slab except for its wall endpoint. The middle arc lies in the vertical plane over \(f=0\).


With both walls used, take an interior station of D whose two wall values have the same strict f sign. Use the portion c of that ruling between the two walls. From each of its two ends use the corresponding wall arc up to the extended section constructed above. These intervals are contained in the prescribed short arcs. This completes one longitudinal circuit, with pauses on connector rulings. It is an embedded core by moving the pauses slightly into collars, or by straightening the arc in each intervening rectangular portion of the strip.

Both wall arcs can be straightened in their respective planes relative to their ends, since all competing strands stay strictly inside the slab except for the designated attachments. The middle arc is disjoint from c and the open connectors miss its plane. Its straightening in the plane preserves the attachments and otherwise stays in the open slab. In particular if at least one connector is absent, or if the two connectors have disjoint projections, the resulting diagram has at most two crossings, those of c with the remaining connectors. It is an unknot.

A degeneracy in the straightening causes no diagram problem. The lifted arcs on planes are simple. They can be changed to straight intervals when the two projected ends are distinct, by a planar isotopy relative to the ends. If a wall arc has coincident projected ends, separate them by an arbitrarily small change of c with its ends sliding on the walls. The two-connector case has disjoint projected connectors, and each is transverse to its wall and to the middle plane in projection. Its straight perturbation can retain those incidences. The two-wall case without connectors uses distinct middle wall attachments. All changes are through embeddings by the original separation in space and local straightening.


## 3. Convex hull assertion

Suppose \(A(I), B(J)\) admit a strict affine separator f with those signs. Use a generic choice so that no extended ruling lies along the zero line. This is possible for the linear interpolations since in each panel the ruling direction is either constant or strictly monotone, so after a generic choice of direction only finitely many offsets are excluded. Extend on both sides as far as the respective ends of J or first wall zeros as in §2.

If one wall zero occurs we can use both walls and omit at least one connector. Indeed c as required always exists. The R value at the start of D and L value at the end of D are strictly positive by the condition on B. If the two values are never strictly of the same sign, their difference must go from strictly positive to strictly negative. Its zero would have both values zero and hence a ruling on the separator, which was excluded. Any common strict sign can be realized in the interior of D. Section 2 gives the contradiction.

If neither wall zero occurs we can use **only R**. At \(l_1\), the initial station of J, join the R contact to the middle cut by the connector in \(f\le0\). Follow the middle cut through J. At the final station \(r_0+1\) join the middle cut to the B endpoint on R, now by the other part of this last ruling, entirely in \(f\ge0\). Complete by following the R cut over D to \(l_1+1\). This is a section with pauses around the entire strip. The two connectors lie on opposite sides of the middle plane. The wall and middle arcs again straighten, giving an unknot. If the two connector ends on the middle plane coincide in projection, slide one attachment slightly on the middle plane while keeping the open connectors on opposite sides. We have proved
\[
                      \operatorname{conv}A(I)\cap
                      \operatorname{conv}B(J)\ne\varnothing .       \tag{1}
\]


## 4. The first crease on each arm

Now require disjoint closed projected creases. Put \(T=\max_I A_y\). Suppose \(T<\min_I B_y\). On either exterior arm, as we leave I, the x coordinate of A initially moves out of the slab and that of B moves strictly in the same direction by positivity and parallelism in the common panel. At the end of that arm B reaches the **opposite** wall. Thus along that arm there is a first actual crease before its end, with B staying between the walls.

If B stays strictly above T throughout the extensions to these two first creases, take the middle line horizontal at a generic height slightly above T and below all those B heights including on I. We have a horizontal ruling across the slab in D since a horizontal ruling must occur by the Möbius sign reversal, and on J one has \(|Q_x|<1\). Avoid its height for the middle line. The two remaining connectors, if both present, are subsegments of distinct actual creases, so are disjoint in projection. Thus §2 rules this out. Consequently with \(I^+\) denoting I extended to the first actual crease in each direction,
\[
                             T\ge\min_{I^+} B_y.                \tag{2}
\]
A limiting argument also handles endpoints on the long-side boundary of the closed interval, but in the strict generic setup the two wall cuts occur inside panels.

## 5. Both-rim variation on I alone

Let \(d=\sqrt{1-w^2}\). On I the vertical gap \(B_y-A_y\) is at least d. We claim
\[
                      \operatorname{Var}_I A_y+
                      \operatorname{Var}_I B_y\ge 2d .           \tag{3}
\]
If the two ranges overlap, use the maximum of A and minimum of B, adding the two vertical variations on the interval between these stations. Otherwise by (2) one of the two terminal panel extensions contains a B height at or below T. Reflect x so this is the arm where A leaves across the left wall. At the terminal station of I let A be \((0,\xi)\), B be \((b,\zeta)\) with \(0<b<w,\ \zeta>T\). The B point further along the extension has x coordinate strictly less than b and y coordinate at most T. Thus the common rim lines of this panel have a finite positive slope m. Since their perpendicular distance is one, the B line is
\[
                     y=\xi+\sqrt{1+m^2}+mx .
\]
The other sign would at \(x=b<1\) put B below \(\xi\), since \(mb<\sqrt{1+m^2}\). Hence \(T-\xi\ge\sqrt{1+m^2}\) and \(\zeta\le T+mw\). At a station attaining T the B height is at least \(T+d\). The two paths on I alone therefore cost at least
\[
             \sqrt{1+m^2}+d-mw\ge 2d,
\]
using the minimum over m. This proves (3). It works also when the terminal contact nearly lies on the opposite wall, without an additive boundary error.

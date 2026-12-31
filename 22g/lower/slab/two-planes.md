# Two horizontal planes on a narrow vertical slab

**Proposed theorem.** Under [the moving-cut hypotheses](moving-cuts.md), a width-one folded Möbius ribbon with nontrivial core and no transverse intersections of projected crease interiors satisfies \(L>2.934\). The argument also gives a scalar necessary condition. All quantities below refer first to a positive trim normalized to width one. Let l denote the normalized length, K its single projected boundary, and \(t_x,t_y\) half the coordinate variations of K in orthogonal axes.

## 1. Statement for a slab

Choose one good vertical cut or two with opposite short sides, following [thin slab §§1–2](thin-slab.md). The active interval I is the closed complement of the interiors of their short base arcs, each arc giving the stations with an end on its short side. All ruling endpoints on I stay in the closed slab of width \(w<1\), given by the long side's depth or the gap between the two cuts, respectively. Let \(d=\sqrt{1-w^2}\). Assume the ranges of the two y coordinates of the ends on I overlap. Then
\[
                            t_y\ge 3d .                            \tag{1}
\]
This is the new assertion. In the single or nested case the overlap hypothesis is automatic by [the hull test](slab.md). In the nonnested case with no overlap, one has \(W_y\ge1+d\) for the projected width by [the first-crease argument, §5](../gate/slab-creases.md). Its wall-lift version is here, §2. In fact the peak is at least one above a terminal lower height, and the upper path is at least d higher still at that peak.

Throughout the proof suppose instead that \(t_y<3d\). On I use letters A and B for the **heights** of the lower and upper endpoints, so \(B-A\ge d\) at every station. On the same interval of material labels both paths go in the same direction around K. At the end of one path one continues on K to the beginning of the other by Möbius exchange. Write
\[
                     H=\max_I A,\qquad F=\min_I B,\qquad H\ge F.
\]
Use \(s_H,s_F\) for chosen stations attaining the respective extrema.

## 2. One cut or nested short arcs

Use only the larger short arc if nested. Orient I so the terminal events are at the lower end of the first ruling and the upper end of the last. Use \(X=A(0),\ Y=B(1)\) for the terminal heights after rescaling I to \([0,1]\). Both events are on the same vertical wall. On its open long side all other points of the rulings on I lie strictly away from the wall.

There must exist stations \(i<j\) with \(A(i)\ge B(j)\). Otherwise the strict inequalities \(A(i)<B(j)\) for \(i\le j\) hold with a uniform positive margin by compactness. Choose a continuous strictly increasing function lying strictly between A and B, for instance the running maximum of A plus a sufficiently small positive constant and a small positive linear term. Follow the corresponding point on each ruling, with strictly increasing terminal connectors from X and to Y along the end rulings. This proper arc is strictly increasing in y. Closing by the intersections on the vertical wall gives an unknot, as in [slab](slab.md). The wall arc can be straightened, and the increasing proper arc has simple projection. The resulting section is a core. This contradiction also works with small wall offsets, which preserve the uniform margin.

Pick \(z\) between \(B(j)\) and \(A(i)\). There can be no three ordered stations alternately satisfying \(A\ge z,\ B\le z,\ A\ge z\), or the reverse pattern. Indeed the first condition implies \(B\ge z+d\), and the second implies \(A\le z-d\). Thus on the two intervals the two paths pay together at least \(4d\) in y variation. On the complementary boundary arcs of K, exchange of the ends makes their combined y variation at least the sum of the vertical gaps at the outer two stations by the triangle inequality, hence at least \(2d\). That would contradict \(2t_y<6d\). In view of the pair i,j, all stations with \(A\ge z\) precede all those with \(B\le z\). In particular \(s_H<s_F\).

Put \(C=\max(H,Y),\ E=\min(F,X),\ q=C-E\). The following is a lower bound for the total y variation:
\[
\begin{split}
 2t_y &\ge (H-X)+(H-F+d)+(H-F+d)+(Y-F)\\
      &\hspace{9mm}{}+|Y-X|+(H-F+2d)\\
      &=4d+4(H-F)+2(Y-X)_+\ \ge\ 4d+2q .                       \tag{2}
\end{split}
\]
The four initial terms count the rise on A to H, both descents from \(s_H\) to \(s_F\), and the rise on B from F to Y. The final two terms count the remaining arcs, one from Y to X, the other from \(A(s_F)\) to \(B(s_H)\) through \(A(1),B(0)\). The last inequality uses \(X\le H,\ Y\ge F\). In particular \(q<d\).

## 3. Nonnested short arcs

Use [the two-wall labels](../gate/slab-creases.md), §1. Both terminal events on I occur on the same material rim. Reflect y if necessary to make this the lower rim A. Orient I so \(s_H<s_F\) by reversing the longitudinal order if needed. Take \(X=A(0),\ Y=A(1)\), now on opposite vertical walls. Outside I, at its initial end the lower endpoint goes beyond the initial wall while B stays within the slab until it reaches the opposite wall. At the other end the analogous statement holds with walls interchanged. Between these exterior arms the two walls cut every ruling, and some ruling there is horizontal since one exists by Möbius exchange and every other station has horizontal span less than one.

Put \(C=H,\ E=\min(F,X),\ q=C-E\). We have
\[
\begin{split}
 2t_y \ \ge\ &(H-X)+2(H-F+d)+(Y-F+d)\\
             &{}+(H+d-Y)+(F-X)\\
      =\ &4d+2(H-F)+2(H-X)\ \ge\ 4d+2q.                       \tag{3}
\end{split}
\]
The first terms pay the A rise to H and both descents to \(s_F\), then count the signed rise from \(A(s_F)\) to Y. The last two terms count the signed rise from Y to \(B(s_H)\) through \(B(0)\), and the signed descent from F to X through \(B(1)\). Signed increments may be negative. Thus \(q<d\). Furthermore \(Y<E\). Indeed in (3) the final term can be increased by at least \(2(Y+d-F)\), since \(B(1)\ge Y+d\) and a rise during a signed descent costs twice the rise in extra variation. This gives
\[
                 2t_y\ge 6d+4(H-F)+2(Y-X).
\]
Consequently \(Y<X-2(H-F)\le F\) and \(Y<X\).

## 4. Separation in station order

In **both** cases every station with \(A\ge E\) precedes every station with \(B\le C\). Suppose there are \(P<Q\) with \(B(P)\le C,\ A(Q)\ge E\). Equality of stations is already impossible because \(q<d\). We obtain an extra variation of at least \(2(d-q)\) over (2) or (3), which is impossible.

* If \(P<s_H\) then the portion of B from the initial endpoint to P descends by at least \(X+d-C\ge d-q\). It lies on the arc counted by signed rise to \(B(s_H)\) in either (2) or (3).
* If \(Q>s_F\) then in (2) the A portion from Q to the final endpoint descends by at least \(E-Y+d\ge d-q\) on that same positively counted arc. In (3) instead use the B rise from F to \(B(Q)\ge E+d\), which is at least \(d-q\) on the arc counted by signed descent to X.
* Otherwise \(s_H\le P<Q\le s_F\). On the A descent counted between the two extrema there is a rise of at least \(E-(C-d)=d-q\) from P to Q.

Let \(s_-\) be the last station with \(A\ge E\), and \(s_+\) the first with \(B\le C\). Then \(s_-<s_+\), \(A(s_-)=E,\ B(s_+)=C\). The two endpoint positions at these events are less than one apart, since \(w^2+q^2<1\). They are on opposite material sides. There is therefore an actual crease c strictly between the two stations. Otherwise both positions lie on opposite sides of the same flat panel, at least one apart.

On the interval up to c, B stays strictly above C. From c onward A stays strictly below E. Choose \(h>C\) and \(e<E\) arbitrarily close, so that up to c every ruling on I crosses the horizontal plane of height h in its relative interior, and from c onward every such ruling crosses the plane of height e in its relative interior. These are **vertical planes in space over horizontal lines of the projection**. In the two-wall case keep \(Y<e\), and avoid the height of a chosen horizontal cross-slab ruling. Use the simple arcs of intersections in these two planes, joined by the portion of c from h to e. At the final end join the arc at e to the terminal event Y along the terminal ruling. In the single-wall case this terminal connector lies in \(e\le y<h\), since \(E\le Y\le C\). In the two-wall case it lies in \(y\le e\).

## 5. First exterior crease at the initial end

Move the initial connection to an actual crease, as follows. In local coordinates take the initial wall to be \(x=0\), with the slab on its positive side. At the beginning of I, A has position \((0,X)\) and B has abscissa \(b\in(0,w]\). Going backward into the short arc, the A and B paths both move left in the common panel until its preceding crease. This crease must occur within the short arc in the one-wall case since A has to return to the wall. In the two-wall case it must occur strictly before B reaches the opposite wall to the right. On this extension B remains strictly on the slab side of the initial wall by the short-arc description.

In coordinates with finite common rim slope m, the two lines of the panel are
\[
             y=X+mx,\qquad y=X+\sqrt{1+m^2}+mx .
\]
The positive sign follows from \(b<1\) and \(B(0)>X\). During the extension B remains strictly above h. For \(m\le0\) its height only increases. For \(m>0\) its height is at least \(X+1>h\) by \(C-X\le q<d\le1\) and our choice of h. The intersection of each extended ruling with the initial wall has height at least X, since it lies between the two parallel panel lines there.

Follow the arc in the h plane backward until it first meets the initial wall, or until the preceding actual crease. If A itself rises to h before the preceding crease, the wall point reaches h first since B stays strictly higher. If the h arc meets the wall there is no initial connector. Otherwise join it to the wall along that crease. This initial connector stays in \(e<y\le h\) because the wall height is at least X. The initial connector and c are disjoint in projection, both being actual creases. The one-wall case uses the wall arc for the remaining stations, completing the core. In the two-wall case use both wall arcs and the chosen horizontal ruling between them, as in [thin slab, §3](thin-slab.md). The whole curve traverses the station circle once with pauses confined to rulings, and is isotopic in the strip to a section.

If parallel contacts of projected creases are allowed, perform this construction after the [wall lift](squares.md). The strict inequalities on the portions up to c and after c persist for small offsets, with c the transverse middle segment in its shifted wall. The first extension also persists until the preceding wall, using its middle segment. Where the wall-intersection height was bounded below by X one needs only the strict bound greater than e. The exterior and terminal events are strictly away from the original crease endpoints, and the order of all stations relative to these creases persists. As usual the shifted wall segments of distinct actual creases are disjoint in projection. This justifies counting actual-crease disjointness also after preliminary trimming of endpoint contacts and resolution of parallel overlaps.

## 6. Straightening

Straighten the wall arc or arcs first in their own planes. The other strands are strictly inside the prescribed side except for the designated attachments. A wall arc can have any simple projected vertical interval connecting the two incident levels, after a tiny perturbation of the attachments to avoid equal levels. In the one-wall case both attachments are in \((e,h]\), with equality to h only when the initial connector was omitted. In the two-wall case the arms can extend outside the range \([e,h]\), but remain on the slab walls.

Next straighten the arcs in the h and e planes. In the **open** slab there are no competitors on either plane, except for the designated attachments. In the one-wall case take the open positive half-plane instead, with any opposite unused wall omitted. A straightening fixes the endpoints and stays in that open region except for the possible initial wall attachment. A small push toward the exterior of \([e,h]\) is available in the one-wall case. In the two-wall case the final terminal connector is below e, but meets that plane only at its own attachment. The horizontal cross-slab ruling has a different height. Thus one can use straight arcs with simple projections on each of the two levels. If projected ends at a level coincide, separate them a little within the plane and taper the changes along the incident segments. The actual lifted pieces are disjoint except at incidences. Changes can be taken arbitrarily small in space using ordinary PL arc isotopy, keeping nonincident strict separations, wall assignments and height inequalities. Coincident projected heights on a wall can similarly be separated in advance. All of these straightening arguments concern simple arcs in planes without interior punctures.

In the one-wall case all projected crossings are now between the final connector and the initial connector or c, hence at most two. In the two-wall case the final connector is below e, the initial connector and c are disjoint, and the extra horizontal segment between the walls can meet at most the latter two if its height is between e and h, or only the final connector if it is below e. In either case choose ordinary transverse general position by a sufficiently small change of the final straight connector or the horizontal segment, retaining the relevant strict disjointness and the placement of the horizontal segment strictly off both levels. At most two crossings give an unknot. This proves (1).

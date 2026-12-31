# Terminal panels of a nonoverlapping slab

Work in the strict width-one folded Möbius model with embedded lift, nontrivial core and pairwise disjoint closed projected creases. Use generic cuts away from the projected crease endpoints. Write \(K\) for the single physical boundary and \(t_y=\operatorname{Var}_K(y)/2\). No upper bound on length, diameter or variation is assumed.

For one or two good vertical cuts with long depths less than one, take the common active interval \(I\) and slab of width \(0<w<1\) in [two planes, §1](../slab/two-planes.md). Put \(d=\sqrt{1-w^2}\). In the case of **disjoint** y ranges of the two rims on \(I\), §§1, 3, 4 and 6 give
\[
                  \boxed{t_y>2+d}.
\]
The simpler argument in §§1–3 alone gives
\[
                 t_y>d+\sqrt{4-w^2}=d+\sqrt{3+d^2}>1+2d>3d.        \tag{1}
\]
In particular, together with the overlapping case of two planes, all these slabs satisfy \(t_y\ge3d\). The [one-wall hull test](../slab/slab.md) already forces overlapping ranges in the one-cut or nested case. Only the nonnested case needs proof here.

## 1. Force a low first exterior crease

Use the labels of [slab creases, §§1–4](slab-creases.md). On \(I\) both rims are in the slab \(0\le x\le w\). At both ends the same rim A reaches a wall and exits. The other rim B stays inside along each exterior arm until it reaches the opposite wall. On \(J\), consisting of \(I\) and its two exterior arms, the transverse vector has absolute x component below one. Reflect y so that B lies above A. On the complementary station interval \(D\) both walls cut every ruling. There is a horizontal ruling in the interior of \(D\) by Möbius sign reversal and the strict bound on \(J\). Reserve one such cross-slab segment \(c\) for the closing arc.

Use \(A,B\) also for the two heights. Let \(T=\max_I A<\min_I B\). On leaving \(I\) along either arm, both rims initially move in the same x direction, so there is a first actual crease strictly before B reaches the opposite wall. By [slab creases, §4](slab-creases.md), at one such first crease \(v\) we have \(S=B(v)\le T\). Indeed if both B heights were greater than \(T\), monotonicity in the adjacent panels would allow a single horizontal level just above \(T\) across \(I\) and both extensions. Stop each extension at its first wall contact with that level, or at its first actual crease and join to the wall along that crease. With the wall arcs and \(c\), straightening gives at most two crossings, both on \(c\).

Orient the traversal of \(I\) so this low arm is the final one and reflect x if needed so A leaves through \(x=0\) at height \(\xi\). Its initial contact is at \(x=w\) at height \(X\). Write \(x_{A(v)}=-a,\ x_{B(v)}=b\) with \(a>0,\ 0<b<w\). Both rims move to decreasing x through the final panel and B decreases in height from above \(T\) to \(S\le T\). Thus the finite rim slope \(m\) is positive. Put \(r=\sqrt{1+m^2}\). The rim lines are
\[
                A(x)=\xi+mx,\qquad B(x)=\xi+r+mx.
\]
The sign follows from unit perpendicular separation and B above A at the final contact, where the horizontal span is less than one. In particular
\[
                  Q=A(v)=\xi-ma,\qquad S=\xi+r+mb.
\]

Every A point of \(I\) in this panel has height at most \(S-(r-mw)\le S-d\), because \(r-mw\ge d\). Hence each station \(H\) attaining \(A(H)=T\) strictly precedes this panel. Its starting crease \(C\) is an actual crease strictly inside \(I\) after \(H\). In particular
\[
              A(C)=\xi+m x_{A(C)}<S,\qquad B(C)>T,\qquad
              P=B(H)\ge T+d .
\]

## 2. Terminal alternative

I claim
\[
                         T-X\ge1\quad\text{or}\quad X\le A(C).       \tag{2}
\]
Suppose both fail. Choose levels
\[
              T<q<\min(\min_I B,X+1),\qquad
              A(C)<p<\min(X,S),
\]
both avoiding the height of \(c\). Follow the section of the strip at height \(q\) from the initial end of \(I\) up to \(C\), join \(q\) to \(p\) on \(C\), then use the section at \(p\) in the last panel. The second section exists from \(C\) until the final wall and onward to \(v\) since A decreases from \(A(C)<p\) while B stays at least \(S>p\). Along that last extension stop at the first wall point with height \(p\) if one occurs, or at \(v\) with a connector along \(v\) to the wall. Its open connector lies below \(p\) because the wall height starts at \(\xi<p\).

At the initial end use the local inward coordinate \(u=w-x\). As in [two planes, §5](../slab/two-planes.md), the rim lines are \(X+Mu,\ X+\sqrt{1+M^2}+Mu\), for a finite slope \(M\). Traveling outward up to the first exterior crease \(U\), B stays strictly above \(q\). For \(M\le0\) its height only increases, and for \(M>0\) it is at least \(X+1>q\) since its inward coordinate remains positive. The point of the ruling on the wall has height at least \(X\) because it lies between the parallel panel lines there. Extend the \(q\) section backward until its first wall contact or until \(U\). In the latter case join to the wall along \(U\). This connector is wholly above \(p\), since \(X>p\). If A rises to \(q\) on this extension, the wall point reaches \(q\) first. No segment outside the slab is used.

The three possible connectors lie on distinct actual creases \(U,C,v\), hence are disjoint in projection. Complete the curve by the two wall arcs and \(c\). It traverses the station circle once in order with pauses on rulings. It is a core, as follows either by perturbing the pauses in disjoint strip collars or by straightening the proper arcs in the successive material rectangles. All wall pieces are in their respective vertical planes, with the other pieces in the open slab except at designated attachments.

Straighten the wall arcs first and then the two sections in the vertical planes over \(y=q,p\). In the open slab each such plane is free of all other strands except the prescribed attachments. This uses the strict lower bound \(X>p\) on the initial connector, the location of the final connector below \(p\), and the choice of levels off \(c\). Thus simple planar arcs can be straightened relative to their ends using the open slab, as in [two planes, §6](../slab/two-planes.md). Coinciding projected attachment positions may be separated slightly in their planes with changes tapered along the incident segments. Use small generic perturbations preserving all strict separations. A crossing can now occur only on \(c\). Between the levels it can meet only \(U,C\), below both levels only \(v\), above both neither. At most two crossings imply an unknot, contrary to hypothesis. This proves (2).

## 3. Charge the whole boundary

In cyclic order on the single boundary we have \(A(H)=T,\ A(v)=Q,\ B(H)=P,\ B(v)=S\). The arc \(E\) from \(B(v)\) back to \(A(H)\) contains the initial A contact \(X\) by Möbius exchange. Let \(R_E\) be its height range. The three other arcs cost together at least
\[
                 (T-Q)+(P-Q)+(P-S)=2(P-Q)+T-S.
\]
The arc \(E\) runs from \(S\le T\) to \(T\) and costs at least \(2R_E-(T-S)\). Consequently
\[
 \begin{split}
 t_y &\ge P-Q+R_E\\
     &\ge d+r+m(a+b)+(T-S)+(T-X).
 \end{split}                                                        \tag{3}
\]
By (2), \(T-X\ge\min(1,T-A(C))\ge\min(1,r-mw)\). Hence
\[
          t_y\ge d+m(a+b)+\min(1+r,2r-mw)>d+\sqrt{4-w^2}.
\]
Here \(1+r\ge2\) and \(2\sqrt{1+m^2}-mw\) is minimized at \(m=w/\sqrt{4-w^2}\), with minimum \(\sqrt{4-w^2}\). Strictness follows from \(m(a+b)>0\). Finally \(3+d^2-(1+d)^2=2(1-d)>0\), proving (1).

The constants pass with non-strict inequalities along converging sequences of strict models. The topological proof here assumes actual closed projected creases are disjoint. For models allowing contacts it requires an additional perturbation or wall-lift argument, as in two planes, §5. The strict alternatives in the contradiction proof persist under sufficiently small such displacements, but the metric identities are those of the unperturbed panels.

## 4. A single level forces an entire crossing of the last panel

Here is a stronger geometric version of (2). Assume \(T-X<1\) and let \(F\) denote the final flat panel between \(C\) and \(v\). For **every** horizontal closing ruling \(c\) in \(D\), let \(h\) be its height. Then the initial crease \(U\) crosses the two rim edges of \(F\) in their relative interiors, first the A edge and then the B edge as one goes up \(U\) from the initial wall. Both crossings are strictly in the slab, and their heights \(k,g\) satisfy
\[
               \xi<k<A(C)<S<g<h\le T.                           \tag{4}
\]
In particular the segment between these crossings is a gate of \(F\) contained in the projection of a different actual crease.

To prove it, take any \(q\) as in §2, avoiding \(h\). Use the same initial extension and follow the section at \(q\) up to \(C\). Now descend \(C\) all the way to \(A(C)\), then follow the actual A edge of \(F\) to its final wall point \((0,\xi)\). Denote this descending broken arc by \(R\). It is a graph over the y interval \([\xi,q]\), since \(m>0\). The wall arcs and \(c\) complete a core as before. Straighten only the wall arcs and the section at \(q\), with their incident ends fixed. The entire open part of \(R\) is below \(q\). No other strand in the open slab meets that plane except the prescribed attachments, so its straightening is available.

The initial connector on \(U\), if present, runs from \((w,z)\), with \(z\ge X\), up and to the left to \(q\), as the other end of the crease is inside the slab and above \(q\). It cannot meet \(C\), and can meet the positively sloped A leg at most once. Such a crossing is transverse and in the relative interiors, since \(U\) misses the ends of that leg by disjointness from \(C\) and strict positivity of its abscissa. The horizontal \(c\) can meet \(U\) and \(R\) at most once each. Thus all three crossings are required. In particular the initial connector exists and crosses the A leg at a point of height \(k\) strictly between \(\xi\) and \(A(C)\). As \(q\) can approach \(T\) from above, \(h\le T\), since at \(h>q\) both crossings on \(c\) are absent.

We must have \(h>k\). If \(h<k\), the crossing at \(k\) has consecutive occurrences on the traversed diagram, since along the subarc from its U occurrence up to \(q\) and back down \(R\) to its A occurrence both strands remain above \(c\). This is a removable loop on the projection sphere. If \(h=k\), perturb \(c\) slightly down with its two wall attachments, preserving the embedding, to give the same contradiction. The same small perturbation avoids a crossing at the corner of \(R\) in any of these tests.

After the crossing at \(k\), the U segment going up enters \(F\) strictly above its A edge. It cannot leave across \(C\) or \(v\), which are disjoint actual creases, or recross the straight A edge. Suppose the segment stayed in the closed panel up to the crossing with \(c\). Then \(U\) and \(F\) would have a constant relative layer order from \(k\) up to \(h\). Likewise \(c\) and \(F\) have constant relative order on the interval between \(c\cap U\) and \(c\cap R\), which is in \(F\) by convexity. Here the lifted chart of \(F\) is a single sheet and is disjoint in space from both of these remote material pieces. The orders at the three projected crossings would therefore be the transitive order of the three sheets at \(c\cap U\). A diagram of this form is descending after starting just before the highest of \(U,R,c\) and choosing the orientation so the middle one follows it. Thus it is trivial. If necessary lower the horizontal segment a little first, preserving \(h>k\), to avoid corner coincidences or equality at the first exit from \(F\). This perturbation is through embeddings by compact separation of the remote strands.

Consequently \(U\) exits \(F\) through the B rim at a height \(g<h\). The intersection is interior to that rim edge since \(U\) misses \(C,v\). This gives \(g>S\) by the positive rim slope. This proves (4) and also gives (2) directly, with \(X\le z<k<A(C)\). This alternative proof uses a boundary segment of the ribbon, which is harmless in the exact embedded model. One may push the section slightly into the material interior after choosing the diagram if desired.

Write \(x_0,x_1\) for the abscissae at \(k,g\), and \(n>0\) for the absolute slope of \(U\). Then
\[
       b<x_1<x_0<x_{A(C)}<w,\qquad
       x_0-x_1=\frac{r}{m+n},\qquad
       T-\xi\ge h-\xi>r+m x_1 .
\]
For instance the middle identity follows by subtracting the equations at the intersections of \(y=z+n(w-x)\) with the two parallel rim lines. It implies \(n>r/w-m\). Since \(E\) in §3 passes in order through \(S,h,X,T\), its variation is at least \((h-S)+(h-X)+(T-X)\), using \(h>k>X\). Thus (3) admits the extra term \(h-S\) on its last line in this branch. These inequalities record dependence on the actual room left on the first crease and at the closing ruling.

## 5. Local checks and limiting examples

The numerical minimization in §3 alone cannot be uniformly improved by replacing its minimum by a larger value. For fixed \(0<w<1\), equality in the relaxed scalar problem requires
\[
       m_*=\frac{w}{\sqrt{4-w^2}},\quad r_*=\frac2{\sqrt{4-w^2}},
       \quad \gamma_*=r_*-m_*w=\frac{2-w^2}{\sqrt{4-w^2}}.
\]
Both \(d<\gamma_*<1\) follow by squaring. The minimizer is unique, since the second derivative of \(2\sqrt{1+m^2}-mw\) is positive and the other branch costs at least two. Near equality at fixed \(w\), the inequalities above require \(a,b\to0,\ x_{A(C)}\to w,\ T-X\to\gamma_*,\ S,h,g\to T,\ k\to T-\gamma_*\), with \(x_0\to w,\ x_1\to0\), and \(P-T\to d\). In particular the projected gate of \(F\) on \(U\) tends, after setting \(\xi=0\), to the diagonal from \((w,m_*w)\) to \((0,r_*)\). Its length is \(\sqrt{w^2+\gamma_*^2}=r_*\), so the unit gate test is satisfied even at this extreme. The triangle it bounds with the vertical limiting \(v\) and the A rim has equal sides \(r_*,r_*\), base \(r_*w=2m_*\) and altitude one to that base. This is a check on the relaxed local expressions only. It does not supply a global folded ribbon realizing them.

As \(w\uparrow1\) the last triangle becomes equilateral of altitude one, with \(m_*\to1/\sqrt3\), \(r_*\to2/\sqrt3\). As \(w\downarrow0\), (1) tends to \(t_y\ge3\). For the equilateral nine-fold Möbius limit, the single boundary runs around the equilateral triangle three times. Indeed there are nine moving rim edges of side length \(2/\sqrt3\) in the full boundary and the other edges have collapsed. Thus in every direction \(t_y=3W_y\ge3\), and every transverse line meeting the interior of the triangle has six boundary intersections counted with multiplicity. There is no generic two-crossing line through its interior. In particular that configuration gives no violation of (1) and cannot be used to claim sharpness of the two-cut theorem. The one-traversal equilateral geometry has only two such crossings but is excluded by the nontrivial-core hypothesis. The bound \(d+\sqrt{3+d^2}\) increases to three on the indicated range and the overlap estimate \(3d\) has the same endpoint, with distinct near-endpoint corrections. Neither estimate asserts a strict gap in that limit.

## 6. The panel containing the horizontal closing ruling removes the scalar extremizer

In fact a second panel comparison forces
\[
                   T-X\ge1,\qquad t_y>d+2.                       \tag{5}
\]
This supersedes the disjoint-range constant in (1). The preceding local extremizer ignores the panel containing \(c\).

Suppose \(T-X<1\), so §4 applies. Since \(c\) crosses the actual crease \(U\), it is not itself an actual crease. Let \(G\) be its flat panel. Its full horizontal ruling has endpoints \((s,h),(t,h)\), with
\[
                        w-1<s<0<w<t<1 .
\]
These are the two strict long-depth bounds. The point \(c\cap U\) is in the interior of \(G\). Neither bounding crease of \(G\) can be \(U\), since the interpolated ruling through an interior station of a flat panel cannot intersect either of its bounding creases in the interior of that panel.

Consider the point \(Z\) at height \(g\) where \(U\) exits the B rim of \(F\). I claim \(Z\) is outside the closed projection of \(G\). Otherwise three order comparisons hold simultaneously.

* The U versus F order at the lower crossing at \(k\) propagates to \(Z\) along the projected U segment in \(F\).
* The U versus G order at \(c\cap U\) propagates to \(Z\) along the projected U segment in \(G\).
* The F versus G order at \(c\cap R\) propagates to \(Z\) along the straight interval joining those two points in both convex panels. Here \(h>g>S>A(C)\), so \(c\cap R\) is on \(C\).

The three orders would then be transitive at \(Z\), giving a descending diagram as in §4. For the last propagation, even if \(F,G\) are consecutive in the material they can agree in space only along their shared bounding crease. Neither endpoint of the indicated interval lies on such a crease. At \(Z\) this follows from disjointness of \(U\) from the actual bounding creases. At \(c\cap R\) it follows since the point is interior to \(G\). An interval between these points cannot meet a supporting edge of the convex panels in its relative interior unless both ends lie on it. The same observations exclude a material identification in either of the first two propagations. Thus the order comparison is legitimate for closed panels.

Descending along \(U\) from \(c\cap U\) to \(Z\), one must therefore leave \(G\) through a rim edge at a height \(z'\) with \(g<z'<h\), since crossing either actual bounding crease is impossible. Put
\[
             \delta=h-z',\qquad \lambda=x_0-x_1=\frac r{m+n}.
\]
The exit abscissa \(x'\) satisfies
\[
             0<\delta/n<x'<x_1,\qquad w-x'>\lambda .
\]
Indeed the abscissa on U increases by \(\delta/n\) on descending from \(h\) to \(z'\), and \(x_0<w\). Also
\[
                       1>T-X>\delta+n\lambda,                    \tag{6}
\]
since \(h\le T,\ k>X,\ g-k=n\lambda\). Now compare points on the two opposite rim lines of \(G\), at distance at least one.

* If the exit is on the rim through \((t,h)\), compare it with \((s,h)\). Then \(0<x'-s<1-(w-x')<1-\lambda\), giving \(\delta^2>1-(1-\lambda)^2\ge\lambda^2\) since \(0<\lambda<1\). Thus \(\delta+n\lambda>(n+1)r/(m+n)>1\), using \(r>m\) and \(r\ge1\).
* If the exit is on the rim through \((s,h)\), compare it with \((t,h)\). Then \(0<t-x'<1-\delta/n\), giving \(\delta^2>1-(1-\delta/n)^2\), or \(\delta>2n/(1+n^2)\). Since \(\delta/n<x'<1\), this requires \(n>1\). But \(\lambda\ge1/\sqrt{1+n^2}\) by Cauchy–Schwarz applied to \(m+n\). Hence
\[
             \delta+n\lambda>\frac{2n}{1+n^2}+
                         \frac{n}{\sqrt{1+n^2}}>1.
\]
The final inequality follows from \(2n/(1+n^2)>1/n\) for \(n>1\) and \(n/\sqrt{1+n^2}>n/(n+1)\).

Both cases contradict (6), proving \(T-X\ge1\). Now (3) gives \(t_y\ge d+r+m(a+b)+(T-S)+1>d+2\). This improved bound still tends to three as \(w\downarrow0\), and stays at most three throughout, consistent with the nine-fold equilateral check of §5.

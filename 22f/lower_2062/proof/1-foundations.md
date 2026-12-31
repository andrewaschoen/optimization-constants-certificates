# Foundations

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## FRAME

Let \(f\) be the smooth isometric embedding on the quotient of the Euclidean strip of width one by \((x,y)\mapsto(x+L,-y)\). The characteristic construction is needed only in its interior before the positive trim.

Write \(f\) also for the invariant lift. Set
\[
 T=f_x,\qquad U=f_y,\qquad N=T\times U,\qquad
 k=N\cdot f_{xx},\quad j=N\cdot f_{xy},\quad b=N\cdot f_{yy}.
\]
All second derivatives are normal by differentiation of the constant first fundamental form. Hence
\[
 T_x=kN,\quad T_y=U_x=jN,\quad U_y=bN,\qquad
 N_x=-kT-jU,\quad N_y=-jT-bU .
\]
Equating mixed derivatives gives \(kb=j^2,\ k_y=j_x,\ j_y=b_x\). Somewhere on \(y=0\) one has \(k\ne0\), since otherwise the periodic unit-speed curve \(s\mapsto f(s,0)\) would be straight. Work near such a point.

Where \(k\ne0\) define \(q=-j/k\) and \(D=\partial_y+q\partial_x\). Substituting \(j=-qk,\ b=q^2 k\) into the two differential identities gives
\[
 Dq=0,\qquad Dk=-q_x k,\qquad D(q_x)=-q_x^2 .
\]
The last equation follows by differentiating the first in \(x\). Put \(q_0(s)=q(s,0)\). Starting at \((s,0)\) with \(k(s,0)\ne0\), the integral curve is the straight line \(x=s+q_0(s)y\). Along it,
\[
 q_x=\frac{q_0'(s)}{1+q_0'(s)y},\qquad
 k=\frac{k(s,0)}{1+q_0'(s)y}.
\]
These formulas initially hold on the maximal connected interval of the line containing \(y=0\) where \(k\ne0\). Neither termination at an interior point nor a zero denominator at an edge is possible. Indeed \(k\) is bounded by smoothness on the compact segment, and any finite nonzero denominator at a limiting point gives nonzero \(k\) there. The formulas therefore reach both edges with
\[
 1+q_0'(s)y>0\quad(-1/2\le y\le1/2).
\]
Since \(DT=DU=DN=0\), with \(C(s)=f(s,0)\) and the subscript 0 denoting restriction to the core, we have
\[
 f(s+q_0(s)y,y)=C(s)+y\big(q_0(s)T_0(s)+U_0(s)\big).
 \tag{1}
\]

## RULINGS

### Construction

Use the invariant lift on the unit-width universal strip. Use the notation and differential equations of FRAME. At a point with nonzero second fundamental form the kernel cannot be horizontal. To see this, suppose the horizontal vector lies in the kernel, so b is nonzero there. Interchange x and y in that proof and follow the line in the kernel. The slope is zero along the entire horizontal line, because it is constant along its characteristics. The coefficient b along the line has the form b₀/(1+cx) with displacement x measured from the initial point and a constant c. Continuation cannot end at a finite x within the universal strip, as in FRAME. A zero denominator would contradict local boundedness of the smooth second fundamental form. Thus the whole line maps to a straight unit-speed line, contradicting the horizontal period 2L. The same proof works at an interior point of any such horizontal line. Only interior points are needed.

Consequently, whenever the second fundamental form is nonzero at an interior point, k is nonzero there. The characteristic through it extends as a straight line across the entire width with the frame constant, and meets the core at a point where k is nonzero. The continuation argument centered at the interior point is identical to the one centered at the core in FRAME. Conversely, for every core label s in the open nonempty set D where k is nonzero, the full ruling is
\[
 (s+q(s)y,y),\qquad q(s)=-j(s,0)/k(s,0).
\]
Two distinct such labels give disjoint lines inside the strip, as each point on a ruling has a unique kernel direction and a line of that direction meets the core once. Therefore
\[
 |q(t)-q(s)|\le 2|t-s|\quad(s,t\in D).
\]
This follows by looking at the ordinate of a potential intersection. Extend q continuously to the closure of D, then linearly on every complementary interval. All intervals are bounded since D is nonempty and L-periodic. The resulting function is globally 2-Lipschitz and q(s+L)=−q(s). For every |y|<1/2 the map from s to s+q(s)y is a strictly increasing bijection of the line, with lower Lipschitz constant 1−2|y|. At a label outside D every interior point of the corresponding line is flat. Otherwise its nonflat characteristic would have a label in D, contradicting this bijection. The frame is constant on these lines as well, since its derivatives vanish at every interior point there. Continuity supplies the edge values. The formulas give a continuous family of straight segments that cover the band, and a genuine foliation with disjoint endpoints on any closed narrower strip. The construction uses no assumptions about how many flat patches occur or how the bent regions approach the edges.

### T-pattern

Write m(s) for the midpoint and u(s) for the oriented unit vector of each such segment, so m(s+L)=m(s) and u(s+L)=−u(s). Consider pairs (s,t) with s<t<s+L, modulo common shifts by L. Collapse each of the two boundary circles of this open cylinder in its end compactification to one point. This gives a sphere. The continuous map
\[
 F(s,t)=\big(u(s)\cdot u(t),\ (m(s)-m(t))\cdot(u(s)\times u(t))\big)
\]
has pole values (1,0) and (−1,0) and changes sign under the involution (s,t)↦(t,s+L). If it omitted zero, any path between the poles would have a signed change of argument equal to a fixed odd multiple of π, independent of the path by simple connectivity. Reversing the involute path negates this number, a contradiction. Its zero gives the two coplanar perpendicular supporting lines. On the trimmed band the corresponding closed segments are disjoint by injectivity and the preceding foliation. At least one of the two segments lies entirely in one open ray at the intersection of the two supporting lines, as required in the wedge proof.

## LOWER185

### 1. The topological criterion

Suppose the embedded band \(S\), with boundary \(K\), is covered by straight segments in \(S\) joining boundary points, one through each interior point. Let three vertical half-planes about a common vertical axis divide space into three closed convex wedges whose angles are strictly between 0 and \(\pi\). Suppose \(K\) misses the axis and meets each half-plane once transversely. Suppose further that for every wedge there is a properly embedded crosscut of \(S\), disjoint from this closed wedge, cutting the band open to a disk. These three crosscuts can differ. Then \(K\) is unknotted.

Indeed, a sufficiently small generic common horizontal translation preserves the stated conditions by compactness and transversality. It makes the face planes and the vertical axis transverse to the interior of \(S\), by Sard applied to the corresponding projections. Fix a wedge \(W\). The part \(J=K\cap W\) is a single arc. The intersection \(S\cap\partial W\) is a compact 1-manifold with corners at the axis, because horizontal projection is a local diffeomorphism at each point of the axis on \(S\). There are precisely two endpoints, the endpoints of \(J\). Thus an embedded arc \(G\) in this intersection joins them, with interior off \(K\). Additional circles cause no problem.

Cutting along the missed crosscut puts \(J\) on the rim of a disk and \(G\) as a proper arc in it. The two arcs bound a subdisk whose rim avoids this cut. Its projection back into \(S\) is an embedded disk \(D\) with interior in the interior of \(S\). For any point of its interior, follow a straight segment of the covering in both directions until first hitting the disk boundary, which must happen at latest on reaching \(K\). Convexity puts the point in \(W\). An interior contact with a face plane is then impossible by transversality. This proves \(J\) boundary-parallel inside the wedge.

Intersect the wedges with a large box enclosing \(S\) in its interior. Each resulting convex ball contains a boundary-parallel proper tame arc, isotopic relative to the whole boundary of the ball to the chord with the same endpoints. To see this, push across the spanning disk to an inward parallel copy of its boundary arc. Any two simple boundary arcs on a sphere joining the same two marked points are isotopic fixing the points. Realize this isotopy in an interior collar, tapering to the endpoints, then reverse the disk push for the chord. The open chord is in the interior since its endpoints are on different faces away from the axis. The isotopies glue, giving an embedded triangle. This proves the criterion.

### 2. A T-pattern and a common slack

The only special input about developable surfaces is [R. E. Schwartz, *The Optimal Paper Moebius Band*, Proposition 2.2 and Lemma 1.3, §§2.1–2.3](https://arxiv.org/pdf/2308.12641). In precisely this smooth embedding class he gives a foliation by straight bends and two disjoint bends on intersecting perpendicular lines. Their preimages cross the full width. Choose one bend so that the other lies entirely on one open ray from the intersection point. This is possible since the two closed bends are disjoint.

In their plane take the first bend to be the segment \(AB\), with \(A=(-x,0)\), \(B=(y,0)\), \(x+y=a\), allowing signed coordinates initially. Let \(C=(0,H)\), \(D=(0,v)\) be the far and near endpoints of the second bend. Thus \(H\ge1+v\), \(v>0\). Vertical means perpendicular to this plane. Set \(b=|AC|, c=|BC|\).

Cut along \(AB\). In the developed strip the top edge goes from \(A\) via \(C\) to \(B\), and the bottom goes from \(B\) via \(D\) to \(A\). The reversed gluing makes the trapezoid symmetric. If \(t\) is the signed extension of the top beyond the bottom at each end, and \(p,q\) are the boundary lengths along \(AC,CB\), respectively, then
\[
 a^2=1+t^2,\quad h= L-t\ge a,\qquad
 p=(L+t)/2+\delta\ge b,\qquad q=(L+t)/2-\delta\ge c .
\]
Here \(h\) is the length along \(ADB\). The other sides have crosscuts joining the same endpoints, the images of the two straight diagonals from \(C\) to the bottom corners. Their lengths are
\[
 g_b=\sqrt{1+(L-p)^2},\qquad g_c=\sqrt{1+(L-q)^2}.
\]
These are valid cutting arcs. Indeed \(|t|<L\) since \(h\ge a\) and \(L+t>0\), while \(0<p,q<L+t<2L\). Each diagonal has absolute horizontal displacement less than \(L\) and its successive deck translates are disjoint and bound fundamental disks.

By the planar triangle inequality,
\[
 L+t\ge b+c\ge\sqrt{4H^2+a^2}>\sqrt{5+t^2}.
\]
Together with \(h\ge a\), this implies
\[
 t_0:=\frac{5-L^2}{2L}<t\le\frac{L^2-1}{2L},\qquad L>\sqrt3 .
\]

## STRETCH

Take a rational length \(L\in[2,2.20]\), and put
\[
 t_0=\frac{5-L^2}{2L},\qquad T=\frac{L^2-1}{2L},\qquad a=\sqrt{1+t^2},\quad h=L-t .
\]
We require \(t_0\le t\le T\), so \(0<t<.875\). As in [COVER](3-variation.md#cover) let
\[
 \begin{gathered}
 x,y=a/2\pm\omega,\quad p,q=(L+t)/2\pm\delta,\quad r=p-t,\quad l=r+\beta,\quad l_-=h-l,\\
 f=(L+t)\delta-a\omega,\qquad j=h\delta+a\omega,\qquad
 2L\delta=f+j,\quad 2La\omega=(L+t)j-h f .
 \end{gathered}
\]
The four excesses are \(F,G=F_0+C_0\pm f,\ J,J_-=J_0+C_0\pm j\) with
\[
 F_0=(L^2+2Lt-5)/4,\quad J_0=(L^2-2Lt-1)/4,\quad C_0=\delta^2-\omega^2-E,\quad E=H^2-1.
\]
The diameter bound gives \(x,y\le T\), so \(x,y>.125,\ |\omega|<.375\), and \(p,q\ge1\) implies \(p-t,q-t>0\). The two triangle inequalities \(L+t\ge\sqrt{a^2+4H^2}\) and \(h\ge\sqrt{a^2+4E}\), the second from the two diagonal excesses, give
\(E\le\min(F_0,J_0)\le (L^2-3)/4\le .46\). Hence \(|\beta|<1,\ 0\le v<.22\).
Also
\[
 2L|\delta|\le |f|+|j|\le (L^2-3)/2+2\delta^2 ,
\]
so \(|\delta|\le (L-\sqrt3)/2<.234\), excluding the larger root by \(p,q\ge1\). Each of \(|f|,|j|\) is at most \(.92+.234^2<1\); \(F,G,J,J_-<2\). The lower-side excess condition for the reverse product in STEP is tested directly in the program. Every \(AC,BC\) diagonal is a proper cut since \(p,q>0\), \(p,q<L\) (use \(p,q\le L+t-1<L\)) and the displacement to the opposite edge is \(L-p\) or \(L-q\). All matched rulings are cuts. The positive denominators and \(H-mx>0\) for \(m\le1\) used in DUAL are preserved. The cut test beyond \(w=d\) uses the checked height condition of COVER, independent of the extra length-2 simplification in VARIATION-REVIEW.

## LORENTZ

Use the T labels of PAIRED. This strengthens the variance comparison by removing the squared ruling length. The argument also works on every subinterval of an arbitrary strip, without reference to a T. We always take the trim guaranteeing disjoint labels at both edges.

In the development let the upper arc \(P(u)\) run from \(A=P(0)\) to \(C=P(p)\) in arclength \(u\). Let \(E\) be any point of the other boundary line at longitudinal coordinate \(\tau\) relative to \(A\) (on \(BD\), \(\tau=t+s\)). Put
\[
 D_1=1+\tau^2-|E-A|^2,\quad D_2=1+(p-\tau)^2-|E-C|^2,\qquad F=p^2-|C-A|^2.
\]
Then \(F,D_1,D_2\ge0\) by the paths in the development. If \(E\) is on a full straight ruling with opposite endpoint on the upper arc, and \(F\le4\), then
\[
                         D_1 D_2\le F.                         \tag{1}
\]
One can reverse the roles of the upper and lower arcs, or use different endpoints of the given upper arc that still bracket the mate.

### 1. Proof

Translate \(A\) to zero and let \(c=C-A,\ z=E-A\). The closed set
\[
  \mathcal D=\{(U,u): |U|\le u,\ |U-c|\le p-u\}
\]
contains the mate at its correct time. Thus the maximum over \(\mathcal D\) of \(h=|U-z|^2-(u-\tau)^2-1\) is nonnegative. At the two vertices the values are \(-D_1,-D_2\). If either is zero we are done. If \(F=0\) the set is a single null segment, with \(h\) affine. Otherwise the maximum is on the boundary by convexity in \(U\) at fixed \(u\). On either cone face follow a generator from its vertex out to the first intersection with the other face. The intersection exists and is unique since \(p>|c|\). Along this segment \(h\) is again affine because the generator has unit spatial speed. It follows that there is a nonnegative value where both inequalities are equalities.

On that rim \(2pu=F+2c\cdot U\). The spatial locus is the ellipsoid with foci \(0,c\) and focal sum \(p\). Its center is \(c/2\) and its squared semiaxis matrix is \((F I+cc^{\mathsf T})/4\). Put \(Z=z-\tau c/p\). The maximum of \(h=-D_1+2\tau u-2z\cdot U\) there is
\[
 \frac{F-D_1-D_2}{2}+\sqrt{F|Z|^2+(c\cdot Z)^2}.
\]
Indeed \(2c\cdot z=2p\tau-F-D_1+D_2\). The radicand is \(F(1-D_1)+(F+D_1-D_2)^2/4\), so its difference from \((D_1+D_2-F)^2/4\) is \(F-D_1D_2\). This proves (1) if \(D_1+D_2\ge F\). Otherwise \(D_1D_2\le F^2/4\le F\).

### 2. Additional order information

For the two entire arcs in common longitudinal coordinates write
\[
 K(u,\tau)=1+(u-\tau)^2-|P(u)-E(\tau)|^2\ge0 .
\]
Then \(K_{u\tau}=-|P'(u)-E'(\tau)|^2\le0\). Both first derivatives vanish on each matched pair, using the complete boundary lifts. Thus for each fixed \(u\), the function of \(\tau\) is nonincreasing up to the matching time and nondecreasing afterward. In fact, denoting the increasing matching function by \(m\), for \(\tau\ge m(u)\),
\[
 K(u,\tau)=\int_{m(u)}^\tau\int_u^{m^{-1}(r)}|P'(w)-E'(r)|^2\,dw\,dr .
\]
For \(\tau\le m(u)\) reverse both integration directions. This verifies monotonicity directly even at flat patches. In particular \(D_1(s)\) increases weakly along \(BD\) and \(D_2(s)\) decreases weakly. The paired tangents agree, so the integrand is zero on the graph of \(m\). Also \(F=\int_0^p\int_0^u |P'(w)-P'(u)|^2\,dw\,du\).

### 3. The equal-height cut, with the full mixed term

Suppose a fixed unit spatial direction \(n\) assigns heights \(d,0\) to \(A,C\), and the paired points \(E,P\) have equal height \(w\in[0,d]\). For \(F\le4\) one has
\[
 \boxed{\qquad (wD_1+(d-w)D_2)^2+F D_1D_2
                \le F^2+4w(d-w)F .\qquad}                         \tag{2}
\]
In particular for \(w>0\),
\[
 D_1/2\le\sqrt{(d-w)F/w+F^2/(4w^2)}.
\]
This removes the full ruling-length factor from PAIRED (2), including the improvement of CENTRAL §7. It uses no inequality between \(D_i\) and 2.

**Proof.** Replace \(E\) by \(E+\epsilon n\) at the same time, and the squared width by \(1+\epsilon^2\). The matched pair still attains that squared width plus its squared time displacement since \(n\cdot(P-E)=0\). The two deficits become \(D_1+2(d-w)\epsilon,\ D_2-2w\epsilon\). If these are both nonnegative, the argument of §1 after rescaling all lengths by \(1/\sqrt{1+\epsilon^2}\) gives
\[
 (D_1+2(d-w)\epsilon)(D_2-2w\epsilon)\le(1+\epsilon^2)F.
\]
If either is negative, their product is nonpositive since the linear coefficients have opposite weak signs, so the same inequality holds. Thus this quadratic inequality holds on the whole real line. The discriminant test gives
\[
 (wD_1-(d-w)D_2)^2\le (F+4w(d-w))(F-D_1D_2),
\]
equivalent to (2). The case \(F+4w(d-w)=0\) follows by the same argument since the remaining linear coefficient must vanish.

## CORE

### 1. Coordinates and what linking identifies

Use the [foliation construction](1-foundations.md#rulings) and frame equations. We can take a positive trim when using disjointness at the endpoints. Any strict length inequality survives a sufficiently small trim followed by rescaling, and core and boundary keep their knot and link types. On the universal cover write
\[
 C(s)=f(s,0),\quad T=C',\quad U=f_y(s,0),\qquad
 W(s)=q(s)T(s)+U(s),\quad A(s)=C(s)+W(s)/2,\quad B(s)=C(s)-W(s)/2 .
\]
Then \(T,C\) are periodic of period \(L\), and \(U,W,q\) antiperiodic. \(A\) traces the boundary once on \([0,2L]\) and \(B(s)=A(s+L)\). The ruling is \(C(s)+uW(s)\) for \(|u|\le1/2\). Its length is \(a(s)=\sqrt{1+q(s)^2}\). All derivatives of the slope below are almost everywhere. The field is Lipschitz, with \(\operatorname{Lip}(q)\le2\), strictly less than two on a positive trim normalized to unit width. The key identities are
\[
 W'=q'T,\qquad A'=(1+q'/2)T,\qquad B'=(1-q'/2)T,\qquad |A'|+|B'|=2 . \tag{1}
\]
Indeed \(qT'+U'=0\) from the null direction, including flat points. In particular all three curves have parallel tangents at matched labels. Once normalized, \(w=W/a\) satisfies
\[
 w'=\frac{q'}{1+q^2}\frac{T-qU}{a},\qquad
 \int_0^L |w'|\,ds\le 2L.                                           \tag{2}
\]

Write \(k=\operatorname{lk}(C,\partial S)\), with the boundary oriented in the increasing material direction. In a zero-linking normal framing about the **actual** core the edge is the \((2,k)\) cable, with \(k\) odd. To see this, contract the width, write the two nearby strands as normal sections in a tubular neighborhood, and straighten to \(\pm\epsilon U\) within the normal disks. The longitudinal projection is locally increasing for small \(\epsilon\), and the two normal coordinates differ by \(2\epsilon U+O(\epsilon^2)\), so the straightening preserves disjointness. The double traversal has meridional degree \(k\), since the longitude links zero times. Over one circuit the angle changes by an odd multiple of \(\pi\), owing to the sign switch. Linear interpolation of its angle lift gives the cable. Compare SMOOTHING §5.3.

If the core is unknotted, \(|k|=1\) gives the unknot, \(|k|=3\) a trefoil, and larger \(|k|\) give the corresponding two-strand torus knots, allowing mirror images. For a knotted core, even \(k=\pm1\) gives a nontrivial satellite. One way to justify the last statement is to take the boundary torus of the core tube. Its exterior is the exterior of the nontrivial companion and has no compressing disk. In the tube any compressing disk would be a meridian disk and has algebraic intersection of magnitude two with the cable. Thus this torus is incompressible in the cable complement. An unknot exterior is a solid torus and has no incompressible torus, by the loop theorem and the impossibility of injecting \(\mathbb Z^2\) in \(\mathbb Z\). The exterior assertion about the companion follows directly as well. An exterior compressing disk must have zero-linking primitive boundary, hence longitudinal slope. Joining it to the parallel annulus in the tube would give a spanning disk for the companion.

## LOCAL-SPHERE

Let \(S\) be a positive trim as in [RULINGS](1-foundations.md#rulings), \(K=\partial S\), and let a compact convex ball \(B_0\) cut out one nontrivial proper strand \(J\) of \(K\) with just two transverse crossings, both in smooth patches of the boundary. Assume a ruling \(AB\) has both ends outside the ball and that the arc of \(K\) from \(A\) to \(B\) in one of the two orders is disjoint from the ball. In other words \(J\) is in the interior of the complementary half of the edge, where halves are measured by ruling labels. Then the core is unknotted. There is also a direct winding test for its link with the boundary.

Indeed, by the convex disk argument of [LOWER185](1-foundations.md#lower185), or by [STEP §1](2-rays.md#step), every full ruling must meet \(B_0\). Enlarge by a small positive amount and approximate from outside by a smooth convex ball \(B\). For polyhedral balls one may round the vertices and edges away from the strand endpoints, with a small outward translation of the faces and preserving the same proper isotopy class. The disjoint exterior arc is compact and stays outside. Every ruling now intersects the interior of \(B\).

Use notation \(C,W,A(s)=C(s)+W(s)/2\) of [CORE](1-foundations.md#core), with the exterior half \(0\le s\le L\) from \(A\) to \(B\) (the letter \(B\) here at the endpoint denotes the endpoint of the ruling). From each such endpoint take the first hit \(H(s)\) of the ruling with the ball. It is an interior transverse hit, continuous, and varies along a simple regular arc on the sphere by disjointness and the transverse intersection with \(S\). The ends are the two hits on the same seam segment \(AB\), and its intervening chord closes the arc to a core representative. The union is unknotted since a simple sphere arc joined by an interior chord is unknotted. Its isotopy to the material core is given by smoothing the jump of a graph across the transverse seam as in [CORE §4](1-foundations.md#core).

Project \(H\) along the seam to the normal plane, with the seam as origin. There are no interior zeroes by convexity and disjointness. Let \(\Delta\) be its lifted net angular change with limiting rays included. Then
\[
                  |\operatorname{lk}(C,K)|=|\Delta|/\pi .
\]
Indeed the center of radial normalization in COLLAPSE-TOPOLOGY §3 can be the midpoint of this chord in the smooth convex body. Every ray from there hits the sphere transversely at a smooth positive radius, and radial normalization still preserves the azimuth. The constant plane along the seam and the orientation of the common projected tangents of the two ends follow by exactly the same positive-factor argument. Thus if \(K\) is knotted one must have \(|\Delta|\ge3\pi\).

## COLLAPSE-TOPOLOGY

Take the arc \(J=H([s_0,s_0+L])\), starting at \(p_+=H_+(s_0)\) and ending at \(p_-=H_-(s_0)\). It is simple by disjointness of the rulings. Close it by the straight chord \(D_*=[p_-,p_+]\) on the seam ruling. This is an alternative core of the strip. In material coordinates the curve follows a continuous graph throughout one circuit and fills its jump at the seam by one segment. As in CORE §4 it can be isotoped to the material core. It is also an unknot, since a simple sphere arc with its ends joined by an interior chord is unknotted. For example isotope the sphere arc relative to its endpoints to a circular arc in a plane containing the chord, using a collar of the sphere and small endpoint neighborhoods. The framing calculation below gives a direct disk as well.

Project parallel to \(w(s_0)\) onto its perpendicular plane and use the projection of the seam line as origin. The interior of the projected \(J\) misses the origin, because the sphere has only the two seam hits on that line. The path has limiting directions at these ends equal to \(p,-p\), respectively, for a unit vector \(p\) in the projection plane. In fact both oriented projected **tangents** are positive multiples of \(\operatorname{proj}T(s_0)\). This follows by differentiating the sphere hit \(C+uW\). The derivative modulo \(W\) is \((1+u q')T\), with positive coefficient for an interior hit. For a Lipschitz \(q\) use the integrated identity (1) of CORE or the tangent of the smooth transverse intersection with the sphere. The oriented tangent after removing the positive speed factor is
\[
 T-\frac{(H-P)\cdot T}{(H-P)\cdot W}\,W .
\]
This formula is continuous and nonzero. At all points of the seam chord the tangent plane of the band is the same, spanned by \(T(s_0),W(s_0)\).

**Framing lemma.** Let \(\Delta\) be the net lifted angular change of this projected sphere arc on its open parameter interval, including the limiting directions. Then
\[
 |\operatorname{lk}(C,\partial S)|=|\Delta|/\pi .                 \tag{5}
\]
In particular \(\Delta\) is an odd multiple of \(\pi\). The formula uses the constant tangent plane on the seam and outward transversality along the sphere arc. It does not apply to an arbitrary framed unknot of this shape.

Here is a proof. Normalize coordinates so the chord is a vertical diameter and the sphere is the unit sphere. For a noncentral chord first take the chord midpoint as origin and rescale each radial ray by the reciprocal of its distance to the sphere. This preserves transverse azimuth exactly. Use a smooth radial interpolation near the midpoint to avoid a singularity there, keeping the radial scale constant close to the midpoint. In detail choose a common initial scale less than the minimum reciprocal radius, and interpolate monotonically to the desired scale before the least sphere radius. Radial distance is then strictly increasing. Along the vertical axis the derivative on the transverse quotient is a positive scalar. Thus the constant vertical plane along the chord is preserved, and the band remains transverse to the sphere along the arc.

Along \(J\) the band tangent plane has the tangent of \(J\) and a transverse vector pointing out of the ball. Homotope the latter vector to the outward sphere normal by convex interpolation. This is a homotopy of planes through the tangent line, fixing the endpoint planes since the normal there is the chord direction. At the chord retain the original constant vertical plane. These plane data compute the normal line framing of the strip about this core. Corners cause no extra rotation because the two limiting planes agree. More explicitly one may straighten \(J\) radially in small polar caps, take the plane data constant there and around the adjacent chord ends by the preceding homotopy, and round the corners in these common planes. Equivalently, actual small roundings on the smooth band have planes uniformly close to the common plane and hence give the same relative winding.

Choose the first limiting azimuth to be zero and write \(\Delta=n\pi\). On the sphere punctured at the two poles, deform the simple arc, with its limiting tangent rays fixed, to a simple arc of strictly decreasing height \(z\) and azimuth \(\varphi(z)\) equal to 0 near the north pole and \(n\pi\) near the south pole. Here is one justification of the relative isotopy. Near each pole the original regular arc is radial-distance monotone and can be made radial by interpolation of its azimuth with the limiting one, preserving the limiting tangent. The remaining path is a proper simple arc across an annulus between two small caps. Two such arcs with equal lifted angular increment are isotopic fixing the boundaries. To see this, subtract the azimuth of the target as a function of height. The lifted path now connects equal horizontal coordinates in the infinite strip. Against the family of translates of a vertical line missing the endpoints, all crossings can be removed in pairs by innermost bigons. At the outermost visited translate a returning subarc bounds a disk on its outer side with no further translate of that line. Choose an innermost such disk among the disjoint path lifts entering it. Its interior avoids those lifts, and it projects injectively because its horizontal span is less than one period. After removing all crossings, work in the cut-open disk, where proper simple arcs with these endpoints are isotopic. A small generic perturbation rel endpoints gives finite transverse crossing sets for this argument. The sphere isotopy extends in a collar fixing the axis and its plane data on the chord. Near the exact poles the initial straightening can be taken tangent to the identity, using cap rotations depending on the radius. Along the deformed arc continue to use the outward normal as above.

Now a spanning disk of the new core is given by the horizontal radii
\[
 (\rho\cos\varphi(z),\rho\sin\varphi(z),z),\quad
 -1\le z\le1,\quad 0\le\rho\le\sqrt{1-z^2}.
\]
Along the spherical edge its tangent plane is homotopic to the chosen plane relative to the endpoints. The horizontal radial vector points strictly out of the ball along the open arc, and in both polar caps the two planes agree. On the vertical chord the disk plane rotates through \(n\pi\) up to sign and the band plane stays fixed. Comparing the two normal lines along the rounded core gives relative degree of magnitude \(|n|\) in the projective normal circle. The disk framing links zero times, so the cable argument of CORE §1 gives (5).

## SECTOR-GATE

Take the notation of CROSSCUTS and the disjoint trimmed foliation. Thus
\[
 A=(-x,0,0),\ B=(y,0,0),\ C=(0,H,0),\ D=(0,v,0),\quad
 x,y>0,\quad H>v>0,\quad a=x+y=\sqrt{1+t^2}.
\]
Here \(AB\) is the base ruling, \(CD\) the stem, \(H-v=\sqrt{1+\beta^2}\), \(b^2=x^2+H^2,\ c^2=y^2+H^2\). Use \(p,q\) for the respective boundary lengths of \(AC,CB\) on the apex side, \(p+q=L+t\). The diagonal lengths from the other copies of the corners to \(C\) are
\[
    g_b=\sqrt{1+(q-t)^2},\qquad g_c=\sqrt{1+(p-t)^2},
    \qquad e_b=\max(p,g_b),\quad e_c=\max(q,g_c).
\]
For instance in the developed quadrilateral bounded by \(AB,AC,CD,DB\) the coordinates are \(A=(0,0),B=(t,1),C=(p,0),D=(p+\beta,1)\). The material triangle \(ABC\) in this quadrilateral has sides \(a,p,g_c\). The other quadrilateral has the reflected data with \(x,y\), \(b,c\), \(p,q\) interchanged and \(\beta\) negated.

**Localization hypothesis.** A compact convex body meets the interior of every ruling, with both ends of \(AB\) and the whole apex boundary arc \(ACB\) strictly outside it. Here and below we require an actual point of the body's interior on each ruling. This follows under the localized nontrivial-strand hypotheses of LOCAL-SPHERE, after a small enlargement and smoothing. For instance the limiting exceptional sector in CROSSCUTS suffices if it misses the compact upper arc, by using a sufficiently late truncated wedge. The hypothesis alone gives the unknotted companion and the first-hit winding formula by LOCAL-SPHERE. The additional test below rules out high winding.

### 1. A scalar certificate

Assume \(t\ge0\) and the following inequalities and their reflections:
\[
 \begin{aligned}
 p&\le 2t+b,\qquad p-t\le a+\sqrt{b^2-1},\\
 p^2-a^2&\le c\,g_c .
 \end{aligned}                                                      \tag{1}
\]
They exclude specified exterior line contacts. See §4 for automatic ranges. Also assume there is a linear functional \(X+\xi Y\) whose maximum on both the apex arc \(AC\) and the localizing convex body is at most \(y\), and impose the reflected condition for \(BC\) with \(-X+\xi'Y\) and \(x\). The slopes may differ. Section 4 gives scalar checks from the exceptional sector and T data. A strict bound on the convex hull of the localized strand suffices by the convex-hull lemma in convex-arc and a small thickening.

Choose a horizontal abscissa \(-x<\tau<y\) and write \(U=x+\tau,\ V=y-\tau\), so \(U+V=a\). Suppose a positive \(h\) satisfies
\[
 \begin{split}
     h &<\min(H+U-e_b,\ H+V-e_c),\\
     2h(H+p/a)&>p^2-H^2+U^2-2tpU/a-\tau^2,\\
     2h(H+q/a)&>q^2-H^2+V^2-2tqV/a-\tau^2 .
 \end{split}                                                       \tag{2}
\]
Then **the edge is unknotted**. In particular (2) needs just a one-variable interval test. The last two right sides are affine in \(\tau\). Compare the maximum of zero and the two lower bounds for \(h\) with the minimum of the two upper bounds. Equivalently intersect their six strict pairwise linear inequalities with \((-x,y)\). The balanced trial
\[
 U=e_b-\kappa,\qquad V=e_c-\kappa,\qquad
 \kappa=(e_b+e_c-a)/2
\]
often works immediately, with available upper bound \(H-\kappa\).

### 2. Replacing the first hits by the apex arc

Project along \(AB\), writing \(\Pi(X,Y,Z)=(Y,Z)\). We first prove that the lifted angular increment of the first-hit curve in LOCAL-SPHERE equals that of the apex boundary arc \(ACB\) itself about the origin of this projection. We also prove that the interior and nonbase sides of both material triangles \(ABC\) avoid the complete supporting line of \(AB\).

For the quadrilateral on the \(AC\) side we first exclude any point on the line strictly beyond \(A\). Such a point has spatial distances from \(B,C\) strictly greater than \(a,b\). Let \((z,\lambda)\) be its material coordinates, \(0\le\lambda\le1,\ t\lambda\le z\le p+\beta\lambda\). Distances in the flat trapezoid are upper bounds. Thus
\[
 z>t+\sqrt{t^2+2\lambda-\lambda^2},\qquad
 z<p-\sqrt{b^2-\lambda^2}.
\]
The other root in the first inequality is excluded by \(t\ge0,\ z\ge t\lambda\). The other in the second is excluded by \(|\beta|\le\sqrt{H^2-1}\le\sqrt{b^2-\lambda^2}\). The sum of the two square roots is concave in \(\lambda\), hence at least \(\min(t+b,a+\sqrt{b^2-1})\). This contradicts the first line of (1).

On the opposite extension beyond \(B\), the functional \(X+\xi Y\) is strictly greater than \(y\). Every point between the endpoint on \(AC\) and the first hit of the localizing body has functional at most \(y\) by convexity. Thus the homotopy along these subsegments avoids the complete line except on the seam itself. The reflected proof applies on the other half. Merely keeping the body disjoint from \(B\) would not justify this linear support step.

For the triangle itself, cover its material points by the closed disks with centers \(A,C\) and radii \(a,c\). To see the cover, on the side \(AC\) choose a point at distance \(\min(p,c)\) from \(C\), and on \(BC\) one at distance \(\min(g_c,c)\) from \(C\). The first lies in the \(A\)-disk by \(p\le a+c\). For this last bound the second inequality in (1) is not required: \(p^2-a^2\le c g_c\) and \(g_c\le a+p\) imply \(p-a\le c\). The second point also lies in that disk. Indeed along \(CB\) at distance \(d\) from \(C\),
\[
 |P-A|_{\rm mat}^2-a^2=(1-d/g_c)(p^2-a^2-dg_c).
\]
Use \(d=c\) when \(c<g_c\). Joining the two chosen points splits the triangle into subsets of the two disks by convexity. No point strictly beyond \(B\) can obey either of these distance bounds. The occupied base itself cannot be met elsewhere by embedding. This proves the asserted line exclusion on the triangle, with the reflected proof for the other one.


There is no ambiguity in the limiting arguments at the base endpoints. On a closed material half adjacent to \(AB\), the unit direction of \(\Pi f\) extends continuously to the entire open and closed base by a constant. Indeed the image of the unit material inward normal along \(AB\) is a fixed unit vector perpendicular to \(AB\), by the constant frame on the ruling. Taylor expansion in the material normal distance, uniform along the base, proves the assertion, also at endpoints by the smooth positive trim. The other half has the opposite constant. Thus the linear first-hit to apex homotopy preserves the entire lifted change. Also, *in either material triangle* one may replace the upper edge from its starting base point to \(C\) by any path in the triangle from any point of \(AB\) to \(C\), without changing the angular increment. Indeed use the extended unit direction on the simply connected triangle, or homotope the paths there with their initial point allowed to slide on the base.

### 3. Replacing the apex arc by a planar arc and an upper return

For a small generic perturbation of \(\tau\) retaining all strict inequalities (2), the plane \(X=\tau\) is transverse to the surface in both material triangles and to their three sides. Sard's theorem gives this for almost every \(\tau\), since the maps and side curves are smooth. It meets the base exactly once. In each triangle follow the component of the slice from that base point until it ends on one of the other two sides. The component is a simple arc, by transversality and compactness.

The other endpoint must have \(Y>h\). On the \(AC\) side, reaching \(X=\tau,\ Y\le h\) requires path length at least \(U+H-h\), by the horizontal displacement from \(A\) and the vertical displacement remaining to \(C\). This is greater than \(p\). The same estimate on \(BC\) uses \(V+H-h>g_c\). On the other triangle use the reflected lengths \(q,g_b\). Stop each of the two plane arcs at its **first** point with \(Y=h\), called \(R\) for the arc in the first triangle.

We claim that the material segment from \(R\) to \(C\) maps entirely to \(Y>0\). A path from \((\tau,h,Z_R)\) to \((0,H,0)\) which touches \(Y=0\) has length at least
\(\sqrt{\tau^2+(H+h)^2+Z_R^2}\), by reflection. It suffices that the material distance from \(R\) to \(C\) be strictly less than \(\sqrt{\tau^2+(H+h)^2}\).

Here is the disk cover proving that strict bound. In material coordinates with \(A=(0,0),B=(a,0)\) and the triangle above the base, \(C=(tp/a,p/a)\). Use the three **open** disks with these three centers and radii
\[
       R_A=\sqrt{U^2+h^2},\qquad R_B=\sqrt{V^2+h^2},\qquad
       R_C=\sqrt{\tau^2+(H+h)^2}.
\]
They cover the boundary of the triangle, because the radii at the ends of each side sum to more than that side length, by (2). The test point \((U,h)\) belongs to both closed base disks and the open \(C\) disk, the latter by the second line of (2). The entire triangle is covered by the three open disks: any other point of it is on a segment from the test point to a boundary point, and the disk containing that boundary point contains the segment except possibly the test point. This argument works even if the test point is outside the triangle. The actual material point \(R\) cannot lie in either open base disk, since its spatial distances to \(A,B\) are at least \(R_A,R_B\). Thus it lies in the open \(C\) disk as claimed. For the other triangle use the last line of (2) with the roles of \(U,V\) interchanged.

The two stopped sections join smoothly across \(AB\), and their union projects along \(AB\) as a simple planar arc through the origin. Both lie in the plane \(X=\tau\). In the material strip the two triangles meet only on their common base and at \(C\), which lies above the stopped sections. Embedding therefore prevents any further intersection of the sections. The ends of the resulting arc are distinct points of \(Y=h\), and all its other points have \(Y<h\). Close by the straight segment between them on \(Y=h\). This is a Jordan curve. By the claim, replacing the two material connections through \(C\) by this straight closing segment does not change the angular increment, since the entire replacement is in \(Y>0\).

The net angular increment on a Jordan curve about a regular point of that curve, from the outgoing to the incoming limiting ray, is \(\pm\pi\). For example, evaluate its windings about points tending to the regular point from the two normal sides. One index is zero and the other is \(\pm1\), and the local passage gives opposite half-turns in the two limits. The remaining increment is their average, in angle units. Here the regular point is the origin, by transversality on the straight base. It follows that the original first-hit increment has magnitude \(\pi\), so \(|k|=1\). LOCAL-SPHERE supplies the unknotted core, proving the test.

### 4. Scalar forms for the data

For \(L\le\sqrt5\), \(t>0\) by the T triangle inequality. The two inequalities in the first line of (1) are automatic. Indeed \(p-b\le L+t-b-c\le L+t-\sqrt{5+t^2}\le t\). Also \(p-t=L-q\le L-c<a+x\), since
\[
            a+x+c\ge a+x+\sqrt{1+(a-x)^2}\ge 1+\sqrt2 .
\]
The second holds even for \(L<1+\sqrt2\).

A simple sufficient inequality for the last line of (1) is \(p^2\le a^2+c^2\), since \(g_c\ge c\). This is automatic for \(L\le\sqrt{2+2\sqrt2}=2.1973\ldots\). Indeed \(p<L\) as \(q\ge1>t\) there. From \(g_b\ge b\) and \(q\ge c\) we have \(p\le\min(L-a+y,L+t-\sqrt{1+y^2})\). The difference between this minimum and \(\sqrt{1+a^2+y^2}\) is largest at \(y=t\), since the first difference is increasing in \(y\), the second decreasing and the branches agree at \(y=t\). At that value the required inequality follows from
\[
             L\le\sqrt{2+2\sqrt2}\le(1+\sqrt2)\sqrt{1+t^2}-t .
\]

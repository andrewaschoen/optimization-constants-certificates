# Rays

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## POLAR

This is an alternative to the angular calibration in [LOWER185](1-foundations.md#lower185). It permits a split at any number of points, accounts for the horizontal position of the origin in estimating the required length for a reversal, and does not require every point of an arc to lie on the same side of a line through the origin. It applies to the boundary and to any chosen crosscuts.

### 1. Angular variation without a calibration

Project a spatial rectifiable arc of length \(\ell\) to a plane. Fix a point \(O\) of that plane at positive distances \(R,S\) from the projected endpoints \(X,Y\). If \(\ell<R+S\), the projection misses \(O\) and its total absolute angular variation about \(O\) satisfies
\[
 V\le \Phi(R,S,\ell):=\arccos\frac{R^2+S^2-\ell^2}{2RS}<\pi .
\]
Indeed write the projection as \(r(t)e^{i\theta(t)}\) about \(O\) in arclength parametrization with continuous angle lift. Replace the angle by the integral of \(|\theta'|\) from the start. The result has unchanged speed by the polar metric. If the new angle reaches \(\pi\) at radius \(r_0\), the two portions have combined length at least \(R+r_0+|S-r_0|\ge R+S\), impossible. Hence the cosine rule for the new endpoint chord gives the bound. The argument applies with no regularity of the projected speed. Both polar functions are absolutely continuous since the path stays away from the origin.

If the endpoint directions have counterclockwise spacing \(\theta\in[0,\pi)\), the net angle must be \(\theta\). Total backward variation is at most
\[
 B=\frac{\Phi(R,S,\ell)-\theta}{2}.
\]
This bounds both the measure of all directions with a backward crossing and any one angular excursion outside the endpoint interval. Indeed the total negative derivative is half the excess of the absolute variation over the net change. Use the one-dimensional area formula for the measure estimate. For a chain of arcs with consecutive counterclockwise endpoint intervals each shorter than \(\pi\) and each satisfying its own length test, sum the individual \(B\)'s. If the full interval is \([\alpha,\beta]\) in a lift, the chain stays in \([\alpha-B,\beta+B]\) and has backward variation at most \(B\), with no assumption that it visits an angle only once.

### 2. A criterion with three or more face rays

Let the three vertices project in counterclockwise cyclic order about \(O\), with the three spacings \(\theta_i\in(0,\pi)\). Use the corresponding orientation of the boundary. Suppose each of the three arcs is a chain as above in its own interval \(I_i\), with backward budget \(B_i\). For each interval take a proper crosscut of the band cutting it open to a disk. Require just that its projected directions belong to \(I_i\) enlarged by \(G_i\ge0\) at both ends, and that its projection misses the origin. The crosscut does not have to join the given vertices. For instance a single diagonal joining the interval endpoints can be tested exactly as in §1 using its own length. A projected chord uses \(G_i=0\). Set \(J_i=\max(B_i,G_i)\).

**Sufficient inequalities.** If
\[
 B_i+J_j+J_k<\theta_i                                                   \tag{P}
\]
for each permutation of the three indices, the boundary is unknotted.

In \(I_i\) remove the portions of sizes \(J_j,J_k\) adjacent to the corresponding intervals. The open window left has measure greater than \(B_i\). It misses the other two boundary arcs and crosscuts. To check wrap-around in this assertion, \(J_j\) is less than the length of *each* neighboring interval by (P). The only way to meet the window from the \(j\) interval would be to exceed \(J_j\) on at least one side. Some regular direction in the window has no backward crossing, by the area formula and Sard. The total degree about \(O\) is one by the net angle of the boundary. Thus the ray has exactly one crossing and it is transverse.

The three rays divide directions into three sectors. The sector containing a vertex direction misses the chosen crosscut of the opposite interval, including the two bounding rays. This follows by following the angular order from that opposite interval in each direction up to the two cuts. If a sector is too wide for convexity, subdivide it by more regular directions of single crossing. The total angular measure of the exceptional set is at most \(\sum_i B_i<\pi\) by (P), so there is a finite set of good directions with all consecutive gaps less than \(\pi\). For instance each open semicircle contains a good direction, and compactness gives finitely many good directions whose associated open semicircles cover the circle of directions. Take the union with the three chosen directions. Every resulting subwedge misses a crosscut. These are strict compact separations.

The [topological proof in §1 of LOWER185](1-foundations.md#lower185) applies in each convex wedge. Straightening its boundary strand relative to the faces gives a polygon. Its projection is simple because each open edge projects strictly into its own sector, with the endpoint rays cyclically ordered. The polygon is unknotted by straight interpolation of its height to zero, an isotopy since the projection is injective.

### 3. Some consequences

* For three unsplit arcs with endpoint-matched diagonals, it suffices that **all six lengths are less than the corresponding sums of projected distances to \(O\)** and \(\theta_i\ge\pi/2\) for each interval. Indeed \(J_i<(\pi-\theta_i)/2\), and the sum of those three right sides equals \(\pi/2\).
* For the T triangle, project to its plane, choose \(O=(u,r)\) in the triangle above \(D\), and split the base arc at \(D\). The order \(A,D,B,C\) is positive precisely when the determinants for the two base pieces are positive in addition to the triangle orientation. Write \(R_A,R_B,R_C,R_D\) for the distances to \(O\). Then
\[
 B_a=\frac{\Phi(R_A,R_D,\ell_-)+\Phi(R_D,R_B,\ell_+)-\theta_a}{2},
 \qquad G_a=0 .
\]
Use \(p,q,g_b,g_c\) to define the individual \(B\)'s and \(G\)'s on the other two sides. For an alternative \(G_c\), if a ruling lies in \(w<w(O)\) as in PAIRED, its projected directions lie in the open semicircle pointing out across \(BC\). This can require unequal enlargements at the two ends. In (P) each \(J_j\) may use the enlargement only on the side adjacent to \(I_i\), provided the other enlargement also stays within that other adjacent interval. The proof uses each excluded interval on its own side.
* A particular choice of backward budget \(0<\alpha\) for one piece, with net spacing \(\theta\) and projected chord \(b\), is valid strictly if \(\theta+2\alpha\ge\pi\) and the sum-of-radii test holds, or, when \(\theta+2\alpha<\pi\), if
\[
 \ell^2-b^2<4\big((X-O)\cdot(Y-O)\sin^2\alpha+
   \det(X-O,Y-O)\sin\alpha\cos\alpha\big).
\]
This is the cosine rule expanded at \(\theta+2\alpha\). Rational tangents permit exact arithmetic verification. At equality \(\theta+2\alpha=\pi\) the same algebraic condition is just the strict sum-of-radii test.

## vertical-variation

**Sufficient test for an unknotted boundary.** This supersedes the setup in parallel-cuts.md. Use the T plane and notation of [the lower proof](1-foundations.md#lower185). A=(−x,0), B=(y,0), C=(0,H), D=(0,v), x,y>0, a=x+y, h=ℓ₋+ℓ₊ where ℓ₋,ℓ₊ are the lengths of AD,DB. The upper arcs AC and BC have lengths p and q. Let E_L and E_R be the planar closed focal ellipses (including interiors) with those endpoints and lengths respectively. These contain the corresponding projected arcs.

Take 0<m_L,m_R≤1/√3. Suppose −X+m_L Y≥s_L on E_L and on some proper crosscut cutting the band to a disk. Similarly suppose X+m_R Y≥s_R on E_R and on some possibly different such crosscut. The two support thresholds can be any real numbers. Put k=m_L+m_R and ℓ=max(ℓ₋,ℓ₊). Then knottedness implies
\[
 2(s_L+s_R)\ \le\ h-a + \ell(\sqrt{1+k^2}-1)+kv .                    \tag{1}
\]
A variant with larger slopes is given below. One can use arbitrary rotated directions of measurement if the indicated geometry and estimates are adjusted.

### Proof

Let Z≥v be the maximum Y on the bottom arc ADB. For each nonzero u in the open interval
\[
 m_L Z-s_L <u<s_R-m_R Z,
\]
we may choose an origin O=(u,z) with z>Z satisfying the same strict inequalities with z in place of Z. Then −x<u<y and z<H from the thresholds at A,B,C. Both ellipses miss O. Consider the ray vertically down in the T plane from O. It misses both upper arcs by the two support inequalities and meets the bottom wherever X=u.

We construct two further rays. On the left use all directions at angles between 0 and λ_R=arctan(1/m_R) above the horizontal to the left. They stay in X+m_R Y<s_R, hence miss E_R and the right crosscut. They miss the bottom by z>Z. At O the direction of A lies below the left horizontal, while C lies above all trial directions since X_C+m_R Y_C≥s_R. The smaller projected angle θ_L between A and C contains the entire trial interval, because O is strictly inside the triangle. The interior assertion is justified below. For E_L the sum of the radii to the foci exceeds p, so the angular variation of the projected arc AC is strictly below π by [POLAR §1](2-rays.md#polar). Its signed change thus follows the smaller arc. Total backward variation is strictly below (π−θ_L)/2 ≤(π−λ_R)/2≤λ_R. The one-dimensional area formula and Sard give a regular direction in the trial interval of single crossing. On the right interchange L,R and use λ_L.

Here O is indeed interior to ABC. For example on the right, if m_R≤y/H then
\[
 u<m_R(H-z)\le y(1-z/H).
\]
If m_R≥y/H then
\[
 u<y-m_R z\le y(1-z/H).
\]
The left inequality follows the same way.

If the downward ray has a single transverse crossing, the three rays divide the plane into convex sectors of angles strictly less than π. The top misses AB. In fact the whole lower-left sector misses the right crosscut, since both of its rays lie strictly in the stated halfspace through O or farther inwards. The lower-right sector likewise misses the left crosscut. The convex disk criterion of [LOWER185 §1](1-foundations.md#lower185) gives an unknot. No handoff between different origins is needed.

Consequently if knotted, almost every u in this interval has at least three preimages on ADB by regularity and the endpoint order. Everywhere else between −x and y it has at least one. Denote by V₋,V₊ the total variation of X on AD and DB. The area formula gives
\[
 a+2(s_L+s_R-kZ)\le V_-+V_+ .
\]
This inequality also holds for the empty interval. On the piece attaining Z the Y-variation is at least 2Z−v, so V_i²+(2Z−v)²≤ℓ_i² by the integral triangle inequality applied to absolute derivatives. The other V_j is at most ℓ_j. Thus
\[
 a+2(s_L+s_R)\le V_i+k(2Z-v)+\ell_j+kv
 \le \ell_i\sqrt{1+k^2}+\ell_j+kv.
\]
This gives (1).

### Exact choices of thresholds and extensions

For the right ellipse the minimum of X+m_R Y is
\[
 \tfrac12\left(y+m_R H-\sqrt{(y-m_R H)^2+(1+m_R^2)(q^2-c^2)}\right).
\]
This follows from the semiaxes q/2 and √(q²−c²)/2. The diagonal from B to C of length g_c fits into its own ellipse, so one can replace q by max(q,g_c) for the joint threshold. Alternatively take the better *cut* threshold from the paired ruling estimates and diagonal before taking the lesser with the actual arc threshold. For the left reflect. When m_R>1/√3 the same argument works provided every permitted O has θ_L≥π−2λ_R. It suffices to restrict origins to the fixed z just above Z and prove the endpoint-angle bound on the resulting horizontal interval. Likewise for m_L.

Possible sharpening. For fixed Z use V_i≤√(ℓ_i²−(2Z−v)²), V_j≤√(ℓ_j²−v²). One can optimize the individual support lines as functions of Z before testing the necessary inequality. The slopes on opposite sides can differ.

## CENTRAL

I use HULL and CROSSCUTS notation for the T, with the two bottom lengths written \(l_-=q-t-\beta\), \(l_+=p-t+\beta\). This note assumes a trimmed foliation. The goal is to extend the [coordinator's vertical variation test](2-rays.md#vertical-variation) and the polar tests in the central ranges. A support estimate for the actual top arc alone does not ensure the sum-of-radii test for that arc.

### 1. Exact exclusion of top intrusions by the opposite base piece

Let \(P=(X,Y,Z)\) be on the top arc from \(A\) to \(C\) at arclength \(u\) from \(A\). Its mate on \(BD\) is \(Q\), at distance \(s\) along the boundary from \(B\). Put \(l=l_+\), \(d=|BD|\), \(J=1+(p-t)^2-c^2\). Then
\[
 1+(u-t)^2-|P-B|^2\le J,\qquad
 |P-B|^2+|P-D|^2\ge 2(1-l/2)_+^2+d^2/2.                         \tag{1}
\]
The first bound follows from the diagonal intersection in Part II of HULL. More explicitly, the ruling crosses the developed diagonal \(BC\) at fractional parameter \(\theta=s/(s+p-u)\) along both \(BC\) and \(QP\). The squared error from the spatial point \((1-\theta)B+\theta C\) is bounded by
\[
 \theta(1-\theta)\{J-[1+(u-t)^2-|P-B|^2]-[1+(p-t-s)^2-|Q-C|^2]\}.
\]
The two bracketed terms are nonnegative by their developed paths, proving the first inequality of (1) by continuity from interior labels. For the second, \(M=(B+D)/2\) has \(|Q-M|\le (|Q-B|+|Q-D|)/2\le l/2\). The full-width ruling has length at least 1. Thus \(|P-M|\ge (1-l/2)_+\), which gives the displayed inequality. An independent companion bound is \(|P-B|+|P-D|\ge2-l\) by the triangle inequality.

Here is an algebraic test for strict support \(-X+mY>\lambda\) over the actual arc, with \(m>0, my<H, mv<x\). Set
\[
 Y_* =\frac{H^2-x^2+2x\lambda-p^2+2pu}{2(H+mx)},\qquad X_*=mY_*-\lambda,
\]
\[
 M_B(u)=u^2+a^2-2a(X_*+x),\qquad
 M_D(u)=u^2-2xX_*-x^2-2vY_*+v^2 .
\]
At any offending \(P\) one has \(|P-B|^2\le M_B(u)\) and \(|P-D|^2\le M_D(u)\). To prove this first fix \(\lambda'=-X+mY\le\lambda\). Substitute \(X=mY-\lambda'\) into the two bounds on each squared distance supplied by \(|P-A|\le u, |P-C|\le p-u\). For \(B\) these are
\[
 u^2+a^2-2a(X+x),\qquad (p-u)^2+2HY-2yX+y^2-H^2 .
\]
For \(D\) they are
\[
 u^2-2xX-x^2-2vY+v^2,\qquad (p-u)^2+2(H-v)Y+v^2-H^2 .
\]
In each pair the first decreases in \(Y\), the second increases. They coincide at \(Y_*(\lambda')\). The resulting maxima increase with \(\lambda'\) since \(\partial_{\lambda'}Y_*=x/(H+mx)\) and \(\partial_{\lambda'}X_*=-H/(H+mx)\).

Intersect \([0,p]\) with the linear tests
\[
 u\ge (x-\lambda)/\sqrt{1+m^2},\qquad
 u\le p-(mH-\lambda)/\sqrt{1+m^2},\qquad
 2a(X_*+x)-2tu\le J .
\]
The first two follow from endpoint distances and the third from (1). If the resulting interval is empty, the asserted support is proved. Otherwise it is enough to check at **its two endpoints** that
\[
 M_B(u)+M_D(u)<2(1-l/2)_+^2+d^2/2,                               \tag{2}
\]
because the left side is convex in \(u\). The reflected test holds with the two sides exchanged. Unlike the usual support of an ellipse, (2) exploits the full width of the strip opposite the point under test.

## STEP

The goal is to handle cases with one loose upper arc \(AC\) and one nearly taut upper arc \(BC\), even when an origin high enough to see across the base is inside the ellipse of the loose arc. Coordinates as in LOWER196. No genericity of the knot diagram is assumed.

### 1. A topological lemma that needs no convexity

Let \(S\) be a smoothly embedded Möbius strip with boundary \(K\). Suppose a closed tame polyhedral ball \(B_0\) meets \(K\) in one proper strand \(J\), with both transverse crossings in face interiors. Suppose \(B_0\) misses a proper cutting arc that opens \(S\) to a disk. Then \(J\) is boundary-parallel in \(B_0\).

To see this, first make the sphere transverse to \(S\) on all its strata by a small generic translation. Such a translation preserves both strict avoidance of the cut and the isotopy class of the proper strand, by identifying translated balls rigidly and applying isotopy extension with moving endpoints. Transversality gives an arc \(G\) on \(S\cap\partial B_0\) joining the endpoints, plus possibly a finite collection of circles. The arc and \(J\) bound a subdisk \(D\) on \(S\) by cutting along the missed crosscut, as in [LOWER185](1-foundations.md#lower185). Its interior is disjoint from all of \(K\).

On the sphere, any extra circle of intersection with the interior of \(D\) bounds a disk on the side disjoint from the connected arc \(G\), hence from both endpoints. Take an innermost such disk. Its interior misses \(D\). Replace the subdisk of \(D\) bounded by this circle by the spherical disk, smoothing and pushing the replacement to the side on which the retained collar of \(D\) lies. The patch can be chosen disjoint from \(K\), since the only sphere hits are on \(G\). This reduces the number of intersection circles, leaving an embedded disk disjoint from the knot except on \(J\). After finitely many steps the open disk misses the sphere. It lies inside by connectedness and the points near the open strand. This proves the lemma. Neither the sphere nor its interior needs to be convex. It is enough more generally that \(G\cup J\) bound a disk on \(S\).

We use this for a partition obtained by extruding three unbounded planar cells along the direction normal to the T plane. Their boundaries consist of a downwards vertical ray, an upward-left ray, and an upward-right ray, with a possible vertical step from the left ray's initial point to the right one's directly above. The partition has a single trivalent vertex at the lower initial point. Clip the plane with a sufficiently large rectangle and extrude to a sufficiently large box. Each cell is a polygonal disk, so each prism is a tame ball. A strand isotopic to the boundary can be isotoped rel sphere to a prescribed strand projecting simply in its own cell. Indeed take a simple planar arc with interior in the open cell joining the projected endpoints and lift it at interpolated heights. Vertical translation toward the top face, extended by the two vertical end segments on the side faces, gives a spanning disk. Any two boundary-parallel arcs in a ball with the same endpoints are isotopic rel boundary by pushing to an inward collar and using the sphere with its two marked points. Thus if each of the three partition edges has a unique transverse hit and each cell misses a cutting arc, the three strand isotopies together give a simple projected knot, hence the unknot. This argument includes the upper cell with a reflex corner.

### 2. A test using negative abscissae alone

Let \(l_-=|AD|_\partial,\ l_+=|BD|_\partial,\ h=l_-+l_+\), \(a=x+y\). Suppose \(Z_-\ge v\) bounds the height \(Y\) on \(AD\), and \(Z\ge Z_-\) on the full base. Take \(0<w<x,\ 0<n<N,\ 0<m\le1/\sqrt3\). Let \(A_N\) bound \(-X+NY\) on \(BD\), for instance
\[
 A_N=\tfrac12\left(Nv-y+\sqrt{(y+Nv)^2+(1+N^2)(l_+^2-y^2-v^2)}\right).
\]
Suppose
\[
 \begin{split}
 \min_{BC\text{ ellipse}}(X+mY)&>m Z,\\
 \min_{AC\text{ arc and a left cut}}(-X+nY)
 &>w+n\max\{Z_-,\,\min(Z,(A_N-w)/N)\}.                          \tag{1}
 \end{split}
\]
Only the **actual** \(AC\) arc is used for the second line. Assume
\[
 \sqrt{(x-w)^2+Z_-^2}+\sqrt{w^2+(H-Z_-)^2}>p,\qquad
 Z_-/H+w/x<1.                                                       \tag{2}
\]
Lastly set \(\lambda=\arctan N-\arctan n>0\), \(G=q^2-y^2-H^2\), and require
\[
 G<4\{y(H-Z)\sin\lambda\cos\lambda
                   -\max_{0\le z\le Z} z(H-z)\sin^2\lambda\}.          \tag{3}
\]
Then knottedness implies
\[
                 a+2w\le V_L+V_R\le h,                               \tag{4}
\]
where the middle quantity is horizontal variation on the base. Either part of the last upper bound can be sharpened using its own vertical excursions. In particular the test is conclusive if \(w>(h-a)/2\).

#### Proof

Fix \(u\in(-w,0)\) regular for the horizontal coordinate on the base and suppose its vertical line has just one base preimage. That point is on \(AD\), so the entire \(BD\) lies strictly to the right. Use staggered ray origins
\[
 O_L=(u,Z_-+\epsilon),\qquad
 O_R=(u,\max\{Z_-,\,\min(Z,(A_N+u)/N)\}+\epsilon)
\]
with sufficiently small positive \(\epsilon\). The left support in (1) keeps the downward ray and vertical step free of \(AC\), since the required threshold at \(O_R\) is greatest at \(u=-w\) by \(n<N\). The right support likewise excludes \(BC\) from both. The step is above both relevant parts of the base at this abscissa.

From \(O_L\) take the open trial interval from leftward horizontal to slope \(1/m\) above it. These rays miss the whole base, as \(BD\) has strictly greater abscissa and \(AD\) lies lower. They miss \(BC\) by (1). The origin is interior to triangle \(ABC\) by (2), and the ray interval is in the smaller angular spacing from \(A\) to \(C\) by the support at \(C\). The origin is outside the \(AC\) ellipse by (2). In fact the sum of radii decreases for increasing \(z\) and increasing \(-u\) inside \(z/H+(-u)/x<1\), as seen by differentiation. Thus [POLAR](2-rays.md#polar) gives variation less than \(\pi\). Since the trial width is at least \(\pi/3\) the backward budget is strictly smaller than its width. This supplies a transverse single crossing.

From \(O_R=(u,z)\) use the open interval of rightward slopes between \(1/N\) and \(1/n\). These miss \(AC\) and the left cutting arc by (1). They miss \(AD\) by height. They miss \(BD\) either by height if \(z>Z\), or since \(-u+Nz>A_N\) and \(-X+NY\) increases on each trial ray. The endpoint \(B\) is below the trial interval and \(C\) above, by (1) and the coordinates. The angular spacing from \(B\) to \(C\) is positive and below \(\pi\), since their determinant about \(O_R\) is \(y(H-z)-Hu>0\). The sum-of-radii condition follows from the first line of (1). Their dot product about \(O_R\) is \((y-u)(-u)-z(H-z)\). Thus (3) implies the backward budget is below the trial width \(\lambda\), by the algebraic condition of POLAR §3. All strict comparisons persist for sufficiently small \(\epsilon\).

Now the left lower cell misses the stem \(CD\), since the cell is in \(X\le u<0\). The right lower cell misses the left cut by (1), since on it \(-X+nY\le-u+nz\). The stepped upper cell misses \(AB\) by height. Section 1 concludes the unknot. Thus for a knotted example there must be at least three preimages for almost every abscissa in \((-w,0)\), by parity, proving (4) by the area formula.

### 3. Improving support of the actual upper arc

Here is a direct application of the product inequality in the opposite direction. Use [CENTRAL §1](2-rays.md#central) with its \(m\) there replaced by \(n\) and proposed threshold \(S\) in place of its \(\lambda\). Suppose \(ny<H,\ nv<x,\ l_+^2-y^2-v^2\le4\). If \(-X+nY\le S\) somewhere on \(AC\), write \(u\) for the arclength of that point \(P\) from \(A\). Put
\[
 Y_*=(H^2-x^2+2xS-p^2+2pu)/(2(H+nx)),\qquad X_*=nY_*-S,
\]
\[
 B_*(u)=2a(X_*+x)-2tu,\qquad
 D_*(u)=1+(p+\beta)^2+x^2-v^2-2(p+\beta)u+2xX_*+2vY_*.
\]
These affine functions bound from below the deficits at \(P\) relative to \(B,D\) by CENTRAL (1) and its distance maximization argument. In particular, with \(J=1+(p-t)^2-y^2-H^2\), the following conditions are necessary:
\[
 \max\{0,(x-S)/\sqrt{1+n^2}\}\le u\le
 \min\{p,p-(nH-S)/\sqrt{1+n^2}\},\quad B_*(u)\le J,\quad
 D_*(u)\le 1+(p+\beta)^2-x^2-v^2 .
\]
The last two bounds follow also from monotonicity in [LORENTZ §2](1-foundations.md#lorentz). If this interval is empty, the support claim follows. If \(B_*,D_*\) are positive at both its endpoints and the product exceeds \(l_+^2-y^2-v^2\) at both, it also follows. Indeed the product is log concave on that interval, while by [LORENTZ §1](1-foundations.md#lorentz) with \(BD\) as the reference edge it cannot exceed this bound at \(P\). This proves strict support on the actual sloping arc. For a simultaneous cut one may use the diagonal across the other half, testing its own ellipse, or a paired witness.

### 4. A smaller left height for unique abscissae

If \(u<0\) is unique on the base, the left trial interval needs height clearance only from the part of \(AD\) with abscissa \(X\le u\). When \(\beta>0\), reflect (5) and the formula for \(V\) of [VARIATION §3](3-variation.md#variation). At any such point the distance along the boundary remaining to \(D\) is at least \(-u\). Hence
\[
  Y\le v+\frac{J_L/2+\beta u}{K},\qquad
  J_L=1+(q-t)^2-x^2-H^2,\quad K=H-v .
\]
For \(O_L\) one may replace \(Z_-\) by the positive part of
\(z_-(u)=\min\{Z_-,v+(J_L/2+\beta u)/K\}\), leaving the right origin unchanged. The top step still misses \(AB\) and the step itself misses \(K\). In (2) test \(z_-(u)\) and \(-u\) over the entire interval, or use the higher value of \(z_-\) and the larger \(-u\) on each subinterval of a finite subdivision. Also, when \(\beta>0\) one has \(Z_-\le v+J_L/(2(K+\beta))\) for the actual maximum on \(AD\), by the remaining vertical distance there. Independently, if that maximum is at least \(\zeta\ge v\), use \(V_L\le\sqrt{l_-^2-(2\zeta-v)^2}\) in (4), reducing the required width. The hypotheses may be checked on separate intervals of possible maxima using the respective upper and lower endpoints.

### 5. A short algebraic test with two bent arms

Use the independent [STEP-REVIEW §§3–5](2-rays.md#step-review). Here is a sufficient version with one slope choice \(n,m\) and automatically assigned turning intervals. Let \(0<w<x\), \(F=p^2-x^2-H^2,\ G=q^2-y^2-H^2\), \(0\le\lambda\le1/m\), and put
\[
 d_L=\frac{\sqrt{(H+\lambda x)^2+(1+\lambda^2)F}-H-\lambda x}{2(1+n\lambda)},
 \qquad d_R=\frac{\sqrt{H^2+G}-H}{2}.
\]
Take \(Z_-, Z, A_n\) as in §2. Assume
\[
 \begin{array}{rl}
 \min_{BC\ \mathrm{arc}}(X+mY)&>m\max\{Z+d_R,\ Z_-+d_L-w/m\},\\
 \min_{AC\ \mathrm{arc}}(-X+nY)&>w+n(Z_-+d_L),\\
 \min_{AC\ \mathrm{arc\ and\ a\ left\ cut}}(-X+nY)&>
                      \max\{w+nZ_-,\,A_n,\,n(Z+d_R)\}.
 \end{array}                                                     \tag{5}
\]
Then (4) follows without the left ellipse or the right angle tests.

To see this, use a right support \(T\) sufficiently close above \(m\max(Z+d_R,Z_-+d_L-w/m)\) for the left arm. Use \(S\) sufficiently close above \(w+n(Z_-+d_L)\) for the left arm. In the notation of the review, \(X_c>-w\), since \(R(-w)>L(-w)\) by strict slack (choose \(T\) first). Thus one can use \(P\) slightly to the left of \(-w-nd_L\), with \(L(P)>Z_-\), and test (2) there at inclination \(\lambda\). For the right arm take a fresh \(S\) above the last threshold in (5), and a fresh \(T\) slightly above \(m(Z+d_R)\). Now \(X_c<0\). Take \(P\) slightly to the right of \(md_R\) with \(R(P)>Z\), and use horizontal outgoing rays. The right graph clears the whole base: \(L(X)>Z_-\) for \(X\ge-w\), \(L(X)>Y\) pointwise on \(BD\) by \(S>A_n\), and \(R(X)>Z\) up to \(P\). Both angular variation inequalities of the review reduce exactly to the indicated widths by rationalizing the square roots. The strict supports allow the arbitrarily small extra width even when either \(d_i\) vanishes.

## STEP-REVIEW

### 2. A stronger pointwise height bound

For \(\beta\ge0\), keep \(b\ge\sqrt{X^2+(Y-v)^2}\) in the preceding estimate. Since \(k^2-\beta^2=1\), solving the increasing scalar inequality yields
\[
 Y\le b_L(X):=\min\left\{Z_-,\ v+kJ_L/2-\beta\sqrt{X^2+J_L^2/4}\right\}
                        \qquad (P\in AD).                            \tag{1}
\]
In particular at the origin this gives \(v+J_L/(2(k+\beta))\). For \(X\le0\) the bound is nondecreasing with slope at most \(\beta\). One can use (1) in STEP §4 at \(X=u\), or below. For arbitrary \(\beta\) the constant bound \(b_L=Z_-\) is always allowed.

### 3. A bent left arm without the left ellipse

Fix a negative regular tested abscissa \(u\) with a unique base preimage, and let the right arm already be available from STEP or §4 below. All choices for the left arm in this section can be made **independently** of that right arm. Choose \(n,m>0\) and strict supports
\[
 -X+nY>S\quad\text{on the actual }AC,\qquad X+mY>T\quad\text{on the actual }BC .
\]
They may use STEP §3 on either side by reflection. No cut support is required here. Define the two lines and their lower envelope by
\[
 L(X)=(S+X)/n,\qquad R(X)=(T-X)/m,\qquad
 W(X)=\min(L(X),R(X)),\qquad X_c=(nT-mS)/(n+m).
\]
They meet at \(X_c\). The graph of \(W\) misses both upper arcs by strict support. Take
\[
 U=\min(u,X_c),\quad P<U,\quad D=U-P,\quad 0\le\lambda\le1/m.
\]
Assume \(L(P)>0\), \(L(P)>b_L(P)\), \(R(u)>b_L(u)\), and that \(L(X)>b_L(X)\) on \([P,u]\). The latter follows from the comparison at \(P\) if \(n\beta\le1\) with (1), or for constant \(b_L\). Require \(R(u)>0\) as well.

From \((u,W(u))\) follow the graph left to any \((q,L(q))\) with \(P<q<U\) and then continue on the straight leftward ray
\[
                        Y=L(q)+\lambda(q-X),\qquad X\le q .
\]
This entire arm misses the base. On the graph use monotonicity of \(b_L\) and of \(R\) and the hypothesis on \(L\). Farther left use \(b_L(X)\le b_L(q)<L(q)\). No point of \(BD\) has abscissa \(X\le u\). The arm misses \(BC\) since \(X+mY\) cannot increase along the outgoing ray. Its ordinate remains positive, so the upper cell misses \(AB\) on this side. The left lower cell misses \(CD\) by abscissa.

**A sufficient test for one transverse crossing of the outgoing ray** is
\[
 F=p^2-x^2-H^2 <
 \frac{4E(H+\lambda x+E)}{1+\lambda^2},\qquad E=D(1/n+\lambda).           \tag{2}
\]
Indeed every intersection of \(AC\) with the complete line \(Y+\lambda X=L(q)+\lambda q\) must be on its outgoing ray by the strict support on \(AC\). The scalar level on the right lies strictly between the endpoint levels \(-\lambda x,H\), using \(P>-S>-x\), \(q<0\), and \(S<nH\). As \(q\) varies the available levels have width \(E\). If every regular trial had at least three crossings, the total variation of \(Y+\lambda X\) would be at least \(H+\lambda x+2E\). The perpendicular coordinate \(X-\lambda Y\) has displacement \(x-\lambda H\). Hence the integral triangle inequality gives
\[
             (1+\lambda^2)p^2\ge(H+\lambda x+2E)^2+(x-\lambda H)^2 ,
\]
contrary to (2). The area formula and Sard give a transverse single hit in the open interval. The straight ray can be joined to the preceding graph at its original corner because the knot misses that corner.

For a uniform test over \(-w<u<0\) use \(U=\min(-w,X_c)\) in the width, and check \(R(0)>\max(0,b_L(0))\). The same \(P\) and the condition on \(L\) through zero then suffice.

### 4. A bent right arm without the right ellipse

Choose fresh \(n,m,S,T\) and the same lines, now requiring \(-X+nY>S\) on **both** the actual \(AC\) and a left cutting arc. Only actual support \(X+mY>T\) on \(BC\) is needed. Put
\[
 U=\max(u,X_c),\qquad P>U,\qquad D=P-U,\qquad 0\le\lambda\le1/n .
\]
Require \(W(X)>0\) and strict clearance above both portions of the base on \([u,P]\). On the outgoing ray from any \((q,R(q))\), \(U<q<P\), require base clearance for \(Y=R(q)+\lambda(X-q)\), \(X\ge q\). Simple sufficient checks for all of these clearances are
\[
 L(u)>Z,\quad R(P)>Z,
\]
or, with \(N>n\) and the \(A_N\) of STEP,
\[
 \begin{split}
 L(u)&>\max\{Z_-,\min(Z,(A_N+u)/N)\},\\
 R(P)&>\max\{Z_-,\min(Z,(A_N+P)/N)\},\qquad \lambda\ge1/N .              \tag{3}
 \end{split}
\]
Indeed the bound for \(BD\) is nondecreasing with slope at most \(1/N\). The line \(L\) rises faster, \(R\) falls, and all the outgoing rays rise at least as fast. Condition (3) also works with \(\lambda<1/N\) when \(R(P)>Z\).

Follow the graph of \(W\) to \(q\) and then the outgoing right ray. This arm and its whole lower cell stay in \(-X+nY\le S\), hence miss the left cut and \(AC\). Every intersection of the full line \(Y-\lambda X=R(q)-\lambda q\) with \(BC\) is on the outgoing ray. The level lies strictly between \(-\lambda y,H\). For the lower bound use \(q<T<y\) and \(R(q)>0\). For the upper bound if \(q\ge0\) use \(T<mH\), and if \(q<0\) use \(R(q)\le L(q)\), \(S<nH\), \(\lambda\le1/n\). By the same variation argument as on the left, a sufficient test for a transverse single crossing is
\[
 G=q_{BC}^{\,2}-y^2-H^2<
 \frac{4E(H+\lambda y+E)}{1+\lambda^2},\qquad E=D(1/m+\lambda).          \tag{4}
\]
Here \(q_{BC}\) is the length of \(BC\), distinct from the trial abscissa \(q\). For a uniform test over \((-w,0)\) take \(U=\max(0,X_c)\), and use \(u=-w\) in the left clearance. Monotonicity of the clearance margin proves the rest.

### 5. Combining the arms and optimizing the tests

The two graph origins at \(u\) can have either height order. Join them by a vertical step, with the downward ray starting at the lower one. The vertical line below the higher origin misses both upper arcs because that origin satisfies both of *its own* actual supports. It has one transverse base hit below the lower origin. The lower cells lie in \(X\le u\) and \(X\ge u\), respectively. The right lower cell only meets the dividing line up to its own origin, even if the left origin is higher. Thus the two cut exclusions still hold. The upper cell lies above the positive arms and misses \(AB\). Clipping outside a sufficiently large box gives polygonal disks as in §1. Either arm can instead be the corresponding one in STEP, with its own hypotheses. A uniform success over \((-w,0)\) therefore gives exactly STEP (4).

To maximize either bound (2) or (4), write \(i=1/n, b=x\) on the left or \(i=1/m,b=y\) on the right. The expression to maximize is
\[
             4D\frac{(i+\lambda)[H+iD+\lambda(b+D)]}{1+\lambda^2}.
\]
The optimal angle \(\arctan\lambda\) bisects the angles of \((i,1)\) and \((H+iD,b+D)\), clipped to the permitted interval. This follows from the cosine product identity. The unclipped maximum is
\[
      2D\big[i(H+iD)+b+D+\sqrt{1+i^2}\sqrt{(H+iD)^2+(b+D)^2}\big].
\]
Alternatively a chosen rational slope only requires the explicit width
\[
 D>\frac{\sqrt{(H+\lambda b)^2+(1+\lambda^2)F_i}-(H+\lambda b)}
              {2(i+\lambda)}
\]
with \(F_i=F\) or \(G\). These tests use only support and variation on the actual arcs. They do not require crossing counts on a hypothetical ellipse.

## OVERSHOOT

### 1. The short bottom half opposite a nearly straight upper arc

Take \(\beta>0\) and \(AD\) of length \(l_-=d\). The reflected estimates apply when the sign is reversed. For a fixed \(0<r<x\), continuity gives a point of abscissa \(-x+r\) on this arc. Let \(s\) be its arclength from \(A\), \(Y\) its ordinate and \(U,V\) the half-deficits in the reflected geometry. Then
\[
 U\ge ar+ts,\qquad V\ge K(Y-v)+\beta(d-s),\qquad 4UV\le G .
\]
At this abscissa the ordinate satisfies
\[
 Y\ge -H_r,\qquad
 H_r^2=\tfrac14(d^2-x^2)\big(1-(x-2r)^2/d^2\big).
\]
Indeed if \(Y<0\), replacing the endpoint ordinate \(v\ge0\) by zero only decreases the focal sum of distances. This is then the vertical radius formula for the ellipse at that abscissa. The case \(Y\ge0\) needs no replacement. Thus, with \(t>0\),
\[
       G\ge4(a+t)r\,\big[\beta(x-r)-K(v+H_r)\big]_+ .             \tag{1}
\]
For any \(0\le b\le H_r\) one can improve (1) by splitting at \(-b\). For \(Y\ge-b\) use \(b\) in place of \(H_r\). For \(Y\le-b\) use \(U\ge ar+t\sqrt{r^2+b^2}\) and \(d-s\ge\sqrt{(x-r)^2+(v+b)^2}\). One may also replace \(\beta(x-r)-K(v+H_r)\) by
\(\beta\sqrt{(x-r)^2+(v+H_r)^2}-K(v+H_r)\), since \(K>\beta\) makes the lower expression increasing in \(Y\). In particular the zero-excess limit \(G=0\) implies \(v+H_r\ge\beta(x-r)\) for all such \(r\), on simplifying the square.

### 2. A local alternative to a whole-ellipse requirement in STEP §5

Keep the left and right ray tests of [STEP §5](2-rays.md#step), specifically the conditions (5). When a negative \(u\in(-w,0)\) has exactly one regular hit on the base, \(BD\) lies strictly to its right. Hence in the third line of (5) one can use the maximum of
\[
              nZ,\qquad w+nP_R(-w)                                 \tag{2}
\]
in place of \(A_n\), where \(P_R\) is given in [TENT §3](3-variation.md#tent). Indeed for \(X\ge0\) the bound \(nZ\) suffices. On \([-w,0]\) convexity bounds \(-X+nY\) by the larger of the endpoint bounds if both come from \(P_R\). At zero the upper bound from \(P_R(0)\) might exceed \(Z\), so use (2) only when \(P_R(0)\le Z\); otherwise use \(nP_R(0)\) instead of \(nZ\) in its first entry or keep the original bound. No change of the other two conditions is needed.

For the contribution from \(AD\) to the left outgoing clearance use the reflected inequality \(Y\le v+G/[4(a+t)(x+X)K]-\beta |X|/K\) for \(X\in(-x,0]\). This can be negative when \(G\) is small. A height bound below zero suffices for clearance of that portion, but the covering arm itself must remain above \(AB\).

## WINDOWS

The trials in [TENT](3-variation.md#tent) require simultaneous support from two cuts. There is a version that tests two separate windows and can use different heights and inclinations to do so. For \(u<0\) the whole left cell misses \(CD\) by abscissa; for \(u>0\) the whole right cell misses \(CD\) instead. In particular each window can use [STEP](2-rays.md#step) and its variants and the moving vertex can be used in the other window. The maximum ordinate on each base half is treated separately, with no sign assumption on their difference.

### 1. The width account

Write \(W=(h-a)/2\). For the negative window take \(0\le w_L<x\), and on the right \(0\le w_R<y\), with \(w_L+w_R>W\). On either side we may require three base crossings only over the reduced width \(w_i-\tfrac12\min(D_i,2w_i)\), using the actual horizontal variation deficits of TENT. It suffices to show that a regular unique hit on either reduced window implies the unknot. One can also prove this on the entire proposed window on either side. The result follows by the same area formula as in TENT. Width zero is permitted for one side.

### 2. One-sided TENT

For \(u>0\) use TENT for the right support and the left trial rays, with \(w_L=0\) **in all the geometric inequalities**, even if the other window uses a positive nominal width. The condition on \(S_L\) may use **only the left ellipse**, with no left cut, no gain and \(Z_L=z(0)_+\) or a valid upper bound on it. Indeed (2) of TENT at \(u=0\) persists across this positive window by the Lipschitz bound. The lower right sector misses \(CD\) by abscissa. The right interval of inclinations uses the same angular test with this choice of \(n\), but only needs clearance from the left upper arc. Reflect for \(u<0\).

### 3. A sharp uniform height on the short half

For \(AD\) when \(\beta\ge0\), put \(c_0=G/(4(a+t)),\ U_0=J_-/2\). Then
\[
 \max_{AD}Y\le v+K^{-1}\max\{c_0/x,\ U_0-\beta(x-c_0/U_0)\}
                                                                    \tag{1}
\]
when \(U_0>0\). In fact for a point of abscissa \(X=-d\) with \(0\le d<x\), use
\(K(Y-v)\le\min(U_0,c_0/(x-d))-\beta d\).
On the part before the two upper bounds meet, the expression is convex, so it suffices to test \(d=0\) and the transition to the decreasing affine cap. If the transition lies left of zero use \(U_0\le c_0/x\). For \(d\ge x\) only the affine bound is needed and for \(d\le0\) the first entry suffices. This also covers \(G=0\). Independently one may keep the original cap. A useful modification for STEP §4 over \(X\le-d_0\le0\), where \(0\le d_0<x\), is to replace \(c_0/x\) by \(c_0/(x-d_0)-\beta d_0\) when \(d_0\le x-c_0/U_0\). Otherwise use \(U_0-\beta d_0\) directly.

### 4. One-sided staggered trial on the left

Throughout this section \(u\in(-w,0)\), \(0<w<x\). Let \(Z_-\) be the bound on \(AD\) from §3 or any other. Suppose
\[
 Z_-/H+w/x<1,\qquad
     \sqrt{(x-w)^2+Z_-^2}+\sqrt{w^2+(H-Z_-)^2}>p.
\]
The left arm is as in STEP §2 from just above \(Z_-\), using any \(m\le1/\sqrt3\) whose upper right ellipse support exceeds \(mZ_-\). Use STEP §4 if smaller heights are required. No right cut is needed on this side.

For the right arm use the bent arm of STEP §5 with \(Z=\max(Z_-,Z_R)\) and \(Z_R\) a global height bound for \(BD\). In STEP (5) retain just
\[
 \min_{BC\ \mathrm{arc}}(X+m'Y)>m'(Z+d_R),\qquad
 \min_{AC\ \mathrm{arc\ and\ a\ left\ cut}}(-X+nY)>
        \max\{w+nZ_-,\,A_n,\,n(Z+d_R)\},
\]
with \(d_R=(\sqrt{H^2+G}-H)/2\). The bound \(A_n\) need only apply for \(X\ge-w\) on \(BD\), by uniqueness of the base hit, and [OVERSHOOT §2](2-rays.md#overshoot) applies. To see that these trials combine, connect the two origins vertically as in STEP-REVIEW §5. The vertical line up to the left origin misses \(AC\) by the left support in this display and is below the right origin chosen in the bent construction, up to arbitrarily small slack. Both full arm graphs stay above the base over their respective abscissae. The left lower cell still misses \(CD\) and the right lower cell misses the left cut. The top cell misses \(AB\).

## ANNULAR

Extension of [POLAR](2-rays.md#polar), [STEP](2-rays.md#step) and [WINDOWS](2-rays.md#windows). The sole change here is the way to certify the single crossing on the outward left arm in WINDOWS §4. It can be used whenever the projected upper arc has known clearance from the proposed origin, even if that origin is inside its length ellipse.

### 1. A radial-variation lemma

For a projected arc at positive minimum radius \(d_*\) from an origin with endpoint radii \(R,S\), total angular variation \(V\ge\pi\) implies
\[
    \ell\ge R+S+(V-\pi)d_*+\tfrac12 d_*^2(1/R+1/S).             \tag{1}
\]
Indeed, in polar coordinates the speed dominates
\[
       d_*|\theta'|+\sqrt{1-d_*^2/r^2}\,|r'|
\]
by Cauchy. Split at a minimum of \(r\), integrating the second term to get at least
\[
       \Phi(R,d_*)+\Phi(S,d_*),\quad
       \Phi(R,d)=\sqrt{R^2-d^2}-d\arccos(d/R).
\]
Now \(\Phi(R,0)=R\), and its derivative in \(d\) is \(-\arccos(d/R)\ge-\pi/2+d/R\). This proves (1), including equality of a radius with the minimum by continuity. All quantities are obtained from the actual projected arc. A spatial length upper bound can be used for \(\ell\).

### 2. A replacement for the left ellipse test

Use \(O_L=(-u,z)\) with \(0<u<w<x,\ z=Z_-+\epsilon\), in the setting of WINDOWS §4. Keep \(w/x+Z_-/H<1\). Take any \(0<m\le1/2\) with the right upper arc support for \(X+mY\) strictly above \(m Z_-\). Choose \(n_0>0\) and actual left arc support
\[
             -X+n_0 Y > w+n_0 Z_-+\sqrt{1+n_0^2}\,d
                              \quad\hbox{on }AC                       \tag{2}
\]
for some \(d>0\). This can be tested by [STEP §3](2-rays.md#step) with no cutting-arc requirement. It gives \(d_*>d\) at small enough \(\epsilon\). The two endpoint vectors about this origin have negative dot product, since
\[
                  -(x-u)u-z(H-z)<0.
\]
Their smaller angular spacing is therefore greater than \(\pi/2\). The whole arc is in a strict half-plane about the origin by (2), so the net angle in the intended direction is this smaller spacing. If every regular ray in the trial interval from leftward horizontal to upward slope \(1/m\) has multiple hits then the total variation is at least that spacing plus \(2\arctan(1/m)\), by multiplicity and the area formula. The trial interval is contained within the smaller spacing, as in STEP §2. Hence \(V-\pi>\pi/2-2m>1.57-2m\).

The sum of radii decreases in \(u,z\) in the indicated triangle by differentiation. A sufficient test is thus
\[
    p<\sqrt{(x-w)^2+Z_-^2}+\sqrt{w^2+(H-Z_-)^2}+(1.57-2m)d .      \tag{3}
\]
Strict comparisons survive the small upward perturbation of \(z\). This supplies the single left crossing by (1). If the radial sum alone exceeds \(p\), use the original WINDOWS argument. The rest of WINDOWS §4, including both the actual left arc **and** the left cut for the right arm, is unchanged. Its slope \(n\) need not equal \(n_0\).

The code uses \(1.5625\) in place of \(1.57\), dyadic \(m\), and chooses \(d\) as an upward enclosure of the missing nonnegative length divided by \(1.5625-2m\). If the missing length is zero its upward enlargement is positive. Applying (2) with that value proves the necessary strict inequality. The quadratic gain in (1) is presently optional.

## SLOPING-ANNULAR

### 1. A sufficient criterion

Use [WINDOWS §4](2-rays.md#windows) with a nominal left width \(0<w<x\). Suppose a positive regular \(u<w\) gives a unique base hit at abscissa \(-u\). It lies on \(AD\) and all of \(BD\) is to its right. Choose \(\lambda\ge0,\ m>0,\ \lambda m<1\), and \(0\le z\le Z_-\) or any \(z\ge0\) obeying
\[
     Y-\lambda(-u-X)\le z\qquad(X\le-u\text{ on }AD).
\]
For a single choice valid throughout the window take \(w<c<x\) and
\[
 \begin{split}
 P_-(s)&=v+\frac{G/[4(a+t)(x-s)]+(-\beta)_+(l_--x+s)}K,\\
 z&\ge\max\{0,P_-(w),\max(P_-(c),Z_-)-\lambda(c-w)\},             \tag{1}
 \end{split}
\]
where \(Z_-\) bounds the whole height on \(AD\). This is the reflected convex cap of [TENT §3](3-variation.md#tent). With \(s=-X\), use monotonicity for \(s\le w\), convexity minus the linear penalty on \([w,c]\), and the global bound beyond \(c\). A verified tighter value from TentHalf::height is also sufficient.

At \(O=(-u,z)\) raise the ordinate by a sufficiently small positive perturbation after all strict tests. Use left rays with inclinations between \(\arctan\lambda\) and \(\arctan(1/m)\) above leftward horizontal. They clear the whole base by (1) and uniqueness, and clear \(BC\) if its ordinary support exceeds \(m z\). Require \(w/x+z/H<1\) and
\[
   -X+nY>S\quad\hbox{on actual }AC,\qquad
   S\ge w+n z+\sqrt{1+n^2}\,d,\qquad d>0 .                        \tag{2}
\]
This forces distance greater than \(d\) to \(AC\), and the entire arc lies in a strict half-plane about \(O\). The smaller endpoint spacing in the intended direction is
\[
       \theta(u)=\frac\pi2+
             \arctan\frac{z}{x-u}+\arctan\frac{u}{H-z}.
\]
The trial interval is inside this spacing. If every regular trial has multiple crossings, angular variation satisfies
\[
 V-\pi\ \ge\ \theta(u)-2\arctan m-2\arctan\lambda
      \ \ge\ 1.5625-2m-2\lambda+\arctan\frac{u}{H-z}.
\]
In particular require \(1.5625>2m+2\lambda\). Apply [ANNULAR §1](2-rays.md#annular) and discard its quadratic gain. With \(R(u)=\sqrt{(x-u)^2+z^2},\ T(u)=\sqrt{u^2+(H-z)^2}\), the obstruction would require
\[
     p\ge R(u)+T(u)+d\left(1.5625-2m-2\lambda+
                                      \arctan\frac{u}{H-z}\right).
\]
The right side is decreasing on the whole window provided
\[
           \frac{x-w}{R(w)}>\frac{w+d}{H-z}.                     \tag{3}
\]
Indeed its derivative is at most the negative left side plus the right side of (3). Thus it suffices to prove
\[
            p-R(w)-T(w)<d(1.5625-2m-2\lambda+c_*),               \tag{4}
\]
where \(c_*\) is any lower bound on \(\arctan(w/(H-z))\). One arithmetic choice is \(s-s^3/3\) for \(s=w/(H-z)\), by integration of \(1/(1+s^2)\ge1-s^2\). Alternatively use \(c_*=0\) and the usual decrease of the radial sum inside the triangle, in which case (3) is unnecessary.

The right arm may be exactly the bent arm of WINDOWS §4 with the old **global** \(Z_-\) and \(Z\). In particular, at its own slope \(m'=1/2\) require
\[
 \begin{split}
 S_G(m')&>m'(Z+d_R),\qquad d_R=(\sqrt{H^2+G}-H)/2,\\
 \min_{AC\text{ and a left cut}}(-X+nY)
       &>\max\{w+nZ_-,\,A_n,\,n(Z+d_R)\},\\
 A_n&=\tfrac12\big(nv-y+
          \sqrt{(y+nv)^2+(1+n^2)(l^2-y^2-v^2)}\big).
 \end{split}                                                       \tag{5}
\]
Different \(n\) in (2) and (5) are allowed, although a common one works below. The vertical joining step misses both upper arcs because each endpoint clears them by its own supports. At the tested abscissa the sole base point lies below both origins. The top misses \(AB\), the left cell misses \(CD\) by abscissa, and the right cell misses the selected cut by (5). This is exactly [STEP-REVIEW §§4–5](2-rays.md#step-review), with just the left ray interval changed. Hence a successful trial forces at least three base hits on almost every level of this left window of a knotted boundary. Taking \(w>W=(L-t-a)/2\) is conclusive by itself, by WINDOWS §1. A smaller successful window can be combined with a separately certified right width.

## QUADRANT

Derivation from [LORENTZ §1](1-foundations.md#lorentz) and [STEP §3](2-rays.md#step). This replaces the support and radius test by a quadratic on the actual disk. Only clearance of the actual upper arc is claimed. Coordinates follow [STRETCH](1-foundations.md#stretch).

### 1. Eliminate the upper time without a chosen support

Let \(P=(X,Y,Z)\) run on \(AC\) at arc length \(j\). Define the two squared distance deficits
\[
  h_A=j^2-|P-A|^2,\qquad h_C=(p-j)^2-|P-C|^2,\qquad
  j_0=\frac{F+2x(X+x)+2HY}{2p}.
\]
Then \(h_A,h_C\ge0,\ 2p(j-j_0)=h_A-h_C\). In the opposite edge product of LORENTZ the factors are
\[
 \begin{split}
  K_B&=1+(j-t)^2-|P-B|^2
      =2a(X+x)-2t j_0+(1-t/p)h_A+(t/p)h_C ,\\
  K_D&=1+(p+\beta-j)^2-|P-D|^2
       =2K(H-Y)+2\beta(p-j)+h_C .
 \end{split}                                                        \tag{1}
\]
Assume \(0\le t\le p,\ -p\le\beta\) and \(E=l^2-y^2-v^2\le4\). Write \(\beta_+=\max(0,\beta),\ \beta_-=\min(0,\beta)\). In particular \(\beta_-\) is **nonpositive**. Let
\[
  U=2a(X+x)-2t j_0,\qquad
  V=2(K+\beta_+)(H-Y)+2\beta_-(p-j_0).
\]
Then \(K_B\ge U,\ K_D\ge V\). The latter uses \(p-j\ge H-Y\) if \(\beta\ge0\) and the nonnegative coefficients \(-\beta/p,1+\beta/p\) of the two deficits if \(\beta<0\). Thus
\[
             \boxed{\quad U>0,\ V>0,\ UV>E\quad}                 \tag{2}
\]
defines a forbidden open convex region for the projected **actual** arc. Convexity follows from concavity of the sum of logarithms for \(E>0\), and from the two linear conditions if \(E=0\). No condition on the unknown out-of-plane coordinate, tangent direction or opposite arclength is needed. A polygon lies entirely in this region if all its vertices do.

Write \(P_0=\nabla U,\ Q_0=\nabla V\) in the projection plane, so
\[
 P_0=2(a-tx/p,-tH/p),\qquad
 Q_0=2(-\beta_- x/p,-K-\beta_+-\beta_- H/p).
\]
Suppose both first coordinates are nonnegative and the second ones nonpositive. This holds if \(K+\beta_++\beta_- H/p\ge0\) under the T conditions above. Thus the forbidden region contains the entire quadrant to the right and below any of its points. The arc \(AC\) cannot wind around such a point \(O=(-u,z)\) by the long way, since the rightward ray is avoided. For \(u,z\ge0,\ u/x+z/H<1\), this fixes the intended smaller angular increment from \(A\) to \(C\), including \(z=0\).

### 2. A disk and all its right and downward translates

At \(O=(-w,z)\) set \(b=U(O), c=V(O)\). For a positive radius \(d\), the following are sufficient for the whole closed disk to lie in (2):
\[
 \begin{split}
 b&>|P_0|d,\qquad c>|Q_0|d,\\
 bc-d|bQ_0+cP_0|+
       \frac{d^2}{2}(P_0\cdot Q_0-|P_0||Q_0|)&>E .                 \tag{3}
 \end{split}
\]
Expand the product at displacement \(h\) of norm at most \(d\). The least eigenvalue of the symmetric product of the two gradients is the coefficient shown, by taking their normalized difference and sum as eigenvectors. The coefficient is nonpositive. This yields (3) also for parallel gradients or if either vanishes. The linear and quadratic minima need not occur at the same displacement, so this is a sufficient test.

Under the gradient signs, every \(O'=(-u,z')\) with \(u\le w,\ z'\le z\) has the same disk clearance. Compactness or (3) with strict inequalities allows a small upward perturbation as well. Hence (3) can replace the left actual support (2) of [SLOPING-ANNULAR](2-rays.md#sloping-annular) and the proof of the intended angular lift. Its clearance holds directly for all points on the arc and all these origins. All hypotheses about the base, opposite arc and opposite **cut** still apply. The independent reflected trial is valid.

### 3. Roofs and connecting paths

The convex hull of the lower-right quadrants of any vertices satisfying (2) is disjoint from \(AC\). This gives a direct check for [DOUBLE-TRIOD §1](7-gates.md#double-triod) on any proposed roof by testing just its vertices. Use both (2) and its reflection at each vertex. Any two origins strictly avoiding both arcs by those tests can be connected by a straight line free of upper arc contacts. The base must still be checked separately. A sloped ray turning horizontal at a remote cap can similarly be tested on the finite part between certified vertices. Horizontal rightward continuation is free by the gradient signs.

A second test is to compare \(U>J\) at a vertex. Monotonicity in [LORENTZ §2](1-foundations.md#lorentz) gives \(K_B\le J\). This also excludes its quadrant. To combine this linear test with (2) one may use separate pieces, or clip the polygon to \(U\le J\) first. The union of the two excluded regions is not assumed convex.

## ORBIT

### 1. A supporting line with a known distance

As in [STRETCH](1-foundations.md#stretch), let \(A=(-x,0),B=(y,0), C=(0,H),D=(0,v)\), \(a=x+y\), \(p=|AC|_{\partial}\), \(q=|BC|_{\partial}\), \(t\in[0,p)\). Write
\[
 F=p^2-x^2-H^2,\quad J=1+(p-t)^2-y^2-H^2,\quad
 P=a-tx/p,\quad Q=tH/p .
\]
Every point \((X,Y)\) on the projected **actual** arc \(AC\) satisfies
\[
                  P X+Q(H-Y)\le (1-t/p)F/2 .                     \tag{1}
\]
Indeed the deficit \(K_B\) of that point relative to \(B\) is at most its terminal value \(J\), since the matched point of \(B\) is \(A\) and the deficit increases away from the match by LORENTZ §2. By [QUADRANT §1](2-rays.md#quadrant),
\[
        K_B\ge U=2a(X+x)- (t/p)\{F+2x(X+x)+2HY\}.
\]
Subtract \(J=2ax-2tp+F\) from the last expression and divide by two. This proves (1). The argument uses neither the sign of the stem slope nor the location of the base maximum. The line is a support of the arc in the sense of a closed half-plane containing it, with no tangency asserted.

For a center \(O=(u,r)\) strictly in the triangle, put
\[
        d=\frac{P u+Q(H-r)-(1-t/p)F/2}{\sqrt{P^2+Q^2}}.
\]
If \(d>0\), the projected upper arc misses the open disk of radius \(d\) about \(O\). This bound applies even inside the ordinary length ellipse of the arc.

### 2. A gain below total variation \(\pi\)

Put \(a_0=|O-A|,\ b_0=|O-B|,\ c_0=|O-C|,\ d_0=|O-D|\). Use the *projected* endpoint distances. If \(d_*\) is the true minimum distance to the projected arc, then the proof of ANNULAR (1) gives
\[
 p\ge a_0+c_0+(V-\pi)d_*+\kappa d_*^2,\qquad
 \kappa=\tfrac12(1/a_0+1/c_0)
\]
for **all** total absolute angular variations \(V\). In fact the Cauchy estimate on the two speed components and the two endpoint radial integrals used there never assume \(V\ge\pi\). Divide before replacing \(d_*\) by the lower bound \(d\). One obtains
\[
                V\le\pi-G,\qquad
 G=\kappa d-(p-a_0-c_0)_+/d .                                     \tag{2}
\]
Require \(G>0\). Then the net angle is the intended shorter spacing, with no extra turn. Use \(f\ge G/2\) for the entry \(f=(\pi-V)/2\) of this one piece in the polar inequality, retaining the actual endpoint radii and angles. More precisely one can use the upper bound \(\pi-\min(G,.5)\) in place of \(\Phi\) on \(AC\). All other entries still use their ordinary \(\Phi\) from POLAR and require their strict focal inequalities. In particular the proper diagonal between \(A\) and \(C\) requires \(a_0+c_0>\sqrt{1+(q-t)^2}\) independently, including when \(p\ge a_0+c_0\).

### 3. Source

The center coordinates in tryOrbit are arbitrary trial binary64 numbers. No search success, score or initial rejection is itself used as a proof. The call orbit checks each proposed center. The four cyclic orientation determinants and strict spacing conditions are those of polar.h. It uses (1) and a lower enclosure of \(d\) in (2), which weakens the result monotonically. If \(s\le \min(.5,G)/2\) is the nonnegative input to the sine bound, \(e\le s-s^3/6\le\sin s\) is available by taking the lower endpoint, with a floor at zero. Take \(f_0=\arcsin e\). The computed angle pair encloses \((\cos(f_0/2),\sin(f_0/2))\), so the same half-angle product test as in BOX-REVIEW §3 applies. In each comparison the four half-angles sum to at most \(\pi\), and all entries are nonnegative.

The base budget uses its two constituent arcs and its straight cut. For a crossing in the base interval check both possible \(AC\) budgets (actual and diagonal) with the worse of the two \(BC\) lengths. For a crossing in the \(AC\) interval itself only its actual budget enters while \(BC\) keeps the longer length. For a crossing in the \(BC\) interval test its actual length with each possible \(AC\) budget separately. These five strict inequalities are exactly sufficient for POLAR (P). Its wedge disjointness and isotopy proof now apply. The auxiliary search never uses the weaker actual-arc budget in place of a diagonal on a different interval.

## DISK-CODE

### 1. Choice of level

The enlarged scalar \(W\) in the function is strictly above the input's \((h-a)/2\). Require \(W<x\). Use the unique left level at \(-u\) whose existence with \(u+D_-^*/2<W\) follows from [SIGNED-PREFIX §1](5-contact.md#signed-prefix) and \(h_-+D_-^*/2\le(h-a)/2\). More precisely choose such a regular unique level at or above the infimum \(h_-\). The whole range \([0,W]\) is tested, or a finite union of closed subintervals with identical binary endpoints, the first starting at zero and the last ending at \(W\). Each subinterval \([s,w]\) may use independent parameters. One successful orientation suffices.

Use oriented abscissa \(d=-X\) on the half \(AD\). Let \(b=(-\beta)_+\), \(b'=\beta_+\), \(f=G/[4(a+t)]\). In [PROPAGATION §4](6-support.md#propagation), replace the right side by this left side and take the lower bound \(s\) for the chosen \(u\) in the nondecreasing loss. Thus every point \(d\ge u\) of this half has both caps
\[
 \begin{split}
 e&=(l_--x-2(W-s))_+,\qquad D=s e+e^2/2+b'(s+e),\\
 T&=\min\left(Z_-,v+\frac{J_-/2+b l_- - D}{K}\right),\\
 P(d)&=v+\frac{f/(x-d)+b(l_--x+d)-D}K \quad(d<x).
 \end{split}
\]
The independent global bound \(Z_-\) uses no subtraction. Choose \(z=\max(0,\min(T,P(w)))\) with upper enclosures. If \(z\) reaches \(T\) use \(\lambda=0\). Otherwise \(z\ge P(w)\). Pick the corner \(w<c<x\) as in SLANT-CODE and require
\(\lambda\ge\max(0,(\max(T,P(c))-z)/(c-w))\).
The cap \(P\) increases before \(x\), and is convex. Thus \(Y\le z+\lambda(d-u)\) on the whole outward part of \(AD\). These comparisons include any \(d\ge x\), using \(T\) past the corner. The global \(Z_-\) is never used with an unproved subtraction.

### 2. The left arm

The proof in [SLOPING-ANNULAR §1](2-rays.md#sloping-annular) applies with the following changes.

* Instead of (2) there one may use [QUADRANT §2](2-rays.md#quadrant), including its gradient guards. The disk and the rightward slit supply both clearance and the lift. In this case no linear support of \(AC\) is asserted or used for the left arm. The fallback is the unchanged actual support proof. The other upper arc's support is required regardless.
* In the gain use \(1.5703125<\pi/2\) and retain \(\arctan(z/(x-s))\), a lower bound for the corresponding endpoint gain throughout the subinterval. For each lower estimate on \(\arctan t\), truncate its nonnegative argument to 1 before using \(t-t^3/3\). The derivative comparison still uses the actual variable \(\arctan(u/(H-z))\) as in SLANT-CODE and the constant lower estimate for the other angle. The quadratically improved bound uses \(1/R(s)\) in place of \(1/R(0)\), since \(R\) decreases. The derivative guard and fixed binary radius suffice as before. Positivity of the gain lower bound before adding the last variable angle is required throughout. Here \(m\le.5,\ \lambda<.75\), so \(\lambda m<1\) regardless.
* The right bent arm's old independent support at \(m=.5\) clears the low left origin as \(0\le z\le Z_-\) is tested. A smaller \(m\) for the left arm is used only after verifying its support.

### 3. The right bent arm

The existing opposite cutting arc test and actual support test in [STEP §5](2-rays.md#step) apply. They need to bound \(-X+nY\) on the base to the right of the unique hit and at both origins, maintaining the collar free of the opposite upper arc. On \(BD\) we retain both the ellipse and [OVERSHOOT](2-rays.md#overshoot) at \(-w\le X\le0\), with the unchanged term \(n(Z+d_R)\) for positive \(X\). On \(AD\) in \(0\le d\le w\) one may use the **uncharged** cap
\[
             U(d)=v+\frac{f/(x-d)+b(l_--x+d)-b'd}K .
\]
Indeed the remaining arclength from such a point to \(D\) is at least \(d\) and at most \(l_--x+d\). Use the half-deficit bound and discard the nonnegative squared slack as in TENT §3. By convexity \(d+nU(d)\) is bounded by its two endpoint values. If \(U(w)\) is high one can use the global bound \(w+nZ_-\) over this whole interval instead. Thus the maximum of
\[
       nU(0),\quad w+n\max\{z,\min(Z_-,U(w))\},\quad n(Z+d_R)
\]
suffices for this half and both heights in the rising graph of STEP. In particular, the new cap is not subject to the signed loss used **outside** the unique level. On a right graph with initial vertex at \(-u\), the height of the left support line there is strictly above \(z\), and strictly above the base point on that vertical. The right support line is higher than \(Z\) until its prescribed bend. Their lower envelope therefore rises strictly above the left origin at that initial abscissa, and the part shown in STEP lying above the base still does so, by the pointwise support just proved. The vertical step is below both upper arcs by their strict supports on the right construction. The left lower cell still misses \(CD\); the right lower cell still misses the cutting arc on the high side of the left support. STEP §1 concludes.

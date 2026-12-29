# A second alignment for Lebesgue's convex universal cover

Private working manuscript, 29 December 2026. Computer-assisted proof. The final section on obstructions distinguishes partial results from an optimality theorem.

## 1. Statement

Let \(C\) be the infimum of the areas of convex plane regions \(\Omega\) such that for each convex plane set \(K\) of diameter one there are \(Q\in O(2)\) and \(t\in\mathbb R^2\) with \(QK+t\subset\Omega\). The motion may depend on K. In particular reflections are allowed.

**Theorem 1.** There is a compact convex region \(\Omega\) containing an isometric copy of every plane set of diameter at most one, with
\[
 0.84408098544779 < |\Omega| < 0.84408098545045 .
\]
Thus \(C<0.844080985451\).

The construction follows the slanted hexagon of Gibbs [G], the upper boundary and balanced alignment of Gu [Gu], the support estimate of Du [D], and the parameters of Tiruviluamala [T]. We replace one line at the lower left. A pair of reflected images can now both fail at that line. We use their contacts to force a second alignment of the same body with the regular hexagon. At this alignment two contacts are too close to the side midpoints for either of the possible failures to occur. All of the cuts are respected by a single motion. The numerical proof uses elementary interval arithmetic, implicit differentiation, and triangles between successive tangents. No search output is needed.

### Completion and existence

Every nonempty set of diameter at most one extends to an inclusion-maximal such set K by the chain union argument. It equals the intersection of the closed unit disks about its own points, hence is compact and convex. At a support point x with unit outer normal n put \(E=\{x-y:y\in K,\ |x-y|=1\}\). This set is nonempty, since otherwise compactness permits a small move in direction n. Its vectors have mutual inner products at least \(1/2\), so their positive cone is closed. Indeed their compact convex hull stays away from zero. The cone contains n. Otherwise separation gives a displacement positive against n and nonpositive against E. Subtracting a small multiple of any member of E makes the latter inequalities uniformly strict. By continuity and compactness a sufficiently small step in this displacement stays in all defining disks, a contradiction. For every \(z\in K\) and \(e\in E\), \(2(x-z)\cdot e\ge |x-z|^2\). A positive combination giving n has coefficient sum at least one, so \(|x-n-z|\le1\). Consequently \(x-n\in K\). Thus the support values in every opposite pair of directions sum to one. The opposite contacts differ by the unit normal because their projection is one and their distance at most one. This proves their uniqueness. This form of the planar completion argument follows [Gu, §1.1].

We may therefore restrict the input to bodies of constant width one. This also establishes equivalence of the formulations with arbitrary sets, convex sets, and diameter equal to or at most one. Closing a convex covering region preserves area. Finite area and the included disk of radius \(1/2\) imply boundedness. In fact, translating that disk to the origin, a point at distance R gives a triangle of area \(R/2\) in the cover. A minimizing sequence after such translations has a Hausdorff convergent subsequence by Blaschke selection. Area is continuous on compact convex sets. For each fixed input, its witnessing orthogonal maps and translations have a convergent subsequence, giving an inclusion in the limit. Thus C is attained.

## 2. Alignments

Write \(e(t)=(\cos t,\sin t)\), \(R_t\) for positive rotation, \(J=R_{\pi/2}\), \([x,y]=Jx\cdot y\), \(L_0=\pi/3\), and
\[
 r=\sqrt3/2,\quad u=(1,0),\quad v=(1/2,r),\quad w=(-1/2,r),\quad
 j=Jv,\quad k=-Jw.
\]
Let \(S,W\) be the reflections with axes v and w. The ambient hexagon is
\[
 \mathcal H=\{x: |x\cdot m|\le 1/2\text{ for }m=u,v,w\}.
\]
For a width-one body with support function h, write \(h(t)=h(e(t))\) and set
\[
 g(t)=h(t)-h(t+L_0)+h(t+2L_0)-1/2.
\]
The relation \(u-v+w=0\) makes g translation invariant. Constant width gives \(g(t+L_0)=-g(t)\). If \(g(\theta)=0\), rotate by \(-\theta\) and translate to set the supports at u and v to \(1/2\). All six sides then have support \(1/2\). Conversely every placement in the hexagon has these six supports. For such a placement the contacts opposite u,v,w are
\[
 M(d)=(-1/2,d),\qquad N(b)=-v/2+bj,\qquad L(c)=-w/2+ck
\]
respectively, with \(|b|,|c|,|d|\le r/3\). The other three are obtained by adding the respective normals. Write \(O(d)=M(d)+u\). Every direction has support at least \(1-1/\sqrt3>0\) by the circumradius, so 0 is interior.

We use Gu's selection lemma [Gu, §1.2]. For any \(0<\delta<L_0/2\) an alignment can be chosen such that
\[
 g(-\delta)g(\delta)\le 0.\tag{1}
\]
For an antiperiodic piecewise linear g with no zeros at its nodes, the number of zeros modulo \(L_0\) is odd, by sign change. If two have circular distance \(\delta\), either gives the desired product. Otherwise the sum, over zeros, of the number of zeros in the open arc of radius \(\delta\) about each one is odd. Self-counts contribute once and pairs twice. Hence one arc contains an odd number of sign changes, giving the result at its center. Approximate an arbitrary continuous antiperiodic g uniformly by such functions, extending the approximation on a period of length \(L_0\) with opposite endpoint values by antiperiodicity. Pass to a subsequential limit of the centers. This includes the identically zero case. Rotations by \(L_0\) negate g, while S and W both change \(g(t)\) to \(g(-t)\), as follows by reversing the three terms and using the period \(2L_0\). Hence all twelve symmetries preserve (1).

## 3. Geometry of the region

The four parameters for the unchanged upper part are those of [T],
\[
 (a,b_0,c_0,\tan(\delta/2))=10^{-15}
 (125314243603025,36833544750384,125694965253976,49448704685906).
\]
Let \(\psi=2\arctan(2a)\), \(\sigma=\pi/6-\psi\), \(p=e(-\psi)\), \(q=R_{L_0}p\). Label the hexagon corners \(A,B,C,D,E,F\) in order of directions \(90,30,-30,-90,-150,150\) degrees. For each corner X denote its direction rotated by \(\pm\sigma\) by \(n_X^\pm\), and the deviation of the support of the placed body at this direction from \(1/2\) by \(X^\pm\). In particular
\[
 n_C^+=p,\quad n_E^+=-q,\quad n_A^-=Sq,\quad n_C^-=-Sp,
 \quad n_E^-=(-p_1,p_2).
\]
Set \(e_0=(-r,-1/2),\ f=j\). For centers x,y define
\[
 \mathcal T(x,y)=(x+y)/2+J(y-x)\sqrt{|y-x|^{-2}-1/4},
\]
the intersection of their unit circles to the left of the oriented line from x to y. Put
\[
 X(b,c)=\mathcal T(N(b),L(c)),\qquad
 D(c)=(c-r)/2+\sqrt{1-(3/4+rc)^2}.
\]
Here D with an argument denotes a scalar function. Indeed
\[
 |L(c)-M(d)|^2=3/4+r(c+d)+c^2+d^2-cd.\tag{2}
\]
This is strictly increasing separately for \(a\le c,d\le r/3\). On \([a,D(a)]\), D is a decreasing involution specifying distance one in (2).

The retained vertices are \(B=(1/2,r/3), F=(-1/2,r/3)\) and \(D_*=(0,-2r/3)\). Define
\[
\begin{aligned}
 Z&=O(-a), & H&=M(-a), & Z_b&=-N(a)=R_{L_0}Z,\\
 R_0&=f/(2f\cdot(-p)),&
 s&=\sqrt{1-(1/2-(R_0)_1)^2}-(R_0)_2,& Z_s&=O(-s),\\
 T_e&=\mathcal T(Z_s,Z_b),&
 I_e&=Z_b-q,& I_c&=M(a)+p,\\
 B_*&=Z-e(2\arctan(407932/10^8)).
\end{aligned}
\]
The last line is the new endpoint. The remaining points are
\[
\begin{aligned}
 d_0&=D(c_0),& G&=L(D(a)),& Q&=L(a),\\
 P_r&=N(a)+v,& P_l&=G+w,& I&=X(a,a),\\
 R&=X(b_0,c_0),& U&=X(-b_0,d_0),& h_*&=R-Q,\\
 T&=Q+(h_*-\sqrt{|h_*|^2-1}\,Jh_*)/|h_*|^2.
\end{aligned}
\]
For the final boundary piece put
\[
\begin{aligned}
 \beta(x)&=j\cdot x-\sqrt{1-(v\cdot x+1/2)^2},&
 \chi(x)&=k\cdot x-\sqrt{1-(w\cdot x+1/2)^2},\\
 x_t&=R+t(T-R), & \Gamma(t)&=X(-\beta(x_t),D(\chi(x_t))),\quad 0\le t\le1,\qquad V=\Gamma(1).
\end{aligned}
\]

Traverse the following list once counterclockwise,
\[
 F,H,B_*,T_e,I_e,N(a),D_*,G,I_c,Z,B,P_r,I,T,R,U,V,P_l,F.
\]
Use straight edges except for \(U\to V\) along \(\Gamma\) and the following short counterclockwise unit arcs.

| Arc | Center |
| --- | --- |
| \(H B_*\) | \(Z\) |
| \(T_e I_e\) | \(Z_b\) |
| \(G I_c\) | \(M(a)\) |
| \(P_r I\) | \(N(a)\) |
| \(I T\) | \(Q\) |
| \(V P_l\) | \(G\) |

Define \(\Omega\) to be the convex hull of this path. We show that the path is its boundary.

## 4. Boundary and exits

All strict algebraic comparisons below, including the inequalities on the whole interval of \(\Gamma\), are certified in §8. Incidences follow from the formulas. In particular \(p\cdot Z=q\cdot Z_b=1/2\), \(M(a)=-Z\), \(|R_0-Z_s|=1\), \(|T-Q|=1\) and \(R-T=\sqrt{|h_*|^2-1}\,J(T-Q)\).

### Two parameters along the top

On the path \(\Pi\) from I through T,R,U to V, both Cartesian coordinates strictly decrease. The arc IT has radius vectors in the second quadrant. On the two segments the coordinate differences have the stated signs, and on \(\Gamma\) both components of the derivative are negative. By symmetry \(I_1=0\). Throughout the rectangle \([V_1,0]\times[V_2,I_2]\), the four projections on v,w,j,k are positive and \(v\cdot x+1/2>r\), as follows from \(V_2>0,\ k\cdot V>0,\ v\cdot V+1/2>r\).

The two functions have the values
\[
\begin{array}{c|ccccc}
 & I&T&R&U&V\\ \hline
 \beta & a&\beta(T)&b_0&-b_0&-\beta(T)\\
 \chi & a&a&c_0&d_0&D(a)
\end{array}
\]
and \(\beta\) decreases strictly, while \(\chi\) is nondecreasing, with
\[
 0<b_0<\beta(T)<a<c_0<d_0<D(a)<r/3.
\]
Here are details to fix the square-root branches. At a unit circle about \(N(b)\) the smaller solution for b is \(\beta(x)\) when \((x-N(b))\cdot j>0\). The parallel statement holds for \(L(c),\chi,k\). On IT the two end radii have positive k projection, so \(\chi=a\). The gradient of \(\beta\) there has two positive coordinates, since \(r<v\cdot x+1/2<1\). For the upper inequality use the value at I. At I,R,U and along the moving pair defining \(\Gamma\) the indicated projections are positive.

On both straight segments the functions are convex with positive radicands, as checked at the endpoints. Their gradients are respectively the radius vectors from the two moving centers divided by the projection of that radius on j or k. Going from R to T the derivative of \(\chi\) ends at zero by tangency and the derivative of \(\beta\) starts positive by \((R-N(b_0))\cdot(T-R)>0\). From R to U, \((R-L(c_0))\cdot(U-R)>0\) and \((U-N(-b_0))\cdot(R-U)>0\) give the other monotonicities. Finally \(\beta(\Gamma(t))=-\beta(x_t)\) and \(\chi(\Gamma(t))=D(\chi(x_t))\) by the checked branches. This proves the table, \(\Gamma(0)=U\), and \(|V-G|=1\).

### Convexity

Write \(\nu(X,Y)=-J(Y-X)\). Since \([\Gamma',\Gamma'']>0\), the tangent to this piece turns strictly forward. At its end, differentiating the second circle constraint gives \(\Gamma'(1)\perp V-G\) by the tangency at T. The orientation is \(\Gamma'(1)\cdot J(V-G)>0\). The following rows of normals are in strictly positive angular order, each inside the sector bounded by its ends.
\[
\begin{gathered}
 -u,\ B_*-Z,\ \nu(B_*,T_e),\ T_e-Z_b,\ -q,\ -v,\\
 -w,\ G-M(a),\ p,\ u,\\
 v,\ I-N(a),\ I-Q,\ T-Q,\ \nu(R,U),\ -J\Gamma'(0),\ V-G,\ w .
\end{gathered}
\]
Each row has positive consecutive determinants and positive inner products with its first vector. Coincident normals at tangencies appear only once. In particular \(T-Q\) is also the normal of TR. The remaining corners turn from \(-v\) to \(-w\), u to v, and w to \(-u\). Segment orientations are fixed by \([X,Y]>0\) for successive vertices. The tangent therefore makes one nondecreasing turn. Projection on any initial outer normal can only decrease then increase back to its initial value, so every tangent supports the path. At corners the same holds for the full intervening cone. This proves the boundary assertion with a single traversal. The triangle \(FD_*B\) contains zero in its interior.

### The slants and the automatic pieces

At any alignment a rotation by a multiple of \(L_0\) gives
\[
 C^+\le0,\qquad E^+\le0.\tag{3}
\]
Indeed opposite deviations have opposite signs. Among one alternating triple of corners there are at least two nonpositive deviations. Rotate that pair onto C,E. We have \(d\ge-a\) from \(O(d)\) and \(b\le a\) from \(N(b)\).

For a unit arc of center o and normal n, any point \(y\in K\) with \(n\cdot(y-o)\le0\) gives \(h_K(n)\le 1+n\cdot o\) by diameter. It suffices to check a common witness at the two end normals, which generate the remaining rays.

* On \(HB_*\) use \(O(d)\) since \(d\ge-a\) and the normals have nonpositive second coordinate.
* On \(T_eI_e\), \(B^+\ge0\) gives a point \(Z_b+tJq\) on the q line. Since \(v\cdot Jq>0\) and \(v\cdot Z_b=1/2\), we have \(t\le0\). The normals have nonnegative dot product with \(Jq\).
* On \(G I_c\), \(F^+\ge0\) similarly gives \(M(a)+tJp\) with \(t\ge0\) using \(u\cdot Jp>0\). The normals have nonpositive dot product with \(Jp\). At G this support bound applied to \(L(c)\) gives \(c\le D(a)\) since \((G-M(a))\cdot k>0\).
* On \(P_r I\) use \(N(b)\), and on \(V P_l\) use \(L(c)\). The normals have nonnegative projection on j and k, respectively.

All other straight sides outside \(\Pi\) and \(B_* T_e\) are sides of the hexagon or lines in (3). If a point of K is outside the cover, the ray to it meets the boundary at a point z with \(tz\in K\) for some \(t>1\). We call z an exit. It is interior to K since 0 is interior. In particular its distance to every point of K is strictly less than one. A support inequality just verified at z would exclude such an exit because \(0\in\operatorname{int}\Omega\). Thus only \(\Pi\) and \(B_*T_e\) need further consideration.

## 5. Reduction to two pairs of exits

This reduction applies at any alignment in \(\mathcal H\), with no sign constraint on g. We follow [G, Gu] except for retaining the possibility of a second lower-left exit.

**Top.** At an exit \(x\in\Pi\) the strict distances to \(N(b),L(c)\) imply
\[
 b>\beta(x),\qquad c>\chi(x)\ge a.
\]
Thus \(C^->0\) by testing \(-Sp\) at \(L(c)\), since \(SL(c)=M(c)\). Also \(A^->0\) since \(Sq\) has positive coordinates and \(Sq\cdot V>1/2\).

**Lower left.** An exit on \(B_*T_e\) implies
\[
 E^->0,\qquad d<-s,\qquad C^-<0.\tag{4}
\]
The first follows by projection at both endpoints. For the second, the chord lies outside the open disk about \(Z_s\), by \((T_e-Z_s)\cdot(B_*-T_e)>0\). The chord lies below \(-s\), so \(d\ge-s\) would contradict strict distance to \(O(d)\).

Put \(l=R_0-Z_s\) and write \(y-R_0=\alpha f+\gamma Jf\) for any \(y\in K\) with \((-p)\cdot y\ge1/2\). Such witnesses exist by (3). We have \(\alpha\cos\sigma+\gamma\sin\sigma\ge0\). Since
\[
 l_2>0,\quad l\cdot f>0,\quad
 (l\cdot Jf)\cos\sigma-(l\cdot f)\sin\sigma>0,
\]
a nonnegative \(\gamma\) would imply \(l\cdot(y-R_0)\ge0\) and \(l\cdot(y-O(d))\ge1+l_2(-s-d)>1\). Hence every such witness has \(\gamma<0\), giving \(n_F^-\cdot y>n_F^+\cdot y\ge1/2\). This proves (4).

Suppose no symmetry of K in \(\mathcal H\) fits, starting in a position satisfying (3). For a lower-left exit consider the following cases, where primes refer to the new copy.

* If \(A^-\le0\), reflect about f. The new \((C^+,E^+,C^-)\) equal the previous \((C^-,A^-,C^+)\). This preserves (3) and forbids a top exit. The image of y above is an \(F^+\) witness with positive \(\gamma\), ruling out another lower-left exit.
* If \(A^->0\) and \(A^+\le0\), rotate by \(120^\circ\). The new \((C^+,E^+,C^-,A^-)\) equal \((E^+,A^+,E^-,C^-)\). The last two entries exclude the lower-left and top exits respectively.
* Otherwise \(A^-,A^+>0\). Apply W. The new \((C^+,E^+,C^-)\) equal \((-A^-,-E^-,-A^+)\). This gives (3) and forbids a top exit. Hence both K and WK exit \(B_*T_e\).

For a top exit reflect about v. The new \((C^+,E^+,C^-)\) equal \((-C^-,-A^-,-C^+)\), giving (3) and excluding (4). Thus K and SK both exit the top, at x and y respectively. The contact parameters for SK are \((-b,d,c)\). The two strict-distance tests and (2) imply
\[
 \beta(x)+\beta(y)<0,\qquad \chi(y)<D(\chi(x)),\qquad \chi(x)<D(\chi(y)).\tag{5}
\]
If either exit is between I and R inclusive, the other must lie between U and V by the \(\beta\) test. Conversely an exit between U and V forces the other between I and R by the \(\chi\) test. Relabel so \(y=\Gamma(t)\) and x is between I and R. Then \(\beta(x)<\beta(x_t)\le\beta(T)\), so \(x=x_s\) with \(s<t\). But then \(\chi(x)\ge\chi(x_t)\), contradicting \(\chi(y)<D(\chi(x))\). Consequently both exits belong to the open chord RU.

We have proved that every alignment failing for all twelve symmetries yields one of two patterns in some symmetry. The **upper pair** has exits of K and SK on RU, with \(c,d>c_0>a\). The **lower pair** has exits of K and WK on \(B_*T_e\), both satisfying (3). The choices at equality in all sign tests were included.

## 6. The first alignment

Choose a placement satisfying (1). To rule out the upper pair use the following one-sided version of Gu's chord estimate, following [D, T]. Write \(n_i=R_\delta m_i\) for \((m_0,m_1,m_2)=(u,v,w)\). Put \(H_0=L(c_0)-M(d_0)\), a unit vector by (2), and solve
\[
 -n_2=\alpha(-w)+\mu H_0.
\]
Both coefficients are positive and \((H_0)_2<0\). If \(y\in SK\cap RU\), then \(Sy,N(b),M(d)\in K\). Thus
\[
 g_K(\delta)\ge n_0\cdot Sy-n_1\cdot N(b)-1/2-\alpha/2-\mu(1+H_0\cdot M(d)).
\]
This uses \(h_K(n_2)=1-h_K(-n_2)\) and the projection onto \(H_0\) of the diameter disk at \(M(d)\). With \(P_b=U-N(-b_0),P_c=U-L(d_0)\), projecting the distances of y from \(N(-b),L(d)\) onto these unit vectors gives
\[
 -b\ge -b_0+\frac{P_b\cdot(y-U)}{P_b\cdot j},\qquad
 d\ge d_0+\frac{P_c\cdot(y-U)}{P_c\cdot k}.
\]
Both denominators are positive. The coefficients of \(-b,d\) in the lower bound for g are positive, so substituting yields an affine lower bound on the chord. It is strictly positive at U and R, by the checker. An upper pair would give the same result with K and SK interchanged, contradicting (1).

## 7. A lower pair forces another alignment

### Coupled contact inequalities

Suppose we have the lower pair. Write
\[
 D_e=T_e-B_*,\qquad z=B_*+tD_e,\qquad z'=B_*+t'D_e
\]
for exit points of K and WK respectively, with \(0\le t,t'\le1\). As \(WN(b)=O(b)\), both \(b,d\ge-a\). Define
\[
 E_*=B_*+t_0D_e,\qquad |E_*-WB_*|=1,\qquad 0<t_0<1.
\]
The root is unique because \(|B_*-WB_*|<1\). Put
\[
\begin{aligned}
 G_0&=E_*-WB_*,&
 d_m&=(E_*)_2+\sqrt{1-((E_*)_1-1/2)^2},&
 A_0&=E_*-O(d_m),\\
 \kappa&=-\frac{G_0\cdot WD_e}{G_0\cdot D_e},&
 a_d&=\frac{A_0\cdot D_e}{(A_0)_2},&
 a_b&=\frac{(B_*-Z)\cdot D_e}{(B_*-Z)_2}.
\end{aligned}
\]
Here \(G_0\cdot D_e,\kappa,a_d,a_b>0\), while \((A_0)_2,(B_*-Z)_2<0\). Project the differences \(z-Wz',z-O(d),z'-O(b)\) respectively on the unit vectors \(G_0,A_0,B_*-Z\). Each projection is at most one. Subtraction of the defining equalities gives
\[
 t_0-t\ge\kappa t',\qquad d_m-d\ge a_d(t_0-t)\ge a_d\kappa t',\qquad b+a\le a_b t'.\tag{6}
\]
The roles can also be interchanged. Hence \(-a\le b,d\le d_m<-11/100\).

At **every** alignment where all twelve symmetries fail, at least two of the three side contact parameters have absolute value exceeding \(11/100\). Indeed the upper pair has \(c,d>c_0>11/100\) and the lower pair has just been treated. A hexagon symmetry only permutes the three absolute values, because opposite contacts have equal displacements from the respective side midpoints. This conclusion used no restriction on g.

### A second zero

We may label the lower pair so that \(g_K(\delta)\le0\), by (1) and \(g_{WK}(\delta)=g_K(-\delta)\). For the remainder of this subsection take
\[
 \Delta=2\arctan(21123/10^5),\qquad n_i=R_\Delta m_i,
\]
so that \(\delta<\Delta<\min(\pi/6,\psi)\).

The opposite of the first slant in (3) gives a witness \(P=P_0-\xi Jp\in K\) on \((-p)\cdot P=1/2\), where \(P_0=Z-p\). Set
\[
\begin{aligned}
 h_1&=(P_0-O(d_m))\cdot Jp,\qquad
 \xi_m=h_1+\sqrt{h_1^2+1-|P_0-O(d_m)|^2},\\
 P_m&=P_0-\xi_mJp,\qquad m=P_m-O(d_m).
\end{aligned}
\]
Then \(|m|=1,\ m_2>0,\ m\cdot Jp<0\). Projecting \(P-O(d)\) on m gives
\[
 \xi_m-\xi\ge (d_m-d)m_2/(-m\cdot Jp).
\]
Write \(-n_0=\lambda A_0+\mu_1 G_0\) with positive coefficients. The diameter disks about \(O(d),Wz'\) give
\[
\begin{aligned}
 h_K(-n_0)&\le\lambda(1+A_0\cdot O(d))+\mu_1(1+G_0\cdot Wz')\\
 &=-n_0\cdot E_*-\lambda(A_0)_2(d_m-d)+\mu_1(G_0\cdot WD_e)t'.
\end{aligned}
\]
Since \(g_K(\Delta)=-1/2-h_K(-n_0)+h_K(-n_1)+h_K(n_2)\), apply the point tests \(N(b),P\) to the last two supports. With \(n_2\cdot Jp>0\), define
\[
 q_0=-1/2+n_0\cdot E_*-n_1\cdot N(-a)+n_2\cdot P_m,\qquad
 q_1=\lambda(A_0)_2+(n_2\cdot Jp)m_2/(-m\cdot Jp).
\]
We obtain
\[
\begin{aligned}
 g_K(\Delta)&\ge q_0+q_1(d_m-d)-\sin\Delta\,(b+a)-\mu_1(G_0\cdot WD_e)t'\\
 &\ge q_0+[q_1a_d\kappa-a_b\sin\Delta-\mu_1 G_0\cdot WD_e]t'>0 .
\end{aligned}
\]
Here (6) was used, and the checker gives \(q_0>10^{-7},q_1>0.83\) and a bracket greater than \(0.004\). By continuity there is a \(\tau\in[\delta,\Delta]\) for which \(g_K(\tau)=0\).

### Contact bounds at the second alignment

Write \(C=\cos\tau, S_0=\sin\tau\) and \(h_0=h_K(-R_\tau u), h_1=h_K(-R_\tau v)\). Denote the components of the corresponding contacts along \(R_\tau Ju,R_\tau Jv\) by \(s_0,s_1\). Let
\[
H_e=1-e_0\cdot B_*,\qquad \psi=2\arctan(2a),\qquad
(\alpha_0,\alpha_1)=(\pi/6,\psi),\qquad (H_0,H_1)=(H_e,1/2).
\]
The previous placement satisfies \(h_K(e_0)\le H_e\) by \(Wz'\), and \(h_K(-n_A^-)\le1/2\) by the slanted cut for \(WK\). These directions are respectively the positive rotates of \(-u,-v\) by \(\alpha_i\). Since \(0<\tau<\alpha_i\), interpolation of the two supporting halfplanes gives
\[
\begin{aligned}
 \min_{x\in\{B_*,T_e\}}(-R_\tau u\cdot x)&\le h_0\le C/2+2(H_e-r/2)S_0,\\
 C/2-d_m S_0&\le h_1\le C/2+a S_0,\\
 \frac{h_i\cos(\alpha_i-\tau)-H_i}{\sin(\alpha_i-\tau)}
 &\le s_i\le \frac{1/2-h_i C}{S_0}.
\end{aligned}
\]
The two lower bounds for the supports use \(z,N(b)\). Rotate by \(-\tau\), then translate by \(x=h_0-1/2, y=(h_1-1/2-x/2)/r\). The zero of g aligns the third pair too. The new offsets on the first two side pairs are
\[
d'=s_0+y,\qquad b'=s_1-rx+y/2.
\]
The preceding bounds imply \(|d'|,|b'|<11/100\) throughout the interval. The checker verifies this on 256 rational cells in \(\tan(\tau/2)\). Therefore neither bad pattern is possible for any symmetry of this new placement. At least one of the twelve copies fits. We do not need a new balanced-angle condition.

## 8. Certification and area

The proof uses the accompanying [checker](batches/fourth/mini-input/check.py). The [run output](receipts/5ecd673c6bdf/run.log) and [hashes](receipts/5ecd673c6bdf/SHA256SUMS) identify the checked files. The reproduction command from this directory is

```
python3 -I -B batches/fourth/mini-input/check.py
```

No external numerical library or data file is required. In the source `H` is the scalar \(1/2\), `O` is \(D_*\), `Y` is I, `V0` is V and `Ue` is \(B_*\). The contact constants \((b_0,c_0,d_0)\) are coded as `b,c,d`. `E` is \(E_*\), `G0` is \(G_0\), and `A` in the lower calculation is \(A_0\). The variable normals in §§6 and 7 are separate in the code. No numerical comparison with zero is used to deduce an exact incidence.

The interval endpoints are integers in units of \(10^{-50}\). Lower arithmetic bounds use integer floor, upper bounds use negative floor after negation. Products use all four endpoints. Reciprocation interchanges endpoints and rejects intervals meeting zero. Square root uses the integer square root after scaling, adding one unit to the upper endpoint. Tests of strict positivity require a strictly positive lower endpoint, with a guard against disabled assertions. Every unit direction given by a half-angle tangent t is evaluated as \((1-t^2,2t)/(1+t^2)\).

All comparisons through §7 except the moving boundary and second-angle estimates are evaluations of explicit expressions in these operations. The positive quadratic root for \(t_0\) uses rationalization. For the second angle, `offset_bounds` covers the entire closed interval of half-angle tangents by 256 equal closed subintervals. The cell bounds on supports extend from the lesser endpoint test on \(B_*T_e\) or the \(N(b)\) test up to the interpolated upper estimates. Lower and upper contact inequalities are evaluated with these entire intervals, including the possible translations.

For \(\Gamma\) take 512 equal intervals covering \([0,1]\). Differentiate its two unit-circle equations. For \(y=\Gamma(t)\), either moving center z, and \(m=y-z\),
\[
 m\cdot y'=m\cdot z',\qquad
 m\cdot y''=m\cdot z''-|y'-z'|^2.
\]
The two radii have strictly positive determinant. A system \(m\cdot Y=a,n\cdot Y=b\) has solution \(J(bm-an)/[m,n]\). The derivatives of the centers follow from the elementary derivatives \(-x/\sqrt{1-x^2}\) and \(-(1-x^2)^{-3/2}\) of \(\sqrt{1-x^2}\). Thus the branch, monotonicity and curvature tests hold on every cell. In particular the checks are independent of a choice of sampling density for the input bodies.

First replace curved pieces by their chords and sum determinants of consecutive vertices to get twice the polygon area. For a short unit arc whose consecutive radii have positive inner product and determinant t, the addition to doubled area is \(\arcsin t-t\). Use
\[
 \sum_{m=1}^{18}\frac{\binom{2m}m t^{2m+1}}{4^m(2m+1)}
\]
with error in \([0,t^{39}/(1-t^2)]\), since the omitted coefficients are between zero and one. For \(\Gamma\) replace UV by the inscribed broken line through all cell endpoints. On one cell let a and b be the endpoint velocities and h its chord vector. The tangent turns forward in a single quadrant, so the cap lies in the triangle between the chord and the two supporting tangents. Its doubled area is at most
\[
 \frac{[a,h][h,b]}{[a,b]}.
\]
Indeed the tangent intersection is at parameter \([h,b]/[a,b]\) along a from the first endpoint. The sum of these bounds is less than \(5.30\cdot10^{-12}\) in doubled area. The resulting outward interval, divided by two, lies between the two rational bounds in Theorem 1. This proves the theorem. \(\square\)

## 9. Status and the obstruction problem

The upper theorem gives no matching obstruction for arbitrary convex regions. The disk together with the Reuleaux triangle gives the exact two-body lower bound \(\pi/8+\sqrt3/4\) by the [hull formula and radial stability argument](notes/hull-stability.md). The larger value \(1677/2000\) is a reported computer-assisted lower bound [BG], listed as unrefereed. We have read its reduction and have not rerun its certificate. Neither it nor any previous numerical upper bound is a premise of Theorem 1.

A conditional obstruction comes from [disk contact rigidity](notes/hexagon-rigidity.md). A universal cover inside \(\mathcal H\) can have at most two further supporting lines tangent to the incircle, with normals 120 degrees apart when both occur. This does not establish that a minimizer is contained in such a hexagon, that both tangent contacts must be present, or that the nontangent boundary above is forced. The [primary-source index](SOURCES.md) distinguishes the conjectures from the available proofs.

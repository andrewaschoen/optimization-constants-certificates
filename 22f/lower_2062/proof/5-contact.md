# Contact

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## OBLIQUE-PAIR

### 1. A staggered triod with two different maximum heights

Use [WINDOWS](2-rays.md#windows) for a positive regular abscissa \(0<u<w-D_R/2\) having exactly one base preimage, where \(0<w<y\). Reflect the entire construction independently for the other window. As usual
\[
 A=(-x,0,0),\quad B=(y,0,0),\quad C=(0,H,0),\quad D=(0,v,0),
 \qquad a=x+y=\sqrt{1+t^2},\quad K=H-v=\sqrt{1+\beta^2}.
\]
The respective lengths of \(AC,BC,BD,AD\) are \(p,q,l=r+\beta,l_-=q-t-\beta\), where \(p+q=L+t,\ r=p-t>0,\ t>0,\ v\ge0\). Write
\[
 F=p^2-x^2-H^2,\quad G=q^2-y^2-H^2,\quad
 J=1+r^2-y^2-H^2,\quad J_-=1+(q-t)^2-x^2-H^2.
\]
Assume \(F,G\le4\). Here \(D_R=l-\int_{BD}|X'|\) and \(D_L\) is its reflection. The sum of the nominal widths must exceed \(W=(L-t-a)/2\). Indeed the positive horizontal travel on \(BDA\) equals \(W-(D_R+D_L)/2\). At a regular level in \((-x,y)\) with more than one hit, the number of positive crossings is at least one. If all regular levels in both shortened windows have multiple hits then the total positive travel exceeds its budget, even if one shortened window is empty.

Choose \(\nu,\lambda,m,n>0\) with \(m\nu<1,\ n\lambda<1\). Define separately
\[
 z_l=\max\big(0,\max_{ADB,\ X\le u}(Y-\nu(u-X))\big),\qquad
 z_r=\max\big(0,\max_{ADB,\ X\ge u}(Y-\lambda(X-u))\big).
\]
The unique hit is on \(BD\), so the entire \(AD\) lies in \(X<u\). Both maxima include the height at the unique hit. At the two origins \((u,z_l),(u,z_r)\), raised by the same sufficiently small positive amount, use the upward left and right trial rays of [ASYMMETRIC](3-variation.md#asymmetric), joining the origins by a vertical step and extending the vertical downwards from the lower origin.

Only the following cut condition is needed in addition to arc clearance and the angular tests:
\[
          \text{some proper cut lies entirely in }\quad X+mY>S,
                \qquad S=u+m z_l .                                  \tag{1}
\]
Indeed the closed lower left cell is in \(X\le u,\ X+mY\le S\) before the small perturbation, because its ray slope above leftward horizontal is below \(1/m\). When \(z_r>z_l\), the upward step borders the top and the right cells only. When \(z_l>z_r\), the whole step is below \(z_l\). Thus (1) works in either order. The right cell misses \(CD\) by abscissa and the top misses \(AB\) by height after perturbation. The nonconvex disk argument of [STEP §1](2-rays.md#step) and [STEP-REVIEW §1](2-rays.md#step-review) applies in both orders.

For example, given \(Z_l\ge z_l,\ Z_r\ge z_r,\ Z=\max(Z_l,Z_r)\), sufficient tests on the actual arcs are
\[
 \begin{split}
 S_G(m)&=\tfrac12(y+mH-\sqrt{(y-mH)^2+(1+m^2)G})>w+m Z,\\
 S_F(n)&=\tfrac12(x+nH-\sqrt{(x-nH)^2+(1+n^2)F})>n Z .
 \end{split}                                                       \tag{2}
\]
These put both vertices outside both ellipses and clear the vertical up to the higher vertex. They also clear the opposite upper arc from each ray. The trial inclinations are \((\arctan\nu,\arctan(1/m))\) on the left and \((\arctan\lambda,\arctan(1/n))\) on the right. For the left use [TENT (3)](3-variation.md#tent) with \(d=(1-m\nu)/(m+\nu)\). A sufficient inequality for \(Z_l\le H/2\) is
\[
 (1+d^2)F<4d\{x(H-Z_l)-d Z_l(H-Z_l)\}.                            \tag{3}
\]
Indeed the omitted \(u\)-terms \(Hu+d u(x+u)\) are positive. For the right it suffices that \(1-n\lambda\ge n+\lambda\). The spacing from \(B\) to \(C\) is obtuse at the right origin, with dot product \(-u(y-u)-z_r(H-z_r)<0\) and positive determinant by triangle interior. Hence total angle less than \(\pi\) suffices by [POLAR](2-rays.md#polar). The supports ensure each window is inside the relevant smaller angular spacing, as in TENT. Strict tests persist after raising both origins.

### 2. The first paired contact

Write \(T=X+mY,\ R=\sqrt{1+m^2}\). For \(S<\min(y,mH)\) suppose there is no full cutting ruling with \(T>S\) at both ends in the material half between \(AC\) and \(BD\). If \(mv>S\), the ruling \(CD\) gives an immediate contradiction. Otherwise let \(M\) at time \(s\) be the first point from \(B\) on \(BD\) where \(T=S\). Its mate \(P\in AC\), at time \(j\) from \(A\), has \(T(P)\le S\). This follows by continuity from every earlier point of \(BD\), at which the base endpoint has \(T>S\) and hence the mate has \(T\le S\).

Define on the base half
\[
 U(M)=\tfrac12(1+(s+t)^2-|M-A|^2),\qquad
 V(M)=\tfrac12(1+(r-s)^2-|M-C|^2),
\]
and \(L_B(P)=(1+(j-t)^2-|P-B|^2)/2\). All three are nonnegative. Use the spacetime scalar product with negative time square and put
\[
 Y_1=(s,M-B),\quad Z_1=(p-j,C-P),\quad N=(j-t-s,P-M).
\]
The first two vectors are future causal, \(N^2=1\) by the straight ruling, and
\[
 -Y_1\cdot Z_1=J/2-L_B(P)-V(M)
\]
by expanding the squares of \(Y_1+N+Z_1,\ Y_1+N,\ N+Z_1\). Along the spatial unit normal \(\mathbf n=(1,m,0)/R\) the first two components are \(-b,\ c'\), where \(b=(y-S)/R\) and \(c'\ge c=(mH-S)/R\). Projecting off this spatial direction and using reverse Cauchy gives
\[
 -Y_1\cdot Z_1\ge b c'+
    \sqrt{(b^2-Y_1^2)(c'^2-Z_1^2)}\ge 2bc .
\]
This part of SUPPORT-PLUS §3 works without equality of the two mate heights. It follows from [LORENTZ §2](1-foundations.md#lorentz) that **every point \(E\) of \(BD\) at or after \(M\)** satisfies
\[
             V(E)\le V(M)\le H_J(S):=J/2-2(y-S)(mH-S)/R^2.        \tag{4}
\]
In particular, if
\[
 S<S_J(m):=\tfrac12(y+mH-\sqrt{(y-mH)^2+R^2J}),
\]
a cutting ruling already exists since \(H_J(S)<0\). This recovers the usual diagonal test.

### 3. Same material half, one quadratic

Suppose \(z_l>0\) is supplied by \(E\in BD\) at \(X_E\le u\). Then
\[
 Y_E=z_l+\nu(u-X_E),\qquad T(E)=S-(1-m\nu)(u-X_E)\le S.
\]
Consequently \(E\) is at or after the first contact, even when \(BD\) is highly nonmonotone. Use [LOCAL-COST (1)](3-variation.md#local-cost) with
\[
 R_\beta(X)=\beta |X|+\tfrac12(\beta-|X|)_+^2,\qquad
 \nu K\ge|\beta|,\qquad 2m\beta_+\le K,\qquad m|\beta|\le K.
\]
The \(|\beta|\)-Lipschitz property gives
\[
 V(E)\ge K((S-u)/m-v)-\beta_+D_R-R_\beta(u)
       \ge K((S-w)/m-v)-R_\beta(w).                                \tag{5}
\]
For the last step \(w-u\ge D_R/2\). With \(\beta\ge0\) the function \(R_\beta\) increases on the positive axis. With \(\beta<0\) the coefficient of \(w-u\) is \(K/m+\beta\ge0\).

Combining (4) and (5), a sufficient test for (1) on **this entire branch** is
\[
 \boxed{\displaystyle\min_{S\in\mathbb R}
  \bigg\{K((S-w)/m-v)-R_\beta(w)-J/2+
           \frac{2(y-S)(mH-S)}{1+m^2}\bigg\}>0.}                  \tag{6}
\]
The minimizer is \((y+mH)/2-(1+m^2)K/(4m)\). If a smaller interval is used, clip the minimizer to it. The test only requires \(S<\min(y,mH)\) at the actual vertex, as follows from (2) or any valid replacement. It has no dependence on \(F\) beyond what might be used to establish the geometric hypotheses.

For \(m=1\) the minimizer is \((y+v)/2\). If \(w\ge\beta_+\), (6) becomes
\[
          w<w_{\rm same}:=
       \frac{yH-(y+v)^2/4-J/2-Kv}{K+\beta}.                        \tag{7}
\]
In particular a positive solution does not involve searching any marker label, angle, position or height. The distinct heights in §1 remove the need to handle an active \(BD\) point to the right of the tested abscissa in (6).

An optional gain, valid when \(D_R\ge f\) is independently certified, adds
\[
 \left(\tfrac12(K/m+\min(0,\beta))-\beta_+\right) f
\]
inside (6), directly from (5). For the prefix version in [PREFIX](4-prefix.md#prefix), \(u<w-\widetilde D_R/2\) with \(\widetilde D_R\ge D_R\) also permits any \(f\le\widetilde D_R\) here. This is one combined substitution and spends no other part of that price.

### 4. Opposite half or zero height

Use an upper bound \(Q_{\rm opp}(s)\) such that
\(S\le s+mQ_{\rm opp}(s)\) whenever \(0<u\le s\) and \(z_l\) is supplied by \(AD\) or is zero. An explicit choice follows in §5. First test \(w+mQ_{\rm opp}(w)<S_J(m)\). For a near miss there is a short correction using **one** chosen threshold \(S_0\ge w+mQ_{\rm opp}(w)\) below \(\min(y,mH)\).

If the cut (1) fails then there is no such ruling above \(S_0\) either. Take the first-contact pair of §2 for this larger threshold. Put
\[
 e=y-S_0,\quad \alpha=(x+S_0)/R,\quad c=(mH-S_0)/R,\quad
 \gamma=\alpha/c,\quad \rho=t/r,\quad H_*=H_J(S_0)\ge0 .
\]
The last inequality is necessary. Denote \(U=U(M),V=V(M)\). For any \(\xi\ge0\), the fictitious point \(M+\xi\mathbf n\) has squared distance to \(P\) at least \(|P-M|^2+\xi^2\), since \(T(P)\le S_0\). Use [LORENTZ §§1,3](1-foundations.md#lorentz) with squared width \(1+\xi^2\). Its diamond argument only needs a nonnegative attained test value. Thus
\[
            (U-\xi\alpha)(V+\xi c)\le (1+\xi^2)F/4 .
\]
A negative first factor is automatic. If \(U\ge\gamma V\), the maximizing quadratic vertex for the left minus right lies at \(\xi\ge0\). The discriminant bound then yields
\(U+\gamma V\le Q_*=\sqrt{F\gamma+F^2/(4c^2)}\), after dropping the nonnegative mixed term. In the other case use \(U<\gamma V\) directly. By (4),
\[
 U+\rho V\le Q'=\max\{Q_*+(\rho-\gamma)_+H_*,\,(\gamma+\rho)H_*\}.
\]
Expanding \(U,V\) as in [DUAL (2)](3-variation.md#dual) cancels time and leaves a nonnegative multiple of \(s^2-|M-B|^2\). Hence
\[
        Y_M\le Y_*=
        \frac{Q'-(a+\rho y)e-\rho J/2}{am+\rho(H+my)} .            \tag{8}
\]
If \(Y_*\le-\eta<0\), then the vertical variation on \(BD\) is at least \(v+2\eta\). Thus \(D_R/2\ge(v+2\eta)^2/(4l)\ge\eta^2/l\). For any verified upper bound \(w'\ge w-\eta^2/l\), either \(w'\le0\) or it now suffices to have \(w'+mQ_{\rm opp}(w')<S_J(m)\). This is a contradiction under the no-cut assumption. No loss from an independent marker may be added to this gain without further justification.

### 5. Elementary caps

Here are sufficient height bounds requiring only the basic product from [TENT §3](3-variation.md#tent). For \(X<y\) on \(BD\), respectively \(X>-x\) on \(AD\), use
\[
 M_R(X)=v+\frac{F/[4(a+t)(y-X)]+\beta_+(l-y+X)}K,\qquad
 P(X)=v+\frac{G/[4(a+t)(x+X)]+(-\beta)_+(l_--x-X)}K .
\]
They are convex, respectively nondecreasing and nonincreasing. The global height bounds
\[
 T_R=v+(J/2+\beta_+ l)/K,\qquad T_L=v+(J_-/2+(-\beta)_+ l_-)/K
\]
follow by monotonicity of \(V\) and its reflection. Take \(0<c_L<x,\ w<c_R<y\) and define
\[
 \begin{split}
 Z_0&=\max(0,P(0),P(-c_L)-\nu c_L,T_L-\nu c_L),\\
 Z_l&=\max(Z_0,M_R(w)),\\
 Z_r&=\max(0,M_R(w),M_R(c_R)-\lambda(c_R-w),T_R-\lambda(c_R-w)).
 \end{split}                                                       \tag{9}
\]
For \(AD\) at \(X\le0\) use convexity on \([-c_L,0]\) and the global bound farther left, yielding \(Y+\nu X\le Z_0\). Positive \(X\) already gives \(Y\le P(0)\). For \(BD\) at \(X\le u\) use \(M_R(w)\). At \(X\ge u\) there is only \(BD\) by uniqueness, and convexity on \([w,c_R]\) proves the stated \(Z_r\).

Let \(j_0=(l_--x)/2\ge0,\ b_s=\min(j_0,s)\). Use
\[
 Q_{\rm opp}(s)=\max(0,Z_l-\nu s,\ P(b_s)-\nu(s-b_s)) .            \tag{10}
\]
In this formula \(Z_l\) can be replaced by \(Z_0\). Indeed for an active opposite point the actual support is \((1-m\nu)u+m(Y+\nu X)\), increasing in \(u\) at fixed point. The largest possible \(X\) on \(AD\) is at most \(j_0\) by the horizontal displacement to that point and back to \(D\). Use \(X<u\le s\), convexity of \(P(X)+\nu X\) between 0 and \(b_s\), and the negative-axis bound from (9). This proves the property required in §4.


### 6. A simpler reflected arc test when the high point is on the opposite half

The staggered geometry has a second advantage. For the right angular test it suffices to have \(S_G(m)>w+mZ_r\), even when \(z_l>z_r\), provided the actual \(BC\) clears the support plane at the left origin. Thus when \(z_l\) is supplied by \(AD\), only the **plane reflection** of [REFLECTED §1](6-support.md#reflected) is needed. There is no angular loss to include in the product of the deficits at the high point. Keep the other tests in §1, including the independent cut. For \(z_l\) supplied by \(BD\) or zero require the old ellipse test at that origin, for instance \(S_G(m)>w+m\max(0,M_R(w))\).

Choose \(S_0\le S_G(m)\) and consider only \(S\ge S_0\) from an active point \(E\in AD\). Put \(X=X_E\), and suppose \(X\ge d_0>-x\). For \(d_0=0\) it is enough to check \(w+m(Z_0-\nu w)<S_0\) from (9). For \(0<d_0<w\) also check \(w+m(P(d_0)-\nu(w-d_0))<S_0\) by convexity. Let
\[
 H_w(S)=K((S-w)/m-v)+\beta_+ w-(-\beta)_+(l_--x-w).
\]
If \(\nu K\ge|\beta|\) then, for \(d_0\le X\le u\le w\), the full deficits at \(E\) with respect to \(B,C\) obey
\[
 \begin{split}
 K_B &\ge 2(a+t)(x+X),\\
 K_C &\ge 2\{H_w(S)+(\nu K-|\beta|)(w-X)\}.
 \end{split}                                                       \tag{11}
\]
Indeed \(Y_E=(S-u)/m+\nu(u-X)\ge(S-w)/m+\nu(w-X)\). The remaining length on \(AD\) is at least \(X\) and at most \(l_--x-X\). Use
\(K_C\ge2K(Y_E-v)+2\beta(l_--s_E)\), with \(s_E\) measured from \(A\). This gives (11) with the signed overhang retained.

For \(H_w(S_0)>0,\ S<\min(y,mH)\), the actual support holds whenever
\[
 G-\frac{4(y-S)(mH-S)}{1+m^2}
  <4(a+t)\min_{X=d_0,w}(x+X)
               [H_w(S)+(\nu K-|\beta|)(w-X)] .                     \tag{12}
\]
The minimum on the right is over just the two endpoints by concavity in \(X\). In fact \(T(E)\le S\), so failure of actual support would give the reverse inequality by [REFLECTED (1)](6-support.md#reflected). The simpler derivative guard
\[
             (a+t)(x+d_0)K/m\ \ge\ (y+mH-2S_0)/(1+m^2)             \tag{13}
\]
suffices for (12) throughout \(S\ge S_0\) in the required range. The left side of (12) is nonpositive at \(S_0\) and has decreasing derivative, whereas both affine bounds on the right start strictly positive and have at least as great a derivative. If the guard fails, take the two quadratic minima on the actual \(S\) interval. The lower left angular test still uses \(Z_l\). The actual upper support at that origin, together with the \(BC\) ellipse test at the right origin, clears both the vertical step and the left trial rays.

## CROSS-CONTACT

### 1. Pick two scarce levels on the same strip

Use subscripts \(i=R,L\) for the positive window and its reflection. The local coordinate \(X_i\) is respectively \(X,-X\). The local material half is \(B_iD=BD,AD\), with lengths \(l_i=l,l_-\), signed parameters \(\beta_i=\beta,-\beta\), local horizontal distances \(y_i=y,x\), opposite distances \(x_i=x,y\), and \(r_i=l_i-\beta_i\). Write \(F_i=F,G,\ J_i=J,J_-\) for the two sets of inputs of the cut test. Put \(D_i=l_i-\int_{B_iD}|X_i'|\,ds\).

Let \(W_0>W=(L-t-a)/2\), with \(W_0<\min(x,y)\). On a putative knotted strip there exist **simultaneous regular unique** levels \(u_R>0,-u_L<0\) on the full base, satisfying
\[
            u_R+u_L+(D_R+D_L)/2<W_0 .                              \tag{1}
\]
Indeed on each open side take the infimum of the regular unique levels in local coordinates, using \(y_i\) for the empty set. Every regular level below this infimum consumes a positive crossing in the traversal \(BDA\), by parity. Their sum is therefore at most \(W-(D_R+D_L)/2\), by the area formula. Neither set can be empty. Approximate both infima from within their sets using the strict slack. One can use the same argument with the [PREFIX](4-prefix.md#prefix) losses in place of \(D_i\) if the discarded parts avoid both level intervals up to the required infima.

First bracket the two levels \(b_i\le u_i\le g_i\). For example prove all regular levels below \(b_i\) have multiple hits without any debit to (1), then set \(g_i=W_0-b_j\), \(j\ne i\). It is also valid to bracket \(u_i+D_i/2\) first, provided the resulting bounds used for the actual \(u_i\) are justified. No cut has to be proved separately at the larger endpoints \(g_i\).

Apply [OBLIQUE-PAIR §1](5-contact.md#oblique-pair) on each sign. Require the two actual arc and angular checks throughout the brackets, using either (2)–(3) there or valid conditional replacements. Let \(z_i\) denote the local **left** height \(z_l\) of that construction in orientation \(i\). Define
\[
 T_i=X_i+m_iY,\quad S_i=u_i+m_i z_i,\quad
 H_i(S)=J_i/2-2(y_i-S)(m_iH-S)/(1+m_i^2).
\]
Each \(S_i<\min(y_i,m_iH)\). A strictly higher cutting ruling in either orientation proves the unknot. Therefore if the strip is knotted both first-contact pairs exist, \(S_i\ge S_{J_i}(m_i)\), and the marker \(M_i\in B_iD\) satisfies
\[
             V_i(E)\le V_i(M_i)\le H_i(S_i)
       \quad\text{for every }E\in B_iD\text{ with }X_i(E)\le u_i .  \tag{2}
\]
Indeed the definition of \(z_i\) gives \(T_i(E)\le S_i\) for **all** those points, using \(m_i\nu_i<1\). Hence the first contact occurs no later than any of them. This is the essential ordering.

### 2. Assigning the two peaks

For each positive \(z_j\), choose a supplying point \(E_j\). Then
\[
 X_j(E_j)\le u_j,\qquad Y(E_j)=z_j+\nu_j(u_j-X_j(E_j)).
\]
When the supplier is on the opposite material half \(B_iD,\ i\ne j\), require a bound \(X_j(E_j)\ge d_j\ge0\). For many data even a substantial positive \(d_j\) is immediate. In the local variables of orientation \(j\), use \(Z_0,P\) from OBLIQUE-PAIR (9)–(10) and verify
\[
 (1-m_j\nu_j)g_j+
 m_j\max\{Z_0,\ P(d_j)+\nu_jd_j\}<S_{J_j}(m_j).                   \tag{3}
\]
All opposing points with \(X_j\le d_j\) then give too small a support by convexity on \([0,d_j]\), the negative-axis bound, and monotonicity in the level. Thus \(X_i(E_j)\le-d_j\), as required for (2). A direct bound \(X_i(E_j)\le u_i\) suffices for the distinct-half case below.

If \(z_j=0\), it may be assigned to a free material half using the point \(D\) and just \(Y(D)=v\ge0,\ V_i(D)=0\). If both positive heights have the same supplier half we treat them in §4. In all other cases there is an assignment of **different** material halves to the two heights. This includes both opposite suppliers at once. Write \(j(i)\) for the height assigned to material half \(i\). Then
\[
      H_i(S_i)\ge V_i(M_i)\ge V_i(E_{j(i)})
                   \ge K(z_{j(i)}-v)-\beta_{i,+}l_i.               \tag{4}
\]
The final estimate is the ordinary expansion
\(V_i(E)=K(Y-v)-\beta_i L_2+(L_2^2-|E-D|^2)/2\)
for remaining length \(L_2\). It applies globally, including the zero-height convention.


### 7. A separate one-sided improvement for a fast first-contact trial

Here is a way to strengthen the scalar [CONTACT-CODE §3](5-contact.md#contact-code) test without the full two-height comparison. When picking the two levels by §1, one can discard **any** prefix of \(B_iD\) that stays in \(X_i>u_i\). The price available in place of \(D_i\) in (1) is then
\[
         \widetilde D_i=s+X_i(s)-y_i+
                          \int_s^{l_i}(1-|X_i'|)\,ds .             \tag{13}
\]
To justify the quantifier, let the two infima of §1 be \(h_i\). Any prefixes chosen after the levels have been picked lie above \(u_i\ge h_i\) in their local coordinates. None of the positive crossings forced on the inner intervals need those pieces. The remaining positive variation is exactly \(W-\sum_i\widetilde D_i/2\), by [PREFIX §1](4-prefix.md#prefix), so \(\sum h_i+\sum\widetilde D_i/2\le W\). Choosing \(u_R+u_L<h_R+h_L+W_0-W\) proves (1) with the adjusted prices for **all** such choices. Taking the longer of a previously discarded valid prefix and the new prefix gives a price at least as large as either one individually.

Under an opposing no-cut assumption take the first contact at any upper threshold \(S_0\ge S_i\) below both foci. Every earlier point is in \(T_i>S_0\), hence in \(X_i>u_i\) by §1. Thus this first contact itself is a valid endpoint of the discarded prefix, with no requirement \(s\le y_i-w_i\). Suppose (8) of OBLIQUE-PAIR gives \(Y_M\le-\eta<0\) for this threshold, write \(e=y_i-S_0,\ R=\sqrt{1+m_i^2}\), and omit the orientation subscripts. Then (13) yields
\[
 \boxed{\displaystyle
  \widetilde D\ \ge\
  \sqrt{(e-m\eta)^2+\eta^2}-(e-m\eta)
                  +\frac{(v+\eta)^2}{2(l-e/R)} .}                \tag{14}
\]
Indeed \(X_M=S_0+m z\) with \(z=-Y_M\ge\eta\), and the prefix length dominates the chord omitting the third coordinate. The function \(\sqrt{(e-mz)^2+z^2}-(e-mz)\) is nondecreasing for \(z\ge0\), since the second norm component increases and the first decreases. The suffix length is at most \(l-e/R\), and the suffix must recover the entire ordinate \(v+\eta\). If \(l\le e/R\) the positive recovery is impossible. If the other half's triod forces an opposing peak \(E\) on this material half of ordinate at least \(h\ge v\) and with \(X_i(E)\le u_i\), use \(2h-v+\eta\) in place of \(v+\eta\) in (14), by the proven order.

One can use the larger of (14) and the previous prices to reduce a nominal width in the following precise way. If each orientation proves that any unique level has either the desired triod cut or \(u_i+\widetilde D_i/2\ge w_i\) for a permitted discarded prefix, then (1) with \(W_0=w_R+w_L>W\) is a contradiction. Pick the two infima as above. If \(W_0\) exceeds a focal distance one may still use the proof whenever unique levels on both sides exist. A side with no unique level simply consumes its whole focal distance and needs no prefix. Old branches proved using the fixed smaller price transfer to the larger chosen price. This argument changes the conclusion of a stand-alone side trial to a statement at the pair of scarce levels, which suffices for the combined width test.

## FIRST-REVIEW

### 3. A stronger prefix substitution in firstSame

Use \(f\) from [PREFIX §2](4-prefix.md#prefix), including its zero fallback, and any \(g\ge(w-f/2)_+\) with \(g<y\). Consider a nonempty reduced window \(0<u<w-\widetilde D_R/2\). Let \(E\) supply \(z_l>0\) on \(BD\). It lies **after** the discarded prefix, since \(X_E\le u<w\) and that prefix stays in \(X\ge w\). Write \(D_E,D_2\) for the usual absolute horizontal deficits on \(BE,ED\), and \(\widetilde D_E=\widetilde D_R-D_2\ge D_E\). Put
\[
 b=\beta_+,\qquad k=\tfrac12(K/m+\min(0,\beta)),\qquad
 L_g(S)=K((S-g)/m-v)-R_\beta(g).
\]
The old slope guards give \(k\ge b\). Under those same guards,
\[
 \boxed{\quad V(E)\ \ge\ L_g(S)+k(\widetilde D_E-f)_+ .\quad}       \tag{A}
\]
Indeed [LOCAL-COST (1)](3-variation.md#local-cost), with only the remaining deficit used, gives
\[
 V(E)\ge L_g(S)+2k(g-u)-bD_2
       \ge L_g(S)+k(\widetilde D_E-f)+(k-b)D_2.
\]
If \(\widetilde D_E\ge f\) this suffices. Otherwise, when \(b=0\), use the first bound and \(g\ge u\). When \(b>0\), PREFIX §2 implies \(Y_E<v\) since \(E\) is after the prefix. Then \(S=u+m z_l\le u+mY_E<g+mv\), so \(L_g(S)<0\) and \(V(E)\ge0\) suffices.

Thus the ordinary price in firstSame can be evaluated at **\(g=P.w\) in both width occurrences**, including \(R_\beta(g)\), with **no further additive gain**. The existing test can remain as an alternative. For exact \(g=w-f/2\), negative \(\beta\) gives the old gain, while positive \(\beta\) improves the price by at least \(\beta f\) beyond the old gain. This strengthening uses the prefix's recovery property. An arbitrary lower bound on \(\widetilde D_R\) alone does not supply that property.

### 4. An inequality at the first contact itself

Now put \(R=\sqrt{1+m^2}\), \(d=y-S>0,\ c=mH-S>0\), both differences **unnormalized**. Denote by \(s\) the arclength \(BM\), by \(D_M\) the absolute horizontal deficit on \(BM\), and put
\[
 \epsilon=s^2-|M-B|^2,\qquad
 \psi=\frac cR\left(\sqrt{(d/R)^2+\epsilon}-d/R\right)\ge0.
\]
The reverse Cauchy estimate of OBLIQUE-PAIR §2, keeping the first squared slack, gives
\[
 V(M)+L_B(P)+\psi\le H_J(S).
                                                               \tag{B}
\]
It applies equally at the larger firstOther threshold \(S_0\). Since \(X_M=S-mY_M\), integration of \((|X'|,Y',Z')\) from \(B\) to \(M\) gives
\[
 (s-D_M)^2\le(d+mY_M)^2+\epsilon.
\]
Also \(V(M)=J/2-rs+yd+(H+my)Y_M+\epsilon/2\). Combining these with (B),
\[
 rD_M\ge d(y+2c/R^2)+(H+my)Y_M+\epsilon/2+\psi
                    -r\sqrt{(d+mY_M)^2+\epsilon}.                 \tag{C}
\]
This uses the **prefix ending at the first contact**, before the high point. There is no assumption of monotone horizontal motion.

Here is a convenient elimination of \(\epsilon\). Choose \(\alpha\ge0,\ 0<\gamma\le1\), write
\[
 P_\gamma(S)=\tfrac12\left(r/\gamma-\{d+(1+\alpha)c\}/R\right)_+^2,
 \quad {\cal I}=\{(1,1),(-1,-1),(\gamma/R,0)\}.
\]
Then
\[
 \boxed{\quad
 rD_M+\alpha\psi\ \ge\
 \min_{(i,j)\in{\cal I}}
   \{d(y+2c/R^2-ri)+(H+my-rmj)Y_M\}-P_\gamma(S).
 \quad}                                                         \tag{D}
\]
For the proof put \(b_0=d/R,\ z=\sqrt{b_0^2+\epsilon}-b_0\) and
\(\Omega=\max(|d+mY_M|,\gamma b_0)\). Squaring shows
\[
 \sqrt{(d+mY_M)^2+\epsilon}\le\Omega+z/\gamma,
 \qquad \epsilon/2=b_0 z+z^2/2 .
\]
The remaining quadratic in \(z\ge0\) has lower bound \(-P_\gamma(S)\). Expanding \(-r\Omega\) gives the three entries in (D). The entry \((-1,-1)\) allows the contact to lie to the right of \(B\).

## CONTACT-CODE

### 1. Windows and the origins

Fix the tested side, positive after reflection. Use the power of its own prefix, so \(0<u<w-\widetilde D_R/2\le g\). The unique level, if any, has \(AD\) wholly in \(X<u\). Put \(z_l,z_r\) as in OBLIQUE-PAIR §1. Their maximum is the old asymmetric tent \(z(u)\), including clipping at zero. Thus the old bounds \(Z,Z_0\) and \(-u+n z(u)\le nZ_0\) remain valid. The left support at \(nZ_0\) therefore clears both origins and the intervening vertical segment. R.rays checks the left trial with maximum \(Z\), irrespective of their order.

When firstSame is inactive one may keep the **original** single vertex and its original ordinary or coupled tests. When it is active for the selected \(m,\nu\), use the two origins, raised by the same arbitrarily small positive amount. In this case the separate guard
\[
 S_G(m)>g+m\max(v,T_R(g,\lambda),0)
\]
is required. It gives ordinary ellipse clearance at the right origin, since its maximum comes only from \(BD\) or zero. It also handles the left origin if supplied by \(BD\) or zero. If \(AD\) attains the left maximum, use its own ordinary or coupled comparison below. This proves actual right arc support at **both** origins, hence throughout the vertical segment. The upper-right trial uses the right origin and either the ordinary polar test or the obtuse shortcut. When the coupled test is needed, the source conservatively requires the shortcut. The actual cutting arc is needed at the *left* origin only, by the geometry of OBLIQUE-PAIR §1. The wall heights can be supplied by different halves.

### 2. Left maximum from BD

Write \(A_m=1+m^2,\ U=(y+mH)/2\), and use \(R_\beta(w)\) as in OBLIQUE-PAIR §3. The exact minimum in (6) there is
\[
 \frac K m(U-w-mv)-R_\beta(w)-J/2
       -\frac{(y-mH)^2}{2A_m}-\frac{A_m K^2}{8m^2}.
\]
This follows by completing the square. Use the optional prefix improvement there with the verified lower bound \(f\le\widetilde D_R\). Indeed
\[
 \frac K m(w-u)-\beta_+D_R+R_\beta(w)-R_\beta(u)
 \ge [\tfrac12(K/m+\min(0,\beta))-\beta_+]f
\]
under the checked guards. For \(\beta<0\) the \(R\)-difference is \(\beta(w-u)\); for \(\beta\ge0\) it is nonnegative. The firstSame call returns an upper bound on \(|\beta|/K\) when this support is available, otherwise 2, beyond all trial inclinations. The actual test requires \(\nu\) at least the returned value. All branches are for strict inequalities. No marker correction was added to this price.

### 3. Left maximum from AD or zero

The previous marker, unpriced and reflected branches on the opposing peak remain available. Another sufficient test, firstOther, uses \(S_0=g+m\bar Q(g)\) rounded up and requires \(S_0<S_G\). Here \(S=u+m z_l\le S_0\) by forward monotonicity of each opposing point's tent expression, also for the zero alternative. Failure of a cutting ruling strictly above \(S\) implies failure strictly above \(S_0\). If \(S_0<mv\), \(CD\) itself supplies a cut. Otherwise use (8) of OBLIQUE-PAIR at that upper threshold. Negative \(H_J(S_0)\) suffices by itself. When \(Y_*<0\), the true \(D_R/2\) is at least \(Y_*^2/l\), since an ordinate this low must recover to \(v\). Use the enlarged reduced endpoint
\[
                       g'=\max(0,w-Y_*^2/l)
\]
rounded upward. This uses the original nominal width. The successful \(g'=0\) case means there can be no nonempty reduced crossing window under the assumed no-cut condition. Otherwise require \(g'+m\bar Q(g')< S_J\), now giving the required cut. The upper arc was already covered using \(S_0\). A zero height belongs to this branch regardless of which material arc attains it. Thus the split trials include all cases without demanding agreement of the selected cut between alternative maximizers.

## SIGNED-PREFIX

### 1. Which prices may be used together

Let \(h_i\) be the infimum of regular levels hit exactly once in local coordinates on each side, taking the focal distance \(y_i\) if there are none. Each side consumes at least \(h_i\) of positive variation of the full base by the one-dimensional area formula. Let \(s_i^*\) be the **first** time at which the local abscissa reaches \(h_i\) on the material arc from \(B_i\) to \(D\), using zero for the empty-set convention. Define
\[
 D_i^*=s_i^*+h_i-y_i+\int_{s_i^*}^{l_i}(1-|X_i'|)\,ds .
\]
As in CROSS-CONTACT (13), each of the two discarded parts stays outside the two open intervals being counted. Consequently
\[
                        \sum_i(h_i+D_i^*/2)\le W.                  \tag{1}
\]
Extending a discarded prefix by \(ds\) adds \((|X_i'|+X_i')ds\ge0\) to its price. Thus (1) dominates the corresponding inequalities using **any pair** of shorter prefixes.

To prove a nominal width \(w<y\) on the right, suppose \(h+D^*/2<w\). In particular the unique set is nonempty. Choose a regular unique level \(u\ge h\) with \(u+D^*/2<w\). If the ordinary PREFIX trial of length \(\sigma\le y-w\) is used, that prefix is in \(X\ge w>u\), and its price is at most \(D^*\). Likewise every point before the first marker \(M\) at a threshold \(S_0\ge S=u+m z_l\) has \(T=X+mY>S_0\). For all \(X\le u\), the definition of the left tent and \(m\nu<1\) give \(T\le S\), so the arc before \(M\) stays in \(X>u\). Both prefixes therefore end no later than \(s^*\). Using the **longer** of them in the price gives \(\widetilde D\le D^*\), hence
\[
                   u+\widetilde D/2 < w,\qquad u\le g,
               \quad g\ge(w-f/2)_+ ,
\]
where \(f\) is the fixed prefix lower loss and \(g\) the rounded-up value used in the code. All former one-sided branches evaluated with their old prices are still valid. The new test proves \(h+D^*/2\ge w\). Summing two successful widths greater in total than \(W\) contradicts (1), including if one width is zero. No assumption \(W<\min(x,y)\) is needed. If a side has no unique level it already supplies every \(w<y\).

### 2. The same-half cost

Assume the firstSame guards and the no-cut case, with the positive left height supplied by \(E\in BD,\ X_E\le u\). Put the first marker at the **actual** \(S\). Use
\[
 d=y-S,\quad c=mH-S,\quad R^2=1+m^2,\quad b=\beta_+,\quad
 k=(K/m+\min(0,\beta))/2>0,\quad k\ge b,\qquad \zeta=1-b/k.
\]
Both prefixes in §1 end at or before \(E\). Write \(D_E=\widetilde D-D_2\) where \(D_2\) is the ordinary deficit on \(ED\). Let \(s\) be arclength to \(M\), and let \(Y=Y_M\). The signed prefix price \(P=s-(d+mY)\) is nonnegative. For \(D_{ME}\) the ordinary horizontal deficit between the marker and \(E\), one has
\[
                     D_E\ge P+D_{ME}.
\]
This inequality follows by ending the discarded prefix at the marker itself. If the fixed prefix ends even later, the price can only increase.

With \(h_0=H+my-rm\), the exact relation for \(V(M)\) in FIRST-REVIEW §4 and \(V(M)\le H_J(S)\) give
\[
 rP\ge p(S)+h_0Y,\qquad
 p(S)=d(y-r+2c/R^2).                                             \tag{2}
\]
Only nonnegative slack is dropped. In particular neither a bound by the absolute value of \(d+mY\) nor a penalty for squared chord slack is needed.

Put \(q_g(S)=K((S-g)/m-v)-R_\beta(g)-H_J(S)\). The basic LOCAL-COST estimate in FIRST-REVIEW §3, with the remaining deficit \(D_2\), gives
\[
 0\ge q_g(S)+2k(g-u)-bD_2
     \ \ge\ q_g(S)+k(D_E+\zeta D_2-f).                           \tag{3}
\]
This uses \(K\nu\ge|\beta|\), the signs of \(R_\beta\), and \(2(g-u)\ge\widetilde D-f\). It does not require \(Y_E\ge v\). Write \(Z=D_E+\zeta D_2-f\).

### 3. Eliminate the marker ordinate

Choose any \(a_0,a_1\ge0\) and put
\[
 A_i=\sqrt{1+a_i^2},\quad B_i=A_i-1,\quad
 e_0=B_0/A_0,\quad q_0=(a_0+B_0m)/A_0,\quad
 a_2=\sqrt{B_1^2+2B_1\zeta}.
\]
Project the chord \(BM\) with the functional \((\Delta x,\Delta y)\mapsto\Delta x-a_0\Delta y\), measuring \(\Delta x\) toward the axis. This gives \(d+mY-a_0Y\le A_0 s\), hence
\[
                            P\ge-q_0Y-e_0d.                       \tag{4}
\]
On \(ME\) integrate \(|X'|+a_1Y'\le A_1\). On \(ED\) integrate \(\zeta |X'|-a_2Y'\le \zeta+B_1\). This last estimate also holds for \(\zeta=0\). The two terms involving length combine exactly. Substitution of \(s=d+mY+P\) yields
\[
 D_E+\zeta D_2\ge
 A_1P-(a_1-B_1m)Y+B_1d+(a_1+a_2)Y_E-B_1l-a_2v .                  \tag{5}
\]
Assume \(h_0+r q_0>0\) and
\[
 \lambda=\frac{a_1-B_1m+A_1q_0}{h_0+r q_0}\ge0,\qquad
 A_1-\lambda r\ge0,\qquad \chi=B_1-(A_1-\lambda r)e_0 .
\]
Using (2) with multiplier \(\lambda\) and (4) with multiplier \(A_1-\lambda r\) in (5) cancels \(Y\) identically. Finally \(Y_E\ge(S-u)/m\). For \(0\le\tau\le \min(1,(a_1+a_2)/(2m))\) one has
\[
 (a_1+a_2)(g-u)/m\ge 2\tau(g-u)\ge \tau(\widetilde D-f)\ge\tau Z.
\]
Consequently (5) gives \((1-\tau)Z\ge N(S)\), with
\[
 N(S)=\lambda p(S)+\chi d+(a_1+a_2)(S-g)/m-B_1l-a_2v-f .
\]
Multiplying (3) by \(1-\tau\) proves the necessary inequality
\[
                 \boxed{(1-\tau)q_g(S)+kN(S)\le0.}                \tag{6}
\]
Every choice of parameters is independent, giving a family of convex quadratic tests in \(S\). In particular a strictly positive whole-line minimum for any one choice certifies the desired cut. The argument does not require any regularity of the first contact as a function of \(S\).

### 4. Opposite half

For the opposing marker at \(S_0\) use CROSS-CONTACT (14), with two optional sharpenings. For \(e=y-S_0\), \(\eta=-\overline Y_M>0\), the prefix length is at least
\[
 s_{\min}=\sqrt{(e-mz)^2+z^2},\qquad
                 z=\max\{\eta,me/(1+m^2)\}.
\]
Indeed this minimizes the projected chord over all allowed depths. For \(L=l-s_{\min}\), the suffix must have \(L\ge v+\eta\), and its deficit is at least \(L-\sqrt{L^2-(v+\eta)^2}\), by monotonicity in allowed length. Add this to the prefix loss in (14). As before, take the larger of this lower bound and the old total variation bound, without adding the fixed prefix price. Only the first-contact regime uses this adaptive prefix.

## SIGNED-REVIEW

### 1. The individual width quantifier

For each orientation let \(h_i\) be the infimum of the regular unique levels in \((0,y_i)\), or \(y_i\) for an empty set. The first hit \(s_i^*\) of \(h_i\) exists by continuity, including \(h_i=0\), since the material arc ends at the axis. For the empty-set convention it is time zero. Each discarded open prefix has abscissa strictly above \(h_i\) in local coordinates. Neither deletion removes any hit in the two open intervals \((-h_L,0),(0,h_R)\) of the original coordinate.

The remaining path runs from \(h_R\) to \(-h_L\). Its absolute horizontal variation is \(\sum_i(l_i-s_i^*-D_{i,\mathrm{suffix}})\), where the suffix deficits are ordinary absolute deficits. Subtracting \(h_R+h_L\) and halving gives its positive horizontal variation, exactly \(W-\sum_i D_i^*/2\). Every regular level in those intervals has at least three hits by parity and the definition of \(h_i\), hence has a positive crossing. Reflection reverses both coordinate and traversal on the left, preserving the counted sign. The area formula therefore proves (1), including empty intervals or an empty unique set. The cost of a discarded prefix is nondecreasing since its increment is \((X'+|X'|)\,ds\).

For an individual successful side the conclusion is \(h+D^*/2\ge w\) on any knotted example. Its negation and \(w<y\) guarantee a nonempty unique set and a regular unique \(u\ge h\) with \(u+D^*/2<w\). The fixed prefix stays at \(X\ge w>u\). Before the first marker for \(S_0\ge u+m z_l\) one has \(X>u\), since \(m\nu<1\) and every point with \(X\le u\) satisfies the opposite support inequality. Thus both prefixes end no later than \(s^*\). The same implication works at a single origin, since the single height is at least \(z_l\). For the longer prefix \(\widetilde D\le D^*\), so \(u+\widetilde D/2<w\) and \(u\le g\). The shorter ordinary prefix remains valid independently for all old comparisons. It is unnecessary to add the two prices. The proof uses a separate near-infimum level for each side, and the two scalar conclusions sum against the same strip's (1). This permits independent successful trials, a zero width, and a single width exceeding \(W\).

### 2. Signed price, order and cancellation

At the actual threshold \(S\), the supplying point \(E\) on \(BD\) has \(T(E)\le S\) and thus is at or after \(M\). It is also after the fixed prefix. Ending the discarded prefix at \(M\) gives exactly \(P+D_{ME}+D_2\), with \(P=s-(d+mY)\ge0\) by horizontal displacement. Extending to a longer fixed prefix before \(E\) can only increase that price, so \(D_E\ge P+D_{ME}\). The sign of \(d+mY\) is unrestricted.

Expanding \(V(M)\) with \(\epsilon=s^2-|M-B|^2\) gives the stronger \(rP\ge p(S)+h_0Y+\epsilon/2\) from the ordinary bound \(V(M)\le H_J(S)\). Dropping the last term yields (2). The local cost with the remaining absolute deficit \(D_2\) gives \(V(E)\ge L_g(S)+2k(g-u)-bD_2\). Since \(2(g-u)\ge\widetilde D-f\), (3) follows with \(\zeta=1-b/k\in[0,1]\).

For (4) the chord inequality uses the functional whose horizontal coefficient points toward the axis. Solving for \(s-(d+mY)\) gives exactly \(-q_0Y-e_0d\). On the two subsequent pieces of lengths \(l_1,l_2\), the integrated bounds are
\[
 D_{ME}\ge a_1(Y_E-Y)-B_1l_1,\qquad
 \zeta D_2\ge a_2(Y_E-v)-B_1l_2.
\]
The identity \(\zeta^2+a_2^2=(\zeta+B_1)^2\) includes \(\zeta=0\). The sum \(l_1+l_2=l-s\) produces \(A_1P\) and \(+B_1d\) in (5). Using nonnegative multipliers \(\lambda,\mu=A_1-\lambda r\), the coefficient of \(Y\) is \(\lambda h_0-\mu q_0-a_1+B_1m=0\). No extra sign of \(h_0\) is required. The coefficient of \(d\) outside \(p(S)\) is \(B_1-\mu e_0\).

Finally \(Y_E\ge(S-g)/m+(g-u)/m\) and \(2(g-u)\ge\widetilde D-f\ge Z\). These yield \((1-\tau)Z\ge N(S)\) with the stated single subtraction of \(f\). They remain valid when \(Z<0\). Since \(1-\tau\ge0\), multiplication of (3) and substitution give (6) with the required direction.

### 3. The preliminary bracket and charges.h

The check of \(q_g\) and the preliminary bracket for \(S\) require \(q_g(S)\le0\) under no cut. **Equation (3) alone need not give this**, since \(Z=D_E+\zeta D_2-f\) might be negative. The required bound follows from FIRST-REVIEW (A), already cited in the parent derivation. For clarity, if \(D_E\ge f\) then (3) suffices. If \(b=0\) it also follows because \(\widetilde D\ge f\). In the remaining case \(D_E<f,\ b>0\), [PREFIX §2](4-prefix.md#prefix) forces \(Y_E<v\), since the longer prefix increases the price up to \(E\). Now \(S<g+mv\) implies \(L_g(S)<0\), and \(H_J(S)\ge V(M)\ge0\). Thus \(q_g(S)\le0\) on every feasible branch.

In contact.h, firstSame keeps the old nominal price and gain, then computes the uncredited price at \(g=P.w\) in both width occurrences. The application of FIRST-REVIEW (A) justifies that comparison. In charges.h the parameter named w is this reduced \(g\). Set \(d_0=1+m^2,\ S_*=(y+mH)/2-d_0K/(4m),\ z=S-S_*,\ D=y-S_*,\ C=mH-S_*\). The argument minimum is a lower bound \(q_-\le\min q_g\). Thus the tested bracket \(|z|\le\sqrt{-d_0 q_-/2}\) is necessary on this path. The two early successes use \(S\ge mv\) and \(S<\min(y,mH)\) with the correct interval directions.

Let \(p_0=y-r+2C/d_0,\ p_1=p_0+2D/d_0\). The identity \(p(S)=Dp_0-p_1z+2z^2/d_0\) gives the three coefficients in the source. In particular the linear coefficient is \(k[(a_1+a_2)/m-\chi-\lambda p_1]\) and the leading coefficient is \(2(1-\tau+k\lambda)/d_0\). The replacement of the constant minimum by \(q_-\) lowers the polynomial, since \(1-\tau\ge0\). The test for positive constant, positive leading coefficient and \(4c_0c_2-c_1^2>0\) gives strict positivity on the whole real line.

The lower bounds on \(k,r\) and on the denominator of \(\lambda\) are checked before their uses. The truncation of \(\zeta\) at zero is valid by the preexisting \(2mb\le K\) and \(m|\beta|\le K\) guards. Both multipliers must have nonnegative lower endpoints. The trial \(\tau\) is taken from the lower endpoint of the nonnegative allowed slope divided by two and clipped to \([0,1]\). It is a single feasible scalar for the whole interval. The cutoff at minimum below \(-.10\) skips a trial. The only change in asym.h passes the trial level, leaving the tests of \(\nu\), actual arc, angular and other-height conditions in place.

### 4. Opposing marker

For actual depth \(z\ge\eta=-\overline Y_M>0\), the signed prefix charge is at least \(\sqrt{(e-mz)^2+z^2}-(e-mz)\). This increases with \(z\), since the second norm component increases while \(e-mz\) decreases, with no sign restriction on that first component. The lower bound on the prefix **length** uses a different minimizer, \(\max(\eta,me/(1+m^2))\), by completion of the square. These two separate lower bounds hold simultaneously at every allowed depth.

The suffix of length at most \(L=l-s_{\min}\) needs vertical recovery at least \(a=v+\eta\). For \(L\ge a\), \(L-\sqrt{L^2-a^2}\) decreases with \(L\) and increases with \(a\), including the boundary by continuity. The code rejects when even the upper room endpoint is below the lower rise endpoint. Otherwise it uses the upper room in both places and outward arithmetic for the square root. In a feasible case the true radicand at that room is nonnegative. The separate whole-half loss in the width is \((v+2\eta)^2/(4l)\). The maximum of the two width deductions is taken against the original nominal \(w\), with no duplicate credit for the fixed prefix. The reduced opposite cap and diagonal retest are unchanged.

## PAIRED-SIGNED

### 1. Brackets and the remaining assignment

Write \(d_i^*=h_i+D_i^*/2\), with both terms fixed by SIGNED-PREFIX §1 on the actual strip. Thus \(d_R^*+d_L^*\le W\). Any independent successful one-sided width \(b_i\) in the signed method gives \(d_i^*\ge b_i\). Choose \(W_0>W\) and \(w_i>W-b_j\) for the other index \(j\), with \(w_i<y_i\). There exist simultaneous regular unique levels with
\[
 u_i+D_i^*/2<w_i,\qquad
                u_R+u_L+(D_R^*+D_L^*)/2<W_0.                     \tag{1}
\]
Indeed each unique set is nonempty, since its absence would give \(d_i^*\ge y_i>w_i\). Then approximate both infima from within the two sets. Use the ordinary fixed prefixes \(f_i\) corresponding to \(w_i\), hence \(u_i\le g_i\) at \(g_i=(w_i-f_i/2)_+\) or a rounded upper bound.

On each side choose \(m_i,n_i,\nu_i,\lambda_i\) with all the ellipse, angular and other geometric requirements of the two-origin triod. Call the left support
\[
 S_i=u_i+m_i z_i,\quad z_i=z_{l,i},\quad
 H_i(S_i)=J_i/2-2(y_i-S_i)(m_i H-S_i)/(1+m_i^2).
\]
On a knotted strip no cutting ruling lies wholly above the left threshold. Thus the first contact \(M_i\) is available on the material half \(B_iD\), with \(V_i(M_i)\le H_i(S_i)\), and \(S_i\ge S_{J_i}(m_i)\).

One particularly simple sufficient test to reduce the possibilities to a crossed assignment is as follows.

* Certify the ordinary right ellipse at \(z_{r,i}\) and for any \(B_iD\) supplier of \(z_i\), and pass firstSame, including all its guards, at the bracket \(w_i\). Any positive \(z_i\) must now be supplied by the opposite half. For zero we use \(D\).
* For that opposing alternative and zero, require \(U_i=g_i+m_i\bar Q_i(g_i)< S_{G_i}(m_i)\). Then \(S_i\le U_i\), with the actual arc cleared. If \(U_i<S_{J_i}(m_i)\) this side already gives a contradiction.
* Put \(T_j(0,\nu_i)\) equal to the opposite half's tent cap at the axis, using its own local coordinate. Require
\[
          (1-m_i\nu_i)g_i+m_i\max(0,T_j(0,\nu_i))<S_{J_i}(m_i).
                                                                    \tag{2}
\]
If a positive supplier \(E\) on that half had \(X_i(E)\le0\), then \(Y_E+\nu_i X_i(E)\le T_j(0,\nu_i)\), contradicting (2). Thus \(X_j(E)<0\), so \(E\) is after \(M_j\) and its fixed prefix.

More generally let \(\pi\) be a permutation of the two sides, giving the height index assigned to material half \(i\). Let \(E_i\in B_iD\) supply \(z_{\pi(i)}\) and require \(X_i(E_i)\le u_i\), enough for the ordering on that half. For a zero-height virtual supplier use \(E_i=D\). For two positive heights with only the same possible material half this assumption is unavailable and a separate test is needed. The sufficient tests above avoid the latter situation entirely.

### 2. Dual price

Use \(\kappa>0,\ \kappa\ge\max_i b_i^+\), where here \(b_i^+=\max(0,\beta_i)\) is the positive slope parameter and is unrelated to the bracket \(b_i\). Put \(\zeta_i=1-b_i^+/\kappa\) and require \(K\nu_{\pi(i)}\ge|\beta_i|\). For a real supplier, by LOCAL-COST and the Lipschitz bound in CROSS-CONTACT §3,
\[
 K(z_{\pi(i)}-v)-R_{\beta_i}(u_{\pi(i)})-b_i^+D_{2i}
             \le V_i(E_i)\le H_i(S_i),
\]
where \(D_{2i}\) is the ordinary deficit after \(E_i\). To include virtual suppliers one may always use
\[
 \mathcal R_i(u)=\max\{R_{\beta_i}(u),-Kv\}.
\]
This is convex on \(u\ge0\). Indeed \(R_b(u)=bu+(b-u)_+^2/2\) there. The virtual choice gives \(V_i(D)=0\) with \(D_{2i}=0\). When \(g_{\pi(i)}<S_{J_{\pi(i)}}(m_{\pi(i)})\), its height is positive and the maximum with \(-Kv\) can be omitted.

Add the two necessary inequalities to \(\kappa(2\sum u_i+\sum D_i^*-2W_0)<0\). In each signed prefix apply (2), (4) and (5) of SIGNED-PREFIX up to the elimination of \(Y_{M_i}\), using \(\zeta_i\) in the choice of the third coefficient. In detail, choose \(a_{0i},a_{1i}\ge0\), put
\[
 A_{\ell i}=\sqrt{1+a_{\ell i}^2},\quad B_{\ell i}=A_{\ell i}-1,
 \quad a_{2i}=\sqrt{B_{1i}^2+2B_{1i}\zeta_i},\quad c_i=a_{1i}+a_{2i}.
\]
Take \(\lambda_i^*,\chi_i\) from SIGNED-PREFIX §3 with its nonnegative multiplier checks. These are algebraic multipliers, unrelated to the tent inclination. For \(p_i(S)=(y_i-S)(y_i-r_i+2(m_iH-S)/(1+m_i^2))\) we get
\[
 D_i^*-(b_i^+/\kappa)D_{2i}
 \ \ge\ \lambda_i^* p_i(S_i)+\chi_i(y_i-S_i)
     +c_i z_{\pi(i)}-B_{1i}l_i-a_{2i}v.                           \tag{3}
\]
Only the price of the prefix through \(M_i\) is used. Its cost is no greater than \(D_i^*\), and the path from that marker to \(E_i\) is in the required order even for \(D\). This proves (3) independently of the height's assignment.

### 3. Two quadratic minima

For each height \(i\) write \(j=\pi^{-1}(i)\) and \(T_i=(K+\kappa c_j)/m_i\). Combining the previous inequalities and substituting \(z_i=(S_i-u_i)/m_i\) gives
\[
 \boxed{\displaystyle
 2\kappa W_0>
 \sum_i\left[
    \min_{S\in [S_{J_i}(m_i),U_i]} Q_i(S)+
       \min_{u\in\{0,g_i\}}\big((2\kappa-T_i)u-\mathcal R_j(u)\big)
       \right],}                                                   \tag{4}
\]
where
\[
 Q_i(S)=T_i S-Kv-H_i(S)
        +\kappa\{\lambda_i^*p_i(S)+\chi_i(y_i-S)-B_{1i}l_i-a_{2i}v\}.
\]
The first term is minimized as an ordinary convex quadratic, with leading coefficient \(2(1+\kappa\lambda_i^*)/(1+m_i^2)\). One can use a larger closed interval or the entire real line. In the absence of a proved upper bracket use the latter. The second term is concave and needs only two endpoints. This calculation uses the width budget only once and cancels the dependence of the two height suppliers on one another. The ordinary prefix loss supplies a bound on \(u_i\) but is not subtracted again. A single valid trial reversing (4) is sufficient for exclusion of the specified assignment.

### 4. Implementation

The first implementation in pair.h uses only the crossed assignment, recorded by asym.h. The two range searches provide the separate lower brackets. The slightly enlarged complementary widths tested against them are the two upper brackets. Both sums against the opposite lower bracket are checked strictly above the upper endpoint of the basic width. The price above uses a separate upward-rounded \(W_0\). Every saved upper threshold comes from a full upper-support and angular test, a successful left firstSame price with \(\nu_i\ge|\beta_i|/K\), and (2). When several complete choices exist for the same cut slope only the smallest successful upper threshold is retained.

Put \(d=1+m_i^2,\ X=y_i-S\). Then the coefficients of \(Q_i\), in descending powers of \(X\), are
\[
 p_2=2(1+\kappa\lambda_i^*)/d,\qquad
 p_1=p_2(m_iH-y_i)+\kappa(\lambda_i^*(y_i-r_i)+\chi_i)-T_i,
 \qquad p_0=T_i y_i-Kv-J_i/2-\kappa(B_{1i}l_i+a_{2i}v).
\]
Use the lower interval endpoints for \(p_1,p_2\), since \(X\ge X_0=\max(0,\operatorname{lower}(y_i-U_i))\). The minimum over that whole half-line is the value at \(X_0\) minus the squared negative part of the derivative there divided by \(4p_2\). All parameter proposals are checked independently, with a common \(\kappa\) and both signs of the slope parameter. The virtual zero correction is omitted only when the tested upper width is below the lower bound on the diagonal threshold.

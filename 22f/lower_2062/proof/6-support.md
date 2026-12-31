# Support

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## PREFIX-REVIEW

### 3. Reflection in the support plane

Now use the right upper arc \(BC\) of length \(q\) and the paired material half \(AD\) of length \(l_-=q-t-\beta\). Let \(E\in AD\) be at distance \(s\) along the rim from \(A\), with developed time \(\tau=t+s\) relative to \(B\). Write \(M\in BC\) for its mate and \(u_M\) for the mate's time. Set
\[
 K_B=1+\tau^2-|B-E|^2,\qquad K_C=1+(q-\tau)^2-|C-E|^2,
 \qquad G=q^2-|B-C|^2\le4.
\]
If \(P\in BC\) has \(X_P+mY_P\le S\) and \(X_E+mY_E\le S\), with \(S<\min(y,mH)\), put
\[
 b=\frac{y-S}{\sqrt{1+m^2}},\quad c=\frac{mH-S}{\sqrt{1+m^2}},
 \quad e=\frac{S-X_E-mY_E}{\sqrt{1+m^2}} .
\]
Then the necessary condition is
\[
 \boxed{\quad G-4bc\ \ge\ K_B K_C+4e\min(bK_C,cK_B).\quad}          \tag{1}
\]
For \(P\) at or before \(M\), reflect \(B\) to \(B'\) in the plane \(X+mY=S\). Then \(|B'-P|\le|B-P|\), so \(|B'-M|\le u_M\). The other time inequality for \(M\) is unchanged. Thus the same mate at the same time belongs to the two-cone intersection of [LORENTZ §1](1-foundations.md#lorentz). We have \(|B'-C|^2=|B-C|^2+4bc\) and \(K_{B'}=K_B+4be\). The new excess lies in \([0,4]\), the lower endpoint following from the mate inequalities. The product bound applies because the LORENTZ proof only uses that cone intersection, the attained ruling length and the two nonnegative endpoint deficits. No reflected band is required. For \(P\) after the mate, reflect \(C\) instead. The two inequalities imply (1). In particular the weaker bound with just \(K_BK_C\) proposed by the lead is valid.

For a regular positive abscissa \(u\) with a **unique** base hit, the entire opposite half \(AD\) has \(X<u\), since \(BD\) already crosses the level from \(B\) to \(D\). If the active tent height \(z=z(u)\) is supplied by \(E\in AD\), then for \(h=u-X_E>0\)
\[
           Y_E=z+\nu h,\qquad X_E+mY_E=u+mz-(1-m\nu)h .            \tag{2}
\]
Thus (1) applies at \(S=u+mz\). In particular this needs no guess about the position of the mate relative to a possible low point.

### 4. An angular version using the same mate

The actual support from §3 does not by itself exclude the trial vertex from the original ellipse of \(BC\). The following test restores the angular criterion. Put \(O=(u,z)\) with \(0<u<y,\ v\le z<H\) and \(S=u+mz<\min(y,mH)\). Assume (2) with \(0\le X_E<u\). Suppose \(X+mY>S\) throughout \(BC\), so its net angular change about \(O\) is the smaller positive spacing \(\theta\) from \(B-O\) to \(C-O\). This follows from the common open half-plane and the positive determinant \(y(H-z)-Hu\), the latter also following by evaluating the support at \(B,C\). The dot product is negative, hence \(\theta>\pi/2\).

Let \(0\le\rho\le\pi-\theta\). If the total angular variation of \(BC\) is at least \(\theta+\rho\), one can rotate \(B-O\) clockwise and \(C-O\) counterclockwise through nonnegative angles adding to \(\rho\), without moving \(M\), so that
\[
           |B'-M|\le u_M,\qquad |C'-M|\le q-u_M .                  \tag{3}
\]
Here the rotations are in the T plane; the third coordinates are unchanged.

Indeed let the net angles on \(BM,MC\) be \(\theta_1,\theta_2\) and their absolute variations \(V_1,V_2\). Neither net angle must be positive. The capacities \(V_i-\theta_i\) are nonnegative with sum at least \(\rho\). Split \(\rho=\rho_1+\rho_2\) within these bounds. On the first part the new required net angle is \(\theta_1+\rho_1\in[-V_1,V_1]\), similarly on the second. Keep the original radius and third coordinate and replace the angular coordinate by the new initial angle plus the accumulated absolute variation times \((\theta_i+\rho_i)/V_i\). The new speed is at most the old one by the polar metric. For \(V_i=0\) the change is zero. This proves (3) with the two modified parts sharing exactly the same actual mate.

During these rotations the \(X\) coordinates of both endpoints decrease weakly. The ordinate of \(B'-O\) is at least \(-R_B\), and that of \(C'-O\) is nonnegative, where \(R_B=|B-O|\) in the T plane. Indeed writing the original angles as \(-\alpha,\pi/2+\gamma\) with \(0<\alpha,\gamma<\pi/2\), the extreme final angles are \(-\pi/2+\gamma,\pi-\alpha\). From \(E-O=(-h,\nu h,*)\) and the fixed endpoint radii we obtain
\[
 \begin{split}
 K_{B'}&\ge K_B-2\nu h(R_B-z)\ \ge K_B-2\nu h(y-u),\\
 K_{C'}&\ge K_C-2\nu h(H-z).
 \end{split}                                                        \tag{4}
\]
Use the actual expressions from the reflected material chart, with \(L_2=l_--s\):
\[
 \begin{split}
 K_B&=2a(x+X_E)+2ts+s^2-|E-A|^2,\\
 K_C&=2K(Y_E-v)+2\beta L_2+L_2^2-|E-D|^2 .
 \end{split}
\]
In particular \(s\ge x+X_E,\ X_E\le L_2\le l_--x-X_E\). Combining with (4) and using \(K=H-v\) yields
\[
 \begin{split}
 B_*&=2(a+t)(x+X_E)-2\nu h(y-u)\le \min(K_B,K_{B'}),\\
 C_*&=2K(z-v)+2\beta_+ X_E-2(-\beta)_+(l_--x-X_E)
                       \le \min(K_C,K_{C'}).                       \tag{5}
 \end{split}
\]
For the second inequality the extra height \(\nu h\) in (2) pays for **all** the possible loss in \(K_{C'}\), leaving \(2\nu h(z-v)\ge0\). Thus the lower estimates use neither the mate label nor the unknown third ordinate.

Whenever \(B_*,C_*>0\), apply LORENTZ to (3) exactly as in §3. Writing \(R_C=|C-O|\), this gives the necessary inequality
\[
 \boxed{\quad
 q^2-\big(R_B^2+R_C^2-2R_B R_C\cos(\theta+\rho)\big)
                                             \ \ge B_* C_*.\quad}  \tag{6}
\]
Here the new excess cannot exceed the old \(G\), since \(\theta+\rho\le\pi\). At \(\rho=\pi-\theta\) this reads \(q^2-(R_B+R_C)^2\ge B_*C_*\). But
\[
 q^2-(R_B+R_C)^2\le G-4bc
\]
by the ordinary triangle inequality through \(O\) on the reflection plane. Consequently the **single comparison**
\[
 \boxed{\quad
        G-\frac{4(y-S)(mH-S)}{1+m^2}<B_* C_*,\qquad
                      B_*>0,\ C_*>0 \quad}                        \tag{7}
\]
simultaneously proves actual support by (1) and absolute angular variation below \(\pi\) by (6). This suffices for the usual \(\pi/4\) shortcut. The separate right cutting arc must still be checked. The reflected product alone is not an assertion about a cut.

For narrower trial rays of angular width \(\Delta\), use (6) at \(\rho=\min(2\Delta,\pi-\theta)\). Equivalently the usual cosine-rule polar test may use \(G-B_*C_*\) in place of \(G\) on this particular branch, after actual support is established. A strict decrease from the tested variation threshold is all that is needed. The strict tests also permit raising the vertex slightly. For example, once the actual support supplies a positive distance from \(O\) to the compact arc, the angular variation integral depends continuously on \(O\) by dominated convergence, using the arclength parametrization.


### 5. One box test without labels, roots in the abscissa or searches over heights

Let \(0<u\le g<y\) be the shortened right window. Select \(S_0>g+mv\) at or below the original ellipse threshold for \(BC\), and prove a separate cutting-arc threshold \(S_{\rm cut}>S_0\). Require the existing \(BD\) contribution to imply ordinary support through \(S_0\). It suffices to handle \(AD\) when it supplies \(S=u+m z\ge S_0\) in the unique-hit alternative. Suppose the opposite tent envelope proves that then
\[
              X_E\ge X_0\ge0,\qquad S\le S_1<S_{\rm cut},
        \qquad S_1<\min(y,mH).
\]
These bounds can use the endpoint \(g\) without any monotonicity of the maximizing point: a fixed \(E\) with \(X_E<u\) has
\[
 u+m\{Y_E-\nu(u-X_E)\}\le g+m\{Y_E-\nu(g-X_E)\}
\]
since \(m\nu<1\). In particular one can cap the earlier \(X_E\le X_0\) interval by the convex endpoints as in END-CAP, and use the upper tail estimate from that note or END-CAP-REVIEW (F) on the rest.

Set
\[
 B_0=2(a+t)(x+X_0)-2\nu(g-X_0)(y-X_0),\qquad
 C_0(S)=2K\left(\frac{S-g}{m}-v\right)
            +2\beta_+ X_0-2(-\beta)_+(l_--x-X_0).
\]
For a nonempty alternative \(X_0<g\). These bound the two quantities of (5) from below. Check \(B_0>0,\ C_0(S_0)>0\). The desired comparison (7) follows from
\[
              G-\frac{4(y-S_1)(mH-S_1)}{1+m^2}<B_0C_0(S_0).       \tag{8}
\]
Another useful test drops the need for a tight \(S_1\) in (8). The function
\[
    G-\frac{4(y-S)(mH-S)}{1+m^2}-B_0 C_0(S)
\]
is concave in \(S\). It is already strictly negative at \(S_0\), since \(S_0\) does not exceed the original ellipse threshold. Thus it suffices to check
\[
          \frac{4(y+mH-2S_0)}{1+m^2}\le \frac{2K B_0}{m}.          \tag{9}
\]
Otherwise one can evaluate the quadratic at its clipped stationary point. All these tests are for the actual upper arc plus its angular allowance, with a separate cut. If the cut uses a marker price, its comparison must retain the original nominal width as in PREFIX. The unconditional opposite and same-side height caps used for the other angular test also remain necessary.

The inequality \(S_0>g+mv\) is a sufficient convenience in this particular version to ensure \(z\ge v\). With a different bound on \(z\) one may instead use (4) directly. The comparison here needs a nonzero \(m\).

## REFLECTED

### 1. Reflection across a plane

Let an upper rim segment of length \(q\) run from \(B\) to \(C\), and let \(E\) be a point on the paired arc with longitudinal time \(\tau\) relative to \(B\). Use \(M\) for its mate at time \(s\in[0,q]\), and write
\[
 G=q^2-|B-C|^2\le4,\quad
 K_B=1+\tau^2-|E-B|^2,\quad K_C=1+(q-\tau)^2-|E-C|^2 .
\]
The latter two quantities are nonnegative. Suppose the signed distances of \(B,C,E\) to a plane are respectively \(b,c,-h\), with \(b,c>0,\ h\ge0\). If the upper arc touches the plane or crosses it, then
\[
 \boxed{\quad G-4bc\ge K_B K_C+4h\min(bK_C,cK_B).\quad}           \tag{1}
\]

Indeed take any such point \(P\) with signed distance \(\le0\). If \(P\) occurs no later than \(M\), reflect \(B\) to \(B'\) across the plane. Then \(|P-B'|\le|P-B|\), hence \(|M-B'|\le s\). Also \(|M-C|\le q-s\), and \(|M-E|^2=1+(s-\tau)^2\). Thus the diamond used in LORENTZ contains a point attaining the prescribed squared width at the correct time. Its upper excess is \(q^2-|B'-C|^2=G-4bc\), nonnegative and at most 4. Its two deficits are \(K_B+4bh,K_C\). Apply the diamond proof of the product inequality. If \(P\) occurs after \(M\), reflect \(C\) instead. This proves (1). It also holds for a normal in any projection plane, retaining all the original three-dimensional deficits.

### 2. Unfolding the angular variation about a vertex

Take \(B=(y,0,0), C=(0,H,0), O=(u,z,0)\), with \(0<u<y,\ 0<z<H\) strictly inside the projected triangle of [TENT](3-variation.md#tent). Suppose a positive linear support about \(O\) places the projected upper arc in one open half-plane. Let \(R=|B-O|,\ T=|C-O|\), and choose endpoint angle lifts \(\phi_B\in(-\pi/2,0)\), \(\phi_C\in(\pi/2,\pi)\), with \(0<\phi_C-\phi_B<\pi\). All angles are measured about \(O\) in the projection. Suppose
\[
                   E_{\rm proj}-O=d(-1,\nu),\qquad d>0,\quad 0<\nu<1,
\]
as for an opposite-half maximizer of the asymmetric tent. Assume
\[
 2\nu u\le(1-\nu^2)(H-z),\qquad
 (1-\nu^2)z\le2\nu(y-u).                                          \tag{2}
\]
If total projected angular variation is at least \(\pi\), then
\[
 \boxed{\quad q^2-(R+T)^2
       \ \ge\ \big[K_B-2dR(\sqrt{1+\nu^2}-1)\big]_+K_C .\quad}    \tag{3}
\]
The bracket uses positive part. The third coordinate of \(E\) can be arbitrary.

**Proof.** Split the angular variation at \(M\) into \(V_B,V_C\). If \(\phi_M\) is the intervening lifted angle, set \(\delta_B=\phi_M-\phi_B,\ \delta_C=\phi_C-\phi_M\). The two slacks \(V_i-\delta_i\) are nonnegative and sum to at least \(\pi-\phi_C+\phi_B\). Allocate this latter amount between them, obtaining \(\alpha,\beta\ge0\) with
\[
 \alpha+\beta=\pi-\phi_C+\phi_B,\qquad
 |\delta_B+\alpha|\le V_B,\quad |\delta_C+\beta|\le V_C .
\]
Rotate \(B\) clockwise by \(\alpha\), \(C\) counterclockwise by \(\beta\), keeping the radii and the third coordinates. Call the results \(B',C'\). These endpoints are on opposite rays, with \(|B'-C'|=R+T\). Importantly,
\[
                         |M-B'|\le s,\qquad |M-C'|\le q-s.
\]
For example keep the radial and third-coordinate paths of the original prefix and replace the angular function by the accumulated absolute variation multiplied by \((\delta_B+\alpha)/V_B\), with start angle \(\phi_B-\alpha\). This ends at the actual \(M\) and only decreases the speed. A zero variation gives the constant angle. Use the same argument on the suffix.

Put \(e=(-1,\nu)\) in the plane. By squaring positive sides, (2) gives
\[
 e\cdot(C-O)/T=(u+\nu(H-z))/T\le1,\qquad
 -e\cdot(B-O)/R=(y-u+\nu z)/R\ge1 .
\]
The directions swept by \(C\) lie between \(\phi_C\) and \(\phi_B+\pi\), contained in the upper-left quadrant. The minimum dot product with \(e\) there is at an endpoint, so \(K_{C'}\ge K_C\). For \(B'\) use \(e\cdot(B'-O)\ge-R\sqrt{1+\nu^2}\) and \(e\cdot(B-O)\le-R\). This gives \(K_{B'}\ge K_B-2dR(\sqrt{1+\nu^2}-1)\). If this bound is nonpositive, (3) follows from the two triangle inequalities via \(M\). Otherwise apply the product inequality using \(B',C'\) and the true mate as above. Its excess is at most \(G\) because \(R+T\ge|B-C|\).

The upper-left quadrant statement uses \(\phi_C>\pi/2\) and \(\phi_B+\pi<\pi\). It is sufficient more generally that the normalized dot at the rotated end of this interval is no smaller than at the original end. The angular proof does not require the mate to lie between the two endpoint directions in projection.

### 3. A single support test pays for both obstructions

Use a right window of [ASYMMETRIC](3-variation.md#asymmetric) about a positive unique regular base level \(u\), and the opposite material half \(AD\) paired with \(BC\). Since \(BD\) already has a crossing, \(AD\) lies in \(X<u\). Suppose the actual nonnegative vertex height \(z\) is positive and realized by \(E=(X,Y,Z_E)\in AD\). Then \(d=u-X>0,\ z=Y-\nu d\). For \(m\nu<1\) and \(S=u+mz\) we have
\[
                  X+mY=S-(1-m\nu)d\le S.
\]
Assume \(S<\min(y,mH)\), (2), and
\[
 G-\frac{4(y-S)(mH-S)}{1+m^2}
       < [K_B-2dR(\sqrt{1+\nu^2}-1)]_+K_C .                      \tag{4}
\]
Then (1) gives strict \(X+mY>S\) on the actual upper arc. In addition \(q^2-(R+T)^2\) is at most the left side of (4), since reflecting \(B\) across this line gives a chord of length at most \(R+T\). Thus (3) forces total angular variation below \(\pi\). The usual obtuse-angle shortcut or any trial interval of width \(\ge\pi/4\) on the right gives a transverse single crossing. This replaces the **arc** part of the right support and angular tests. A cutting arc is still required separately, for instance by the diagonal support. The left ellipse and the left angular test are also still required.

All these conclusions hold first at the limiting vertex with no added elevation. Strict support gives a uniform lower bound on distance to the arc. Angular variation is continuous in the origin there by the polar derivative formula and dominated convergence. Consequently a small upward perturbation of the vertex preserves strict support and the angular conclusion. This avoids imposing an equality for the slope from a perturbed origin to \(E\). When the original full ellipse is excluded, none of (2) or the additional estimates on \(E\) are necessary.

### 4. Variant used in the calculation

The independent [PREFIX-REVIEW §§3–5](6-support.md#prefix-review) gives a second derivation of both reflections and a stronger range for the angular estimate without (2). This is the one used in reflect.h. Both polar rotations decrease horizontal abscissae. Their ordinate drops are at most \(R-z\le y-u\) and \(H-z\). Putting \(X=X_E\ge0\), the rotated deficits have simultaneous lower bounds
\[
 B_*=2(a+t)(x+X)-2\nu (u-X)(y-u),\qquad
 C_*=2K(z-v)+2\beta_+X-2(-\beta)_+(l_--x-X),
\]
provided \(z\ge v\). The \(C\) loss due to rotation is paid for by \(Y-z=\nu(u-X)\). The actual deficits also dominate these bounds.

Take \(0<u\le g\), \(S_0\) at or below the original \(BC\) ellipse threshold with \(S_0>g+mv\), and \(S_1=g+m\bar Q(g)\) using END-CAP. For the actual opposing contribution one always has \(S\le S_1\) by monotonicity. Require \(S_1<\min(y,mH)\) and the independent diagonal support strictly above \(S_1\). When \(S<S_0\) the ellipse suffices. Otherwise \(z\ge(S_0-g)/m>v\). Use a trial \(0\le d_0<g\) with
\[
 \max\{T_L(0,\nu)-\nu g,\ P_L(0)-\nu g,\
                        P_L(-d_0)-\nu(g-d_0)\}<(S_0-g)/m .
\]
This guarantees \(X>d_0\) by the zero-axis bound, convexity for \(X\ge0\), and \(m\nu<1\). Therefore replace \(B_*\) by its lower bound \(B_0\) using \(X=d_0,\ u-X\le g-d_0,\ y-u\le y-d_0\). Replace \(C_*\) by the lower bound \(C_0(S)\) with \(z=(S-g)/m,\ X=d_0\). Require \(B_0,C_0(S_0)>0\). To verify
\[
     G-4(y-S)(mH-S)/(1+m^2)<B_0 C_0(S)
\]
one may use \(S_1\) at left and \(S_0\) at right, or the derivative criterion (9) of PREFIX-REVIEW. The latter uses that the left minus right is strictly negative at \(S_0\) and its derivative is decreasing. The binary search for \(d_0\) only chooses a trial. Every accepted value including zero passes the explicit strict inequality.

The dispatch retains the original \(BD\) contribution bound at the same \(m\), as well as the left angular test and strict left support. When the actual maximum is on \(BD\), the original ellipse and cut tests therefore apply. On \(AD\), the new branch ensures the actual right arc and a diagonal cutting arc both clear the vertex. They need not be the same cut as for the alternative maximum. When the new branch is needed, require the right fan to have width at least \(\pi/4\). A zero height is already covered by \(S_0>g+mv\). All earlier prefix conventions and guards are unchanged.

## REFLECT-REVIEW

### 4. A smaller sufficient trial width, uniform over both branches

The following is a new extension of the coupled angular test. Keep the proof above of actual support and \(V<\pi\). For the right trial let
\[
 \Delta=\arctan(1/n)-\arctan\lambda>0,\quad
 d=\tan\Delta=\frac{1-n\lambda}{n+\lambda},\quad
 D_e=\sqrt{(mH-y)^2+(1+m^2)G}.
\]
In place of \(d\ge1\), **either** of the following inequalities suffices:
\[
               d\ge m,\qquad d(H+my)\ge D_e .                   \tag{A}
\]
These tests apply to the ordinary ellipse and the coupled branch alike, with no changes to the other support, height or cut tests. The second also applies by reflection to the left arm using its own ellipse and support slope. The first uses \(u>0\).

**Proof.** Write \(B-O=R(\cos\alpha,-\sin\alpha)\), \(C-O=T(-\sin\gamma,\cos\gamma)\), and \(\mu=\arctan m\). Put
\[
 A_1=\pi/2-\alpha-\mu,\qquad A_2=\mu-\gamma .
\]
Both are positive by the endpoint support, their sum is \(\pi-\theta\), and the signed normal distances to the line \(X+mY=S\) are \(b=R\sin A_1,\ c=T\sin A_2\). Here \(\alpha,\gamma>0\) on the right. For the reflected ordinary left arm \(\gamma\) can be negative, which does not affect the second test.

If \(\theta+2\Delta\ge\pi\), the strict variation bound already suffices. Otherwise an obstruction requires \(V\ge\theta+2\Delta\). At \(\rho=2\Delta\) the rotated focal squared distance has increased by
\[
          \Omega=4RT\sin\Delta\sin(\theta+\Delta).
\]
Thus on the ordinary branch an obstruction requires \(G-\Omega\ge0\) by the two rotated distance inequalities alone. On the coupled branch it requires \(G-\Omega\ge B_0C_0(S)\) by the full product argument. The exact difference from the support comparison is
\[
             4bc-\Omega=4RT\sin(A_1-\Delta)\sin(A_2-\Delta).
\]
When \(d\ge m\), one has \(\Delta\ge\mu>A_2\) on the right, and \(A_1+A_2>2\Delta\) forces \(A_1>\Delta\). Thus \(G-\Omega\le\Psi(S)\), sufficient in both cases.

For the second test put \(P=y+mH-2S>0,\ Q=H+my\). The two sine factors multiplied by their radii and by \(\sqrt{(1+m^2)(1+d^2)}\) are respectively
\[
 L_1=(1-md)(y-u)-(m+d)z,\qquad
 L_2=(m-d)(H-z)-(1+md)u .
\]
Their sum is \(P-dQ\). At most one can be negative since \(A_1+A_2>2\Delta\), so \(4L_1L_2\le[P-dQ]_+^2\). This proves the scalar bound
\[
   (1+m^2)(G-\Omega)
       \le D_e^2-P^2+\frac{[P-dQ]_+^2}{1+d^2}.                    \tag{B}
\]
If \(dQ\ge D_e>0\) and \(P>D_e\), the right hand side is strictly negative, since it is at most \(D_e^2-P^2+(P-D_e)^2\). The degenerate case \(D_e=0\) follows directly using \(dQ>0\) in (B). If \(P\le D_e\), the extra term vanishes and the right side is \((1+m^2)\Psi(S)\). This last case requires the coupled test, because ordinary strict ellipse support gives \(P>D_e\). Both alternatives exclude the obstruction. This proof uses the true ellipse threshold, even when the numerical trigger \(S_0\) lies a little below it.

The implementation could compare \(1-n\lambda\) with \(m(n+\lambda)\) using the small dyadic slopes, or test
\[
 (1-n\lambda)^2(H+my)^2
       \ \ge\ (n+\lambda)^2\{(mH-y)^2+(1+m^2)G\}
\]
outwards with \(1-n\lambda>0\). A success using (A) has to retain the **same \(m\)** in the \(n\) loop. The existing Boolean alone would lose that information. One can retain a list of admissible slopes or a certified upper bound on the smallest required \(d\) across them. No change to the separate diagonal check is justified. For scale, on the example box of PREFIX-REVIEW §6 with \(m=1\), \(D_e/(H+y)<.58\), considerably below 1.

## BOTH-SIDES

### 1. The two inequalities

Use the [TENT](3-variation.md#tent) notation, with \(a=x+y,\ t\ge1/\sqrt{48},\ b=\beta_+,\ K=H-v\), and \(F\le4\). Let \(p,u\) be the absolute horizontal variations on the prefix \(BP\) and suffix \(PD\), and \(D=l-p-u\) the total variation deficit on this half. Use \(D_2\) for the deficit of the suffix alone. Write
\[
 d=y-X>0,\qquad e=l-y-D\ge0,\qquad r=u-X\in[0,e],\qquad p=d+e-r.
\]
The sign of \(X\) is unrestricted. In particular \(r\ge-2X\) when \(X<0\), which we may weaken to \(r\ge0\).

Take the half-deficits \(U,V\) relative to \(A,C\) in [DUAL](3-variation.md#dual), with \(4UV\le F\). The two integral triangle inequalities, retaining the absolute horizontal and the two signed transverse components, give
\[
 \begin{split}
 U&\ge U(p):=ad+tp+(p^2-d^2)/2,\\
 V&\ge K(Y-v)-bD_2-bu+(u^2-X^2)/2 .                       \tag{1}
 \end{split}
\]
Indeed in \(U=ad+ts+(s^2-|P-B|^2)/2\) use \(s\ge p\) and \(s^2-|P-B|^2\ge p^2-d^2\). In \(V=K(Y-v)-\beta(l-s)+((l-s)^2-|P-D|^2)/2\) the same argument applies with \(l-s=u+D_2\).

### 2. Convex reduction

For \(p\ge d\), \(U(p)>0\), and \(1/U(p)\) is convex. Its second derivative has numerator \(2(t+p)^2-U(p)\), increasing with \(p\), and at \(p=d\) equal to
\[
                 2t^2+(3t-a)d+2d^2\ \ge\ 2(t-d)^2 ,
\]
since \(7t\ge a\). Thus, with \(A=a+t\),
\[
 V\le V_f+\kappa r,\quad
 V_f=\frac{F}{4[(A+e)d+e(t+e/2)]},\qquad
 \kappa=\frac{(t+d+e/2)V_f}{A d}.                                  \tag{2}
\]
This is the secant joining \(p=d+e\) and \(p=d\). At \(e=0\) it is interpreted by continuity. Both \(V_f\) and \(\kappa\) decrease weakly in \(e\), the latter by the secant property of a convex function. Therefore every verified \(e_0\in[0,e]\) may replace \(e\) **in both coefficients**, with no need to bound \(r\) by \(e_0\).

It follows by maximizing a quadratic over all \(r\ge0\) that
\[
 \boxed{\quad K(Y-v)\le bD_2+H_0(X),\quad
 H_0(X)=V_f+bX+\tfrac12[\kappa+b-X]_+^2 .\quad}                    \tag{3}
\]
On \(X<y\) the function \(H_0\) is convex. In fact at fixed \(e_0\) the two coefficients are nonnegative increasing convex functions of \(X\). To see this for \(\kappa\) put \(q=t+e_0/2\) and use the identity
\[
 \frac{d+q}{(A+e_0)d+e_0q}
  =\frac1{A+e_0}
       \left(1+\frac{Aq}{(A+e_0)d+e_0q}\right).
\]
Multiply this function by \(F/(4Ad)\). Nonnegative increasing convex functions have convex product. The squared positive part in (3) is nondecreasing and convex as a function of its argument.

### 3. Use at a right window

In the notation of [PREFIX](4-prefix.md#prefix) put \(\widetilde D\ge D\), and use \(g\ge(w-f/2)_+\), with \(f\le\widetilde D\) a verified prefix price. A nonempty window has \(0<u_0\le g\), \(u_0<w-\widetilde D/2\). In this section \(u_0\) denotes a tested abscissa, not the suffix variation.

Choose \(D_0\ge0\). For \(D\le D_0\) use \(e_0=\max(0,l-y-D_0)\) or any smaller nonnegative bound in (2). Write \(P(X)=v+H_0(X)/K\). For any lower bound \(X_-\le(y-l)/2\) and any \(g<c<y\), define
\[
 M=\max\big\{v,\,P(X_-)+\nu X_-,\,P(0),\,P(g),\,
                 P(c)-\lambda(c-g),\,Z_R-\lambda(c-g)\big\}.       \tag{4}
\]
Here \(Z_R\) is a global upper ordinate bound on \(BD\) and \(X_-\le0\). By convexity on the three finite intervals with these endpoints, the contribution to the asymmetric height from \(BD\) is bounded by \(M+bD/K\). For \(X\le0\) subtract at least \(-\nu X\), for \(0\le X\le g\) use no penalty, and for \(X\ge g\) subtract at least \(\lambda(X-g)\). For \(X\ge c\) the global cap applies. One can minimize over several trials \(c\).

When \(2mb\le K\), an unpriced support \(S^0\) on the arc and cut suffices on this branch if
\[
                  S^0>w+m M-(1/2-mb/K)f.                           \tag{5}
\]
This uses \(D\le\widetilde D\) before inserting its lower bound \(f\) into the combined expression. On the other branch \(D>D_0\), the interval is empty if \(D_0\ge2w\); otherwise it suffices to check
\[
 S^0>g_0+m\max(0,T_R(g_0,\lambda)),\qquad
             g_0=(w-\max(D_0,f)/2)_+ .                              \tag{6}
\]
The old unconditional caps still apply for the angular test and the contribution from the other material half. Different cases can use different verified caps at the same slope.

## BOTH-REVIEW

### 2. Removing the paid cap correction

Let \(g_M\) be the actual marker gain in dual.h. In the marker case of positive depth \(\eta\), it can be taken at most \((v+2\eta)^2/(2l)\) and at most \(1/8\). In the unmarked case take zero. The argument of END-CAP-REVIEW (D) applies to this precise choice.

For a point \(P\) with \(Y\ge v\) after the marker, the preceding horizontal deficit is at least \(g_M\) by the vertical excursion. If \(P\) comes before the marker, integrate the triple \((|X'|,|Y'|,Z')\) over the suffix from \(P\) to \(D\). Its vertical variation is at least \(Y+v+2\eta\). The increase in the lower bound on half the squared slack over the signed vertical displacement is at least
\[
 \tfrac12[(Y+v+2\eta)^2-(Y-v)^2]=2(v+\eta)(Y+\eta)
     \ge (v+2\eta)^2/2\ge b g_M .
\]
Here \(b\le l\) because \(l=r+\beta,\ r>0\). Both orders therefore permit the combined term \(b(\widetilde D_R-g_M)/K\) instead of \(b\widetilde D_R/K\) in the paid height, including at negative \(X\) with the \(\nu K\ge b\) guard. Points below \(v\) and clipping at zero already fit the basic paid cap. Since \(m b/K\le1/2\), the credited comparison \(s_R>w+mM\) suffices. Dropping \(b/(8K)\) on this path is valid.

In the unpriced path, the contribution at any \(u\le g\) of a point on the discarded prefix is at most \(Y-\lambda(X-g)\), bounded by \(\sigma\sqrt{1+\lambda^2}-\lambda(y-g)\) by the chord from \(B\). The source uses the global interval function named g via the qualified call. The later portion uses [PREFIX §2](4-prefix.md#prefix), so the resulting M1 is sufficient with R.basic. The checks on \(\lambda,\nu\) remain in paidHeight and the dispatch, respectively. An independently valid available or travel branch for the same slope does not need the paid guards.

The before/after marker improvement also carries over directly to the low-\(D_R\) travel estimate. The extra squared slack occurs in \(V\) on the suffix, independent of the secant upper bound on \(V\) obtained from \(U\). Thus the low-deficit case in travel.h can alternatively use \(s_R>w+m M\). The high-deficit case still needs its own check, for example the current unpriced test. If \(\chi=1/8\), another high-deficit option is \(s_R>w+mZ-(\max(f,D_0)-\chi)_+/2\), by \(\widetilde D_R-g_M\ge(\max(f,D_0)-\chi)_+\). These alternatives are absent from the reviewed delta.

## PROPAGATION

### 1. Separate the heights on all branches

Use the two heights \(z_l,z_r\) of [OBLIQUE-PAIR §1](5-contact.md#oblique-pair) on **every** regular unique positive level. The original single tent has height \(\max(z_l,z_r)\). The following statements suffice for a successful width trial.

* The left upper ellipse clears both heights with slope \(n\). The usual \(S_F(n)>nZ_0\) suffices, since the full tent minus its height at zero grows by at most \(\lambda u\).
* At \(z_r\), require the ordinary right ellipse support at slope \(m\). Its supplier is on \(BD\) or the clipping value zero. At \(z_l\), require actual right upper arc support and a proper cutting ruling above \(u+m z_l\).
* Check the two angular tests separately at their own heights. The step can have either order, by the geometry and perturbation in OBLIQUE-PAIR §1.

All previous estimates on the \(BD\) contribution in [BOTH-REVIEW](6-support.md#both-review), [PREFIX](4-prefix.md#prefix) and [ASYMMETRIC](3-variation.md#asymmetric) apply at **each** \(BD\) supplying point, even if that height is below the maximum of the two. This includes the peak price, using the point's actual ordinate or its effective height enlarged to \(v\), since the path also attains \(v\). They provide the ordinary right ellipse and cut when needed. For \(AD\) supplying \(z_l\), use its ordinary comparison, firstOther with ellipse support, or the plane reflection and separate cut. A clipped left zero can be covered by the opposite branch. A firstSame cut still requires the right upper support check at each origin.

In particular the reflected case needs **no angular comparison at the higher left origin for the right trial**. The ordinary right polar criterion may always be run with \(T_R(g,\lambda)\) alone, even when reflection was needed at the left origin. The angular losses in the reflected product can be dropped when proving just the plane support, as in OBLIQUE-PAIR §6. This separates the right ray from the height of \(AD\), and allows the left trial below to use the axis bound alone.

### 2. A left angular test using just the axis

Write \(D=(1-m\nu)/(m+\nu)>0\). If \(D\ge n\), the left angular test is **automatic** given \(S_F(n)>n Z_0\). If \(D<n\), it suffices that \(S_F(D)>D Z_0\). Equivalently use \(d=\min(D,n)\) and check
\[
                 (1+d^2)F<4d(x-d Z_0)(H-Z_0).                    \tag{1}
\]
This uses no term involving the maximum height on the entire window.

Indeed \(Z_0<H,\ n Z_0<x\) by axis support. Take the left polar estimate at the smaller allowable angular width \(\arctan d\). Its brace is
\[
 \Phi_L(u,z)=x(H-z)+Hu+d\{u(x+u)-z(H-z)\}.
\]
The possible height is at most \(Z_0+\lambda u\). At \(u=0\), \(\Phi_L(0,z)\) decreases for \(0\le z\le Z_0\), since \(x>dZ_0\) and \(H>Z_0\). Over \(0\le z\le Z_0+\lambda u\), the minimum occurs at the smaller of the upper endpoint and \((x+dH)/(2d)\). On the moving endpoint the derivative of that minimum is at least
\[
             H+dx-\lambda(x+dH)\ \ge\ (1-d)(H-x)\ge0 .
\]
On the constant part it is positive. Thus the axis gives a uniform lower bound. The original left trial interval contains the smaller one, so the regular single-ray conclusion follows. There is no \(2Z\le H\) guard here. When \(d=n\), (1) follows by squaring the strict axis comparison.

One can even use \(Z_0^\ell=\max(0,T_R(0,1),T_L(0,\nu))\) in (1), leaving the original \(Z_0\) in the support guard. On \(BD\) with \(0<X\le u\), use \(Y-X\le T_R(0,1)\), and at \(X\le0\) use \(Y\le T_R(0,1)\). On \(AD\) use its ordinary axis estimate. They give \(z_l\le Z_0^\ell+u\), for which the same proof applies with the derivative bound at \(\lambda=1\). To ensure \(Z_0^\ell\le Z_0\), take the smaller certified right cap at zero from inclinations \(1,\lambda\).

### 3. A right angular bound from a declining height envelope

Put \(d=(1-n\lambda)/(n+\lambda)\). For \(d\ge1\) use the ordinary obtuse shortcut. Otherwise \(0<d<1\), and the right brace is
\[
 \Phi_R(u,z)=y(H-z)-Hu-d\{u(y-u)+z(H-z)\}.
\]
Suppose on \(u\le g\) the actual right height is at most \(T+\kappa(g-u)\), with \(T,\kappa\ge0\). Put \(T'=\min(T,(y+dH)/(2d))\). Then
\[
 \boxed{\quad \Phi_R(u,z_r)\ \ge\
 \Phi_R(g,T')-
 \frac{[\kappa(y+dH-2dT')-H-d(y-2g)]_+^2}{4d(1+\kappa^2)}.\quad} \tag{2}
\]
For the proof minimize first over the vertical interval, which clips the upper height at \((y+dH)/(2d)\). On the moving part use \(s=g-u\). The resulting quadratic has constant \(\Phi_R(g,T')\), linear coefficient \(H+d(y-2g)-\kappa(y+dH-2dT')\) and leading coefficient \(d(1+\kappa^2)\). After clipping it is nondecreasing in \(s\), since \(H+d(y-2g)>0\). This proves (2). Require \(4d\) times the lower bound to exceed \((1+d^2)G\). For several alternative supplying cases with different upper lines it suffices to check each. For several simultaneous upper bounds one can retain the best result, or minimize exactly over their piecewise linear lower envelope. The choice \(\kappa=0\) already permits the ordinary right cap alone without a half-height guard.

Here are additional upper lines for the split right arm, with \(u<w-\widetilde D_R/2\), \(g\ge w-f/2>0\). They apply without any \(\nu\) guard.

* Use \(T=M_1,\ \kappa=2b/K\) for the unpriced paidHeight cap \(M_1\) including the prefix chord bound of BOTH-REVIEW §2, with \(\lambda K\ge b\). After the prefix, at \(Y\ge v\) the remaining deficit is at most \(\widetilde D_R-f\le2(g-u)\). Since \(X\ge u>0\) on the right, the negative abscissa case of the paid proof is absent.
* For any \(0<\rho\le1\), vertical variation on the whole half is at least \(2Y-v\). The unit disk inequality with coefficients \((1-\rho^2,2\rho)/(1+\rho^2)\) gives \(2Y-v\le \rho l+(\rho^{-1}-\rho)D_R/2\). Thus use \(T=[v+\rho l+(\rho^{-1}-\rho)(w-g)]/2,\ \kappa=(\rho^{-1}-\rho)/2\) when \(g\le w\). If the rounded \(g>w\), enlarge \(w-g\) to zero.
* For \(0<\rho\le\min(\lambda,1)\), a point after the prefix with \(Y\ge v\) and remaining length \(L_2\) satisfies \(Y-v\le\rho L_2+(\rho^{-1}-\rho)D_2/2\) by the same calculation on its suffix. Use \(L_2\le l-y+X\), subtract \(\lambda(X-u)\) and use \(D_2\le2(g-u)\). Thus \(T=v+\rho(l-y+g),\ \kappa=(\rho^{-1}-2\rho)_+\) suffices for these points. Enlarge \(T\) by taking its maximum with \(\sigma\sqrt{1+\lambda^2}-\lambda(y-g)\) for the prefix itself.

### 4. A loss from the entire excess travel beyond a right supplier

This is particular to the signed-prefix width quantifier. Use \(h,D^*\) from SIGNED-PREFIX §1, and the regular unique \(u\ge h\) with \(u+D^*/2<w\). For **every** \(E\in BD\) with \(X=X_E\ge u\), the prefix through \(E\) is eligible. Indeed the sole level hit separates the preceding \(X>u\) from the subsequent \(X<u\). Thus \(E\) is no later than the first hit of \(h\). With arclength \(s\) to \(E\), suffix length \(L_2=l-s\), horizontal variation \(V_2\) and deficit \(D_2=L_2-V_2\), set
\[
  D^*(E)=s+X-y+D_2\le D^*,\qquad
  V_2=X+e,\qquad e=l-y-D^*(E)\ge e(u)=(l-y-2(w-u))_+ .
\]
The nonnegative clipping follows from \(V_2\ge X\). Thus the entire excess in the signed-prefix account is on the suffix of this supplying point. Integrating \((|X'|,Y',Z')\) on the suffix and retaining its square gives
\[
 K(Y-v)\le V(E)+\beta L_2-Xe-e^2/2 .
\]
Write \(b=\beta_+,\ b_-=(-\beta)_+\). Since \(X+e\le L_2\le l-y+X\) and \(L_2\le l\), a loss that can be subtracted from the usual basic cap **and** the global \(J/2+bl\) cap is
\[
   C(u)=u e(u)+e(u)^2/2+b_-(u+e(u)).
                                                               \tag{3}
\]
In particular set \(A=F/[4(a+t)]\) and choose \(g<c<y\). Convexity on \([u,c]\) and the elementary global bound beyond \(c\) give
\[
 \begin{split}
 B(u)&=A/(y-u)+b(l-y+u),\\
 T_c&=\max\{A/(y-c)+b(l-y+c),\ J/2+bl\},\\
 z_r(u)&\le\max\left\{0,\ v+\frac{B(u)-C(u)}K,\
             v+\frac{T_c-C(u)}K-\lambda(c-u)\right\}.           \tag{4}
 \end{split}
\]
For clarity the convexity step first subtracts the **common** loss (3), then bounds the residual by \(A/(y-X)+b(l-y+X)-K\lambda(X-u)\). No angular or height marker gain is needed. Do not subtract (3) from a different sharpened global cap without proving its slack separately.

The function \(C\) is increasing and convex on \(u\ge0\). Before the switch its derivative is \(b_-\), and after the switch it is \(2u+3e(u)+3b_-\). Replace \(B\) by its secant on \([0,g]\), of slope \(A/[y(y-g)]+b\). Thus the maximum of \(u+m z_r(u)\) in (4) needs only two concave quadratic maxima on each piece, and the endpoint \(g\) for clipping at zero. A success below \(S_G(m)\) proves the ordinary right ellipse condition. For an angular test one may replace \(C\) by any tangent lower bound, resulting in two upper lines. A negative slope in \(g-u\) may be replaced by zero, and the constant term may be raised to zero. Then use (2). This argument is for the right origin only. The left origin and its cut retain their own checks.

## ADVANCE

### 1. Angular tests

Use the two origins on **all** branches. The same selected \(m,n,\lambda,\nu\) are checked together in the innermost loop. For \(z_0=\max(0,T_R(0,\lambda),T_L(0,\nu))\) require \(S_F(n)>n z_0\). Only one admissible \(n\) need be tried. This ensures full left ellipse clearance, at both heights, since \(n\lambda<1\). For the left trial use the smaller of \(n\) and \((1-m\nu)/(m+\nu)\). If the smaller is \(n\), the tested axis support suffices for the left angular check, else use PROPAGATION (1) on the smaller angular width. Here \(0<\lambda,n\le1,\ x\le H\), and the bound \(z_l\le z_0+\lambda u\) remains true if the larger height is on the right. Products on dyadic grid proposals used for preliminary guards are exact.

For the right trial at \(z_r\) we always prove ordinary \(BC\) ellipse clearance. The case where \(z_l\) needs a reflection does not affect it. For angular width \(d=(1-n\lambda)/(n+\lambda)\), try the obtuse shortcut, then [REFLECT-REVIEW §4 (A)](6-support.md#reflect-review), then the older direct right polar test, using just the unconditional bound \(T_R(g,\lambda)\) clipped at zero. Thus there is no angular requirement at the other vertex on the actual \(BC\) arc beyond its strict support there.

### 2. Supports

For the opposing \(AD\) contribution to \(z_l\) and its zero alternative keep exactly the ordinary, adaptive firstOther and reflected comparisons of the signed stage. These supply actual \(BC\) support and the required proper cut at the left origin. No contribution to \(z_r\) can be from \(AD\) by uniqueness of the level.

For \(BD\) there are the following sufficient tests. The first three compare a common support for both \(BC\) and the cut and apply at **each** supplying point separately, as in PROPAGATION §1.

* The available branch is unchanged, using the known height or the same height enlarged to \(v\), with the variation price determined by visiting that height.
* The paid branch includes the prefix chord bound and drops the old residual marker term exactly as in BOTH-REVIEW §2. Its \(\lambda\) guard is in paidHeight, the \(\nu\) guard at dispatch.
* The travel branch uses travel.h unchanged from the reviewed both stage, including its \(\nu\ge 3/16\) guard. It only runs on selected unsuccessful attempts.
* The step branch uses the positive left-height firstSame cut with its own \(\nu\) guard, and ordinary \(BC\) ellipse clearance for **both** heights. The old uniform \(g+m\max(v,T_R(g,\lambda))\) suffices. The alternative is a pair of distinct estimates below, one for each origin. Right zero is included by requiring \(g<S_G(m)\).

For the left \(BD\) height, at any supplying point \(E\), \(X_E\le u\le g\) and the point is past the fixed prefix. The basic product gives \(V(E)\le U=\min(J/2,F/[4(a+t)(y-g)])\). Use FIRST-REVIEW (A), which did not use a first marker in its derivation. Equivalently for \(Y_E\ge v\), the remaining deficit is at most \(\widetilde D_R-f\le 2(g-u)\) by the ordinary fixed prefix. Substitution in LOCAL-COST (1) with \(K\nu\ge|\beta|\), \(2m\beta_+\le K\), \(m|\beta|\le K\), gives
\[
                      u+m z_l\le g+mv+(m/K)(U+R_\beta(g))_+ .
\]
The positive part includes \(Y_E<v\). This proves leftSupport. The estimate is needed even in the branch of firstSame that did not itself use a positive prefix gain.

### 3. Right excess travel

For the right supplier use PROPAGATION (3)–(4). Set
\[
   \chi=\operatorname{lower}(l-y-2w),\quad b=\operatorname{lower}((-\beta)_+),
   \quad e=(\chi+2u)_+,\quad C(u)=u e+e^2/2+b(u+e).
\]
These are lower bounds on the corresponding costs. The trial corner \(g<c<y\) gives an upper bound \(T\) on
\[
 \max\left\{M_R(g),\
 \max\{M_R(c),v+(J/2+\beta_+l)/K\}-\lambda(c-g)\right\},
\]
where \(M_R\) is OBLIQUE-PAIR (9). Without a valid corner only the fallback branches are intended. For positive right height this gives \(u+m z_r\le mT+u-m C(u)/K\), since the nonnegative rising terms are bounded at \(g\). For \(a_*=m/K\), the last difference where \(e=0\) is at most
\(\min(g,(-\chi/2)_+)(1-a_* b)_+\).
Where \(e>0\) it equals
\[
 -4a_*u^2+(1-3a_*(\chi+b))u-a_*(\chi^2/2+b\chi).
\]
Take its maximum over all \(u\ge0\) by the squared positive linear coefficient divided by \(16a_*\), plus the constant. The gain routine returns the larger of the two upper bounds. This only gives right-origin arc support. All other requirements are imposed separately.

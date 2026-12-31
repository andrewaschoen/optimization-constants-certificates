# Prefix

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## BEYOND-TILT

### 1. The initial part of a rim cannot contribute to the window

Use only the untilted width coordinate here. On \(BD\) let \(s\) denote arclength from \(B\), \(b_0=p-t\) and \(D(s)=s+X(s)-y\). For a chosen time \(\sigma\le y-w\) the discarded prefix stays in \(X\ge w\). Its full signed price is
\[
 \widetilde D_R=D(\sigma)+\int_\sigma^l(1-|X'|)\,ds.
\]
This quantity dominates the ordinary horizontal deficit because \(1+X'\ge1-|X'|\). The same argument applies to the reflected half.

A change in vertical ordinate is forced if the unused mass is small. If \(D(\sigma)\le d\) and \((a+t)s-ad>0\) for some \(0<s\le\sigma\), then
\[
 \boxed{\quad
 -Y(s)\ge H_s(d):=
 \frac{J/2-(b_0-y)s-yd-F/[4((a+t)s-ad)]}{H}.\quad}                \tag{1}
\]
In fact the two half-deficits with respect to \(A,C\) are exactly
\[
 U=(a+t)s-aD(s)+\epsilon/2,\qquad
 V=J/2-(b_0-y)s-yD(s)+H Y(s)+\epsilon/2,
\]
where \(\epsilon=s^2-|E(s)-B|^2\ge0\). Now use \(UV\le F/4\) from [LORENTZ](1-foundations.md#lorentz) and \(D(s)\le d\). This is a constraint at an arbitrary time of our choosing. No crossing or contact has to occur there. For the left half replace \(F,J,\beta,b_0,y\) by \(G,J_-,-\beta,q_{\rm arc}-t,x\), respectively.

### 2. A scalar price at a single time

Write \(f_s(\eta)=s-\sqrt{s^2-\eta^2}\) for \(0\le\eta\le s\). For any \(d\ge0\) with \((a+t)\sigma-ad>0\), put \(\eta=\max(0,H_\sigma(d))\), and take
\[
 d_{\rm forced}=\min\{d,\ f_\sigma(\eta)+f_{l-\sigma}(v+\eta)\}       \tag{2}
\]
when \(\eta>0\). An infeasible square root means use \(d\), since that alternative is impossible. If \(\eta=0\), just use zero. Then \(\widetilde D_R\ge d_{\rm forced}\). Indeed if \(D(\sigma)\ge d\) this is immediate. Otherwise the point at \(\sigma\) has ordinate at most \(-\eta\). The prefix must pay \(f_\sigma(\eta)\) by its chord and its signed horizontal displacement. On the suffix the ordinate recovers by at least \(v+\eta\). Integrating \((|X'|,Y')\) bounds the horizontal variation by \(\sqrt{(l-\sigma)^2-(v+\eta)^2}\). This applies also up to any earlier recovery to height \(v\), since for fixed displacement the loss decreases with available length. One can use the weaker quadratic lower bounds \(\eta^2/(2\sigma)\) and \((v+\eta)^2/(2(l-\sigma))\) without testing roots.

For a parameter box one may choose any trial \((\sigma,d)\) passing the side conditions and use a lower bound on (1), upper denominators in the quadratic prices, and a lower bound on \(v\). The sufficient scalar inequality for certifying the full trial \(d\), using only a square in (2), is
\[
 \eta>0,\quad \eta^2/(2\sigma)+(v+\eta)^2/(2(l-\sigma))\ge d .
\]
In particular the choice of \(d\) may be heuristic. No assumption that a numerical optimum was found is necessary.

### 6. An angular estimate

There is a separate improvement in the geometry of [ASYMMETRIC](3-variation.md#asymmetric). In a right window \(u>0\), the angle from \(B\) to \(C\) at \(O=(u,z)\) is **always obtuse**. Indeed the dot product is \(-u(y-u)-z(H-z)<0\) for \(0<u<y,\ 0<z<H\), and the determinant is positive by the right support at both foci. Whenever the ellipse of this arc is excluded by that same support, the backward angular budget is strictly less than \(\pi/4\). Thus
\[
                     1-n\lambda\ge n+\lambda                       \tag{11}
\]
suffices for the right arm regardless of the numerical value of \(G\). There is no need to check the TENT quadratic for this arm when (11) holds. This can be a substantial improvement when the trial interval is wide. The left arm still uses its own angular inequality. This argument also applies to the bent lower arm of TILT.

For the opposite material half \(AD\), put \(j=(l_- -x)/2\). It lies entirely in \(X\le j\), by the horizontal variation needed to visit a positive abscissa and return. Choose a right window \(w>j\). The asymmetric tent contribution of this half at \(w\) is at most
\[
 Q_*=\max\big\{0,\ T_0-\nu w,\ P_L(0)-\nu w,\
                             P_L(-j)-\nu(w-j)\big\},                \tag{12}
\]
where \(T_0\) bounds its contribution from \(X\le0\) at zero and \(P_L\) is the reflected function of TENT §3. On \(0\le X\le j\) maximize the convex upper bound \(P_L(-X)-\nu(w-X)\) at an endpoint. With any larger known bound for \(j\) still less than \(w\), the same endpoint proof works using that bound. An additional refinement is to split this range anywhere and on the far end use
\[
              Y\le(v+\sqrt{l_-^2-(x+2X)^2})/2,
\]
from the required two coordinate variations, when \(Y\ge v\).

If using the ordinary unpenalized right support \(S_R\), require
\[
                   S_R>w+m\max\{T_R(w,\lambda),Q_*\}.               \tag{13}
\]
This works over the entire open window by monotonicity of \(u+mz(u)\). If using the reduced untilted window \(w-D_R/2\) then the opposite-half inequality can instead use \(S_R+(1-m\nu)g_0/2>w+mQ_*\) for any \(0\le g_0\le D_R\). Indeed the lower slope of \(u+mz_{AD}(u)_+\) is at least \(1-m\nu\). There is no need to displace the endpoint by a fixed \(1/16\) in this version.

## PREFIX

### 1. Width and the loss on discarded pieces

Choose independent nominal widths \(0\le w_R<y,\ 0\le w_L<x\) with sum \(>W=(h-a)/2\). Traverse the base from \(B\) to \(A\), and remove prefixes of lengths \(\sigma_R\le y-w_R\) at \(B\) and \(\sigma_L\le x-w_L\) at \(A\). No removed part can hit either open window. At either end measure local time from that end and local abscissa \(X\) toward that end from the central axis. Put
\[
 d_0=\sigma+X(\sigma)-y,\qquad
 \widetilde D=d_0+\int_\sigma^l (1-|X'|)\,ds
\]
on the right, with the reflected version at left. This is at least the ordinary absolute-variation deficit \(D\) since \(1+X'\ge1-|X'|\).

The remaining path has total *positive* horizontal variation in the original traversal exactly
\[
                W-\tfrac12(\widetilde D_R+\widetilde D_L).
\]
This follows by subtracting its net leftward displacement from its horizontal variation, then halving. If the edge is knotted we will force multiplicity at least three on each reduced window of width \((w_i-\widetilde D_i/2)_+\) for almost every level. Those endpoints of the remaining base span both windows, so each of these levels uses at least one positive crossing. The sum of their widths is strictly larger than the available positive variation. This proves the required contradiction, including empty windows.

### 2. Uniform trial

Use \(\sigma>0\) and any trial \(d>0\) meeting the prefix and denominator guards in BEYOND-TILT, and write \(\eta=H_\sigma(d)>0\) or a smaller positive bound. In particular, \(d_0<d\) implies \(Y(\sigma)\le-\eta\) from that note. Then
\[
 f=\min\left\{d,\frac{\eta^2}{2\sigma}+
                         \frac{(v+\eta)^2}{2(l-\sigma)}\right\}
 \le \widetilde D.
\]
For every point *after* the prefix with ordinate \(Y\ge v\), even the deficit remaining after that point is at most \(\widetilde D-f\). Indeed if \(d_0\ge d\) the prefix alone suffices. Otherwise the prefix's horizontal displacement and the vertical recovery between its end and the indicated point force both quadratic losses. On an interval of length \(s\) and ordinate change \(e\), absolute horizontal variation is at most \(\sqrt{s^2-e^2}\) by the triangle inequality, so the cost is at least \(e^2/(2s)\).

Use any verified choice on each side, including \((\sigma,f)=(0,0)\). From now on \(w=w_R\), and \(g\) denotes an **upper** bound on \((w-f/2)_+\). Every positive level to be certified has \(u\le g\). Zero \(g\) suffices on its own. A successful one-sided staggered arm on \((0,g)\) also suffices, with its own tests unchanged.

### 3. Asymmetric inequalities after the prefix

Use the ASYMMETRIC §1 test with \(g\) for all geometric widths. In particular retain an unconditional upper bound \(T=T_R(g,\lambda)\) for the right half and the maximum of the two caps at zero for the axis. All upper ellipse and angular checks on these caps are unchanged. Select the same actual support \(S\) for the entire right comparison, chosen by DUAL, with
\[
 S\ge s^0,\qquad S+\gamma/2\ge s,\qquad 0\le\gamma\le \min(D,1/8)
\]
where the two lower bounds are from the same cut comparison. The extra peak cost \(D-\gamma\) of ASYMMETRIC (1) still applies. Here \(s^0,s\) correspond to basic and support, respectively.

For the contribution of \(BD\) one may use either of ASYMMETRIC (1)–(2) **with original \(w\) on the right**, replacing just \(T_R(w,\lambda)\) and \(M(w)\) by the caps at \(g\). Indeed \(u\le g\) validates those caps and \(u\le w-D/2\) still pays for their costs. With the paid cap require \(\lambda K,\nu K\ge b=\beta_+,\ 2mb\le K\).

Alternatively either unpriced test suffices:
\[
 s^0>g+m\max(v,T),\qquad
 s^0>g+m\max\{M(g),\sigma-\lambda(y-\sigma-g)\}.               \tag{1}
\]
Use the same paid guards for the second. The first is direct. For the second, all points on the prefix have \(Y\le\sigma,\ X\ge y-\sigma\). All later points with \(Y\le v\) are harmless since \(M\ge v\). For any later one with \(Y\ge v\), [LOCAL-COST §1](3-variation.md#local-cost) with the *remaining* deficit and the proof of PAID-HEIGHT give the bound \(M(g)+(b/K)(\widetilde D-f)\). Now \(u\le g-(\widetilde D-f)/2\) for a nonempty reduced window. This proves (1).

For the contribution of \(AD\) the test uses **either**
\[
             s>w+m\bar Q((w-1/16)_+),\qquad s^0>g+m\bar Q(g)
\]
as in END-CAP. In particular clipped gains are compared with the original nominal width. Whichever branches apply on the two material halves, they imply the same required inequality \(S>u+m z(u)\). This is why they can be tested independently for a fixed slope. Strict angular support and perturbation then give the usual triod contradiction for every regular unique level.

## NESTED-REVIEW

### 2. An extra charge from the two null directions

Let \(X,Y\) in this subsection be the nondecreasing arclengths on paired boundary segments, with totals \(X_*,Y_*\). The first point minus the second gives the oriented ruling vector \(W\). Its longitudinal material difference is \(q\), so \(dW=T(dX-dY),\ dq=dX-dY\) for their common unit tangent \(T\). Moreover \(|W|^2-q^2=1\) and \(W\cdot T=q\) by isometry. Use arbitrary fixed, distinct unit spatial directions \(p,w\). Put \(c_0=1-p\cdot w>0\). The two deficits on an oriented block are measured against \(w\) on the first edge and \(p\) on the second. The directions need not be the actual initial and terminal ruling directions. Use
\[
 H=W\cdot p-q,\qquad G=q-W\cdot w.
\]
For \(H,G>0\) define
\[
 \sigma=\sqrt{1-2HG/c_0},\qquad D=c_0(1+\sigma)^2/2,\qquad
 \Phi(H,G)=\sqrt{2c_0}\arctan\frac{\min(H,G)}{\sqrt D}-\min(H,G).
 \tag{A}
\]
Set \(\Phi=0\) outside the open positive quadrant, and put
\[
 \Psi(H,G)=\Phi(-H,-G)-\Phi(H,G).
\]
Then with \(Z,V_*\) the first and second net displacements,
\[
 \boxed{X_*+Y_*-w\cdot Z-p\cdot V_*
    \ \ge\ \Psi(H_{\rm end},G_{\rm end})-\Psi(H_{\rm start},G_{\rm start}).}
 \tag{B}
\]

#### Proof

Give spacetime the product \(\langle(z,t),(z',t')\rangle=z\cdot z'-tt'\). Write
\[
 S=(W,q),\qquad P=(p,1),\qquad R=(w,1),\qquad N=(T,1),\qquad
 x_0=1-p\cdot T,\quad y_0=1-w\cdot T .
\]
The last three vectors are null, \(\langle P,R\rangle=-c_0\), and \(\langle S,S\rangle=1,\ \langle S,N\rangle=0\). The complement of \(P,R\) is Euclidean. Projecting onto it gives
\[
 S=(G P-H R)/c_0+S_\perp,\quad N=(y_0 P+x_0 R)/c_0+N_\perp,\quad
 |S_\perp|^2=1-2HG/c_0,\quad |N_\perp|^2=2x_0y_0/c_0.
\]
Thus (A) is real on the reachable set. Cauchy applied to the two perpendicular parts yields
\[
 (Gx_0-Hy_0)^2\le 2(c_0-2HG)x_0y_0,
 \qquad (Gx_0+Hy_0)^2\le 2c_0x_0y_0 .                             \tag{C}
\]
In either common-sign quadrant \(x_0,y_0>0\), by (C), since the directions are distinct and the two deficits cannot vanish simultaneously. Solving for their ratio gives \(x_0/y_0\le D/G^2,\ y_0/x_0\le D/H^2\). To avoid any square-root degeneracy, use \(c'>c_0\) throughout (A) and the ratio bounds, justified by (C), and pass down to \(c_0\) at the end.

In the positive quadrant assume \(H\le G\). Put \(r=H^2/D,\ R_0=G^2/D,\ k=HG/D=(1-\sigma)/(1+\sigma)\), so \(r\le k\le R_0,\ rR_0=k^2\). Direct differentiation gives
\[
 1+\Phi_H=\frac1{\sigma(1+r)},\qquad
 \Phi_G=\frac{r}{\sigma(1+r)} .
\]
Both partials are nonnegative since \(r\le k\). They agree on the diagonal, and \(\Phi\) extends \(C^1\) by zero at the axes since both partials tend to zero there. In particular the charge is nonnegative. The derivative inequalities needed are
\[
 \frac{D}{H^2}\Phi_G-\Phi_H=1,\qquad
 \frac{D}{G^2}\Phi_H-\Phi_G\le1 .
\]
The second reduces to \((1-k)(r+R_0-2k)\ge0\). Interchange the variables for the other half of the quadrant. In the negative quadrant the partials are evaluated at \((-H,-G)\). Now
\[
 dH=-x_0(dX-dY),\qquad dG=y_0(dX-dY).
\]
Hence in either active quadrant the coefficient of \(dX-dY\) in \(d\Psi\) is \(\Phi_H x_0-\Phi_G y_0\), between \(-x_0\) and \(y_0\) by the ratio bounds. Elsewhere the derivative is zero. Integrating \(d\Psi\le y_0\,dX+x_0\,dY\) and letting \(c'\downarrow c_0\) proves (B).

#### Weighted version and a direct expression

For \(\alpha,\beta>0\) the identical proof with \(P,R\) scaled by \(\beta,\alpha\) gives (B) with its first-edge deficit multiplied by \(\alpha\), second-edge deficit by \(\beta\), and \((H,G,c_0)\) replaced by \((\beta H,\alpha G,\alpha\beta c_0)\) in both potentials. The limiting single-weight inequalities are immediate. Thus one may also test arbitrary unit directions and optimize the weighted comparison.

## NULL-PREFIX

### 1. A prefix price from a whole upper excess

Label the coupled halves \(AC,BD\), directed that way. Thus the initial directed width is \(W=A-B=(-a,0,0)\) and slope \(-t\), the final directed width is \(C-D=(0,K,0)\) and slope \(-\beta\). At paired arclengths \(j,s\) from \(A,B\), let \(P\) and \(E=(X,Y,Z)\) be the upper and lower points, \(W=P-E,\ q=j-t-s\). Put
\[
 D(s)=s+X-y\ge0,\qquad r=p-t,\qquad
 U=\tfrac12(1+(s+t)^2-|E-A|^2),\quad V=\tfrac12(1+(r-s)^2-|E-C|^2).
\]
This \(D(s)\) is the **signed** prefix loss defined at the actual endpoint, even if a reversal occurred earlier.

Fix \(0<c<1,\ d=\sqrt{1-c^2}\), and \(\alpha>0\). Against the upper motion use \(w=(c,d,0)\) with cost multiplier \(\alpha\), and against the lower use \(-e_x\) with multiplier one. Put
\[
 \Delta=p-cx-dH=\frac{F+(dx-cH)^2}{p+cx+dH},\qquad
 h=-W_x-q,\quad g=\alpha(q-W\cdot w),\quad C_0=\alpha(1+c).
\]
Write \(\Phi(h,g;C_0)\) for (A) of NESTED-REVIEW, zero outside the positive quadrant. Its modulus is not used in the negative quadrant. On a prefix ending at \(s\),
\[
 D(s)+\alpha\Delta\ \ge\
 \Phi(a+t,\alpha(ac-t);C_0)-\Phi(h,g;C_0).                       \tag{1}
\]
Indeed the actual upper cost only up to its mate is at most \(\alpha\Delta\). The initial \(h>0\), and at the end we may drop the nonnegative term \(\Phi(-h,-g;C_0)\) from the right side. In particular **any** prefix terminating with \(g\le0\) earns the full initial charge, less \(\alpha\Delta\).

### 2. A scalar test with no mate parameters

Suppose \(0<s<l\), \(F\le4\), and test a proposed \(b>0\). Under \(D(s)<b\), [BEYOND-TILT (1)](4-prefix.md#beyond-tilt) gives, when \(u=(a+t)s-ab>0\),
\[
              Y\le Y_*=\frac{(r-y)s+yb+F/(4u)-J/2}{H}.
\]
This upper bound may have either sign. The favorable upper deficit is nondecreasing along its edge and at most \(\Delta\), so
\[
 \frac{g}{\alpha}=(ac-t)+(j-w\cdot(P-A))-(s-w\cdot(E-B))
           \ \le\ ac-t+\Delta-(1+c)s+cb+dY_* .                    \tag{2}
\]
Consequently
\[
 \boxed{\quad b\le\Phi(a+t,\alpha(ac-t);C_0)-\alpha\Delta,\
     u>0,\quad ac-t+\Delta-(1+c)s+cb+dY_*\le0
                      \ \Longrightarrow\ D(s)\ge b.\quad}           \tag{3}
\]
A failure to prove the last inequality is harmless. This is a necessary prefix cost even before recovering the vertical position or using a marker.

### 3. The price in the one-sided window

Use the fixed actual accounting of SIGNED-PREFIX §1. Suppose \(h_{\rm first}+D^*/2<w<y\), where \(h_{\rm first}\) is the infimum of regular unique positive levels. If \(f_0\le D^*\) is the old prefix test, then \(h_{\rm first}<w-f_0/2\). At any fixed \(0<s\le y-w+f_0/2\), the prefix ends before the first visit to \(h_{\rm first}\), since \(X(v)\ge y-s\) for all times \(0\le v\le s\). In particular it may be discarded with its entire signed cost. If (3) succeeds we may replace \(f_0\) by \(b\) whenever \(b>f_0\), and the new selected prefix time is this very \(s\). Choose a regular unique level as near the infimum as needed. All such levels in a small enough right neighborhood are absent from the new prefix.

The new price has every property needed in PREFIX, including the remaining-deficit claim after the selected prefix, since here the full charge was already paid on that prefix. The proof only uses \(s\le y-g_{\rm true}\) for the actual level \(g_{\rm true}\) being tested, not \(s\le y-w\). In particular the marker and prefix may still be combined by taking the longer of the two discarded portions. The direct estimate for the tilted height on this prefix remains \(s\sqrt{1+\lambda^2}-\lambda(y-g)\) at every tested \(u_{\rm level}\le g\), by the chord bound. One never adds the previous loss to (3). The reflected construction uses the identical local convention, with the reflected T data.

## NULL-REVIEW

### 3. Upward tilt with cancellation of the prefix ordinate

This gives a **strict first-order improvement of the untruncated price** whenever the original initial charge is positive. It keeps the same guard on \(g\) and needs no new mate estimates. It yields a prefix-plus-recovery price in the sense of [PREFIX §2](4-prefix.md#prefix), which suffices in the current Asym implementation. It does not assert that the entire improved loss has occurred at time \(s\).

Use \(p_0=(-C,S,0)\), \(C>0,\ S\ge0,\ C^2+S^2=1\), against the lower edge and keep \(w=(c,d,0)\) on the upper. Define
\[
 \Lambda=\alpha(1+Cc-Sd),\quad h_0=Ca+t,\quad g_0=\alpha(ac-t),
 \qquad Q=\Phi(h_0,g_0;\Lambda)-\alpha\Delta .
\]
The current normalized terminal \(g/\alpha\) is unchanged by this tilt. Keep \(b>0\) as an independent branch threshold, \(u=(a+t)s-ab>0\), and suppose the upper bound (2) of NULL-PREFIX is nonpositive at \(D=b\). On the branch \(D(s)<b\), the weighted inequality then gives
\[
              Q\le L_s=(1-C)s+CD(s)-SY(s).                         \tag{5}
\]
For any later point \(s'\in[s,l]\) with \(Y(s')\ge v\), in particular for the terminal point, integrate \(C|X'|+S Y'\le1\) on \([s,s']\) to obtain
\[
 C\int_s^{s'}(1-|X'|)\,d\tau
          \ge S(v-Y(s))-(1-C)(s'-s).
\]
Adding to the rearranged (5) **cancels \(Y(s)\)**. In the other branch \(D(s)\ge b\) no recovery is necessary. Thus the certified price at time \(s\) is
\[
 \boxed{\displaystyle
 f=\max\!\left(0,\min\!\left\{b,\frac{Q+S v-(1-C)l}{C}\right\}\right).} \tag{6}
\]
Precisely, \(D(s)+\int_s^{s'}(1-|X'|)\ge f\) for every such \(s'\). This is the same remaining-price property as PREFIX §2. Taking \(s'=l\) gives the full bound on the price with discarded prefix ending at \(s\). If a later marker is used, all prices only increase. At the marker-based same-half test the algebra of SIGNED-PREFIX does not require \(D_E\ge f\) for an arbitrary low \(E\), just \(\widetilde D\ge f\) and \(D_E\) at least the marker price plus the ordinary deficit through \(E\). The stronger through-point bound is used for paid heights at \(Y\ge v\), exactly where it was proved. The prefix height cap M1 stays unchanged. The implementation may select the best pair of loss and time across these and older trials.

For a strictly checked trial of the same form as null-prefix.h, first compute a lower endpoint of the uncapped quantity \((Q+S v-(1-C)l)/C\), and use that number, or a slightly smaller positive value, as \(b\) for the usual denominator and ordinate guards. The trial passes only after those guards. Use interval \(\Lambda\) and \(h_0\), with \(\sigma=\sqrt{1-2h_0g_0/\Lambda}\). The special simplification for \(\sigma\) in §2 is specific to \(S=0\). A trial \(S\) can be fixed dyadic with \(C=\sqrt{1-S^2}\) enclosed by intervals. One must not independently round both components to unit-length guesses.

#### Strict gain and a stable radical

For fixed \(h_0,g_0>0,\ 0<\sigma<1\), set \(m=\min(h_0,g_0)\), \(z=m\sqrt{2/\Lambda}/(1+\sigma)\). Then \(2\Lambda\partial_\Lambda z=-z/\sigma\), and
\[
 2\Lambda\Phi_\Lambda=
   \sqrt{2\Lambda}\left(\arctan z-\frac{z}{\sigma(1+z^2)}\right)<0 .
\]
Indeed \(z^2\le(1-\sigma)/(1+\sigma)\), so \(\sigma(1+z^2)<1\). At \(S=0\) the initial radical is strictly between zero and one whenever \(0<c<1,\ ac>t\). Also \(C'(0)=0,\ \Lambda'(0)=-\alpha d\). The right derivative of the uncapped price in (6) with respect to \(S\) is therefore
\[
                         v-\alpha d\Phi_\Lambda>0 .
\]
At \(S=0\) the value is exactly the original uncapped price. Thus for every point where the original price is positive and the denominator and terminal guards are strict at that price, a small positive tilt gives a strictly better verified mathematical price, by continuity. No claim of a fixed improvement uniform over large boxes or of success when the guard is tight is intended.

A more stable interval formula, also valid when the radical vanishes, is
\[
 \nu=\frac d{1+c},\qquad \lambda=\frac S{1+C},\qquad
 \boxed{\displaystyle
    \sigma=\frac{|(a+t)\nu-(a-t)\lambda|}{1-\nu\lambda}.}             \tag{7}
\]
Both parameters are half-angle tangents in \([0,1)\). Substitute \(c=(1-\nu^2)/(1+\nu^2),\ d=2\nu/(1+\nu^2)\) and the analogous expressions for \(C,S\), then use \(a^2-t^2=1\). In particular \(1+Cc-Sd=(1+c)(1+C)(1-\nu\lambda)^2/2>0\). This avoids subtraction of nearly equal quantities before taking a square root. The previous half-angle and polynomial proof applies to the modified potential verbatim.

### 4. Allow a residual positive terminal coordinate

The strict \(g\le0\) requirement can be removed with a quadratic loss for small positive upper bounds, still without a mate search. This applies to both the original and tilted tests. With \(s,b\) as in §3, let
\[
 Y_0=\min\{Y_*,\sqrt{s^2-(s-b)_+^2}\},\qquad
 g_1=\alpha\big(ac-t+\Delta-(1+c)s+cb+dY_0\big)_+ .
\]
The chord bound justifies \(Y_0\) under \(D<b\). Also
\[
 h=h_0+L_s-(j-p_0\cdot(P-A))\le h_0+L_s
         \le h_1=h_0+(1-C)s+Cb+S\sqrt{s^2-(s-b)_+^2}.
\]
Set \(\sigma_*=\sqrt{(1-2h_1g_1/\Lambda)_+}\). On the active terminal quadrant its radical is at least \(\sigma_*\), so \(\arctan z\le z\) in the potential gives
\[
        \Phi(h,g;\Lambda)\le
     \min(h_1,g_1)\frac{1-\sigma_*}{1+\sigma_*}=:T_* .
\]
The inequality extends outside that quadrant by zero. Thus (6) is valid with \(Q\) replaced by \(Q-T_*\). One can use \(2h_1g_1^2/(\Lambda(1+\sigma_*)^2)\) as a simpler upper price even when the actual radical lower bound is clipped to zero. In this test \(b\) is a trial fixed in advance and must be capped as in (6). At a tight terminal guard \(g=0\), an \(O(S)\) increase in trial \(b\) under a strict denominator guard costs only \(O(S^2)\) through this bound, using the smooth original \(Y_*\) as the ordinate cap. Thus the first-order improvement of §3 can also be retained in this borderline case.

## TILTED-NULL

### 1. Price

Use [NULL-REVIEW §§1–4](4-prefix.md#null-review), specifically its (5)–(7). Each original choice of upper direction and multiplier gives the old untilted trial and at most one selected upward tilt. The positive vertical coordinates tried are \(1/16\) from level 1, also \(1/8\) from level 2, and also \(1/32,3/16,1/4\) at level 3. The remaining component is an interval square root. Value is an outward enclosure of the uncapped lower price using the angle lower estimate, and selection takes its lower endpoint. The tilt with the largest such positive trial is retained, without inferring success from comparison with other trials. There are at most 24 records. No assertion about optimal parameters is needed.

At fixed time \(s\), let \(b\) be the trial price on entry to the loop. Under \(D(s)<b\), the guarded denominator and (2) of NULL-PREFIX give an interval upper bound for \(g/\alpha\) at the end. When nonpositive the full price \(b\) follows. When positive and level at least 2, an optional lower price follows from NULL-REVIEW §4. In that formula use \(Y_*\) directly for the upper bound in \(g_1\), and \(s\) as a simple upper bound for \(|Y(s)|\) in \(h_1\). With \(\sigma_*=\sqrt{(1-2h_1g_1/\Lambda)_+}\) the code bounds the terminal loss by \(\min(h_1,g_1)(1-\sigma_*)_+/(1+\sigma_*)\). The interval square root helper already clips its argument to the nonnegative axis. Subtract the loss divided by \(C\) from the original lower endpoint and cap at \(b\). On the other branch \(D(s)\ge b\) the capped price holds automatically. The original trial remains the branch threshold throughout. A replacement changes the stored time, loss and geometric upper bound together.

### 2. Invariant and call sites

A positive price \(f\) at \(s\) has the following precise meaning for the actual arc, including for the old Prefix fallback.
\[
 D(s)+\int_s^{s'}(1-|X'|)\,d\tau\ \ge f
       \quad(s\le s'\le l,\ Y(s')\ge v).                            \tag{A}
\]
In particular \(s'=l\) is admissible. No call uses \(D(s)\ge f\) alone. The full signed discarded-prefix price at the selected time dominates the ordinary full deficit and \(f\), and it can only increase when the discarded portion is extended.

* **Asym.** The trial time uses the old P.w as detailed in TILTED-NULL-REVIEW §3 and stays fixed on that call. The extra prefixInside guard requires \(s\le y-g\) for the *new* upper width and \(0<s<l\) for a positive loss before any use, including the zero-width return and storage for PairArms. The actual unique level is below the geometric upper bound by the signed account. The entire prefix contributes at most \(s\sqrt{1+\lambda^2}-\lambda(y-g)\) to the tilted height. M1 takes the maximum with the paid cap. For a later supplier below \(v\) that cap already includes \(v\). For a later supplier at height at least \(v\), (A) leaves the ordinary suffix deficit at most the signed total minus \(f\). This is the full hypothesis in the unpriced paid branch.
* **Approach and firstSame.** The left supplier, when real, is after the prefix by its abscissa. Its support estimate uses (A) at height at least \(v\) and covers smaller ordinates separately as in ADVANCE §2. At firstSame the basic prices use the full fixed lower bound, and the signed quadratic uses the marker prefix or the fixed one, whichever is longer. The marker inequality uses the price at the marker itself, with no additional copy of \(f\). No recovery cost is required to have been spent already at a low marker. Travel uses the full bound, taking the maximum with an ordinary deficit threshold, not their sum. The crossed arm uses only stored geometric widths and independent signed accounting.
* **DOUBLE-PRICE.** The call in earned resets P.w to the actual bracket \(w\) before constructing the null trial. The final guard requires \(s\le y-w\), independently of the computed reduction. This is the appropriate stronger bound here. The prefix misses both open forced intervals. With \(s'=l\), (A) is exactly the lower bound on the removed allowance in [DOUBLE-PRICE §1](7-gates.md#double-price). Its subsequent contractions only decrease both candidate widths. The derived \(e_i,m_{*,i}\) compare positive variation on separate necessary windows with the *retained* positive variation on the two sides. The suffix term in (A) is already part of the exact retained-variation identity and is not used a second time as a separate displacement. Thus this stage can use the new charge in both branches without changing the other geometric leaves.

The same prefix calculations apply to codes 17, 21 and 22.

## TILTED-NULL-REVIEW

### 1. What is paid

Put \(p_0=(-C,S,0),\ w_0=(c,d,0)\), both unit, \(C>0,\ S\ge0\). Use upper multiplier \(\alpha\) and lower multiplier one. With the lower point \(E\) at time \(s\), upper mate \(P\) at time \(j\), \(W=P-E,\ q=j-t-s\), let
\[
 h=W\cdot p_0-q,\quad g=\alpha(q-W\cdot w_0),\qquad
 \Lambda=\alpha(1+Cc-Sd).
\]
The initial values are \(h_0=Ca+t,\ g_0=\alpha(ac-t)\). These signs agree with [NESTED-REVIEW §2](4-prefix.md#nested-review), including its weighting. In its notation the derivative of the potential along a progress increment is bounded above by \(y_0\,dX+x_0\,dY\), where \(y_0=\alpha(1-w_0\cdot T),\ x_0=1-p_0\cdot T\). The weighted null vectors scale their mutual negative product to \(\Lambda\). Thus, writing \(D(s)=s+X(s)-y\), \(\Delta=p-cx-dH\), and \(Q=\Phi(h_0,g_0;\Lambda)-\alpha\Delta\),
\[
 (1-C)s+CD(s)-SY(s)\ge Q-\Phi(h,g;\Lambda).
\]
This drops a nonnegative terminal negative-quadrant potential and uses at most the entire upper cost. The lower loss through any later \(s'\) with \(Y(s')\ge v\) satisfies
\[
 C\int_s^{s'}(1-|X'|)\ge S(v-Y(s))-(1-C)(s'-s)
\]
by integrating \(C|X'|+SY'\le1\). The two \(Y(s)\) terms cancel on rearranging and adding. If \(T_*\) bounds the remaining positive-quadrant potential on the branch \(D(s)<b\), then
\[
 D(s)+\int_s^{s'}(1-|X'|)\ \ge\
 \min\{b,(Q+Sv-(1-C)l-T_*)/C\}.                              \tag{1}
\]
Indeed the other branch pays \(b\) at once. In particular this holds at the terminal time \(l\). Generally one cannot conclude \(D(s)\ge f\) at the stored price \(f\).

### 2. Interval audit

In null-prefix.h both directions are specified by one exact dyadic component and one interval radical. The rationalized \(\Delta\) is correct, including \(F\) and the square \((dx-cH)^2\). With \(\nu=d/(1+c),\ \tau=S/(1+C)\), the identities
\[
 Ca+t=\frac{a+t-(a-t)\tau^2}{1+\tau^2},\quad
 ac-t=\frac{a-t-(a+t)\nu^2}{1+\nu^2}
\]
and \(a^2-t^2=1\) give the absolute-value formula in [NULL-REVIEW (7)](4-prefix.md#null-review). The interval positive part of the maximum of the numerator and its negative encloses its absolute value even across zero. At \(S=0\) the alternative radical agrees. All divisions involving the tilt, half angles and normalization have positive lower denominator bounds.

For \(M=\sqrt{2\Lambda},\ m=\min(h_0,g_0)\), the argument of the arctangent is \(z=2m/[M(1+\sigma)]\). One may replace it by a positive lower endpoint, keep the full intervals for \(M,m\) elsewhere, and take the degree-eleven alternating lower bound at \(z/(1+\sqrt{1+z^2})\in(0,1)\) with the factor two. The Horner signs and terminal division by \(C\) are correct. The field price is a lower bound on the *uncapped* expression before residual subtraction. Retaining just one positive tilted proposal in addition to each untilted proposal costs only strength. At most \(2(3+5+4)=24\) records are used.

Inside apply the time is fixed throughout, even when the stored width is changed. The branch threshold \(b\) is the original trial price. On \(D(s)<b\), the positive lower denominator \((a+t)s-ab\) and \(4UV\le F\) imply
\[
 Y(s)\le Y_*=\frac{(r-y)s+yb+F/[4((a+t)s-ab)]-J/2}{H}.
\]
The interval division by \(H\) handles either sign. The computed end bounds \(g/\alpha\) above by \(ac-t+\Delta-(1+c)s+cb+dY_*\). A nonpositive upper endpoint permits \(T_*=0\). Otherwise the optional residual calculation has
\[
 h\le h_1=h_0+(1-C)s+Cb+Ss,\qquad
 g\le g_1=\alpha(\mathrm{end})_+ .
\]
Here \(h=h_0+(1-C)s+CD-SY-(j-p_0\cdot(P-A))\). The last term is nonpositive and \(|Y|\le s\). In the active quadrant the radical is at least \(\sigma_*=\sqrt{(1-2h_1g_1/\Lambda)_+}\). The clipped interval square root encloses this quantity even for a negative upper input. The arctangent bound by its argument gives \(T_*=\min(h_1,g_1)(1-\sigma_*)_+/(1+\sigma_*)\) as a valid upper estimate. Zero suffices outside this quadrant.

The lower endpoint of the original \(b\) minus the interval \(T_*/C\), capped above by \(b\), is therefore permitted by (1). There is no need to re-evaluate the ordinate or terminal tests at that smaller price. Both tests used the original branch. A failed proposal never raises the recorded price. Every replaced time, price and reduced width belong to a single accepted trial.

### 3. Consumers of the price

* In asym.h, suppose \(h_{\rm first}+D^*/2<w\) as in [SIGNED-PREFIX §1](5-contact.md#signed-prefix). The old Prefix time was at most \(y-w\), hence its full price is at most \(D^*\). Thus the old reduced width is already an upper bound on the first scarce level, with strict room to choose an actual regular unique \(u\). The new time uses this old width before any replacement. Consequently it is still before that first visit and its signed price through \(l\) is at most \(D^*\). This justifies the new width without circularity. The final prefixInside check independently confirms \(s\le y-g\) for the new width, or the zero fallback, before storing geometric data or returning success. It would not by itself justify choosing a time from an unproved reduced width.
* The two alternatives in paid have different accounting. The test with support and original \(w\) uses the ordinary total deficit and its dual credit, so it needs no exclusion of an early supplier by the new price. The test with basic and \(g\) includes M1. Through time \(s\), Cauchy bounds \(Y-\lambda(X-u)\) by \(s\sqrt{1+\lambda^2}-\lambda(y-g)\). Later, a supplier at \(Y\ge v\) has remaining ordinary deficit at most \(\widetilde D-f\le2(g-u)\) by (1). Below \(v\), the paid bound includes \(v\). The positive-slope guards in paidHeight and the dispatch for \(\nu\) are retained.
* The left supplier of Approach has \(X\le u\) and is after the prefix. Its positive-part estimate handles heights below \(v\). In firstSame, the gain at \(w\) needs only \(\widetilde D\ge f\). The reduced-width test requires \(q_g(S)\le0\) under failure of a cut. For a supplier at \(Y_E\ge v\) this uses the remaining deficit as above. If \(Y_E<v\) and \(\beta\ge0\), it follows directly from \(S\le g+mY_E,\ R_\beta(g)\ge0,\ H_J(S)\ge0\). If \(\beta<0\) there is no remaining-deficit penalty. Thus the quadratic domain check of signedPrice is also valid. Its other marker inequalities use the longer discarded prefix and retain the subtraction of \(f\) in SIGNED-PREFIX (3)–(6). They never demand recovery by a low marker.
* Travel uses \(\max(f,D_0)\) on the high-deficit branch. On the low branch its loss multiplier is nonnegative and [BOTH-SIDES (5)](6-support.md#both-sides) uses the full price. The crossed PairArms receives a geometric upper width and each complete eligible arm threshold. Its own marker accounting does not add the tilted price. The staggered fallback requires just the geometric upper width.
* In doubleh.h, earned restores the actual geometric bracket \(w\) before apply and verifies \(s\le y-w\) afterwards. Thus even if a bracket endpoint equals the true infimum, the prefix misses both open counted windows. Taking \(s'=l\) in (1) bounds exactly the parenthesis in [DOUBLE-PRICE §1](7-gates.md#double-price). The two prices apply before contraction and stay valid after contraction. The full suffix deficit already occurs in the retained positive-variation identity. The outer and inner bounds then use the forced positive variation, with no second subtraction of the recovery cost. The remainder of this leaf is unchanged from [DOUBLEH-REVIEW](7-gates.md#doubleh-review).

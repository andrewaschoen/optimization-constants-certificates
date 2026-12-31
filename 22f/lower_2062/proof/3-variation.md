# Variation

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## NEXTPOLAR

### 1. A sufficient one-sided test

Use the notation of LOWER196 for the T, and write \(E=(X,Y,Z)\) for the point at arclength \(s\) from \(B\) on \(BD\), of total length \(d=p-t+\beta\). Its mate is on \(AC\). Put
\[
 b_0=p-t>0,\qquad F=p^2-|C-A|^2\in[0,4],\qquad J=1+b_0^2-|C-B|^2.
\]
Assume \(t>0\). All formulas in §§1–3 are for the right-hand arc. Reflect them by exchanging \(A,B\), \(x,y\), \(p,q\), changing \(\beta\) to \(-\beta\), and negating the horizontal center coordinate on the other side.

Choose \(O=(u,r)\), \(-x<u<y,\ v<r<H\), inside the triangle with positive angular order \(A,D,B,C\). Measure directions from down toward the right. Define
\[
 R=|B-O|,\quad S=|D-O|,\quad
 \gamma=\arctan((y-u)/r),\quad \omega=\arctan(-u/(r-v)),\qquad
 \theta=\gamma-\omega\in(0,\pi).
\]
A cut of slope \(m\) will mean a complete straight ruling in \(X+mY>\kappa=u+mr\). For a trial \(m>0\), suppose \(-x<\kappa<\min(y,mH)\), \(mx\le H\), and set
\[
 N=\sqrt{1+m^2},\quad w=(mH-\kappa)/N,\quad a_1=(x+\kappa)/N,\quad
 s_0=(y-\kappa)/N ,
\]
\[
 T=\sqrt{a_1F/w+F^2/(4w^2)},\quad
 C_0=\frac{aH(y-\kappa)-amJ/2}{H+my},\quad
 K=t+\frac{am b_0}{H+my},\quad D_0=C_0+Ks_0 .
\]

**Cut test.** If \(s_0>d\) or \(D_0>T\), this cut exists. Otherwise, absence of a cut forces a point \(E\) as above with
\[
 X+mY\le\kappa,\qquad s_0\le s\le s_*=(T-C_0)/K .                         \tag{1}
\]
Assume in addition that \(F>0,\ D_0>0\), and
\[
 \frac{T^2}{F(1+T/(2D_0))}\ge t/b_0,\qquad mHt\le ab_0+ty.              \tag{2}
\]
Define
\[
 g=a+ty/b_0,\quad c_1=Ht/b_0,\quad
 Y_* = \frac{T-tJ/(2b_0)-g(y-\kappa)}{mg+c_1},\qquad
 \rho_*=N(r-Y_*).
\]
Then the same forced point satisfies
\[
 Y\le Y_*,\qquad
 \frac{m(X-u)+r-Y}{N}\ge\rho_* .                                      \tag{3}
\]
If \(Y_*<r\) this gives a positive lower bound on its projected radius independent of the mate label. An optional improvement to the left side of (2) is given below.

#### Proof

Use an equal-height ruling in the direction \(n=(-1,-m,0)/N\), with the height of \(C\) set to zero. Its existence follows by the opposite endpoint signs in PAIRED. If it does not give the cut, its actual common height \(w'\) is at least \(w\), so \(X+mY\le\kappa\), \(s\ge s_0\). For
\[
 D_1=1+(s+t)^2-|E-A|^2,\qquad D_2=1+(b_0-s)^2-|E-C|^2
\]
the shifted-point argument of [LORENTZ §3](1-foundations.md#lorentz) yields, for **every** \(h>0\),
\[
 (D_1-2a_1 h)(D_2+2wh)\le F(1+h^2).                                   \tag{4}
\]
Indeed shift by \(-hn\). The new deficits are \(D_1-2(a_1+w-w')h\) and \(D_2+2w'h\), both at least the factors on the left. If the first displayed factor is negative the desired inequality is automatic. Otherwise apply the shifted product bound after scaling by \(1/\sqrt{1+h^2}\). This argument works even for \(w'>a_1+w\).

For \(F=0\), take the limit \(h\downarrow0\) after dropping \(D_2\), obtaining \(D_1=0\). Otherwise use \(h=F/(2wT)\) in (4), so \(2wh=F/T\). Subtract the value at \(D_2=0\) to get
\[
 D_1\le 2T-\frac{F(1+h^2)}{(2wh)(D_2+2wh)}D_2.                         \tag{5}
\]
Write \(\epsilon=s^2-|E-B|^2\ge0\). Direct expansion gives
\[
 \begin{split}
 D_1&=2ts+2a(y-X)+\epsilon,\\
 D_2&=J-2b_0s+2y(y-X)+2HY+\epsilon .
 \end{split}
\]
Eliminate \(Y\) using \(X+mY\le\kappa\) to obtain
\[
 D_1/2\ge C_0+Ks+\frac{am}{2(H+my)}D_2+\frac{H-mx}{2(H+my)}\epsilon .
\]
This proves the cut test and (1). By LORENTZ §1, \(D_2\le F/(2D_0)\) when \(D_0>0\). Thus (2) makes the coefficient of \(D_2\) in (5) at least \(t/b_0\). One may instead check this coefficient directly with \(D_2\) replaced by \(\min(J,F/(2D_0))\), since \(D_2\) decreases from \(J\) by LORENTZ §2.

The combination \(D_1+(t/b_0)D_2\) cancels the unknown arclength exactly. Dropping its nonnegative \(\epsilon\) term gives
\[
 g(y-X)+c_1Y\le T-tJ/(2b_0).
\]
Intersect this half-plane with \(X+mY\le\kappa\). Their intersection lies in \(Y\le Y_*\), and the minimum of \(m(X-u)+r-Y\) occurs at the vertex \((\kappa-mY_*,Y_*)\) since \(m c_1\le g\). The value there is \(N^2(r-Y_*)\), proving (3).

## VARIATION

This is a strengthening of [vertical variation](2-rays.md#vertical-variation). An interior ruling that does not give much separation in the projection can itself use up some of the horizontal and vertical length budgets.

### 1. A split at one lower point

Use the T coordinates of LOWER196. Choose slopes \(m,n>0\) for the right and left cuts. Let \(k=m+n,\ g=\sqrt{1+k^2}\). Suppose the right threshold \(S_R\) is a lower bound for \(X+mY\) on the right upper ellipse and on a proper cutting arc. Define \(S_L\) similarly for \(-X+nY\). Under the ray hypotheses of vertical variation, if the base reaches its greatest ordinate \(Z\) on \(BD\), knottedness requires
\[
 a+2(S_L+S_R)\le V_R+V_L+2k Z .
\]
Here \(V_R,V_L\) are horizontal variations on \(BD,AD\). This case selection can be made before choosing \(m,n\), as it depends only on the curve.

Write \(l=|BD|_\partial\). For an arbitrary \(E=(X,Y,*)\) at distance \(s\) from \(B\) on the right half, one has
\[
 V_R+2kZ\le gl+kv-\Delta,\quad
 \Delta=\min\{gs-\sqrt{s^2-Y^2}-kY,\quad
 g(l-s)-\sqrt{(l-s)^2-(v-Y)^2}+k(v-Y)\}.                         \tag{1}
\]
Indeed if the maximum is attained between \(E\) and \(D\), the vertical variation on that part is at least \(2Z-v-Y\), so its horizontal variation plus \(k(2Z-v-Y)\) is bounded by \(g(l-s)\). On the first part use just the two ordinates. This yields the first option. A maximum between \(B,E\) gives the second. Both penalties are nonnegative. To use upper bounds on \(Y\), the first expression can use the smaller of such a bound and \(ks/g\), the second its minimum with \(v+k(l-s)/g\).

On the side where the maximum need not be attained, reflect all data and instead use
\[
 V\le l-\Delta_0,\quad \Delta_0=l-\sqrt{s^2-Y^2}-\sqrt{(l-s)^2-(v-Y)^2}.       \tag{2}
\]
For a one-sided lower bound on \(\Delta_0\) from an upper bound on \(Y\), take its minimum with zero in the first root and with \(v\) in the second root. All three penalties can also use affine lower bounds from \(-\sqrt{b^2-c^2}\ge -b\sqrt{1+\lambda^2}+\lambda c\) for any real \(\lambda\).

### 2. The equal-height ruling and its cost

Use \(m x\le H\). Put
\[
 R=\sqrt{1+m^2},\quad
 w(X,Y)=\frac{mH-X-mY}{R},\quad w_B=(mH-y)/R,\quad w_D=m(H-v)/R,\quad d=(x+mH)/R.
\]
There is a ruling \(PE\), \(P\in AC,E\in BD\), with \(w(P)=w(E)=w\) by the opposite signs at the two ends. Write \(p=|AC|_\partial,\ q=|BC|_\partial,\ b_0=p-t,\ l=b_0+\beta\) and
\[
 F=p^2-x^2-H^2,\quad G=q^2-y^2-H^2,\quad J=1+b_0^2-y^2-H^2,\qquad
 W(T)=\frac{w_B+\sqrt{w_B^2+T}}{2} .
\]
The right upper arc and diagonal are in \(w\le W(G), w\le W(J)\) by the ellipse support formula, respectively. Therefore one can always take
\[
 S_R=mH-R\max\{W(G),\min(w,W(J))\}.
\]
When \(w\le W(G)\), take zero penalty as a conservative choice. Otherwise \(w>w_B\) and \(w>0\). For \(w\le d\) use [LORENTZ §3](1-foundations.md#lorentz). The case \(w>d\) must be handled separately when applying this argument.

Write \(\epsilon=s^2-|E-B|^2\ge0\), \(U=D_1/2,\ V=D_2/2\) in the notation there. Expansion gives
\[
 \begin{split}
 U&=aR(w-w_B)+amY+ts+\epsilon/2,\\
 V&=J/2-b_0s+yR(w-w_B)+(H+ym)Y+\epsilon/2,\\
 U&=U_0+\mu V+(1-\mu)\epsilon/2,\quad \mu=am/(H+ym)\le1,\\
 U_0&=\frac{aHR}{H+ym}(w-w_B)+(t+\mu b_0)s-\mu J/2.
 \end{split}
\]
Consequently for \(0<w\le d\)
\[
 w-w_B\le s,\quad s\le l-|w-w_D|,\quad
 U_0\le U\le G_*(w)=\sqrt{F(d/w-1)+F^2/(4w^2)}.                      \tag{3}
\]
A linear threshold in \(V\) comes from the squared term of (2) there, and for \(U_0\ge0\) the complete condition gives
\[
  [wU_0+(d-w+\mu w)V]^2+F(U_0+\mu V)V\le w^2 G_*(w)^2 .               \tag{4}
\]
Recover an upper bound for \(Y\) from the second equation above by dropping \(\epsilon\). Also
\[
 \big|RY+m(w-w_B)\big|\le\sqrt{s^2-(w-w_B)^2},\qquad
 \big|R(Y-v)+m(w-w_D)\big|\le\sqrt{(l-s)^2-(w-w_D)^2}.
\]
These are bounds in the plane perpendicular to the height vector. If using (4) with \(U_0<0\), impose it only at \(U_0+\mu V\ge0\). Otherwise retain the original inequality with \(\max(0,U_0+\mu V)\) in place of \(U\). Thus infeasibility of (3)–(4), or a uniform lower bound on \(2S_R+\Delta\), can be checked separately on each half. All estimates are scale-dependent for width one.

### 3. Constraining the highest ordinate itself

In §§1–2 the maximum on \(BD\) can occur either before or after \(E\), in the order from \(B\) to \(D\). Write \(K=H-v=\sqrt{1+\beta^2}\). For any point at arclength \(r\) on this half of ordinate \(T\), the value \(V(r)=D_2(r)/2\) satisfies
\[
 J/2\ge V(r) = K(T-v)-\beta(l-r)+\tfrac12\{(l-r)^2-|E(r)-D|^2\}.
\]
This follows from monotonicity in LORENTZ §2. In particular for the maximum,
\[
                 2K Z+2\beta r\le l^2-y^2-v^2 .                    \tag{5}
\]
When the maximum comes after \(E\), monotonicity gives the sharper
\[
 Z\le v+(V(s)+\beta_+(l-s))/K .                                    \tag{6}
\]
When it comes before, the variation on \(BE\) is at least \(2Z-Y\) in height while the other two coordinates still have at least their chord lengths. Thus
\[
  \epsilon\ge4Z(Z-Y),\quad 2Z\le s+Y.
\]
The elementary upper bounds \(\epsilon\le s^2-(w-w_B)^2,\ \epsilon\le 2(G_*(w)-U_0)/(1-\mu)\) for \(\mu<1\) are useful here. Any upper bound on \(Z\) gives an additional lower bound on the penalty in (1) by using
\[
 V_R+2kZ\le\sqrt{l^2-(2Z-v)^2}+2kZ
\]
and taking the smaller of the height bound and \((kl/g+v)/2\).

A further improvement keeps the coupling with \(Y\). Put
\[
 c_1=aR(w-w_B)+ts,\quad c_2=J/2-b_0s+yR(w-w_B),
 \quad \lambda=w/d,\quad B=H+ym-\lambda(H-mx),
\]
\[
 P=\lambda G_*(w)-\lambda c_1-(1-\lambda)c_2,\qquad
 Y_0=\frac{c_1-c_2-G_*(w)}{H-mx}
\]
for \(mx<H\). From \(U-V\le G_*(w)\) and \(\lambda U+(1-\lambda)V\le\lambda G_*(w)\) we have
\[
 Y\ge Y_0,\qquad BY+\epsilon/2\le P .
\]
At a maximum before the point, \(P\ge2Z^2+(B-2Z)Y\). If \(2Z\le B\), substitute \(Y_0\); if \(2Z\ge B\), use \(Y\le Z\). Thus the upper bound
\[
 Z\le\max\{P/B,\ (Y_0+\sqrt{Y_0^2+2(P-BY_0)})/2\}                 \tag{7}
\]
holds whenever \(B>0\). Negative \(P-BY_0\) means the point is impossible. In fact \(2(P-BY_0)=2(G_*(w)-U_0)/(1-\mu)\). When \(2Z<B\), the additional estimate \(Y\le(P-2Z^2)/(B-2Z)\) can enter the split of (1).

### 4. A diagonal through the highest point

Let the highest point \(Q=(X,Z,*)\) be at arclength \(r\) on \(BD\). The straight segment in the development from \(Q\) to \(C\) is a proper cutting arc provided \(|b_0-r|<L\), which holds throughout the T ranges under consideration since \(0<b_0<L,\ |\beta|<L\). Its squared length excess is \(2V(r)\). Thus another available cut threshold for \(X+mY\) is
\[
 S_Q=\tfrac12\left(X+mZ+mH-\sqrt{(X+mZ-mH)^2+2(1+m^2)V(r)}\right).
\]
Any upper arc threshold still needs to be applied. When \(V=V(r)>0\), the product bound and the expression for \(V\) give
\[
 X\ \ge\ y+\max\left\{(tr-F/(4V))/a,\ (J/2-b_0 r+HZ-V)/y\right\}.   \tag{8}
\]
Also \(K(Z-v)-\beta(l-r)\le V\le J/2\), \(Z\le r\le l-Z+v\). These imply an inequality involving only global scalars by minimizing the max in (8) at the crossing of its affine lines. In (8) the first term can be omitted if \(V=0\). The horizontal variation on this half is at most \(\sqrt{r^2-Z^2}+\sqrt{(l-r)^2-(Z-v)^2}\). Thus the test can be complementary to the bounds using the equal-height point.

### 5. Restricting when the high point occurs

If \(Z\ge z\ge v\) on \(BD\), then \(r\ge Z,\ l-r\ge Z-v\). Hence
\[
 V(r)\ge V_0(z):=K(z-v)-\beta_+(l-z)+(-\beta)_+(z-v).
\]
If \(V_0(z)>0\), use (8) with just the first alternative to obtain
\[
 X\ge X_0=y+(tz-F/(4V_0(z)))/a,\qquad
 r\le R_0=l-\sqrt{\max(0,X_0)^2+(z-v)^2}.
\]
If \(R_0<z\), this alternative is impossible. Otherwise take any \(\alpha\ge k,\ \gamma=2k-\alpha\ge0\). Horizontal variation on \(BQ\) plus \(\alpha Z\) is at most \(r\sqrt{1+\alpha^2}\). On \(QD\) the corresponding price is \(\gamma(Z-v)\). Thus
\[
 V_R+2kZ\le \sqrt{1+\gamma^2}l+
  \big(\sqrt{1+\alpha^2}-\sqrt{1+\gamma^2}\big)R_0+\gamma v .
\]
For \(Z\le z\) use the capped inequality of §3, and take the worse upper bound. This uses only \(t>0\) and the product at \(Q\), even when the active threshold comes from the actual sloping arc.

## DUAL

Goal: reduce the search for the upper bound on horizontal variation in [VARIATION](3-variation.md#variation) to at most one extra scalar per half. Use the notation there including \(U,V,F,G,J,l,b_0,Y,\epsilon\), \(n\) for the opposite slope and \(k=m+n,\ g=\sqrt{1+k^2}\). Reflect all data if the maximum is on \(AD\), so the right half is the one carrying \(Z\). Define
\[
 e=y-X-mY,\quad R=\sqrt{1+m^2},\quad w=(mH-y+e)/R,\quad
 d=(x+mH)/R,\quad \Pi=mH-y+2e .
\]
For an equal-height ruling on this half the threshold is \(y-e\), which equals \((y+mH-\Pi)/2\). The actual upper ellipse and diagonal thresholds have the same formula with respective losses
\[
 D_\mathrm{arc}=\sqrt{(mH-y)^2+R^2G},\quad
 D_\mathrm{diag}=\sqrt{(mH-y)^2+R^2J}.
\]
Hence the effective loss is \(\mathcal L=\max(D_\mathrm{arc},\min(\Pi,D_\mathrm{diag}))\). The corresponding loss on the other side is defined independently.

Let \(c=2Z-v\), \(B=V_R-l+k c,\ D=l_--V_L\ge0\). Knottedness implies
\[
 \mathcal L_R+B+\mathcal L_L-D\ge 2a+kK-h .                     \tag{1}
\]
Here \(K=H-v\) and \(h=2-t\) at \(L=2\). We can bound the two summands independently. In particular when the arc is active the only price needed on the high side is an upper bound on \(B\). Work below with \(\Pi>D_\mathrm{arc}\), so \(e>0,w>0\). Assume \(mx<H,\ t>0,\ b_0>0,\ w\le d\). For \(w>d\), one can apply the shifted-product argument of [NEXTPOLAR §1](3-variation.md#nextpolar) at height \(d\) to deduce \(U\le F/(2d)\). Checking \(U_0>F/(2d)\) at \(e=a,\ s=a/R\) rules out that range by monotonicity.

From LORENTZ (2), with \(Q=\sqrt{F(d/w-1)+F^2/(4w^2)},\ \gamma=(d-w)/w,\ \mu=am/(H+ym)\), one obtains
\[
 \begin{split}
 Q&\ge U+\gamma V\ge c_0+(t+\mu b_0)s+(\mu+\gamma)V,\\
 c_0&=aHe/(H+ym)-\mu J/2,\qquad s\ge s_0=e/R,\\
 U&=ae+ts+amY+\epsilon/2,\qquad V=J/2-b_0s+ye+(H+ym)Y+\epsilon/2,\\
 U-V&=xe+ps-(H-mx)Y-J/2.
 \end{split}                                                     \tag{2}
\]
All upper bounds on \(Q\) can use the smallest feasible \(e\), while \(\gamma\) uses the largest.

### 1. Low side

For bounding \(\mathcal L_L-D\), omit the penalty when possible. If \(\gamma\ge t/b_0\), the combination \(U+(t/b_0)V\le Q\) gives
\[
  Y\le Y_*=\frac{Q-(a+ty/b_0)e-tJ/(2b_0)}{am+t(H+ym)/b_0}.
\]
When \(Y_*<0\), the total vertical variation is at least \(v-2Y_*\), so \(D\ge l-\sqrt{l^2-(v-2Y_*)^2}\) in reflected notation. The sharper estimates in NEXTPOLAR can sometimes be used if \(\gamma<t/b_0\).

### 2. A necessary height in the high-side test

If testing \(\mathcal L_R+B\ge M\), we require
\[
 k c+\sqrt{l^2-c^2}-l\ \ge\ B\ \ge\ M-\min(\Pi,D_\mathrm{diag}) .
\]
Thus with \(B_*=M-\min(\Pi,D_\mathrm{diag})>0\) the smaller root gives
\[
 c\ge\frac{2l B_*+B_*^2}{k(l+B_*)+\sqrt{(1+k^2)l^2-(l+B_*)^2}}.
\]
A negative radicand excludes the case. This can be evaluated monotonically with the upper \(l\) and the lower \(B_*\), since the upper function increases in \(l\) and is increasing in \(c\) up to its maximum. Set \(z\le (v+c)/2\) from the resulting lower bound, with \(z\ge v\), using \(z=v\) for nonpositive \(B_*\). The cap of VARIATION §5 limits \(B\) separately.

### 3. Exclusion before and after the selected point

If \(Z\) comes after \(E\), then \(V\ge K(z-v)-\beta_+(l-s_0)\) by VARIATION §3. In (2) take the positive part of this bound with \(s\ge s_0\). For a second test put \(q_*=(g-1)l-B_*\), an upper bound on the allowable penalty in VARIATION (1). Even the simple bound
\[
 Y\ge ((g-1)s_0-q_*)/k
\]
is useful in \(Q\ge U\ge ae+t s_0+amY\). In general for \(0\le b\le k\), the inequality \(Y\ge[(g-\sqrt{1+b^2})s_0-q_*]/(k+b)\) follows from Cauchy.

If \(Z\) comes before \(E\), let \(\alpha,\eta\ge0,\ \alpha^2+\eta^2\le1\) and \(c_1=\eta-m\alpha\), allowing either sign. Horizontal displacement \(e+mY\) and vertical variation at least \(2Z-Y\) imply
\[
 s\ge\alpha e+2\eta z-c_1Y,\qquad \epsilon/2\ge2z(z-Y).
\]
The second follows from VARIATION §3 when \(z\ge Y\) and trivially otherwise. Thus
\[
 (H-mx+p c_1)Y\ge(x+p\alpha)e+2p\eta z-J/2-Q
\]
by \(U-V\le Q\). Whenever \(H-mx+p c_1>0\), this is a lower bound on \(Y\). Use the best among such lower bounds in
\[
 Q\ \ge\ (a+t\alpha)e+2t\eta z+2z^2+
                 (am-2z-t c_1)Y                                  \tag{3}
\]
for any possibly different trial \((\alpha,\eta)\) with \(am-2z-t c_1\ge0\). This eliminates both \(s,Y\). If the coefficient is negative use an upper bound on \(Y\), such as \(Y_*\) in §1. Also, from the penalty when the maximum comes first,
\[
 (k+b)Y\ge(g-\sqrt{1+b^2})(l-s)+(k+b)v-q_*
\]
for \(b\ge0\). Substituting the upper bound on \(s\) from (2) works for \(b\le k\). All these tests use scalar inequalities only. They do not require interval subdivision in the position of the selected point.

## SPLIT

These refinements are independent of the length 2 specialization. Use [DUAL](3-variation.md#dual) notation, with \(\hat s\) the arclength of a point attaining the maximum \(Z\) on \(BD\). Recall \(l\) is the whole length, \(s\) the time of \(E\), and \(Y\) its ordinate. The objective for this side, apart from the support loss, is
\[
 B=V_R-l+k c,\qquad c=2Z-v .
\]
Here and below both orders are included at ties.

### 1. Two dual prices

Write \(g_b=\sqrt{1+b^2}\). For \(0\le b\le k,\ |d|\le b\), consider each time order separately. Then
\[
\begin{array}{ll}
 s\le\hat s: & B\le(g_b-1)l-(g_b-g_d)s+(b-d)Y+(k-b)c,\\
 s\ge\hat s: & B\le(g_b-1)l-(g_b-g_d)(l-s)+(b-d)(Y-v)+(k-b)c .
\end{array}                                                     \tag{1}
\]
Indeed for the first order the vertical variation of the second segment is at least \(c-Y\); use \(b\) there and the signed coefficient \(d\) with increment \(Y\) on the first segment. In the second order the first segment has vertical variation at least \(2Z-Y=c+v-Y\); use \(b\) there and \(d\) with increment \(Y-v\) on the reversed second segment. The integral triangle inequality or pointwise Cauchy gives (1) in both cases. This includes separate caps on \(s,Y,c\) and their interaction. We only need \(d=0\) presently.

### 2. Peak time

When \(s\le\hat s\), we have
\[
 \hat s\ge s+(Z-Y),\quad l-\hat s\ge Z-v,\qquad
 V(s)\ge (K+|\beta|)(Z-v)-\beta_+(l-s+Y-v).
\]
Here \(V(s)\) denotes the second half-deficit of DUAL, not horizontal variation. Use \(V(s)\ge V(\hat s)\ge K(Z-v)-\beta(l-\hat s)\). Consequently, with \(s\ge s_0,\ Y\le Y_u,\ V(s)\le V_*\),
\[
 c\le v+\frac{2[V_*+\beta_+(l-s_0+Y_u-v)]}{K+|\beta|},\qquad
 c\le l-s_0+Y_u.
\]
When \(s\ge\hat s\), the vertical variation of \(BE\) yields the simpler
\(c\le s_1+Y_u-v\) using \(s\le s_1\). Intersect each order's bounds with the unconditional cap. This can be tested before (3) of DUAL.

In particular for a bound \(c\le C\) let \(A\) be an upper bound on \((l-s)\) in the first order, and \(s\) in the second. With \(Y'=Y\) or \(Y-v\), respectively, (1) with \(d=0\) gives
\[
             B\le (g_b-1)A+bY'_u+(k-b)C,\qquad 0\le b\le k.        \tag{2}
\]
Choose trial \(b\) near the minimizer \(b=(C-Y'_u)/\sqrt{A^2-(C-Y'_u)^2}\) when that value exists and lies between 0 and \(k\). Any exact binary trial in that range is sufficient, provided the difference \(k-b\) is computed with an enclosure.

### 3. A finer unconditional peak cost

Treat \(z\le Z\le z'\) with \(z>v\). Use the upper bounds (D) and (E) of [VARIATION-REVIEW §4](3-variation.md#variation-review) for the arclength \(\hat s\) to this peak. In (E) the endpoints for evaluating the convex function \(tV+b_0 F/(4V)\) are \(V_0(z),J/2\), and the resulting lower bound for the horizontal coordinate is used in \(\hat s\le l-\sqrt{(Z-v)^2+(X_{\rm min})_+^2}\). Write \(R_1\) for the lesser of the two bounds. Strict \(R_1<z\) excludes the slice. For any two nonnegative trial numbers \(\alpha\ge\gamma\) we have
\[
 B\le(g_\gamma-1)l+(g_\alpha-g_\gamma)R_1+
         (2k-\alpha-\gamma)Z+(\gamma-k)v.
\]
Use the upper bound on the third term over the tested interval. This follows by Cauchy on the pieces from \(B\) to the peak and from the peak to \(D\), separately at their two prices. There is no restriction on their sum. For the whole range below the smallest tested height simply use the clipped unconditional price of COVER §3. This procedure can be stopped after any number of slices, or skipped entirely.

## VARIATION-REVIEW

### 4. A stronger cap on peak position at no extra dimension

Fix \(Z\ge z\ge v\) and \(V_0(z)>0\). Define
\[
 b=t/a,\quad f=F/(4aV_0(z)),\quad d_0=z-v,\quad C=y+bl-f .
\]
The first inequality of (8) gives \(X_{\rm plane}\ge y+br-f\). For \(\sigma=l-r\), the chord to \(D\) implies
\[
 \sigma^2\ge d_0^2+(C-b\sigma)_+^2.
\]
Consequently \(r\le R_1=l-\sigma_0\), with
\[
 \sigma_0=\begin{cases}
 d_0,& C\le b d_0,\\
 \dfrac{C^2+d_0^2}{\sqrt{C^2+(1-b^2)d_0^2}+bC},& C>b d_0 .
 \end{cases}                                                       \tag{D}
\]
The second line is the positive root after rationalizing. The residual is increasing for \(\sigma\ge d_0\), since the right side decreases. This always improves or ties the old \(R_0\) for a feasible peak, as it retains the true \(r\) in (8). Exclude if \(R_1<z\). The same formula with \(d_0=z,C=f\) gives a *lower* bound on \(r\) only after interchanging the active cases appropriately. More explicitly \(r^2\ge z^2+(br-f)_+^2\), so use \(r\ge z\) for \(f\ge bz\) and \(r\ge(\sqrt{f^2+(1-b^2)z^2}-bf)/(1-b^2)\) for \(f<bz\).

A useful second bound, already independent of \(r\), follows by taking the weighted average of the two lower bounds in (8) that cancels \(r\):
\[
 X_{\rm plane}\ge y+\frac{t(Hz+J/2)-
  \max_{V\in\{V_0(z),J/2\}}(tV+b_0F/(4V))}{ab_0+ty}.                \tag{E}
\]
Here \(V_0(z)>J/2\) excludes the entire case. Otherwise convexity in positive \(V\) proves the endpoint test. Apply (E) in the previous chord cap as well, taking the smaller upper bound on \(r\).

## COVER

### 2. Polar test

For a trial point \(O=(u,r_O)\), the determinant tests in polar.h put \(O\) strictly inside triangle \(ABC\), above \(D\), with positive spacings along \(A,D,B,C\). For side lengths \(l_-,l,\max(p,\sqrt{1+(q-t)^2}),\max(q,\sqrt{1+(p-t)^2})\), require all four strict sums-of-radii inequalities. Apply [POLAR (P)](2-rays.md#polar) using \(AB\) and the two diagonals as cuts. If \(d\) is the tested length, \(R,S\) the radii, put \(f_i=(\pi-\Phi_i)/2\). Then
\[
 \sin f_i=\sqrt{(R+S-d)(R+S+d)/(4RS)}.
\]
For each of the three full spacings \(\theta_i\) the sufficient inequality is \(\sum f_i>\pi-\theta_i\), with the tested side allowed to use its own actual boundary length instead of the maximum. This is the expression in (P) since the four positive spacings sum to \(2\pi\). A lower bound on each sine clipped to \([0,1]\) gives a lower angle in \([0,\pi/2]\). Form the unit complex numbers for **half** these lower angles by two square roots and division. The real part of the product must be strictly smaller than \(\sin(\theta_i/2)=\sqrt{(1-\cos\theta_i)/2}\). This is sufficient since the sum of four half angles is at most \(\pi\). The non-interval trigonometric search in 'findpolar' only selects trial points. All three tests are redone using interval arithmetic.

### 3. Vertical test

Use [vertical variation](2-rays.md#vertical-variation), [VARIATION](3-variation.md#variation), [its review](3-variation.md#variation-review) and [DUAL](3-variation.md#dual). Slopes \(m,n\in(0,1]\) are exact dyadic numbers. For \(m\le .577\) the ordinary angular test suffices; the binary literal is strictly below \(1/\sqrt3\). Otherwise let \(\lambda=\arctan(1/m)\) and let \(\theta\) be the spacing on \(AC\) at an allowed origin \((u,z)\), \(z\) just above the maximum height \(Z\) on the base. The strict supports put it strictly inside \(ABC\), outside the upper ellipses, with \(\theta\ge\lambda\). If \(\theta+2\lambda\ge\pi\) use POLAR directly. Otherwise \(\theta<\pi/2\) and \(u>0\) since the dot product is \(u(x+u)-z(H-z)>0\). Thus the two radii have product at least \(x(H-z)\), and \(\sin(\theta+\lambda)\ge\sin\lambda\). By POLAR §3 it suffices to have
\[
 F(1+m^2)<4x(H-Z).
\]
Use \(G,y,n\) on the right arc. Both tests use an upper bound for \(Z\) on \(BD\). The auxiliary reflected data used for the second test do not change the location of the maximum.

The coarse price bound 'price' is obtained by maximizing
\[
 V_R-l+k c\le\sqrt{l^2-c^2}-l+kc,\qquad c=2Z-v,
\]
with an upper bound on \(c\), using monotonicity in \(l\) and truncating \(c\) at \(kl/\sqrt{1+k^2}\). For the height cap use VARIATION §3 and the elementary vertical variation estimate, taking their minimum:
\[
 Z\le v+\frac{J/2+\beta_+(l-v)}{K+|\beta|},\qquad
 2Z-v\le\sqrt{l^2-y^2}.
\]
Indeed at the peak at label \(r_*\), the decreasing deficit \(V(r_*)\le J/2\) is at least \(K(Z-v)-\beta(l-r_*)\), with \(r_*\ge Z,\ l-r_*\ge Z-v\). In 'maxPrice' split at arbitrary trial \(z>v\). Use the coarse bound clipped to \(Z\le z\) and the better of the coarse and VARIATION §5 prices above \(z\). For \(Z\ge z\), the lower bound \(V_0\) from §5 and \(U V\le F/4\) force
\[
 X_{\rm peak}\ge X_0=y+(tz-F/(4V_0))/a,\qquad
 r_*\le l-\sqrt{(X_0)_+^2+(z-v)^2}
\]
when \(V_0>0\). If the last upper bound is below \(z\) this branch is empty. Otherwise for \(0\le b\le k\), use the two prices \(k+b,k-b\) on the pieces separated by the peak. With \(g_b=\sqrt{1+b^2}\) this gives the bound
\[
 (g_{k-b}-1)l+(g_{k+b}-g_{k-b})r_*-bv
\]
on \(V_R-l+kc\).

For the rest write \(D_a,D_g\) for the arc and diagonal losses of DUAL, and retain all notation there. Initially \(\mathcal L\le\max(D_a,D_g)\) on each side. If a better estimate is sought, it suffices to handle \(\Pi\) above the **upper** bound on \(D_a\); the other range costs at most this bound, with nonnegative low penalty and the coarse or refined price already applied on the high side. To see that one need only search \(e<a\), use either [VARIATION-REVIEW §2](3-variation.md#variation-review) or the independent check in the constructor of 'Cut' using [NEXTPOLAR §1](3-variation.md#nextpolar). In the latter check, any \(e\ge a\) gives \(w\ge d\), \(U\le F/(2d)\), but \(U\ge (aH/(H+my)+(t+\mu r)/R)a-\mu J/2\). If the check does not give a strict contradiction, revert to the initial estimate.

For a half-interval \(\Pi\ge P\) use lower bounds for \(e=(\Pi-mH+y)/2\) and \(W=Rw=(\Pi+mH-y)/2\), the first clipped at zero. Then
\[
 Q^2=F(a-e)/W+R^2 F^2/(4W^2)
\]
is bounded above by substituting these lower bounds. An insufficiently positive \(W\) disables exclusion. Function 'q' discards a range only for \(e>a\) or if the lower bound in DUAL (2) with \(s=e/R,\ V=0\) exceeds that upper bound on \(Q\). Thus 'bound' can reduce the upper bound on \(\Pi\) by bisection, keeping the larger of the new effective bound and the arc bound.

In 'bounds', \(s_0\le s\le s_1\) come directly from (2). A lower bound \(\gamma_0\) on \((a-e)/W\) can be increased by a lower bound on \(FR^2 u_0/(2W^2 Q)\) with \(u_0\ge0\) a lower bound on \(U\), by VARIATION-REVIEW (H). If the denominator is too small the improvement is omitted. Thus
\[
 V\le\min\{J/2,(Q-c_0-(t+\mu r)s_0)/(\mu+\gamma_0)\}.
\]
The ordinate bounds are from \(U-V\le Q\), \(U+(t/r)V\le Q+(t/r-\gamma_0)_+ V_{\max}\), and \(K(Y-v)\le V+\beta_+(l-s)\) from the distance to \(D\). If infeasible, discard. On the low side partition the remaining range and subtract at least \((v-2Y_{\max})^2/(2l)\) when \(Y_{\max}<0\), from \(1-\sqrt{1-x}\ge x/2\). On the high side use DUAL §§2–3 over the remaining range with forced minimum \(M\). The two possible time orders are individually excluded; failure of either test calls for subdivision or abandons that trial. The directions \((\alpha,\eta)\) in (3) are binary64 pairs in the unit disk as checked by assertions, and \((0,1)\). The same directions are used in both tests. Empty ranges close only by a necessary inequality. Additional early returns for insufficient margin are failures to certify by that trial.

### 4. Staggered and bent tests

These are the two tests of [STEP §§2–5](2-rays.md#step) as justified by [STEP-REVIEW](2-rays.md#step-review), using the diagonal as left crosscut. Choose a binary \(w\) strictly larger than \((h-a)/2\), and require \(w<x\). In the straight version the tangent of the trial width is \((N-n)/(1+nN)\), and in (3) use \(H^2/4\) to bound the maximum. The optional finite split of \([0,w]\) uses the bound of STEP §4. In the bent version both extra margins \(d_L,d_R\) are evaluated by rationalizing.

In either case 'actual' tests the upper left arc with proposed threshold \(S\) first by the arc ellipse and then by STEP §3. Write \(T=H+nx,\ B=1+(p+\beta)^2-x^2-v^2\). The affine lower bounds simplify to
\[
 B_*(u)=a(2H(x-S)-nF)/T+2(anp/T-t)u,\quad
 D_*(u)=B+(2xK(x-S)-(nx+v)F)/T-2(\beta+Kp/T)u.
\]
Intersect the allowed interval for \(u\ge0\) with \(B_*\le J,\ D_*\le B\), using lower bounds on both coefficients after subtracting the respective right hand side. Small divisors can be skipped. If the entire lower line has positive value the interval is empty. For the remaining interval apply the product and positivity tests at both of its enclosing endpoints, using log concavity on the intervening segment.

### 5. Arithmetic and termination

The intended execution uses IEEE binary64 round-to-nearest, elementary operations and correctly rounded square root, with fast math and contraction off. Arithmetic used to select parameters, subdivisions and witnesses is immaterial provided the resulting binary values pass the tests. Guards enforce assertions enabled, expected precision, finite bounded elementary endpoints and round-to-nearest. Binary64 numbers passed as witness coordinates or planar slopes are interpreted as exact reals equal to those binary rationals. Sums, differences and halves of the small prescribed dyadic slopes are exact. Interval endpoints are inflated after each elementary operation by adding or subtracting \((1+|x|)2^{-44}\), far above the one-step rounding error even allowing rounding of the inflation itself. For example a nearest rounded result \(x\) differs from the real value by at most \(2^{-52}(1+|x|)\). The computed inflation before final addition or subtraction is at least \((1+|x|)2^{-45}\), and the final rounding loses less than \(2^{-51}(1+|x|)\). Zero clipping in squares is exact. The square root primitive evaluates the nonnegative part, which loses no feasible value whenever the mathematical quantity is nonnegative. No interval claim depends on the quality of a library trigonometric function.

## TENT

Original lower-bound criterion. The linear projection, mixed ruling estimates and angular argument are those of [COVER](3-variation.md#cover), [LORENTZ](1-foundations.md#lorentz), [DUAL](3-variation.md#dual) and [POLAR](2-rays.md#polar). This argument uses **both** horizontal penalties and dispenses with assigning the maximum height to a specific half. Unlike the price split, it allows base points far from a vertical test line to be higher than the triod vertex.

### 1. A level on the base with a unique hit

Let \(A=(-x,0),B=(y,0),C=(0,H),D=(0,v)\) and lengths \(a,p,q,l_-,l,h\) have their usual meaning. For a chosen \(\lambda>0\), let
\[
 z(u)=\max_{(X,Y)\in\operatorname{proj}(ADB)} [Y-\lambda|X-u|].
\]
This is a \(\lambda\)-Lipschitz function. Choose nominal widths
\[
 0<w_L<x,\quad 0<w_R<y,\qquad w_L+w_R>(h-a)/2 .
\]
Let \(D_R=l-V_R,D_L=l_--V_L\) be the nonnegative deficits of absolute horizontal variation on the two halves. Let \(S_R,S_L\) be lower bounds for \(X+mY\) on the upper right ellipse and some cutting arc, and for \(-X+nY\) on the upper left ellipse and some cutting arc, respectively, for slopes \(m,n>0\) with \(\lambda m,\lambda n<1\). The cut can depend on the actual strip. For \(Z_R,Z_L\) upper bounds on \(z(u)_+\) over \([0,w_R]\) and \([-w_L,0]\) respectively, suppose
\[
 S_R+\tfrac12\min(D_R,2w_R)>w_R+m Z_R,\qquad
 S_L+\tfrac12\min(D_L,2w_L)>w_L+n Z_L.                         \tag{1}
\]
Define \(u_R=w_R-\min(D_R,2w_R)/2\) and \(u_L=-w_L+\min(D_L,2w_L)/2\). Then
\[
 2(u_R-u_L)>h-a-D_R-D_L=V_R+V_L-a\ge0.
\]
There is a regular \(u\in(u_L,u_R)\) with precisely one hit on the base. Otherwise the multiplicities on that interval are almost everywhere at least three by parity, and elsewhere on \([-x,y]\) at least one. This contradicts the displayed inequality by the area formula. Also, for every such \(u\), monotonicity of \(u+m z(u)_+\) and \(-u+n z(u)_+\) gives
\[
           u+m z(u)_+<S_R,\qquad -u+n z(u)_+<S_L.                \tag{2}
\]

### 2. Two outward rays

Take \(O=(u,z)\) with \(z\) sufficiently close above \(z(u)_+\). The strict supports (2) hold at \(O\), putting it inside the triangle, outside both upper ellipses and strictly above the unique base hit. The downward ray misses the upper arcs and meets just this hit. On the left test the interval of inclinations from \(\arctan\lambda\) to \(\arctan(1/m)\) above leftward horizontal. These rays miss the base by definition of \(z(u)\) and the other upper arc and right cut by (2). Their entire interval belongs to the smaller spacing between \(A,C\), exactly as for [vertical variation](2-rays.md#vertical-variation). On the right interchange \(m,n\), using the corresponding left support. The top sector misses \(AB\) and each lower sector misses its respective opposite cut. Thus a regular single crossing of each trial interval proves unknottedness.

Put \(d=(1-\lambda m)/(m+\lambda)\), the tangent of the left trial width. A sufficient condition throughout \(-w_L\le u\le w_R\), \(z=z(u)_+\), is
\[
 (1+d^2)F<
 4d\{x(H-z)+Hu+d[u(x+u)-z(H-z)]\}.                              \tag{3}
\]
This is the backward-angle test of POLAR §3. The right version uses \(G,y,-u,n\). Strict bounds persist for the slightly higher actual vertex. With a uniform bound \(z\le Z\le H/2\), and \(w_L<x\), the brace is at least
\[
 x(H-Z)-Hw_L+d[-xw_L-Z(H-Z)].
\]
For a sharper version, if \(H+dx>2dw_L\) replace \(-xw_L\) by \(-w_L(x-w_L)\), by differentiation. One can further split the interval of \(u\) at zero. All tests in this note are sufficient conditions only.

### 3. A local envelope

Use the right half \(BD\). At a point of abscissa \(X<y\), ordinate \(Y\), and arclength \(s\) from \(B\), the deficits of DUAL obey
\[
 U\ge a(y-X)+ts\ge(a+t)(y-X),\qquad V\ge K(Y-v)-\beta(l-s).
\]
Since \(UV\le F/4\), for \(t>0\)
\[
 Y\le P_R(X):=v+\frac{F/(4(a+t)(y-X))+\beta_+(l-y+X)}K .
\]
This function is increasing and convex on \(X<y\). Let \(M_R\) be any global maximum ordinate bound on this half, for example 'zcap' in data.h. For any \(0\le w<y\) and any \(b\in[w,y)\), the contribution of \(BD\) to \(z(u)\) throughout \(u\le w\) is at most
\[
 T_R(w)=\min\{M_R,\max(P_R(w),P_R(b)-\lambda(b-w),M_R-\lambda(b-w))\}.    \tag{4}
\]
For \(X\le w\) use monotonicity. On \([w,b]\) subtract the lower bound \(\lambda(X-w)\) and take the larger endpoint by convexity. Beyond \(b\) use the global cap. Reflection gives \(T_L\). In particular, one can take
\[
 Z_R=\max(0,T_R(w_R),T_L(0)),\qquad Z_L=\max(0,T_L(w_L),T_R(0)).
\]
The same quantities bound \(z(u)_+\) on each half of the nominal interval in (3).

### 4. Testing (1)

For each side independently use its DUAL low-side bound with the gain clipped at \(2w_i\). Thus \(S_R+\min(D_R,2w_R)/2\) is bounded below by
\((y+mH-\mathcal L^{\rm eff})/2\), where \(\mathcal L^{\rm eff}\) is the computed upper bound on \(\mathcal L_R-\min(D_R,2w_R)\). The unreduced upper ellipse is always part of this test. There is no assumption that the same maximum is attained on both sides. For all trial slopes, the existing low-side estimate can be used simultaneously with the angular test for that slope. This makes the choice of left and right trial independent once the two widths and height bounds have been fixed.

## TENT-REVIEW

### 2. A single additional same-side penalty with no loss of the existing support

There is free extra variation available when a high point competes with the low cut. Let \(Z_i^{\rm act}\) be the actual greatest ordinate on half \(i\). Fix a slope and the associated equal-height cut. The support \(s_i\) already computed in tent.h has the following property for some gain \(g_i\in[0,.125]\), depending on the actual geometry,
\[
 S_i+g_i/2\ge s_i,\qquad
 D_i\ge g_i+\frac{2t(t-v)}{l_i}\qquad(v\le t\le Z_i^{\rm act}).          \tag{A}
\]
Indeed use \(g_i=0\) where the arc bound suffices. Else if the mate ordinate is \(Y_i\), take \(d_i=2(-Y_i)_+\) and \(g_i=\min(.125,(v+d_i)^2/(2l_i))\). This dominates the gain used on its subinterval. The vertical variation on this half is at least \(2t-v+d_i\), whether the high point or the negative point comes first. Since \(D_i\) is at least the square of that variation divided by \(2l_i\), expansion proves (A). Taking a higher \(S_i\) from a diagonal does not lose the visit to the mate ordinate.

As a drop-in improvement keep the current widths and angular tests. In the right support test replace \(m Z_R\) by
\[
 \max\{m T_L(0),\;m T_R(w_R)-(w_R-.0625),\;
          m t_* -t_*(t_*-v)/l\},\qquad
 t_*=\min\{T_R(w_R),\,\max(v,(v+ml)/2)\}.                           \tag{B}
\]
Reflect on the left. Use \(T_R(w_R)\ge v\) as this uniform bound includes \(u=0\) and the point \(D\). Indeed when the right side supplies the height, take \(t\) equal to the larger of \(v\) and that effective height. Then
\[
 \tfrac12\min(D_R,2w_R)\ge g_R/2+
       \min\{t(t-v)/l,w_R-.0625\}.
\]
Maximizing \(mt\) minus this last minimum gives (B). An opposite-side height still uses only \(g_R/2\). The \(t_*\) term is a scalar concave quadratic maximum. In an interval upper bound one may first replace \(v,l\) by their upper bounds and enlarge the interval for \(t\) to \([0,\max(T_R(w_R),v^{\rm hi})]\). This change leaves the angular tests unchanged. It can be combined with the current test by taking the better bound.


### 3. A joint price test for the two endpoints

The following variant handles a dominant height on the opposite side as well. It uses the entire gain, so use the current default \(c.\mathrm{low}\) without .125 clipping. Set \(s_R=(y+mH-\mathcal L_R^{\rm eff})/2\), and reflect for \(s_L\). Choose widths as in TENT, now allowing a surplus over \(B=(h-a)/2\). Keep the angular tests on the nominal interval \([-w_L,w_R]\). Let \(T_i=T_i(w_i)\) be the cap of (4) on that **half-arc's** contribution everywhere on this interval. For \(k>0\) put
\[
 P_i(k)=\max_{v\le t\le T_i}\{kt-t(t-v)/l_i\},\qquad P(k)=\max(P_R(k),P_L(k)).
\]
Use the quadratic maximum in (B). Sufficient tests in addition to the widths and angles are
\[
 \begin{aligned}
 s_R+w_L&> B+P(m),\\
 s_L+w_R&> B+P(n),\\
 s_R+s_L&> B+P(m+n).
 \end{aligned}                                                       \tag{C}
\]
The first two can use smaller opposite-side contributions if the endpoints are separately known to stay on their own sides. No such condition is needed for (C).

**Proof.** Take \(t=\sup_{-w_L\le u\le w_R} z(u)_+\), attained by some half \(i\). Since \(D\) lies above \(u=0\), \(t\ge v\), and \(t\le\min(Z_i^{\rm act},T_i)\). With uncapped gains in (A), one has
\[
       (D_R+D_L)/2\ge(g_R+g_L)/2+t(t-v)/l_i .
\]
One may take \(g_j=0\) on an inactive side or the actual quadratic gain as in §2 on an active side. The interval with endpoints
\[
  -\min(w_L,S_L-nt),\qquad \min(w_R,S_R-mt)
\]
has length greater than \(B-(D_R+D_L)/2\). Indeed expand the sum of the two minima as a minimum of four sums. The width sum handles one, and the three cases of (C) handle the rest by the displayed inequality and \(S_j\ge s_j-g_j/2\). Therefore this is a nonempty subinterval of the nominal one. Every interior point satisfies both strict supports with \(t\) in place of \(z(u)_+\). The single-hit and sector proof works unchanged with the actual vertex raised just above \(z(u)_+\). In particular there is no obstacle if both endpoints are on the same side of zero.

A sharper price uses the existing routine for capped variation. With \(c_t=2t-v\) write \(f_l(c)=l-\sqrt{l^2-c^2}\). On the attaining half
\[
 D_i\ge g_i+f_{l_i}(c_t)-v^2/(2l_i).
\]
Indeed \(f_l(c_t+d_i)-f_l(c_t)\ge ((v+d_i)^2-v^2)/(2l)\) by integrating \(f'_l(r)\ge r/l\) and \(c_t\ge v\). Thus one may replace \(P_i(k)\) above by
\[
 \frac12\left[kv+\frac{v^2}{2l_i}
       +\max_{0\le c\le\min(l_i,\,2T_i-v)}
          \{\sqrt{l_i^2-c^2}+kc-l_i\}\right].                         \tag{D}
\]
This is the price function in data.h with a local height cap. For an interval upper bound use the upper cap \(2T_i-v^{\rm lo}\), the existing maximization at \(l_i^{\rm hi}\), and interval bounds on the two additive terms. The maxima need only be computed once per slope or slope sum at fixed widths. A local cap need never exceed the global cap.

### 4. A sharper piecewise convex cap when \(\beta\ge0\)

Here is an independent improvement of (4). On the right half let \(d=y-X>0\), and put
\[
 q(X)=\frac{l^2+y^2+v^2-2yX}{2l},\qquad R(X)=l-q(X).
\]
At any actual point with \(Y\ge v\) one has
\[
 Y\le\max\{P_e(X),P_s(X)\},
 \quad
 \begin{aligned}
 P_e(X)&=\frac{F/(4(a+t)d)-J/2+(b_0-y)d}{H},\\
 P_s(X)&=v+\frac{F/(4(ad+tq(X)))+\beta R(X)}{K+\beta v/l}.
 \end{aligned}                                                       \tag{E}
\]
Both are convex on \(X<y\). The second is increasing. Take a maximum with \(v\) to include lower points.

In fact write
\[
 U\ge ad+ts,\quad
 V\ge\max\{V_1(s),V_2(s)\},\quad
 V_1=J/2-b_0s+yd+HY,\quad
 V_2=K(Y-v)-\beta(l-s).
\]
The two affine functions are equal at \(s_*=q(X)+v(Y-v)/l\). If \(s\ge s_*\) and their common value \(V_*\) is nonnegative, then
\(
 UV\ge (ad+tq(X))V_*
\)
by \(\beta\ge0\). If \(V_*<0\) this last inequality holds trivially. The same comparison with \(F/4\) gives \(P_s\) because \(V_*=(K+\beta v/l)(Y-v)-\beta R(X)\). In the other case \(d\le s\le s_*\), the quadratic \((ad+ts)V_1(s)\) is concave and lies below \(UV\) even where \(V_1<0\). At least one endpoint therefore gives a value at most \(F/4\), yielding \(P_e\) at \(d\) and \(P_s\) at \(s_*\). This proves (E).

A convenient sufficient condition to omit \(P_e\) throughout \(X\le b<y\) is
\[
                b_0(a+t)(y-b)\ge tJ/2 .
\]
Indeed in the second case above \(V_*\le V_1(s)\le V\le J/2\) and the difference of the endpoint products at \(d\) and \(s_*\) is
\((s_*-d)(b_0(a+t)d-tV_*)\ge0\).
Then \(P_s\), maximized with \(v\), can replace \(P_R\) everywhere through \(b\) in (4). In the general case use the maximum in (E) also at the far left endpoint \((y-l)/2\) when bounding all \(X\le w\). Any uniform lower bound for this endpoint suffices. Convexity proves the resulting cap. The earlier cap remains available independently, so take the smaller of the two resulting valid bounds.

For a box of uncertain sign, replace \(\beta\) in \(V_2\) by \(\beta_+\) only as a weaker inequality. This changes the crossing \(s_*\), so one must either split signs or rederive (E). The easy valid choice when \(\beta\le0\) is to keep the original cap, or use the following small improvement. Since \(l-s\ge |X|\), replace the zero term \(\beta_+(l-y+X)\) in TENT §3 by \(\beta |X|\). The result is convex on each side of zero. Include zero in the endpoint list for intervals straddling it.

## LOCAL-COST

Use [TENT](3-variation.md#tent) and REVERSALS §2. All statements below refer to the right-hand side. Apply the reflected estimates separately on the left. The goal is to certify (2) of TENT for the actual two endpoints of the interval in §1 there, without replacing every height profile by the worst one over all possible cuts.

### 1. A bound independent of the remaining time

Let \(D_R=l-V_R\) be the total horizontal deficit. For any \(P=(X,Y,*)\) on \(BD\) let \(L_2\) be the remaining length to \(D\), \(V_2\) its horizontal variation and \(d_2=L_2-V_2\). Write \(V(P)\) for the half-deficit relative to \(C\), so
\[
 V(P)=K(Y-v)-\beta L_2+\tfrac12(L_2^2-|P-D|^2).
\]
By the integral triangle inequality retaining both signed transverse components,
\[
 L_2^2-|P-D|^2\ge V_2^2-X^2.
\]
With \(d_2\le D_R,\ V_2\ge |X|\), completing the square gives
\[
 K(Y-v)\le V(P)+\beta_+D_R+
   R_\beta(X),\qquad R_\beta(X)=\beta|X|+\tfrac12(\beta-|X|)_+^2 .        \tag{1}
\]
Indeed maximize \(\beta V_2-(V_2^2-X^2)/2\) at \(\max(|X|,\beta)\). One may replace \(D_R\) by any upper bound on the **remaining** deficit. The function \(R_\beta\) is \(|\beta|\)-Lipschitz, since it is \((\beta^2+X^2)/2\) on \(|X|\le\beta\), and \(\beta|X|\) elsewhere.

For \(X<y\), \(V(P)\le F/[4(a+t)(y-X)]\). In general \(V(P)\le J/2\), and on the remaining arc after a marked point \(E\), \(V(P)\le V(E)\). In particular on any portion where \(V(P)\le V_*\), for every \(\lambda\ge|\beta|/K\),
\[
 Y-\lambda|X-u|\le v+\frac{V_*+\beta_+D_R+R_\beta(u)}K .                \tag{2}
\]
This is useful even on a portion that extends beyond \(y\). On \(0\le u\le w\), bound \(R_\beta(u)\) by \(R_{\beta_+}(w)\), or its exact maximum at one of the endpoints.

### 2. Before the marker

Use the marker \(E\) of DUAL and \(e,s,Y_E\) there. For each \(P\) between \(B\) and \(E\), \(X\ge y-s\), and for nonnegative \(\alpha,\eta,\ \alpha^2+\eta^2\le1,\ \eta>0\),
\[
 Y\le\frac{s-\alpha e+(\eta-\alpha m)Y_E}{2\eta}.
\]
Indeed use signed horizontal displacement \(e+mY_E\) and the lower bound \(2Y-Y_E\) on vertical variation. If \(s\le s_1,\ 0\le u\le w\), subtract at least \(\lambda(y-s_1-w)_+\) from this ordinate bound for the contribution to \(z(u)\). Use any number of such directions and \(Y_E\) enclosed by DUAL. The peak need not be at \(P\). This step is specifically useful for large \(\Pi\), where both \(V(E)\) and the interval of possible marker times are small.

### 3. Combining the cases

Choose \(w,m\) as in TENT and \(D'=\min(D_R,2w)\). A sufficient condition at \(u=w-D'/2\) is
\[
       \mathcal L_R-D' + 2m z(u)_+ < y+mH-2w .                      \tag{3}
\]
Take the already available unconditional cap of TENT for the opposite arc and for the right arc in the arc-only loss case. Whenever \(D_R\ge2w\) use \(u=0\) and the unconditional cap for both halves at zero. Otherwise the coefficient of \(D_R\) after using (2) in (3) is \(-1+2m\beta_+/K\). When nonpositive, a **lower** bound on \(D_R\) still suffices. This can be taken from the upper bound on \(Y_E\) as in DUAL, or strengthened by
\[
 D_R\ge\frac{(Y_E)_-^2}{2s_1}
       +\frac{(v-Y_E)_+^2}{2(l-s_0)} .
\]
Omit terms with a vanishing denominator. When using (1) after the marker one may deduct the first of these two terms from \(D_R\) inside \(\beta_+D_R\), since that much is already spent on the prefix. For \(D_R=0\) or any signed \(Y_E\) the same deductions remain valid. If the opposite arc or the pre-marker cap dominates instead, no coefficient is lost. Failing any of the tests leaves the unconditional TENT bound available. All angular tests can retain their original unconditional caps.

The two directions in local.h for the pre-marker ordinates are respectively \((0,1)\) and \((1,m)/\sqrt{1+m^2}\). The latter gives \(Y\le(\sqrt{1+m^2}s_1-e)/(2m)\) with no endpoint ordinate term. All local calculations keep the bound for the opposite half at zero, which suffices on the whole one-sided trimmed interval by (4) of TENT. An upper bound on height using \(D_R\) cannot simply substitute a smaller \(D_R\) before applying the variation correction. In local.h the substitution is done only for the combination of height and minus deficit in (3), after testing the coefficient. The maximum of the three branches (opposite half, before, after) is nonincreasing in \(D_R\) after this combination. The widths and slope choices have no proof role until the final checks.

## PAID-HEIGHT

Original extension of [LOCAL-COST](3-variation.md#local-cost) that works even in the arc-only case and when a peak occurs before the selected marker. Here \(D=l-V_R\) is the total horizontal deficit on \(BD\), \(b=\beta_+\), \(R(t)=bt+(b-t)_+^2/2\) for \(t\ge0\), \(C=F/[4(a+t_0)]\) with \(t_0\) the T offset called \(t\) elsewhere, \(U=J/2\). Use \(\lambda K\ge b\). For \(0\le w<y\) let
\[
 c=\max(w,y-C/U),\quad
 M(w)=v+\frac1K\max\left\{\min(U,C/(y-w))+R(w),\
                 U+R(c)-\lambda K(c-w)\right\}.                     \tag{1}
\]
If \(U=0\) take \(c=w\). For all \(u\le w\), the contribution to the tent height from \(BD\) is at most
\[
             M(w)+(b/K)D                                             \tag{2}
\]
**when \(u\ge0\)**. For \(u<0\) use the unconditional TENT envelope instead. The sign restriction is needed in general since \(R(|X|)\) can increase left of zero. On a negative window the reflected statement is used.

In fact [LOCAL-COST (1)](3-variation.md#local-cost) applies at every point of the arc. For \(X<0\), \(V(X)\le\min(U,C/y)\) and the growth of \(R(|X|)\) is canceled by \(\lambda K|X-u|\). For \(0\le X\le w\) use monotonicity of both terms. If \(c>w\), on \([w,c]\) use convexity of \(C/(y-X)+R(X)-\lambda K(X-w)\). For \(X\ge c\) the \(U\) bound and \(R'\le b\) give the second term in (1). When \(c=w\) that term already covers the whole interval \(X\ge w\). For an interval estimate the second expression decreases in \(c\) for each choice of true data. Evaluate it at a certified lower bound at least \(w\) and use \(w\) if the division is uncertain.

Suppose now that \(2mb\le K,\ w\ge1/16\), and that the DUAL cap \(s_R\) of [TENT-REVIEW §2](3-variation.md#tent-review) is computed with gain clipped at \(1/8\). Thus for some \(0\le g\le\min(1/8,D)\), \(S_R+g/2\ge s_R\). Denote by \(Z\) the unconditional upper bound for \(z(u)_+\) on this window, and by \(Z_0\) the contribution bound from the opposite arc (also at least zero). It suffices for (1) of TENT to have
\[
    s_R>w+\max\{mZ_0,\quad mZ-(w-1/16),\quad m(M(w)+b/(8K))\}.        \tag{3}
\]
For \(D\ge2w\) the middle term suffices. Otherwise the opposing arc uses the first term. For the right arc use
\[
 m\{M(w)+(b/K)D\}-(D-g)/2\le m\{M(w)+(b/K)g\}
\]
giving the last term. The unconditional angular test is unchanged. One may take the better of this sufficient test, [TENT-REVIEW (B)](3-variation.md#tent-review) and the original test. All expressions are rechecked with outward rounding.

A refinement for [LOCAL-COST §3](3-variation.md#local-cost) uses the unreduced arc loss itself and thus \(g=0\) in this same argument. For any marked case where \(\Pi\) exceeds the arc loss and the marker enforces a lower bound \(D_*\) on \(D\), the term \(2m Z-D\) is bounded by
\[
 2m\max\{Z_0,\ M(w)+(b/K)D_*\}-D_*,
\]
provided the \(D\ge2w\) and endpoint-zero cases have already been handled. This version works also when \(0<w<1/16\). For the arc-only case \(D\ge2w\) is handled at \(u=0\), separately from the body of the estimate.

## ASYMMETRIC

This is a vertical-window extension of [TENT](3-variation.md#tent), [WINDOWS](2-rays.md#windows), [TENT-REVIEW §2](3-variation.md#tent-review) and [PAID-HEIGHT](3-variation.md#paid-height). It also treats the low side of a window without reserving a positive minimum width. Orient the test to the right, writing \(0<w<y\). Every regular vertical base level
\[
                    0<u<w-D_R/2
\]
will have at least three crossings on a knotted example, if the following tests pass. For \(w\le D_R/2\) this request is empty. The independent reflected statement and the width accounting in WINDOWS §1 combine any two such conclusions, with zero allowed for one of the target widths.

### 1. Two inclinations

Take \(\lambda,\nu>0\) and
\[
 z(u)=\max(0,\max_{ADB}\{Y-\lambda(X-u)_+-\nu(u-X)_+\}).
\]
The left test above leftward horizontal begins at inclination \(\arctan\nu\), the right one at \(\arctan\lambda\). For the right cut slope \(m\) require \(m\nu<1\), and for the opposite ellipse \(n\lambda<1\). Thus \(u+mz(u)\) increases and \(-u+nz(u)\) decreases. In TENT (3) use \(\nu\) for the ray on the left and \(\lambda\) for the ray on the right. Each ray avoids the base on its own side by the definition of \(z\). The other arm and the level argument are exactly the one-sided argument of WINDOWS §2. In particular the left ellipse must satisfy \(S_L>nZ_0\), with
\[
 Z_0=\max(0,T_R(0,\lambda),T_L(0,\nu)),\qquad
 Z=\max(Z_0,T_R(w,\lambda)).
\]
Here \(T_i\) are the existing unconditional half caps. For \(BD\) the estimate over \(u\le w\) only subtracts a distance to the right of \(w\); for \(AD\) over \(u\ge0\) it only subtracts a distance to the left of zero. This justifies their separate uses. Require the two angular inequalities with height \(Z\), opposite widths zero and \(w\), respectively.

### 2. The support at the right end

Use the clipped estimate \(S_R+g/2\ge s_R\) with \(0\le g\le\min(1/8,d_*)\). The DUAL proof allows \(d_*=(v+2\eta)^2/(2l)\) for a selected marker of depth at least \(\eta\) below zero, or \(d_*=v^2/(2l)\) with \(\eta=0\) in the unmarked case. In the implementation the unmarked gain is zero. For the portion of \(z\) from \(BD\), [TENT-REVIEW (B)](3-variation.md#tent-review) yields the sufficient requirement
\[
              s_R>w+\max_{s\ge v}\{m\min(s,T_R(w,\lambda))-s(s-v)/l\}.       \tag{1}
\]
Indeed the peak \(s\) forces \(D_R\ge(2s-v+2\eta)^2/(2l)\), so \((D_R-g)/2\ge s(s-v)/l\). The maximum uses \(s=\min(T_R(w,\lambda),(ml+v)/2)\), enlarging the cap to \(v\) as needed. Alternatively one may use
\[
                   s_R>w+m\{M(w)+b/(8K)\},                         \tag{2}
\]
when \(2mb\le K,\ \lambda K\ge b=\beta_+\), by PAID-HEIGHT, with the qualification below. For points of \(BD\) with \(X<0\), the former paid proof needs a penalty on the left. One sufficient extra guard is \(\nu K\ge b\). Another is to handle this portion separately by \(T_R(0,\lambda)\), since for \(X<0\), \(Y\le P_R(0)\) and the proof of the cap at zero works unchanged. The implementation below uses the first guard.

For the contribution from \(AD\), write \(P_L\) for the reflected function in TENT §3 and \(T_0=T_L(0,\nu)\). Its contribution to \(z(s)\) is bounded for every \(s\ge0\) by
\[
 Q(s)=\max\{0,\min(T_0,\max(P_L(-s),\max(P_L(0),T_0)-\nu s))\}.
\]
In the left abscissa \(-X\ge0\) the height bound at zero decreases by exactly \(\nu s\) before clipping. In \([-s,0]\) use convexity of \(P_L\) minus the linear penalty, and to the left of \(-s\) in that coordinate use monotonicity. The unconditional cap \(T_0\) remains valid throughout \(s\ge0\), since its proof only penalizes points at \(-X>0\). The function \(Q\) is nonincreasing.

A sufficient extra inequality, in addition to either (1) or (2), is
\[
                        s_R>w+m Q((w-1/16)_+).                     \tag{3}
\]
Indeed in the nonempty case \(0<u<w-D_R/2\le w-g/2\) the maximum of \(u+m z_{AD}(u)\) is bounded by its value at \(w-g/2\), giving (3) by monotonicity of \(Q\). If \(g>2w\) there is no level to check. Thus there is no \(w\ge1/16\) hypothesis here. Nor does the ordinate term for \(D_R\ge2w\) in the joint TENT argument need to be paid in these separate windows.

## END-CAP

### 1. Opposite cap

Write \(s\ge0\) for a proposed right-window endpoint. In the notation of ASYMMETRIC let \(j=(l_- -x)/2\). Every point on \(AD\) has \(X\le j\), since a positive excursion costs at least \(x+2X\) horizontal variation. Put \(a_0=\min(s,j)\), and let \(\bar Q(s)\) denote the nonnegative contribution from \(AD\) at \(s\). For the envelope \(P_L\) in that note, define
\[
     Q_0=\max(T_0,P_L(0))-\nu s,\qquad
     p(b)=P_L(-b)-\nu(s-b).
\]
By convexity on \([0,a_0]\), the estimate at zero on \(X\le0\), and monotonicity of \(P_L(-X)\) above \(s\), one obtains
\[
             \bar Q(s)\le\max\{0,Q_0,p(a_0)\}.
\]
This remains true if an upper bound on \(j\) is used. One may always intersect with the valid bound \(\max(0,T_0)\).

For any \(0\le b<a_0\), another valid bound is
\[
          \bar Q(s)\le\max\{0,Q_0,p(b),v,E(b)-c\},\qquad
          E(X)=\tfrac12\left(v+\sqrt{l_-^2-(x+2X)^2}\right).
\]
Use \(c=0\) always, or \(c=\nu(s-b)\) if \((1+\nu^2)(x+2b)^2\ge\nu^2 l_-^2\). To prove this, use the earlier bounds up to \(b\). For \(X\ge b,\ Y>v\), variations in the two coordinates are at least \(x+2X,2Y-v\), giving \(Y\le E(X)\). This latter bound decreases in \(X\) and its derivative at \(b\) is at most \(-\nu\) with the stated guard. Then \(E(X)-\nu(s-X)\) is nonincreasing from \(b\) to \(s\), and \(E(X)\le E(s)\) for \(X\ge s\) if that range exists. If \(x+2b>l_-\) the far range is empty, so evaluating the square root with nonnegative clipping is harmless. The slope guard and all upper bounds are checked again at the numerical choice of \(b\).

### 2. Two uses on the window

The same-side support test is unchanged, but the opposite contribution now takes the better of two sufficient tests
\[
 s_R>w+m\bar Q((w-1/16)_+),\qquad
 s_R^0>w+m\bar Q(w).
\]
Here the second support is unpriced, whereas the first includes the clipped marker credit. For the first comparison it is the **upper bound on the contribution at that point**, not monotonicity of the true contribution, that is required. To justify the comparison at \(w-g/2\ge(w-1/16)_+\) explicitly, the contribution bound above is uniform for **all positions to the right** of \(s\). Indeed \(X\le s\) only increases the tent penalty on translating its vertex further right. At \(X>s\) the proof has already dropped the penalty and used either \(P_L(-s)\) or the decreasing ellipse. This gives exactly the transfer in ASYMMETRIC (3). For the second comparison simply use monotonicity of the actual \(u+mz_{AD}(u)\). There is no need to reserve an endpoint at the axis in the empty-window case.

### 3. Angular shortcut

For a right-window level \(u>0\) with strict supports, the right upper ellipse is excluded and the dot product of the directions from the vertex to its foci is negative. The smaller spacing exceeds \(\pi/2\), so the backward polar budget is less than \(\pi/4\). Thus \(1-n\lambda\ge n+\lambda\) suffices, independently of \(G\). See BEYOND-TILT (11). This test has only small exact dyadics on its two sides. If it fails, the usual angular test may still succeed. The other trial arm needs its own full test.

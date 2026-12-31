# Ten exterior vertices and a central unit edge

Write $Q,X,Y,U,W,W',U',Y',X',P$ for the exterior vertices. Thus the direct vertices are $F,G,H,E$. Use the notation of [Nine](Nine.md) except that the parameter $z$ there is dropped. The four hits still include $a$ beyond $X$ and by $W$, and the reflected condition for $d$, by the same counting argument as in [Nine](Nine.md). Indeed a path from $c$ to $a$ of length at least $4+y$ leads to $s+g(s)\le x+.058$ as before, and here $s\ge1$ as proved below. The outer hit $a$ can occur on any of the three edges $XY,YU,UW$.

## The central four vertices

In this chapter $l$ denotes a squared-distance excess and no longer the direct vertex count. Likewise $A,B$ below are local excesses. Put $A=|EQ|^2-1$, $B=|PF|^2-1$, $C=|EF|^2-1$, $l=|PQ|^2-1$. Then

$$
 \Delta=(1-x)(1-y)l+x(1-y)A+y(1-x)B+xyC,
 \quad p=(1-y)l+yB,\quad q=(1-x)l+xA.
$$

The three-step clipping calculation of the original bound gives $\Delta\ge16xy/9$ regardless of the fate of the clipped arc. Use the stronger individual estimates of [Four](Four.md) wherever the simultaneous slide test succeeds. If $s<\sqrt2$ then each of $A,B,C$ is greater than one by sliding to a chord of length at most $\sqrt2$ and using [Four](Four.md). Thus $s^2\ge1+x^2+y^2-xy\ge1$. For $s\ge\sqrt2$ the latter uniform lower bound on $s$ is automatic. At the other extreme the $3\pi/2$ sweeps give

$$
 10+u+v\ge3.686(2/1.231+.48(u^2+v^2))+2.638s,
 \qquad u=x-1/2,\quad v=y-1/2.
$$

Consequently $1\le s<1.7$.

For $s\le1.3$, the slide of [Four](Four.md) at $L=3/2$ gives $A,B,C\ge5/4$. Thus

$$
 s^2\ge1+(x+y)/4+x^2+y^2-5xy/4
 \ge 1+x/4+x^2-\max(0,5x/4-1/4)^2/4.
$$

For $x\ge.8$ the right side increases from $1.699375>1.69$. Thus $x,y<.8$, though the main Python code covers out to 1. The following contraction is used in the additional C++ check. For $5/4\le C_0\le\min(C,16/9)$ put

$$
 B_0=1+(x+y)/4+(C_0-1/2)(x^2+y^2)/2+(5/2-C_0)(x-y)^2/2.
$$

Then

$$
 s^2-B_0=(1-x)(1-y)l+x(1-y)(A-5/4)+y(1-x)(B-5/4)+xy(C-C_0).
$$

This nonnegative quantity dominates $(1-x)(p-5y/4)$ and $(1-y)(q-5x/4)$, and bounds each term separately.

To charge the endpoint of a crossing edge use $\delta\ge(1-y)A+yC-\Delta$ and the identity $x\delta=(1-x)(\Delta-p)$. As in Nine charge first the obstacle at $E$. At $P$ the analogous identity uses $f_0=x(2x-1)$ and coefficient $t_0=-2xw$, so a lower bound $j$ on weighted excess at $a$ can be increased using either

$$
 j_{actual}\ge 2(1-x)w|a-b|-f,\qquad j_{actual}\ge -2xw|a-b|-f_0.
$$

For either pair of constants write $t$ for a lower coefficient and $f_*$ for an upper subtracted term. When $t>0$ iterate as in Nine. For $t\le0$ and $f_*<0$, use $j\ge\max(0,t\sqrt{r-f_*}-f_*)$ as a new lower estimate. Indeed it suffices to consider $j_{actual}<-f_*$, when $|a-b|^2\le r+j_{actual}<r-f_*$. This sign distinction is important.

## Charging the middle edge

Write $h=|WP|^2-1$, $h'=|W'Q|^2-1$. Call one arm large if one of $Q,X,Y,U,W$ has squared radius about $b$ at least $9/4$, and reflect for the other arm. Consider the case $\Delta<3/2$ with neither arm large. Then

$$
 h+h'\ \ge\ \max(0,5/2-2\sqrt{1+l}).                              \tag{1}
$$

If either excess is at least $3/2$ this is immediate. Otherwise, holding $b$ fixed, slide $c$ to $W$, then slide $b$ to $P$. The bilinear excess remains below $3/2$ by its values at $c$ and at every visited vertex, ending at $h$. This retains essentiality. If $|W'P|^2\le9/4$, continue to $W'$ with $P$ fixed. This would give an essential four-step chord of length at most $3/2$, impossible by Four. Therefore $|W'P|^2>9/4$, and by reflection $|WQ|^2>9/4$. The squared distance identity gives

$$
 2(Q-P)\cdot(W'-W)=|WQ|^2+|W'P|^2-|WP|^2-|W'Q|^2>5/2-h-h',
$$

proving (1). Since $2\sqrt{1+l}\le2+l$, one also has $l+h+h'>1/2$. In (1), any upper bound for $l$ may be used. The identities for $p,q,\Delta$ give three such bounds when their coefficients on $l$ are positive.

To apply (1) for a lower bound $e_0$ on $h$, we have $|W-b|^2\ge m=r+(1-x)e_0$. For an early crossing on $XY$ or $YU$ apply the arm estimates in Nine with the terminal radius $m$. The obstacle $P$ now gives $2(W-U)\cdot(P-U)\le 1+p_U-e_0$, so replace $p_*/2$ in the linear objective there by $(1+p_*-e_0)/2$, keeping $1+p_*$ as the upper squared radius. The weighted final-step tests may use any smaller $e_0$, in particular zero. For a late crossing on $UW$ set $l_0=|a-W|$, $D=|a-b|$. Then

$$
 D^2\ge r+j-l_0(1-l_0),\qquad
 (W-b)\cdot e\le(l_0^2-m-D^2)/(2D).
$$

On each interval for $l_0$, upper bound the numerator's first term, lower bound $D$ as displayed, and maximize the rational expression on the half-line beyond this lower bound. The maximum is at the lower endpoint or at $D=\sqrt{m-(\sup l_0)^2}$ if real and larger.

If a large radius occurs we may drop (1) but charge that radius in the total angular bound from $c$ to $W$, around $b$. Put $G=J(r,9/4,1)$ and use $H,T$ from Nine. For a large $Q$ take $J(s^2,9/4,y^2)+G+3T$, for a large $X,Y,U$ take $H+2G+2T$, and for a large $W$ use $H+J(r+q,r,1)+2T+G$. These bound $\pi$ plus the angle of $W-b$ from $-e$, charging the final radius as in Nine. If the angular bound exceeds $3\pi/2$, a safe upper axial component is 3 since the path from $a$ to $W$ costs at most three.

The two axial upper bounds, for $(W-b)\cdot e$ and $(W'-c)\cdot(-e)$, must sum to at least $s-1$. For a nonnegative lower bound $D_0$ in (1), cover the two terminal excesses by $h\ge iD_0/n$, $h'\ge(n-1-i)D_0/n$, $0\le i<n$. This covers equality as well.

## Endpoint formula for a late crossing

The interval search over $l_0$ in the late crossing case is unnecessary. For $v=r+j$ and $m\ge3/4$, the maximum over $0\le t\le L\le1$ and $D^2\ge v-t+t^2$ of

$$
 \frac{t^2-m-D^2}{2D}
$$

occurs at $t=L$. Indeed for fixed $t$ the maximum is $-\sqrt{m-t^2}$ when $m-t^2\ge v-t+t^2$. Otherwise it is $(t-m-v)/(2\sqrt{v-t+t^2})$. The first increases with $t$. The derivative of the second has sign $v-m+(2m+2v-1)t$, which is nonnegative on that branch because $v-m\ge t-2t^2$ and $m+v\ge3/2$. The two values agree at the junction. Thus for $UW$ use simply $(1-m-r-j)/(2\sqrt{r+j})$. The same formula with $L=(M-j)/(M-n)$ before the last step applies when the hit on $YU$ has the height constraint of Nine.

## Requiring the same terminal direction

Use the identity $2s e\cdot(Q-P)=2-x-y+p+q$ obtained by expanding four squared distances. Let $a_0=Q-P$, $d_0=W'-W$, $l\le l_0$, $a_0\cdot e\le b_0$ with $b_0\ge0$, and $R_0=\sqrt{1+l_0}$. Suppose a full cover of the excess split in (1) gave an upper bound $V$ on the sum of the two arm components. Then $d_0\cdot e\ge s-V=:g$. If $0<g\le1$ and $R_0 g>b_0$, the scalar product is constrained by

$$
 a_0\cdot d_0\le b_0g+\sqrt{(R_0^2-b_0^2)(1-g^2)}.
$$

Indeed, for $d_0\cdot e$ fixed, the two orthogonal components achieve the largest dot product when parallel. The resulting expression increases in $a_0\cdot e$ up to $R_0(d_0\cdot e)$ and then, at $a_0\cdot e=b_0$, decreases in $d_0\cdot e$ on the stated range. The upper bound is also valid given only an upper norm bound for $a_0$. Substitute into $h+h'>5/2-2a_0\cdot d_0$, truncating to $1/2$ to include $h$ or $h'$ at least $3/2$. This improves the split and can be iterated. The escape cases are tested independently at every iteration. An alternative bound useful in the Python calculation follows by applying Cauchy to $a_0+t e$ and $d_0$. For every $t\ge0$ we have

$$
 a_0\cdot d_0\le\sqrt{R_0^2+2t b_0+t^2}-tg.
$$

This version does not require any sign restriction on $g$. A partially evaluated split cannot be used to improve a direction bound.

## An interior hit on the last part of the turn

Put $v=.26$. If $B(0)+T+\arcsin(v/\sqrt r)<\pi$, the hit cannot be on $XY$. Moreover, when it is on $YU$, $|a-Y|>v$ by the tangent from the center $b$ to a ball of radius $v$ about $Y$. Either $|a-U|<v$, in which case the upper angular budget through $U$ may be taken as $\pi+\arcsin(v/\sqrt r)$, or $|a-U|\ge v$. The second case improves the crossing charge because $|a-b|^2\le r+j_{actual}-v(1-v)$. For a negative lower tilt $t$ with subtracted term $f_*<0$, any $j\ge0$ satisfying

$$
 j+f_*\le t\sqrt{r+j-v(1-v)}
$$

is a lower bound on $j_{actual}$ by monotonicity, and one may replace $r$ by its upper bound. This improvement applies only to that second case. Retain the original lower crossing charge for a hit on $UW$.

## Simultaneous support at the first step

A further cut uses the full three-dimensional relative positions of the initial direction, the edge $PE$, and $Q$. Write $R=Q-b$, $V=P-b$, $T=X-b$ and $\rho=|T|$. For arbitrary $i,z\ge0$ with $z<20+i$ define

$$
 N=20s e-(20+i)R+zV.
$$

We have $2T\cdot R=\rho^2+r+q-1$ and

$$
 2T\cdot V\le\rho^2+x^2-1,
$$

which follows directly from $|X-P|\ge1$. Hence

$$
 20s\cos\angle cbX
 \ge\tfrac12\left[(20+i-z)\rho+\frac{(20+i)(r+q-1)+z(1-x^2)}{\rho}\right]-|N|.
$$

Minimize the bracket over $\rho\ge\sqrt r$. Equivalently one may use AM-GM when the minimizer lies above that lower bound. The squared norm can be written without any denominators involving $x,y$:

$$
 |N|^2=400y^2+i^2r+20iy+z^2x^2+20(z-i)\Delta
 +(20+i)(i-z)q-20zp+(20+i)z l-iz x(2x-1).
$$

The same formula holds with 20 replaced throughout by any positive number, in particular 12.

## A second upper angle at the first vertex

The preceding norm estimate sharpens $B(L)$ of Nine. A separate estimate uses the angle at $E$. Put $C_E=|c-E|^2=r'+\Delta(1,y)$ and

$$
 \gamma=J(C_E,1+A,y^2)+J(1+A,1,1).
$$

The path from $c$ via $Q$ to $X$ shows that $\angle cEX\le\gamma$. When $\gamma\le\pi/2$, the scalar product of $c-E$ and $X-E$ is at least $\sqrt{C_E}\cos\gamma$ since $|X-E|\ge1$. Interpolation gives

$$
 j_X=(1-x)(|X-P|^2-1)+x(|X-E|^2-1).
$$

For $x>0$, use $|X-E|^2\le1+j_X/x$ in the upper bound for $|c-X|^2$. Then

$$
 (c-b)\cdot(X-b)
 \ge\sqrt{C_E}\cos\gamma
 +\tfrac12\left(s^2-C_E-x(1-x)-(1-x)j_X/x\right).
$$

Divide the lower bound by $s\sqrt{r+j_X}$ with the denominator rounded up for nonnegative numerators and down for negative ones. Split $j_X\ge L$ into intervals and bound the angle on each, also using $H+J(r+q,r+j_X,1)$. The maximum gives a valid angle bound on the union. For $C_E$ use the lower bounds on $\Delta(1,y)$ above and the upper bounds from $|c-E|\le s+1-x$ and $x\Delta(1,y)=\Delta-(1-x)p$.

## Putting the cases together

For an early crossing the new upper bounds for $\angle cbX$ may be used anywhere in the angular list of Nine. Replace the final radius requirement by $m$ and the obstacle comparison as specified here, with no separate alternative for avoiding that obstacle. In the formula for the optimized obstacle in Nine this means replacing $p_*$ by $1+p_*-e_0$ **in the linear restriction only**, leaving $D=1+p_*$. In the code $p_*<3$ and $0\le e_0\le1/2$ when that expression is used. Hence $0\le1+p_*-e_0\le2\sqrt D$. With the small terminal-distance alternative $|a-U|<.26$ the ordinary radius and obstacle bounds still apply. A hit on $UW$ is always tested separately with the original crossing charge.

On the $YU$ crossing, with $j_U\in[L,M]$, $j_U\ge j$ and $|a-U|\le l_0$, the endpoint formula applied at $U$ with $m=r+\max(L,j)$ gives a further upper bound $z$ on $(U-b)\cdot e$. For $z<0$ divide it by an upper radius $\sqrt{r_{\rm high}+M}$, otherwise by $\sqrt m$. For the resulting upper cosine $c_0$ reduce $K$ to at most $2\pi-\arccos c_0$, since the angle needed in the terminal estimate is $\pi+\angle(-e,U-b)$. An upper cosine exceeding one provides no improvement, and a value below $-1$ is impossible.

The [piercing test](Piercing.md) supplies another upper bound on the allowed axial projection of $W'-W$. The [verification details](Verification.md) give the domains and the tests used to cover them.

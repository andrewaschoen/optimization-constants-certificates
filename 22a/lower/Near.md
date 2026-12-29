# The 40-crossing budget and necessary conditions

This supplement uses the estimates of Lower.md, Disk.md and Gain.md. All additional arithmetic checks are in [near.py](near.py), using only integer and rational arithmetic for the comparisons.

## Crossing split

No 40-crossing example can have $L/c^{3/4}\le6.09269$. At this length cap the upper bound for $G_P$ is already below $4\pi c$ by more than $.00124$. The same test in fact gives the uniform estimate
$$
 \inf_{c(K)>0}\frac{L(K)}{c(K)^{3/4}}>6.09270.
$$

To see this, use the $m,b,t,d_0,e_0,\eta$ of (6), and put $d=d_0+.1438=1.28960161$, $C_0=15.56035$, $Q=.89268$. The correction $.1438$ is a constant curvature deduction, so the coefficient $e_0=1.13813712$ is unchanged. With $y=1/R$, the bounds for $G_P/R^4$ are
$$
 f_i(y)=m+by+t_i y^2-d_i y^4+e_0 y^4 e^{-4\eta/y^2},
 \qquad
 (t_1,d_1)=(t,d+C_0),\quad (t_2,d_2)=(t-Q,d).
$$
Use $f_1$ for all radii, $f_2$ when $R\ge4.15$. For each trial ratio $A$ dilate to the cap as in §7, so $R^{12}=(3A/4)^4 c^3$. The following entries are strict lower bounds on $(4/3)^4(4\pi)^3-A^4f_i(y)^3$.

| Trial ratio | Last crossing count using $f_1$ | Margin | First crossing count using $f_2$ | Margin |
|---|---:|---:|---:|---:|
| 6.09269 | 40 | .046 | 41 | .62 |
| 6.09270 | 40 | .005 | 41 | .62 |
| 6.09271 | 39 | 6.33 | 41 | .58 |

The derivative estimates of §7 apply at each endpoint. In the first branch $b+2ty-4(d+C_0-e_0)y^3$ and its derivative are negative at the endpoint and remain so for larger $y$. In the second branch $b-4dy^3>0$ through the endpoint. Thus the first two rows exclude every nontrivial knot. Their strict margins persist on a neighborhood by continuity. The last row leaves only 40 crossings to consider.

### Coefficient check

For clarity, the constant and exponential terms have separate origins. With $a_*,c_0$ from §7 the compactly supported part of $h$ contributes the integral
$$
 4\pi c_0\int_0^{a_*}(1-r^2/a_*^2)(1-3r/(4R)+r^3/(16R^3))\,dr
 =4\pi c_0\left(\frac{2a_*}{3}-\frac{3a_*^2}{16R}+\frac{a_*^4}{192R^3}\right).
$$
After multiplication by $-p_0 R^3$ its constant term is $-p_0 H_0a_*^3/128$. The Gaussian contributes a constant and an exponential together, from the lower bound $2(1-e^{-X^2})/(\sqrt\pi X^3)$ on the residual overlap in §7. Multiplication by $-p_0 h_0 R^3$ gives $-E_0+E_0 e^{-4\eta R^2}$. Thus $D_0-E_0=p_0 H_0a_*^3/128>0$, and the outward rounding takes $d_0<D_0$ and $e_0>E_0$. The new subtraction applies only to the constant term. The signs of the two branch adjustments follow by dividing the constant Fáry–Milnor subtraction and the $QR^2$ confinement subtraction by $R^4$.

## What the first remaining case requires

Suppose a representative with reach at least one satisfies $c>0$ and $L/c^{3/4}\le6.09271$. Necessarily
$$
 c=40,\qquad 96.9069<L<96.9071,\qquad 4.173227<R<4.173230 .
$$
The upper bound on $G_P$ using $f_1$ increases with $R$ since $t>4\eta e_0$. At the length cap it is less than $160\pi+\epsilon$, $\epsilon=.00098$. We give several simultaneous consequences without assuming that such a knot exists.

**Projection counts.** Fewer than $.000078$ of projection directions retain more than 40 crossings, in normalized area measure. Indeed each generic projection retains at least 40 by §1 and the mean count is $G_P/(4\pi)<40+\epsilon/(4\pi)$. This also bounds the fraction of nonminimal diagrams after eliminating the short arcs as in §1. The original diagrams may have extra short crossings.

**Bridge number.** The knot must be a two-bridge knot. In fact, choose $h$ with probability proportional to $W_h\,dh$ from §3, and independently choose a uniform height direction. The probability that the moving average $\gamma_h$ has more than two local maxima in this direction is below $.000127$.

Indeed, in the fixed Fáry–Milnor branch every loss is nonnegative. Reserving the added Gain.md weight for its constant deduction gives
$$
 \int_0^\pi W_h[{\rm TC}(\gamma_h)-4\pi]\,dh <\epsilon.
$$
The average number of maxima of a regular closed $C^2$ curve over height directions is its total curvature divided by $2\pi$. For completeness, parametrize the directions perpendicular to the unit tangent by the normal circle at each arclength. The absolute area Jacobian is $|v'\cdot\omega|$ for unit tangent $v$ and direction $\omega$, with integral $4|v'|$ around the circle. The area formula counts critical points for almost every height direction, half of them maxima. The curves $\gamma_h$ are $C^2$ even for $C^{1,1}$ input. Each is isotopic to the original and has at least two maxima in every generic direction, since a single maximum and minimum bound two monotone arcs spanning a disk by horizontal segments. The probability of more than two is therefore at most $\epsilon/(2\pi\int W_h\,dh)<.000127$. In particular two maxima occur for some representative and direction.

**Confinement.** Some ball of radius $8.528$ contains the entire centerline. In the fixed curvature branch, the majorant in §6 loses at least $.0019$ for all $s\ge2.04$ and $.0219$ for $s\ge2.24$. Here $s=|z-w|/R$, and the Gaussian loss at $2$ is below $.0001$ as in Disk.md. This uses the two edge drops, monotonicity up to $\sqrt6$, and the $.142$ tail bound. For independent uniform tube points,
$$
 \mathbb P(s\ge2.04)<.00096,\qquad \mathbb P(s\ge2.24)<.000084,
$$
by dividing $\epsilon$ by the respective losses times $16R^4/9$. Thus for some $w$ less than $.00096$ of the tube lies beyond $2.04R$.

Let $p$ maximize the centerline distance to this $w$, and $n=(p-w)/|p-w|$. The projection on $n$ has zero derivative at $p$ and second derivative bounded by one in absolute value. If $|p-w|\ge2.04R+.014$, the arc within arclength $.167$ of $p$ projects strictly past the supporting plane at $2.04R$, since $.167^2/2<.014$. At each point of this arc at least one half-disk in its normal plane projects outward. Its probability under the tube Jacobian is at least $1/2-2/(3\pi)>.287$, by integrating the most adverse linear tilt over a half-disk. This forces a fraction at least $.334(.287)/L>.00096$ outside, a contradiction. Consequently $|p-w|<2.04R+.014<8.528$.

**Near-coplanar pairs.** Write $z=x-y$, $d'=|z|$ and $v=T_x\times T_y$. On the retained set $P$ one also has
$$
 \iint_{\{(x,y)\in P:\ |v\cdot z|\le |v|/4\}}
       \frac{|v|}{(d')^3}\,d\mu(x)d\mu(y)<.045.
$$
This restricts retained pairs where the secant lies close to the plane spanned by the tangents. Discard $v=0$ and orient $e=\pm v/|v|$ so $a=e\cdot z\ge0$. For the difference $Z$ of two independent shifts with density $\sigma$ of §1, the signed kernel has unchanged mean by harmonicity on every sphere of radius below $2\le d'$. Consequently the loss in replacing the original absolute kernel by its smoothed version is at least
$$
 \frac{2|v|}{(d'+2)^3}\,\mathbb E[(-a-e\cdot Z)_+].
$$
At the boundary $d'=2$ one may first condition on $|Z|<2$ at each radial value and integrate the nonnegative excess. Jensen's inequality removes one shift. A single coordinate $X$ of the other shift has density $2\sqrt{1-x^2}/\pi$ on $[-1,1]$ by disk integration. For $a\le1/4$,
$$
 \mathbb E[(X-a)_+]\ge\mathbb E[X_+]-a\,\mathbb P(X>0)
 \ge 2/(3\pi)-1/8 .
$$
Using $d'+2\le2d'$ gives a loss exceeding $.0218|v|/(d')^3$. Integrating and dividing $\epsilon$ by $.0218$ proves the claim.

The curvature and pair estimates also hold by approximation as in §1. For fixed $h>0$ the smoothed curves converge in $C^2$ under $C^1$ approximation of the original, so Fatou applies to the nonnegative curvature excess. For the pair estimate one can take the continuous lower bound with factor $(2/(3\pi)-a/2)_+$ before passing to the limit, and only then restrict to $a\le1/4$.

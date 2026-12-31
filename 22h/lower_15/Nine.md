# Nine exterior vertices cannot meet at a common bead

## Parameters and topology

With nine exterior vertices write their order as

$$
 Q,X,Y,U,Z,U',Y',X',P.
$$

The direct path has five internal vertices, the first and last denoted by $F,E$. Let $b=P+x(E-P)$, $c=Q+y(F-Q)$, $s=|bc|$, $e=(c-b)/s$. We will show that $a$ lies on $XY$ or $YU$. Use the reflection exchanging $b,c$ and the arms for $d$. Put $r=1-x+x^2$, $r'=1-y+y^2$, so $|V-b|^2\ge r$ at every vertex $V$ off $PE$. Write $\Delta(i,j)$ for the bilinear interpolation of the four excesses over 1 of the squared distances between $PE$ and $QF$, as in Section 5.1 of the [earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md).

The two $3\pi/2$ sweeps of Section 3 of the [earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md) start at distance $s$ from their respective observers and are separated by at least $s$ in length. Use its estimate (2) with $\rho=1/T_x,1/T_y$ and the tangent $g_\rho(s)\ge s\sin(.96)-.96\rho$, where $\sin(.96)>.819$. Then $9+u+v\ge 3.686(2/1.231+.48(u^2+v^2))+2.638s$ with $u=x-1/2$, $v=y-1/2$. Completing the squares gives $s<1.3$. If $|EF|^2\le2$, slide the two ends of $bc$ simultaneously along straight segments to $E,F$. The distance is less than $\sqrt2$ until the terminal point. At the terminal pair any limiting transition needs distance at least $\sqrt3$. Thus $EF$ is essential, contradicting [Four](Four.md) since it spans four steps. This argument includes the cases of zero motion at one or both ends.

Set

$$
 p=\Delta(0,y),\quad q=\Delta(x,0),\quad
 \Delta=\Delta(x,y)=xy+z,\quad s^2=r+r'-1+xy+z.
$$

Then $z\ge0$, $(1-x)p,(1-y)q\le z$, keeping the $EF$ term apart from the indicated row or column. We can use $z\le1.19$ and $p,q\le5$ by $s<1.3$, $|Pc|,|Qb|<2.3$. Both endpoints $x,y=0,1$ are included.

In particular

$$
 s^2\ge 1-x+x^2-(1-x)^2/4\ge((1+x)/2)^2,
$$

where the first step minimizes over $y$. The hit $a$ cannot be reached by $X$ since $y+1\le2<A$. If the path from $c$ to $a$ has length at least $3+y$, the Section 3 estimates would give

$$
 8+x+y\ge 3+y+2B+s+A+g(s),\qquad s+g(s)\le x+.058.
$$

But $s+g(s)-x\ge g(1)>.058$ by the preceding lower bound, the monotonicity and 1-Lipschitz property of $g$ and its tangent at $.6$. This proves the location claim, including the limiting endpoints. Reflect for $d$.

If the four vertices $Q,X,Y,U$ have squared radii below $9/4$ about $b$, then

$$
 |Z-b|^2\ge 1+(1-x)^2,\qquad
 |Z-b|^2\ge9/4\quad\text{or}\quad |Z-P|^2>2.                 \tag{1}
$$

Indeed unless the last radius is also below $9/4$, both hold. Otherwise slide $c$ along the path through $Q$ to $Z$ holding $b$ fixed. On each supporting edge the squared distance minus one plus the two fractional corrections is affine, less than $3/2$ at all visited vertices and at $c$. A transition requires at least $1/2+2h_x h_v\ge3/2$ by the essential subsecants at a borderline chord, with $v$ the other parameter. Thus $bZ$ is essential. If $|Z-P|^2\le2$, slide $b$ to $P$ by the same argument. The four steps from $Z$ to $P$ would violate [Four](Four.md). This proves the second restriction. Interpolating $|Z-P|^2>2$ and $|Z-E|^2\ge1$ proves the first. The statements use no division by a vanishing weight.

## Angular bounds for one arm

Use the two-radius upper angle $J(A,B,d)$ of [Three](Three.md), with all three arguments squared. Write

$$
 H=J(s^2,r+q,y^2),\quad T=J(r,r,1),\quad
 B(L)=\min\{H+J(r+q,r+L,1),J(s^2,r+L,(1+y)^2)\}.
$$

Call $j_V=|V-b|^2-r$ the excess at $V$. When $j_X\ge L$, the angle between $e$ and $X-b$ is at most $B(L)$. We may use this shorter angular path in all arguments since $a$ occurs after $X$.

Put $w=(P-E)\cdot e$, $\xi=xw$, $f=(1-x)(1-2x)$, $\delta=\Delta(1,y)-\Delta$. We have

$$
 \delta\ge y-\Delta,\quad x\delta=(1-x)(\Delta-p),\qquad
 2(1-x)sw=\delta-f,\qquad 2s\xi=\Delta-p-x(1-2x).
$$

In particular any positive lower bound $t$ on $(\delta-f)/s$ gives $\xi\ge xt/(2(1-x))$ when $x<1$. For the crossing edge, let $j$ be a lower bound for the linearly interpolated vertex excess at $a$. Starting at zero, when $t>0$ we can update

$$
 j\gets\max(0,t\sqrt{r-1/4+j}-f)
$$

by (10) of the [earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md), since $|a-E|^2\ge1-\lambda(1-\lambda)$ at edge parameter $\lambda$. A lower bound on $\delta-f$ that is nonpositive needs no update.

We seek an upper bound $K$ on $\pi$ plus the angle between $-e$ and $U-b$. The spherical path from $e$ via $X,Y$ to $U$, based at $b$, visits $-e$. First separate any of $Q$, $X$ or $Y$, or $U$ with squared radius at least $9/4$. With $G=J(r,9/4,1)$, the respective bounds are

$$
 J(s^2,9/4,y^2)+G+2T,\qquad H+2G+T,\qquad H+J(r+q,r,1)+T+G.
$$

Use $|U-b|^2\ge9/4$ in the last case, otherwise $\ge r$. These cases will not need (1).

For all remaining cases cover $j_U\in[0,3/2]$ by intervals $[L,M]$. Set $A=J(r+j,r,1)$. The following list covers the crossing.

* If $j_Y\ge j$, take $K=B(0)+A+J(r+j,r+L,1)$.
* If $a$ lies on $XY$ and $j_X\ge j$, we need $B(j)+A\ge\pi$. Take $K=B(j)+A+J(r,r+L,1)$.
* Otherwise $a$ lies on $YU$, $j_Y<j$, and $j_U\ge j$. Set $L'=\max(L,j)$, so this case is empty if $M<j$. For $m\le j_Y\le n\le j$ take

$$
 K=B(0)+J(r,r+m,1)+J(r+m,r+L',1).
$$

If $n<j$, put $l=(M-j)/(M-n)$. Since $|a-U|j_Y+(1-|a-U|)j_U\ge j$, we have $|a-U|\le l$. Whenever $l^2<r+L'$, the ray from $b$ to $a$ passes within $l$ of $U$ and thus we may decrease $K$ to at most $\pi+\arcsin(l/\sqrt{r+L'})$. Use squared lower radius $r+L'$ for $U$ in this case, and $r+L$ in the other two.

A bound below $\pi$ excludes the case. Taking the maximum of valid upper bounds over alternatives with the same lower radius is safe.

## The two final steps must meet

An arm must allow the value $(Z-b)\cdot e$. Let $u^2$ be our lower bound for the squared radius at $U$. For $\pi\le K\le3\pi/2$ put $X_0=u\cos K$, so $(U-b)\cdot e\le X_0$. We always have $(Z-b)\cdot e\le 1+X_0$ in that range. For larger $K$ retain the safe upper bound 4 as justified below.

For a required terminal squared radius $m$ define

$$
 C(m)=
 \begin{cases}
  1+X_0 & m\le1+u^2+2X_0,\\
  \sqrt m\cos(K+J(u^2,m,1)) & m>1+u^2+2X_0.
 \end{cases}
$$

This is an upper bound for the desired component. For fixed actual terminal squared radius $v\ge m$ the last step turns by at most $J(u^2,v,1)$ and $K+J<2\pi$. More precisely for $v\le1+u^2$ the actual angle is bounded using **fixed** final radius and first radius at least $u$, so the axial upper bound is

$$
 w_0\cos K-\sqrt{1-(w_0-u)^2}\sin K,\qquad w_0=(u^2+v-1)/(2u).
$$

For $v\ge1+u^2$ it is $\sqrt{v-1}\cos K-\sin K$. The first expression is nonincreasing after $w_0=u+\cos K$ by circle support, the second also nonincreasing, and they agree at their common endpoint. In the improvement branch $m>(u-1)^2$. Thus evaluation at $m$ gives a bound, even if the two-lower-radius $J$ at $m$ relaxes the fixed terminal radius. If the whole interval starting at $m$ lies above the junction use the second expression directly.

In the nonescape cases use $C(1+(1-x)^2)$ by (1). For the second restriction in (1), either use $C(9/4)$ or impose the obstacle at $P$. For $S_0=Z-U$, $v_0=P-U$, $p_U=|v_0|^2-1$ we have $2S_0\cdot v_0\le p_U$ from $|Z-P|^2>2$. Moreover

$$
 p_U\le p_* = M/(1-x),\qquad v_0\cdot e\ge g=\xi-X_0.
$$

The first follows by interpolation and $|U-E|\ge1$. Skip the obstacle if $x=1$ or $p_*\ge2$. For any $\lambda\ge0$ we get

$$
 S_0\cdot e\le |e-\lambda v_0|+\lambda p_U/2
 \le \sqrt{1-2\lambda g+\lambda^2(1+p_*)}+\lambda p_*/2.
$$

When $2g>p_*$ and $g^2\le D=1+p_*$ the infimum over $\lambda$ is

$$
 \frac{gp_*+\sqrt{(D-g^2)(4D-p_*^2)}}{2D}.
$$

This follows by differentiation, or by resolving the allowable unit direction into components along an axis of length $\sqrt D$ and perpendicular to it. At $g^2=D$ use a limit. If $g>\sqrt D$ the obstacle case is impossible. Take the maximum of $X_0$ plus the last-step bound and $C(9/4)$, and the minimum with the previous bounds.

The two reflected maxima must sum to at least $s$, as the axial components add to $s$ identically. A case with $K>3\pi/2$ may always be retained by assigning an arbitrarily large upper bound. In fact $U$ lies within two steps of $a$, with $(a-b)\cdot e<0$, hence $(Z-b)\cdot e<3$ and 4 suffices.

## Exact verification

[Primary code](nine/nine.py), [output](checks.txt), 11,211 leaves at depth at most 32. From `nine/` run `python3 -IB nine.py` without disabling assertions. The first computation uses fixed-point upper angles in radians with scale 10,000 and lengths, squared lengths and cosines at scale $10^8$, by the Taylor comparison of [Three](Three.md). For an upper bound $K$ between $\pi$ and $2\pi$, the upper cosine is evaluated with argument $2\pi-K$ rounded down, clamped to the table. Sharp comparisons against the actual $\pi$ are unnecessary since the integer lower endpoint suffices for the rejection test. The terminal component uses the rounded upper cosine times the lower or upper radius according to sign. For the additional arcsine bound use the lower square root of $1-l^2/(r+L')$ as a lower cosine. Every split retains both closed halves. The angles for the two arms are computed separately on each rectangle. The single symmetry cut $x\le y$ retains ties.

[Independent check](nine/review.py), [output](checks.txt), 16,465 nodes at depth at most 28, minimum accepted axial margin at least 208 units of $10^{-7}$. From `nine/` run `python3 -IB review.py`. This implementation covers the full square without a symmetry cut and uses a different splitting order and excess subdivisions. It uses rational rotations as in [Three](Three.md), and lower cosines from the signed square root of the cosine-law quotient, decreasing negative values by an additional unit. Its entire angular grid is in steps of $2\arctan(1/16000)$ and all other quantities use scale $10^7$. Instead of evaluating the terminal bound with an angle sum, it uses the explicit two algebraic expressions for circle support, decreasing the nonnegative coefficient of the negative cosine and increasing the transverse term. For the obstacle it picks a rational $\lambda\ge0$ and uses the square-root inequality directly. A negative upper bound for a squared norm excludes that alternative. The changed cutoff requires a positive margin of more than 200 units before accepting the comparison.

Here is why it is safe to round down the working radius $u$ and use an upper value of $X_0$ in the branch test. We optimize with the relaxed radius constraint $|U-b|\ge u$ throughout. Whenever the improvement branch is used, the test against the upper $X_0$ implies the test against $u\cos K$ as well. In the algebraic evaluation, $w_0$ is nonnegative and its lower bound gives an upper bound for $\sqrt{m-w_0^2}$. The two implementations use working ranges at least as large as $z\in[0,1.19]$ and $p,q\in[0,5]$.

In both implementations lower bounds for $r$ use distance from the interval to $1/2$. Upper bounds use the farther endpoint. Products of nonnegative interval endpoints are rounded down or up as appropriate. The maximum of $f$ is at an endpoint, the maximum of $x(1-2x)$ at the point nearest $1/4$. The code takes the best lower bound on $\delta$ and $\xi$ from the identities above, dividing a nonnegative numerator by an upper bound and a negative one by a lower bound. When the lower bound for $\delta-f$ is nonpositive no iteration for $j$ is used. Each pass on $[0,3/2]$ for $j_U$ is itself a complete cover. If needed it is replaced by a finer cover. No mesh points are used as representatives for an interval.

Together with [Three](Three.md) this leaves **four direct vertices and ten exterior vertices** in any hypothetical fourteen-bead knot. No additional quadrisecant multiplicity or genericity hypothesis is used.

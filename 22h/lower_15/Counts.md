# At least three and at most five direct vertices

Section and equation numbers here refer to the [earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md). Use its notation $T=1.231$, $R=1/T$, $A=2.498$, $B=1.222$, $h=1/\sqrt2$, $s=|bc|$. In that argument $R$ is the reciprocal angular rate. Later chapters sometimes use $R$ for a geometric radius instead.

## The direct arc has 3, 4 or 5 internal vertices

The exterior needs $N\ge9$, without a hypothesis on $n$, by Section 3. Thus $l\le5$. Since the direct arc has length $l+1-x-y\ge A$, we have $l\ge2$. We exclude $l=2$.

Put $t=x+y\le0.502$. Take $p,q$ as in Section 4, with prefix from $c$ to $q$ and $p$ in the open chord $cq$. Write $\theta_b=\angle cbp$, $\theta_c=\angle bcp$. For both $l=2$ and $l=3$, the tail after the essential prefix has length at most $4-A=1.502<A$. Hence $p$ lies on the exterior by essentiality of $pq$. In the case $l=2$ this tail is at most $.502$. The direct arc from $c$ to $b$ has length $3-t$. Its essential prefix reaches the third edge, as its length is at least $A$. Thus the entire direct arc has disjoint support from $p$, which lies on the exterior path. We have

$$
\theta_b+\theta_c\le\Omega=T(3-t)+0.066-\pi\le0.618-1.231t,\qquad
s\ge\sqrt{2+(1-t)^2}\cos(\Omega/2)>1.42.
$$

The second estimate uses the log-convexity argument in Section 4.2 and the separate extremes $t\le0.502$, $\Omega\le0.618$. Hence $g(s)>0.38$ by the tangent at $0.96$. If $p$ is on $ac$, Section 4.1 retaining the additional $g(s)$ on $bd$ gives $14\ge4A+2B+s+g(s)$, impossible. If $p$ is on $bd$, the analogue of (5) with the extra $g(s)$ on $ac$ gives

$$
1.564\ge s+g(s)+g(d_0)+D-R\theta_c .
$$

But $g(d_0)+D\ge g(\sqrt2)>0.37$ and $\theta_c\le\Omega\le0.618$, so even this is impossible.

It remains to treat $p$ on $ad$. The key is that **the first exterior vertices are far from the opposite middle hits**. Let $r=|c-p|$, $v=|b-p|$, $u=(c-p)/r$ and $k=(p-b)/v$. The angle between $u$ and $k$ is at most $\Omega$. Since $|V_1-p|\ge\sqrt3/2$,

$$
(V_1-p)\cdot u\ge(r^2+3/4-y^2)/(2r)\ge \sqrt{3/4-y^2}.
$$

The component perpendicular to $u$ has norm at most $y$. It follows that

$$
(V_1-p)\cdot k\ge \sqrt{3/4-y^2}\cos\Omega-y\sin\Omega
\ge 0.866-0.66(0.503-x)^2 .
$$

Indeed $\sqrt{3/4-y^2}\ge0.866-0.64y^2$ by rationalizing the difference from $\sqrt3/2$, since $y\le0.502$. Use $\cos\Omega\ge1-\Omega^2/2$, $\sin\Omega\le\Omega$ and $0\le\Omega\le1.231(0.503-x-y)$. The losses are bounded by $0.64y^2+0.433\Omega^2+y\Omega$, at most $0.66(0.503-x)^2$ by comparing coefficients of the two nonnegative variables $y$ and $0.503-x-y$.

Since $v\ge h_x\ge0.707$, we get

$$
|V_1-b|^2\ge 1.25+(0.5-x)^2+1.414(0.866-0.66(0.503-x)^2)>1.56^2 .
$$

For instance $(0.503-x)^2\le(0.5-x)^2+0.00301$. Likewise $|V_{12}-c|>1.56$.

Remove the first partial edges of lengths $y$ and $x$ from the two exterior paths going to $p$. These two steps sweep at most $0.73y$ and $0.73x$ respectively, by $\arcsin(y/s)\le0.73y$ for $s>1.42$, $y\le0.502$, and similarly for $x$. The remaining paths have total length 11. They must sweep at least $2\pi-\theta_b-0.73y$ and $2\pi-\theta_c-0.73x$ respectively. Use (2) starting at their first vertices, lowering the starting radii to $1.56$. The derivative with respect to $\rho$ in that estimate is at least $2\pi-0.618-0.73(0.502)-0.066-1.05$, since $\arccos(R/1.56)<1.05$. Multiplying this derivative by $0.24$ gives more than $1$. The tangent at angle $0.96$ gives $g(1.56)>0.497$. Therefore

$$
11\ge (4\pi-0.132-0.618+0.501t)R+0.994+(1-t)^2 .
$$

The right side decreases up to $t=0.502$ on this range, and there it exceeds 11. Thus $l=2$ is excluded.

## For $l=3$ the clipping coefficient improves to 2.88

Fully clipping leaves two full sides. On every sufficiently close approximant the two-step arc is inessential by the clean corner argument, so a borderline transition occurs. At its limiting parameters $X,Y$ the remaining arc has length at least $A$, so $m=X+Y\le1.502$. Using the log convexity estimate from Section 4.2 in (6) gives

$$
\Delta(X,Y)\ge1.5+(1-m)^2/2\ge 2.88m^2/4\ge2.88XY.
$$

The middle difference decreases in $m$ and is positive at $1.502$. Consequently $\Delta\ge2.88xy$ by the comparison of weights in Section 5.1. In particular $s^2\ge1-(x+y)+(x+y)^2+0.88xy\ge3/4$.

The prefix middle $p$ cannot lie on $ac$ for $l=3$. Otherwise let $r=|c-p|$ and write $A+D$ for the part from $c$ to $p$ on $ac$. Section 4.1, now applying (2) to the direct arc starting at $c$ about $p$, gives

$$
1.564\ge s+g(s)+D+g(r)+R\theta_c.
$$

If $r\le1.15$, use $D\ge0.87$ and $s\ge\sqrt3/2$, already a contradiction. Otherwise $D+g(r)\ge g(\sqrt2)>0.37$, so $s<1.11$ by the tangent of $g$ at angle $0.8$. But $\theta_b+\theta_c\le 4T+0.066-\pi<1.849$. Since $|b-p|\ge h$, the cosine law gives

$$
s\ge(r+h)\cos(1.849/2)>1.11.
$$

In the inequality for $1.564$, use the sweep $\pi+\theta_b+\theta_c$ of the entire direct arc so the angle cancellation is unchanged.

Here and below $D+g(r)\ge g(\sqrt2)$ follows from the bound on the tail of an essential arc and the Lipschitz property of $g$.

The middle $p$ cannot lie on $bd$ either. Use the notation of Section 4.3 and $m=x+y$. We know $u\le1.502-m-g(d_0)$ and $D+g(d_0)>0.37$. Thus the length from $b$ to $p$ is at least $A+D-u>1.366+m>1+x$. This puts the support of $p$ beyond the first whole edge from $b$ toward $d$. Hence all the supports of the direct arc are disjoint from its observer $p$. The projected direct arc gives $s\ge f(1-m)$ with $f$ as in Section 4.2. Also $s\ge h+d_0-u$.

We have $\theta_c\le\pi/2$, since $s^2+|cq|^2\ge3/4+2>1.502^2$. For $u<h+d_0$ we improve this to $\theta_c\le\arcsin(u/(h+d_0))$. Relative to (5), retain $g(s)$ on $ac$ and the positional corrections on $ac,ad,pd$. For $ac$ the derivative in (2) is at least $\pi-0.066-\pi/2$. For $pd$ the sweep is at least $\pi/2$, so its improvement under (1) is at least $0.72(y-1/2)^2$. Add the two quarter-turn improvements on $ad$. Together these are at least $1.44((x-1/2)^2+(y-1/2)^2)\ge0.72(1-m)^2$. Thus

$$
1.564\ge s+g(s)+D+g(d_0)+0.72(1-m)^2-R\theta_c.
$$

The rational comparator [outer.py](pre/outer.py) with [constants.py](pre/constants.py) bounds the right hand side below by more than $1.594$ on $0\le m\le1.502$ and $d_0\ge h$. Use the left endpoint of each $m$ interval of width $0.02$ for the decreasing upper bound on $u$ and the increasing lower bound $f(1-m)$ for $s$. The latter uses the monotonicity already proved in Section 4.2, with cosine argument truncated below at zero. The truncation is harmless because a negative argument would already contradict the required sweep, and throughout any interval containing a feasible value the left endpoint of $m$ gives a nonnegative argument. Use the left endpoint of each $d_0$ interval for $g(d_0)$ and $h+d_0$, the right endpoint in (3) for $D$ capped at $1.08$, and $D\ge0$ on the unbounded top interval. The comparisons use tangent lower bounds on $g$ and sine lower bounds for upper angles. Run from `pre/` with `python3 -B outer.py`. The preceding scalar checks are in [extra.py](pre/extra.py).

Consequently for $l=3$ both orientations of the shortest-essential-prefix construction have middle hit in the part $ad$.

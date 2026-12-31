# Three direct vertices

Use $l=3$, $N=11$. Write $b,c$ for the middle quadrisecant hits, $s=|bc|$, and put $P=V_{11}$, $Q=V_1$, $b=(1-x)P+xE$, $c=(1-y)Q+yF$. The direct arc has three internal vertices $F,G,E$. Take the middle $p$ of a shortest essential prefix from one end of this arc. By [Counts](Counts.md) it is on $ad$. Put $\theta_b=\angle cbp$, $\theta_c=\angle bcp$. Write $R(t)=1-t+t^2$ for a **squared** radius, $T(t)=2\arcsin(1/(2\sqrt{R(t)}))$.

The direct arc has angular length at least $\pi+\theta_b+\theta_c$ about $p$ and at most $4(1.231)+.066$. All its edges are disjoint in indices from the support of $p$, as in the [earlier proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md). Thus $\theta_b+\theta_c\le1.849$. On the path from $a$ to $p$ the angular length about $b$ is at least $\pi-\theta_b>1.231$. Consequently the support of $p$ must start after reaching $a$ from $c$. Likewise from the other direction it starts after reaching $d$ from $b$. These conclusions persist along a subsequence, with the same choices of supports, by the strict gaps. In particular $p$ is on a whole edge $WW'$ of the exterior path, at fractional position $z$ from $W$. Count the full steps from $Q$ to $W$ and from $P$ to $W'$ as $n,n'$. They sum to nine. Reflect the labels if necessary to take $n\le4$. The direct sweep argument uses the full arc, so the direction of its essential prefix becomes irrelevant. Since $ca$ costs at least $2.498$, the first vertex after $Q$ on the way to $W$ is reached before $a$, and symmetrically at the other end.

## The feedback inequality

For lower bounds $A,B$ on squared radii and an upper bound $d$ on a squared chord, let $J(A,B,d)$ be the largest angle allowed by these bounds. If $A\le B$, its cosine is

$$
\sqrt{1-d/B}\quad(B>A+d),\qquad
\max(-1,(A+B-d)/(2\sqrt{AB}))\quad(B\le A+d).
$$

Interchange the radii as necessary. This is the two-radius observation in the earlier proof. Conversely $M(A,B,w)$ denotes the minimum squared chord between such radii with angular separation at least $w$. For $0\le w\le\pi$, $A\le B$, set $j=\cos w$. The minimum is $B(1-j^2)$ if $j\sqrt B\ge\sqrt A$ and $A+B-2j\sqrt{AB}$ otherwise, by minimizing the quadratic. For a negative $w$ take zero. If a required angular separation exceeds $\pi$ the case is impossible and any lower bound, such as 99, is valid.

Write $X=R(x),Y=R(y),Z=R(z)$. Maintain lower bounds $S,B,C$ for $s^2,|bp|^2,|cp|^2$, initially $1/2,Z+X-1,Z+Y-1$ respectively. The first inequality below follows by projecting the direct arc about $p$. The second follows by the cosine law and AM-GM.

$$
\begin{aligned}
\theta_b+\theta_c&\le f=J(B,Z,(1-x)^2)+J(C,Z,(1-y)^2)+2T(z)-\pi,\\
S&\gets\max(S,4\sqrt{BC}\cos^2(f/2)).
\end{aligned}
$$

Stop at a contradiction if $f<0$. In the code the loose interval bound on $f$ is still below $\pi$, since $B,C\ge1/2$ and $Z\ge3/4$.

For the first two pieces of the exterior from $c$ through $Q$, we can replace them by the shorter angular geodesic before $a$. The resulting angle at $b$ is at most

$$
H=\min(J(S,X,(1+y)^2),J(S,X,y^2)+T(x)).
$$

After this replacement the remaining path to $W$ still encounters the ray opposite $c$ as seen from $b$. Thus $\angle cbW\ge w=2\pi-H-(n-1)T(x)$. Continuing to $p$ gives $\theta_b\ge w-J(X,B,z^2)$. Interchange the ends and use $n'$ in place of $n$ to get $w'$ for $\angle bcW'$ and the corresponding estimate on $\theta_c$. The sum of the positive parts of these two lower bounds must be at most $f$. If $n<4$ use $n=3$ as an upper bound in the first estimate and drop the opposite estimate by setting $w'=0$.

Now $|W-c|^2\ge M(S,X,w)$ and $|W'-c|^2\ge Y$. Interpolating their squared distances gives

$$
C\gets\max(C,Z+Y-1+(1-z)\max(0,M(S,X,w)-Y)).
$$

Similarly update $B$ with coefficient $z$, swapping $X,Y$ and using $w'$. In a box where $Y$ is replaced by a lower bound, this substitution is legitimate since $Y+(1-z)\max(0,M-Y)$ increases with $Y$. Each pass tightens valid bounds and can be stopped at any time.

## Integer arithmetic

All angles in the checker use units of $10^{-4}$ radians and all lengths and squared lengths units of $10^{-8}$. Upper cosines come from the Taylor sum through degree 20 rounded strictly upward by at most one unit. The first omitted term has magnitude below one unit up to 3.2 radians, so subtracting two units is a lower bound. Tabulate up to 3.1415 and use 3.1416 as the upper bound when the table is exhausted. The negative upper cosine table is checked monotone. To bound an angle from above, find the first entry with upper cosine no larger than the available lower cosine. For $M$, use an upper cosine in both the test and the value, since the minimum decreases with cosine. Lower squared lengths and upper squared chords are rounded outwards. The two cases for $n$ each start from the full closed unit cube. Every split keeps both closed halves. Only $f<0$ or the incompatible sum of angles can certify a box.

## Independent replay and result

[Both checks](checks.txt) completed. The [main checker](three/three.py) used 37 terminal boxes for $n\le3$ and 557 for $n=4$, depth at most 13. The [second implementation](three/review.py) subdivided in a different order and treated $n=2,3,4$ separately, obtaining 5, 26 and 432 terminal boxes respectively. No unresolved leaf. From [the three-vertex directory](three/) run `python3 -IB three.py && python3 -IB review.py` without disabling assertions. Standard library only.

The second implementation measures angles in units of $2\arctan(1/16000)$. It successively rotates the unit vector using the rational cosine and sine of this step and truncates both coordinates after each rotation at scale $10^{18}$. The Euclidean error grows by at most two last-place units per step because rotation preserves length. The first strict negative sine locates the crossing of $\pi$, as earlier noninitial sines have strictly positive lower bounds and one step is shorter than $\pi$. Rounding the cosine upper bound up to the $10^7$ scale yields an enclosure at most three units wide. Instead of the first checker's explicit angle formula the replay uses binary search with the inverse inequality $M$ to get a grid upper bound on each angle. The search right endpoint is always an impossible angle or one already above $\pi$. The replay never requires a numerical library.

Together with [Counts](Counts.md), this excludes $l=3$. The only remaining index pairs are $(l,N)=(4,10)$ and $(5,9)$.

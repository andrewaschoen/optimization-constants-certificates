# Fourteen pearls are necessary for a nontrivial knot

Proposed lower bound for [the trefoil pearl problem](https://github.com/teorth/optimizationproblems/pull/1722) · 31 December 2026 · awaiting independent mathematical review

**Theorem.** Let a closed polygon in three-dimensional Euclidean space have unit edges and distance at least one between any two distinct vertices. If the polygon is knotted, it has at least fourteen vertices.

In particular this would leave 14 and 15 as the possibilities for the pearl number of either trefoil. We allow extra tangencies, straight vertices and arbitrary geometry. There is no monotonicity assumption on feasible bead counts.

**Proof overview.** Suppose there are at most thirteen vertices. Take an essential alternating quadrisecant. The path between its middle hits that visits both outer hits must contain at least nine vertices. The other path must contain at least four. If there are exactly nine and four, the two fourth vertices counted inward from opposite ends of the nine-vertex path must be at most two units apart. Clipping the shorter path toward its inner vertices forces a tilt or separation of the two central edges. The resulting angular estimates put those fourth vertices more than two units apart. Only this final comparison uses subdivision, in three scalar variables with integer arithmetic.

## 1. Topological input and limits
Write $xy$ for a straight segment and $[x,y]_K$ for the oriented arc of the polygon. Use essential arcs in the sense of Denne, Diao and Sullivan. A secant is essential if both arcs between its endpoints are essential. We use the definitions on [pp. 21–23 of Denne](https://arxiv.org/pdf/math/0510561#page=21), including the convention for a chord meeting the knot again. Here are the topological inputs.

- By [Denne, Theorem 26](https://arxiv.org/pdf/math/0510561#page=30), a nontrivial generic polygonal knot has an essential alternating quadrisecant. Its four hits have order $a,b,c,d$ on the line and $a,c,b,d$ along the knot after choosing orientations. The middle secant $bc$ is essential.
- Given an essential arc, take its shortest essential prefix $[x,y]_K$. Short enough prefixes are inessential and the set of essential arcs is closed away from the diagonal. The chosen prefix is therefore borderline essential. Some point $z$ of the complementary arc lies inside the segment $xy$, with both $xz$ and $zy$ essential secants. See [Denne and Sullivan, Theorem 1.1 and Section 2](https://arxiv.org/pdf/math/0409438#page=2), or [Denne, Diao and Sullivan, Theorem 7.1 and the proof of Lemma 8.1](https://arxiv.org/pdf/math/0408026#page=15). We use only the topological part of the prefix argument.

Approximate the necklace vertexwise by generic polygons with the same number of edges (Denne, Section 3). Small perturbations preserve the knot. Indeed linear interpolation keeps nonincident edges apart and the angle between rays from each vertex stays positive, even at an initially straight vertex. This is an isotopy of tame polygons.

**An essential secant of a sufficiently close approximant cannot have its endpoints on the same or on incident edges.** For incident edges consider the closed triangle $UVW$ of two successive original unit sides meeting at $V$. Each point $X$ in it is within $1/\sqrt2$ of some vertex. If $|X-V|^2\ge 1/2$, the barycentrically weighted mean of the three squared distances is at most $1-|X-V|^2\le 1/2$, by taking $V$ as origin. On the other hand, a point on a side disjoint from all three vertices is at least $\sqrt3/2$ from each, by expansion of squared distance along that unit side. The strict gap persists under small perturbations. The edges continuing at $U,W$ meet the triangle plane only at their respective endpoints by genericity.

Consequently a chord across the corner and the short arc bound a triangle clean of the rest of the knot. A small ball neighborhood of the triangle meets the knot in just that unknotted arc with short extensions. The same holds for a segment on a single edge, using a thin neighborhood. The short arc is inessential even allowing sufficiently small perturbations of the chord, by [Denne and Sullivan, Lemma 2.3](https://arxiv.org/pdf/math/0409438#page=3).

Use the quadrisecants and shortest essential prefixes on the approximants, then pass to a subsequence fixing the supporting edge indices and converging in all selected edge parameters. When a point is a vertex use the incident side traversed by the arc under consideration. The preceding exclusion applies to either choice. All metric estimates below are on the limit polygon. In particular, statements about lengths of essential arcs are lower bounds on limits of lengths of such arcs in the approximants. No essentiality of a limiting chord is assumed.

The four quadrisecant hits are supported on different sides since a generic polygon has no edge line meeting it elsewhere. The pairs $a,b$ and $c,d$ have disjoint supporting sides by their cyclic order, and $b,c$ do by essentiality. Thus all three successive line gaps in the limit are at least $h=1/\sqrt2$. Indeed, for two points at fractions $x,y$ of sides with no common vertex, the squared distance is the bilinearly weighted mean of four squared vertex distances minus $x(1-x)+y(1-y)$, hence at least $1/2$.

For each selected shortest essential prefix, every edge traversed from $x$ to $y$ is disjoint in indices from the side supporting $z$. The latter lies on the complementary arc and cannot be incident to either terminal edge because $xz$ and $zy$ are essential. Thus in the limit the prefix sweeps angle at least $\pi$ about $z$, since its endpoints are on opposite rays.

When a quadrisecant hit is a vertex, make a consistent choice of its supporting side on the approximant. Count the vertex on the appropriate path by allowing a terminal piece of length zero. The counts and side choices are taken before passage to the limit. In particular, a zero-length piece does not change the indexing of the other vertices. The same convention works at a limiting hit on a vertex. In the rest of the proof, statements using essentiality refer to the approximants and estimates refer to their limits. For any further choice such as a new essential prefix we may always pass to a further subsequence. The elementary estimates are uniform over those choices.

## 2. Projection bounds

Let $o$ be an observer at fraction $x$ on an edge. Define

$$
h_x=\sqrt{1/2+(x-1/2)^2},\quad
r_x=\sqrt{3/4+(x-1/2)^2},\quad
T_x=2\arctan(1/(2h_x))=2\arcsin(1/(2r_x)).
$$

Each vertex on a disjoint edge is at distance at least $r_x$ from $o$, and every point of that edge is at distance at least $h_x$. Throughout write $T=1.231$, $R=1/T$. The radial projection onto the unit sphere about $o$ of any arc on such edges has spherical length $\Phi$ satisfying

$$
\Phi\le T_x L+0.066,\qquad T_x\le T,\qquad
1/T_x\ge R+0.48(x-1/2)^2, \tag{1}
$$

where $L$ is arclength. Here and below all terminating decimals used as constants are exact.

To bound the angle subtended by a chord of fixed length with two prescribed lower bounds on the radii, the maximum occurs at the two lower radii if the triangle is feasible there and the difference of the squared lower radii in absolute value is at most the squared chord length. Indeed, shrinking the two radii proportionally with the chord fixed increases the angle until one lower bound is reached. With that radius fixed the optimal square of the other is the fixed square minus the squared chord, no greater than its lower bound. We use this cosine-law observation repeatedly.

A whole edge contributes at most $T_x$. For a part of length $t$ measured from a vertex the lower bounds on the two radii are $r_x$ and $\sqrt{r_x^2-t+t^2}$. For $t\le1/2$ the angle is at most $\arcsin(t/r_x)\le T_x t$ by the tangent to the ball of radius $t$ about the starting vertex, then convexity. For $t\ge1/2$ the cosine-law observation gives the upper bound

$$
\arctan z+\arctan((2t-1)z),\qquad z=1/(2h_x).
$$

Its excess over $T_x t$ is $\arctan(\lambda z)-\lambda\arctan z$ with $\lambda=2t-1$. For $0\le\lambda\le1$ this increases with $z$, so take $z=1/\sqrt2$. The excess is less than $0.033$. For example $1.2309<2\arctan(1/\sqrt2)<1.231$, and the maximum of $\arctan v-1.2309 v/\sqrt2$ occurs at $v=\sqrt{\sqrt2/1.2309-1}$ and is less than $0.033$. The two ends give the error in (1). If the entire arc lies inside one edge, center a segment of length $L$ at the perpendicular foot to bound the angle by $2\arctan(Lz)$ when that foot is on the edge. Use the same excess bound with $\lambda=L$. If the foot is outside, the angular speed is at most $1/r_x\le T_x$.

Finally, $T_x$ is convex as a function of $(x-1/2)^2$, by differentiation. Its end values on $[0,1/4]$ are below $1.231$ and equal to $\pi/3$, respectively. The secant line therefore gives $T_x\le T-0.73(x-1/2)^2$, yielding the reciprocal bound.

Write

$$
g_\rho(s)=\begin{cases}
0 & s\le\rho,\\
\sqrt{s^2-\rho^2}-\rho\arccos(\rho/s)&s>\rho,
\end{cases}
\qquad g=g_R.
$$

If an endpoint of the arc is at radius $s$ and the sweep is at least $F\ge\pi$, the length is at least

$$
\rho(F-0.066)+g_\rho(s) \qquad (\rho=R\text{ or }1/T_x). \tag{2}
$$

For $s>\rho$, until first reaching radius $\rho$, the length is at least $\rho$ times angular length plus $g_\rho(s)$. Apply Cauchy–Schwarz to the signed radial and transverse speeds with coefficients $-\sqrt{1-\rho^2/r^2}$ and $\rho/r$, and integrate. Use (1) on the rest. If the minimum radius $m$ exceeds $\rho$, use $m$ in place of $\rho$ up to the first minimum and $m$ times angular length thereafter. The resulting $m F+g_m(s)$ increases with $m$, since its derivative is $F-\arccos(m/s)$. We will use $g(s)\ge s\sin v-Rv$ for $0\le v<\pi/2$, the tangent at $s=R/\cos v$, and the fact that $g$ is nondecreasing and 1-Lipschitz.

Set $A=2.498$, $B=1.222$. Since $TA+0.066<\pi$ and $TB+0.066<\pi/2$, a sweep of $\pi$ costs at least $A$, and $\pi/2$ costs at least $B$.

### Consequences for essential arcs

**Essential length.** Every essential arc costs at least $A$, by its shortest essential prefix. In particular both arcs between the endpoints of an essential secant have this length bound.

**Tail length.** For an essential arc of chord length $d_0$ and length $A+D$, we have $D\ge\sqrt2-d_0$. Indeed the prefix has endpoint distance at least $2h$ by the two essential secants on its trisecant. If $D\le1.08$ and $d_0\le\sqrt2$, then

$$
D\ge\sqrt2\arccos(d_0/\sqrt2). \tag{3}
$$

To see this, let $z$ be the trisecant middle. The prefix end is at cyclic arclength distance at least $A$ from $z$. Along the remaining tail this stays at least $A-1.08>\sqrt2$, so the Euclidean distance stays at least $h$. For disjoint sides use Section 1. On the same or incident sides the chord is at least half the local length by the minimum vertex angle of $60^\circ$. The two endpoint radii of the whole arc about $z$ are thus at least $h$, so their angular separation is at most $2\arcsin(d_0/\sqrt2)$. The tail starts on the ray opposite the initial ray and has angular speed at most $1/h$. This proves (3).

**Three edges.** An essential arc of three full edges between vertices has chord at least $5/3$. Its shortest essential prefix must reach the third edge since $A>2$, so the trisecant middle has disjoint support from all three edges. Their total projected angle is at most $3\alpha$, where $\alpha=2\arcsin(1/\sqrt3)$. The prefix needs at least $\pi$. Hence the two terminal rays of the whole arc make angle at least $2\pi-3\alpha$, and the radii are at least $\sqrt3/2$. The chord is at least $\sqrt3\sin(3\alpha/2)=5/3$.

## 3. The exterior path needs nine vertices

Suppose $n\le13$. Write $s=|b-c|$. Denote the number of internal vertices along the path $c,a,d,b$ by $N$, and along the complementary arc from $c$ directly to $b$ by $l=n-N$. Name the former vertices $V_1,\ldots,V_N$ in order from $c$. Set $x=|b-V_N|$, $y=|c-V_1|$. These are fractions on the two middle supporting sides. The lengths of the two paths are $N-1+x+y$ and $l+1-x-y$.

The parts $ac$ and $bd$ of the exterior path sweep at least $\pi$ about $b$ and $c$ respectively. Their supporting edges are disjoint from the respective observers by the ordering and essentiality of $bc$. Each costs at least $A+g(s)$. Thus $a,c$ and $b,d$ cannot be on incident edges. For example, if $a,c$ were on incident sides then the short route through their common vertex would have to be the part $ac$ just considered, since neither of the other two hits can be on those sides. Its length would be at most two. Consequently the part $ad$ is supported on edges disjoint from both middle observers. On this part, from $a$ to $d$, take the first hit of the plane through $b$ perpendicular to the line and the last hit of the parallel plane through $c$. They occur in that order. The two outer pieces sweep at least $\pi/2$ about the respective centers, with a gap of length at least $s$. Thus $ad$ costs at least $2B+s$.

Projecting without splitting at $a,d$ gives a sweep of at least $3\pi/2$ from $c$ via $a$ to the first plane, and similarly from $b$ via $d$ to the second. With $G=3\pi/2-0.066$ we obtain

$$
N-1+x+y\ge G(1/T_x+1/T_y)+s
\ge 2GR+2.22((x-1/2)^2+(y-1/2)^2)+h .
$$

Completing two squares gives $N\ge 2GR+h-2/(4\cdot2.22)>8$. Thus $N\ge9$ and $l\le4$.

## 4. The direct arc needs four vertices

Suppose $l\le3$. Take a shortest essential prefix from $c$ to $q$ of the direct arc from $c$ to $b$. Write $p$ for its trisecant middle, so $p$ lies strictly between $c$ and $q$ on a line and $cp,pq$ are essential secants. The tail from $q$ to $b$ has length

$$
u\le 13-3A-2B-s=3.062-s<A
$$

by Section 3 and the prefix bound. Since the two arcs between $p$ and $q$ cost at least $A$ each, $p$ cannot lie on this tail, even in the limit. It lies on the exterior path. Put $\theta_b=\angle cbp$ and $\theta_c=\angle bcp$. These are well defined as $p$ stays away from $b$ by the strict tail bound and from $c$ by essentiality. The direct arc sweeps at least $\pi+\theta_b+\theta_c$ about $p$, since after the prefix the angle from the ray $pq$ to $pb$ is $\pi-\angle cpb=\theta_b+\theta_c$. This includes the collinear case. We use this sweep only in the first two cases below.

### 4.1. The middle $p$ lies between $c$ and $a$ along the exterior path

The part $cp$ costs at least $A$. The part from $p$ to $a$ sweeps at least $\pi-\theta_b$ about $b$, costing at least $A-R\theta_b$ by (1). The direct arc costs at least $A+R(\theta_b+\theta_c)$. Indeed all edges of this arc are disjoint from the support of $p$, since one way from $p$ to this arc passes through the part $pc$ and the other through $db$, each of length at least $A>2$. Adding the parts $bd$ and $ad$ gives at least $4A+2B+s>13$.

### 4.2. The middle $p$ lies between $a$ and $d$

The path from $c$ via $a$ to $p$ sweeps at least $2\pi-\theta_b$ about $b$. The path from $b$ via $d$ to $p$ sweeps at least $2\pi-\theta_c$ about $c$. All required supports are disjoint by Section 3. For the direct arc about $p$, both ways from $p$ to that arc include a part of length at least $A$, as before. Applying (2) to the two exterior parts and (1) to the direct arc gives

$$
13\ge (5\pi-0.198)R+2g(s).
$$

The tangent at angle $0.8$ gives $s<1.2$. In the two exterior bounds now replace $R$ by $1/T_x$ and $1/T_y$ respectively. The derivative of the right side of (2) with respect to $\rho$ is at least $\pi-0.066-0.84$, since $\arccos(R/1.2)<0.84$. Thus (1) and the sum of two squares give, for $t=1-x-y$,

$$
13\ge (5\pi-0.198)R+2g(s)+0.53t^2. \tag{4}
$$

The direct arc has length at most $3+t$, so $\theta_b+\theta_c\le T(3+t)+0.066-\pi$. The product of the two endpoint radii about $p$ is at least $h_xh_y\ge 1/2+t^2/4$, by convexity of $\log\sqrt{1/2+v^2}$ on $[-1/2,1/2]$. By the cosine law,

$$
s\ge f(t)=\sqrt{2+t^2}\cos\left(\frac{T(3+t)+0.066-\pi}{2}\right).
$$

Here the cosine argument $v$ is in $[0,\pi/2)$, since the sweep is possible and $t\le1$. The logarithmic derivative $t/(2+t^2)-(T/2)\tan v$ is negative. This is immediate for $t\le0$. For $0<t\le1$ use $\tan v\ge v$ and $1/2-T^2/4<T(3T+0.066-\pi)/4$.

On the ranges $t\le0.5$, $0.5\le t\le0.8$, $0.8\le t\le1$, this gives $s>1.22,1.12,1.03$ respectively. Substitution in (4), using $g(s)\ge s\sin(0.8)-0.8R$ and $t^2\ge0,0.25,0.64$ respectively, contradicts (4) in all three ranges.

### 4.3. The middle $p$ lies between $b$ and $d$

Put $d_0=|q-p|\ge h$. The prefix $cq$ costs at least $A+g(d_0)$ by (2). Write $A+D$ for the length from $q$ via $b$ to $p$. By essentiality of $qp$ and Section 2,

$$
D\ge\max(0,\sqrt2-d_0),\qquad
D\ge 1.08\ \text{if }d_0\le1,\qquad
D\ge 0.87\ \text{if }d_0\le1.15.
$$

For the last two bounds it suffices to consider $D\le1.08$ and use (3). The part from $p$ to $d$ sweeps at least $\pi-\theta_c$ about $c$. Adding $da$ and $ac$ gives

$$
s+g(d_0)+D-R\theta_c\le 13-4A-2B=0.564. \tag{5}
$$

Since the direct arc has length at most $4-x-y$, we have $u\le1.502-x-y-g(d_0)$. In the triangle $cbq$, the angle at $c$ equals $\theta_c$, with $|c-q|\ge h+d_0$ and $|b-q|\le u$.

- If $d_0\le1$, the two radii are at least $\sqrt2,h$ and the opposite chord is at most $1.502$. The cosine-law observation of Section 2 gives $\theta_c<1.46$ using this largest chord and the two minimum radii. Thus $h+1.08-1.46R>0.564$ contradicts (5).
- If $1\le d_0\le1.15$, the ball about $q$ of radius $1.502$ gives $\theta_c\le\arcsin(1.502/(1+h))<1.09$, and $h+0.87-1.09R>0.564$.
- If $d_0\ge1.15$, the Lipschitz and monotonicity bounds on $g$ give $g(d_0)+D\ge g(\sqrt2)>0.37$, using the tangent at angle $0.96$. Also $g(d_0)>0.17$ by the tangent at $0.8$. Hence $\theta_c\le\arcsin(1.332/(h+1.15))<0.81$. If $s\ge0.86$, then $0.86+0.37-0.81R>0.564$. Otherwise $s^2\ge1/2+(x-1/2)^2+(y-1/2)^2$ gives $x+y\ge1-\sqrt{2s^2-1}>0.30$. Now $\theta_c\le\arcsin(1.032/(h+1.15))<0.60$, and $h+0.37-0.60R>0.564$.

These contradictions prove $l\ge4$. Hence the only case left is $n=13$, $N=9$, $l=4$.

## 5. Clipping the direct arc and bounding the two fourth vertices

### 5.1. A restriction on the central sides

Write $B_1=V_9,\ C_0=V_1$. Let $B_0,C_1$ be the respective other ends of the sides through $b,c$. Thus $b=xB_0+(1-x)B_1$ and $c=yC_1+(1-y)C_0$. Move $b,c$ toward $B_0,C_1$ by increasing $x,y$ to $X,Y$ in $[0,1]$. Call the resulting points $b',c'$ and put

$$
\Delta(X,Y)=|b'-c'|^2-1+X(1-X)+Y(1-Y),\qquad \Delta=\Delta(x,y).
$$

This is the bilinear interpolation of the four nonnegative excesses of squared vertex distances above one. Consequently $\Delta\ge0$ and $xy\Delta(X,Y)\le XY\Delta$ by comparing each of the four weights.

At a borderline-essential transition of the remaining direct arc, Section 1 gives a middle point on the chord, with both subsecants essential. Its distances from the two ends are at least $h_X,h_Y$ respectively. Hence

$$
\Delta(X,Y)\ge 1/2+2h_Xh_Y\ge2XY, \tag{6}
$$

since $h_X^2-3X^2/4=3/4-X+X^2/4\ge0$, and similarly for $Y$. To justify this use of a transition, perform the sliding on each approximant with its own initial fractions. If the final arc is inessential, a continuous path of arcs from the essential initial arc to it meets the boundary of the essential set. The arcs remain off the diagonal because three complete edges remain between $C_1$ and $B_0$. Take a convergent subsequence of the boundary parameters and trisecant middles and use the distance estimates in the limit.

At full clipping either such a transition occurred, or the remaining three-edge arc is essential on a subsequence, giving $\Delta(1,1)\ge(5/3)^2-1=16/9$ by Section 2. Transferring back by the weight inequality gives

$$
\Delta\ge16xy/9. \tag{7}
$$

There is also a one-sided implication

$$
\Delta<x(1/2+\sqrt3\,h_y)\quad\Longrightarrow\quad
\Delta(1,y)\ge16y/9. \tag{8}
$$

Indeed the hypothesis requires $x>0$. Sliding only $b$ cannot lose essentiality on infinitely many approximants, since any limiting transition would give $\Delta(X,y)\ge X(1/2+\sqrt3\,h_y)$ by (6), whereas $x\Delta(X,y)\le X\Delta$. Now clip the other end from $(1,y)$ as in (7). The symmetrical implication holds with $x,y$ interchanged. When a right side in (7) or (8) vanishes the conclusion is already true by nonnegativity.

### 5.2. Where the outer hits occur

The point $a$ occurs on one of the two whole edges from $V_2$ to $V_4$. The path to $V_2$ has length $y+1\le2<A$. If the path from $c$ to $a$ has length at least $3+y$, then Section 3 gives

$$
8+x+y\ge 3+y+2B+s+A+g(s),\qquad s+g(s)\le x+0.058.
$$

For $x\le9/16$ this contradicts $s\ge h$. For $x\ge9/16$, (7) gives

$$
s^2\ge1-x+x^2+y^2+(16x/9-1)y\ge ((1+x)/2)^2.
$$

Thus $s+g(s)-x\ge g(1)>0.058$ by monotonicity and the 1-Lipschitz bound, using the tangent at $0.6$. This is again impossible. Likewise $d$ occurs on one of the two whole edges from $V_8$ to $V_6$.

### 5.3. Tilt and radial excess

Write $e=(c-b)/s$, $v=B_1-B_0$, $w=v\cdot e$, $f=(1-x)(1-2x)$ and $\delta=\Delta(1,y)-\Delta$. Expansion gives

$$
2(1-x)sw=\delta-f.
$$

We have two ways to bound $\delta$ below. When (8) applies, use $\delta\ge16y/9-\Delta$. Also, for a threshold $\eta\in(0,1)$, if $\Delta(0,y)\le\eta$, $x>0$ and $\Delta>\eta$, use

$$
\delta=\frac{1-x}{x}(\Delta-\Delta(0,y))\ge\frac{1-x}{x}(\Delta-\eta). \tag{9}
$$

The alternative $\Delta(0,y)\ge\eta$ will sharpen the angular estimate at the opposite end of the path. In fact $|V_9-c|^2=r_y^2+\Delta(0,y)$. Similarly $|V_1-b|^2=r_x^2+\Delta(x,0)$.

For each vertex $Z$ from $V_1$ to $V_4$ call $|Z-b|^2-r_x^2\ge0$ its excess. Write $a=b-De=(1-\lambda)U+\lambda V$ on the crossing edge, with $D>0$. Suppose we have a positive lower bound $t$ on $(\delta-f)/s$. Since $|a-B_0|^2\ge1-\lambda(1-\lambda)$ and $a-B_0=(1-x)v-De$,

$$
\begin{aligned}
(1-\lambda)|U-b|^2+\lambda |V-b|^2
&=D^2+\lambda(1-\lambda)\\
&\ge 1-(1-x)^2+Dt\\
&=r_x^2+Dt-f.
\end{aligned} \tag{10}
$$

Consequently, if $j$ is a lower bound on the weighted average excess of $U,V$, then $D\ge\sqrt{h_x^2+j}$, and

$$
j_{\rm new}=\min(1,\max(0,t\sqrt{h_x^2+j}-f))
$$

is also a lower bound. Start at $j=0$, keeping this trivial value whenever no positive $t$ is available. At least one endpoint of the crossing edge has excess at least $j$.

### 5.4. Viewing the second vertex from two points

Write $E=|V_2-b|^2-r_x^2$ and $\beta=\angle cbV_2$. For any $0\le J\le1$, the angle at $b$ of a whole edge with at least one endpoint of excess at least $J$ is at most $F(J)$, where

$$
\cos F(J)=\frac{2r_x^2+J-1}{2r_x\sqrt{r_x^2+J}}.
$$

This uses the cosine-law observation of Section 2. In particular $F(0)=T_x$. For the partial edge from $c$ to $V_1$ the initial radius is $s$, the final radius is at least $r_x$, and the step length is $y$. Thus its angle is at most

$$
H=\begin{cases}
\arccos((s^2+r_x^2-y^2)/(2sr_x))&s^2\le r_x^2+y^2,\\
\arcsin(y/s)&s^2>r_x^2+y^2.
\end{cases}
$$

This follows by minimizing the cosine over the final radius. The two bounds give

$$
\beta\le H+F(\min(1,\max(E,\Delta(x,0)))). \tag{11}
$$

For $y\le1/2$, $x<1$ there is another estimate. View the same two steps from $B_1$. Since $|V_1-B_1|\ge1$, the initial angle is at most $\arcsin y$. The next one is at most $\pi/3$. The sum is at most $\pi/2$, and the two terminal radii are at least $r_y$ and $1$. Therefore

$$
(c-B_1)\cdot(V_2-B_1)\ge P=\tfrac12r_y(\sqrt{1-y^2}-\sqrt3\,y).
$$

By expanding $|V_2-B_0|^2\ge1$ we have $(V_2-b)\cdot v\ge(2x-1)/2-E/(2(1-x))$. Translate the preceding dot product by adding $xv$ to each vector, and use $2(1-x)sw=\delta-f$. This yields

$$
s\sqrt{r_x^2+E}\cos\beta
=(c-b)\cdot(V_2-b)
\ge P+\frac{x}{2(1-x)}\big(\delta-2(1-x)^2-E\big). \tag{12}
$$

### 5.5. The incompatible separation

The last two steps from $V_2$ to $V_4$ together sweep about $b$ at most

$$
\gamma=T_x+F(\min(1,\max(E,j))).
$$

Indeed one step is on the crossing edge and one is incident to $V_2$, possibly the same step. Use just the larger of the two improvements. Replace the projected path from $c$ to $V_2$ by a shortest spherical arc. This preserves the subsequent visit to the ray $-e$ at $a$. Hence for an upper bound $W$ on $\beta+\gamma$ formed by adding the two angular bounds, $W\ge\pi$, and the final angle between $-e$ and $V_4-b$ is at most $W-\pi$. We may take $W\le2\pi$. Whenever $K=\cos(W-\pi)\ge0$, we obtain

$$
(V_4-b)\cdot e\le-r_xK.
$$

Apply the same calculation from $b$ to $V_6$ about $c$ with interchanged parameters, and denote the corresponding bound by $K'$. Section 6 verifies that whenever both angles can reach $\pi$, the above bounds give

$$
K,K'\ge0,\qquad s+r_xK+r_yK'>2. \tag{13}
$$

This contradicts $2\ge|V_6-V_4|\ge(V_6-V_4)\cdot e\ge s+r_xK+r_yK'$. The first inequality uses the two remaining edges $V_4V_5,V_5V_6$.

## 6. Exact verification of (13)

The [primary checker](cover.py) is a finite integer proof of the remaining inequality. We give the details of the enclosure here so that the three-dimensional computation can also be reproduced in other ways.

### 6.1. Parameters and alternatives

Cover the closed box

$$
0\le x,y\le1,\qquad 0\le z=\Delta-16xy/9\le10.
$$

The lower bound is (7). Section 3 and the essential direct arc give $s\le13-3A-2B=3.062$, so the upper bound is ample. The two quantities to reconstruct are

$$
\Delta=16xy/9+z,\qquad s^2=r_x^2+r_y^2-1+\Delta.
$$

Use the exact interval extrema of each quadratic $r_x^2,r_y^2$, adding the separate ranges in these expressions with outward rounding. Write $S,U$ for the lower and upper bounds on $s^2$.

For each of $\Delta(0,y)$ and $\Delta(x,0)$ consider both possibilities, at most or at least $\eta$. The primary checker takes $\eta=\lfloor Q/10\rfloor/Q$ for $Q=2^{34}$. The names `low` and `high` refer respectively to the first quantity being small and the second being large. Under interchange of ends the two Boolean values become the negations of the second and first, respectively. The four cases cover equality as well. At either end use the five iterations of (10), with $f$ bounded above at an interval endpoint by convexity. For a lower bound on $t$ use only strictly positive lower numerators divided by an upper bound on $s$, checking the hypotheses of (8) or (9) on the entire box. A failed test simply forgoes that estimate.

At each end separately split the excess $E$ at

$$
\lfloor Q/25\rfloor/Q,\quad \lfloor Q/12\rfloor/Q,\quad \lfloor Q/7\rfloor/Q.
$$

The final interval is unbounded. Its upper sentinel in the code disables (12), and no finite upper bound on $E$ is used in that interval. In each interval $[L,M]$ use $L$ for the excess in (11) and in $\gamma$. To use (12) require $y\le1/2$, $x<1$ and (8) throughout the box, and $M$ finite. In the numerator use the smallest $r_y$, largest $y$, lower bound $16y/9-\Delta$ for $\delta$, upper bound on $(1-x)^2$ and $M$ for $E$. Multiply the resulting parenthesis by the lower or upper bound on $x/(2(1-x))$ according as the parenthesis is nonnegative or negative. Use an upper denominator for a nonnegative result and a lower denominator for a negative one. This gives a second lower bound on $\cos\beta$.

### 6.2. Enclosing the angles

All elementary angles $H,T_x,F(J)$ are in $[0,\pi/2]$. Lowering $r_x^2$ and $J\in[0,1]$ decreases the cosine bound for $F(J)$ by differentiation. For $H$ use a lower bound $r$ on $r_x^2$ and an upper bound $u$ on $y^2$. This relaxes the lower radius and enlarges the permitted chord. In the cosine formula the minimum over $p=s^2\in[S,U]$ occurs at $r-u$ clamped to the interval. Indeed $(p+r-u)/(2\sqrt{pr})$ decreases up to $r-u$ and then increases, and the tangent branch $\sqrt{1-u/p}$ continues increasing past $r+u$. The numerators are nonnegative since $p\ge1/2$, $r\ge3/4$ and $u\le1$.

The routine `pair` takes lower cosine bounds $c,d$ for two elementary angles. It rounds down

$$
cd-\sqrt{1-c^2}\sqrt{1-d^2}
$$

to get a lower cosine for their sum, using upper bounds on both square roots. Clip from below at $-1$. For the first pair improve this by taking the maximum with the estimate from (12), if available. Denote the two resulting cosines by $i,k$. Thus an upper bound on the angle sum is $W=\arccos i+\arccos k$. If $i+k>0$ then $W<\pi$, impossible. Otherwise $W\in[\pi,2\pi]$ and $-\cos W$ decreases there. A lower bound on $K$ is obtained by rounding down

$$
\sqrt{1-i^2}\sqrt{1-k^2}-ik
$$

using **lower** bounds on both square roots. Require nonnegativity before multiplying by a lower bound on $r_x$. Take the worst of the possible $E$ intervals independently at each end. A box passes if for each Boolean case one end is impossible or the resulting lower bound on the sum in (13) strictly exceeds two.

The code represents each real by an integer divided by $Q$. For a nonnegative scaled integer $a$, the scaled square root is bracketed by $\lfloor\sqrt{Qa}\rfloor$ and the next integer. Products and quotients use floor division, with ceiling or explicit upward allowances for upper bounds. All integers have unbounded precision. For example the upper bound on $s^2$ adds two units of the last place for the two floored quadratic terms. The initial box is repeatedly cut along a longest side into two closed boxes covering the parent. By symmetry the primary checker discards boxes strictly in $x>y$. An unresolved box at the resource limit is a failure. The successful run uses 41,161 cuts, with 40,559 separation leaves and 603 symmetry leaves at maximum depth 41. This proves (13) and completes the argument.

### 6.3. Reproduction

Use Python 3.10 or newer with the standard library and assertions enabled. Run from this directory.

```sh
python3 -IB constants.py
python3 -IB cover.py
python3 -IB recheck.py
```

[constants.py](constants.py) checks the scalar comparisons with fractions, Taylor bounds for sine and cosine and integer square roots. The series terminate after the alternating terms are decreasing. The partial-edge check uses the tangent to $\tan$ at $0.368$ as a lower bound on $\tan(1.2309z/\sqrt2+0.033)$, checking the resulting affine inequality at $z=0,0.708$. Printed margins are diagnostic only.

[recheck.py](recheck.py) is a separate implementation using rational arithmetic, square roots bracketed to $10^{-10}$, no symmetry reduction, $\eta=1/10$ and a different subdivision rule. For (10), if $th_x>f$, the quadratic $D^2-tD-h_x^2+f$ is negative at $h_x$. Since $D\ge h_x$ and the quadratic must be nonnegative at $D$, the larger root gives a direct lower bound. The checker uses lower $h_x,t$ and upper $f$ in that argument. It first tries all $E\ge0$ together, then uses a finer set of intervals if needed.

The second calculation used 38,720 cuts and 38,721 leaves at maximum depth 33. The [recorded output](checks.txt) is included for comparison. Both checkers are automated calculations of the geometric inequalities. The topological and analytic reductions above require mathematical review.

## Attribution and status

This argument addresses [A. Klotz's proposal for 22h](https://github.com/teorth/optimizationproblems/pull/1722), in the normalization where consecutive centers are exactly one apart and all centers are at least one apart. The earlier trefoil bounds are 11 and 15, as recorded in [H. Maehara, Theorem 8 and Table 1](https://doi.org/10.1007/s00373-007-0702-7). The 14-vertex near-example reported by [A. Klotz](https://arxiv.org/abs/2608.19441) has a smaller minimum separation. The proof above leaves the existence of an admissible 14-vertex trefoil open.

Andrew Adams Schoen directed the investigation and authorized submission. OpenAI Codex developed the argument and both programs for the final comparison, carried out the automated checks and prepared this text. Gemini suggested preliminary local geometric ideas including barycentric variance. Grok Bot studied numerical configurations separately. No numerical optimizer or assumed contact pattern enters the proof. No human verification or third-party confirmation of this new bound is claimed.

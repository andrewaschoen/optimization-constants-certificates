# A larger gain by subdividing a shared edge once

**Theorem.** Let $s_G$ denote the mean accepted saving in Gupta's planar unit-intensity rule. Then
$$
 C_{112a}\le C_{109a}-s_G-1.5\cdot10^{-7}.
$$
The input pair $C_{109a}\le0.656894,\ s_G\ge0.0072697$ gives $C_{112a}\le0.64962415$, conditionally on the two upstream certificates. [STAR.md](STAR.md) gives a separate strictly improving example with whole, undivided edges and no new candidate family. The estimates are not added here.

## 1. A symmetric four-point event

Use the corner definitions in [SOURCES.md](SOURCES.md) and the gain formula in [STAR.md](STAR.md). Work in a unit-intensity planar Poisson process. All distance ties are null. Write an ordered path as $A,B,C,D$, with successive lengths $ar,br,dr$, where $r$ is their maximum. Let $m=\min(a,b,d)$. Require

* $m\ge 4/5$.
* $A,D$ lie on opposite sides of the line $BC$. Both inner angles $\theta=\angle ABC,\ \phi=\angle BCD$ are between $\alpha(m)=\arccos(m/2)$ and $75^\circ$.
* The union of the four discs of radius $r$ centered at these points contains no further Poisson point. Write $U$ for its area in units of $r^2$.

An endpoint convention on the angle interval is immaterial. Each two-edge chord is longer than either of the corresponding legs, since $\cos\theta,\cos\phi\le m/2$. Also
$$
 |AD|^2/r^2=b^2+(a^2-2ab\cos\theta)+(d^2-2bd\cos\phi)+2ad\cos(\theta-\phi)>1.
$$
Indeed both parentheses are nonnegative, and adding either to $b^2$ gives at least the square of the corresponding outer leg. The endpoints A and D point to B and C as nearest neighbors. If $BC$ is not the longest leg, at least one of B and C points along it, so both corners are eligible by the nearest-neighbor rule. If it is the longest, the two mutual pairs both propose across it. The three edges are forced in either case. In particular the four-point MST is the path and is unique up to reversal.

At scale $r$ these vertices form a whole four-point component of the graph of edges of length at most $r$, almost surely. Any two such components at different scales are nested or disjoint. Equal cardinalities and uniqueness of the four-point MST therefore give a disjoint collection of vertex sets when reversals are identified. For the area we will use
$$
 \pi\le U\le\pi+2(a+b+d)\le\pi+6.
$$
Sweeping a unit disc along each successive segment adds at most twice that segment's length.

## 2. Which outside edges can matter

Reverse names if necessary so that the corner at B has the smaller gain. Ties can be broken by a deterministic ordering because both tied corners are rejected by strict dominance. Put $k=1-\sqrt3/2$. Each gain exceeds k times either of its own legs, since
$$
 g(u,v,75^\circ)\ge \max(u,v)g(.8,1,75^\circ)> k\max(u,v)
$$
for leg ratios at least .8, by monotonicity and homogeneity. More precisely, in the following we use $g_B> k\max(a,b)r$ and $g_C>k\max(b,d)r$.

Call a path spoiled if there is an exterior point $Z$ with nearest neighbor $P$ and with $\angle ZPQ<90^\circ$ for one of
$$
 (P,Q)=(A,B),\ (B,A),\ (B,C).
$$
For an unspoiled path, no Gupta-accepted corner uses $AB$, and if any accepted corner uses $BC$, it has apex C. To see this, a different eligible pair using a protected edge at a listed apex must go to an exterior point, by the tree property. It cannot be a proposal at B since A and C are both within $r$. At A a proposal with an outside point would need mutuality with B, and the disc about B would then contain C as well. The apex already has an internal nearest neighbor, so an exterior edge of the remaining type must point inward. At an angle at least $90^\circ$ a corner with protected length $l$ and other length $t$ has gain at most $kl$, since its Fermat length is at least $t+(\sqrt3/2)l$ for a positive corner. Hence it cannot defeat the B corner. That corner itself loses to or ties the C corner.

For each listed ordered pair, put $t=|PZ|/r\ge1$. Nearest-neighbor separation requires
$$
 \arccos(1/(2t))\le\angle ZPQ<\pi/2.
$$
Only **one** of the two possible signs of this angle can occur. At B, on the side toward the other internal neighbor the direction is within 30 degrees of that neighbor, precluding an inward nearest-neighbor edge. At A, measure the direction $\eta\in[60^\circ,90^\circ]$ from AB toward C. The projection of $(C-A)/r$ on this direction is
$$
 (a-b\cos\theta)\cos\eta+b\sin\theta\sin\eta\ \ge b\sin\theta.
$$
Indeed the minimum of the positive sinusoid on the interval is at an endpoint, and $a-b\cos\theta\ge .3 b>(2-\sqrt3)b\sin\theta$. Moreover
$$
 |AC|^2/r^2\le1+b^2-b/2<\sqrt3 b\le2t b\sin\theta.
$$
The first inequality uses $\cos75^\circ>1/4$ and monotonicity in $a$, and the strict inequality follows by convexity on $[.8,1]$. Thus Z is closer to C than to A on that side. In all, the available angular measure summed over the three tests is at most
$$
 3\arcsin(1/(2t))\le \pi/(2t)
$$
by convexity of arcsine on $[0,1/2]$.

## 3. An edge-disjoint network improvement

On an unspoiled path with $BC$ unclaimed, simply add the B corner. Otherwise write the accepted C corner as $BC,CX$, possibly with X outside the path. Replace this accepted tripod and the intact edge AB with two tripods on $A,B,M$ and $M,C,X$, where $M$ is a quarter of the way from B to C. In the underlying tree this is a single replacement of $AB,BC,CX$. Subdividing BC once gives lengths $br/4$ and $3br/4$, which are disjoint in their interiors and sum to the original length. All four terminals stay connected. The new angles at B and C remain in $[60^\circ,120^\circ)$, so the Fermat formula holds for both triples even after subdivision.

No other path can require the same accepted corner. Its second edge CX, if external, cannot be an internal edge of another four-point set since C already lies in this one. Each path uses one free edge AB and at most one previously accepted pair, or two free edges. All previously accepted pairs omitted from these operations are left intact. Thus no edge has a second charge.

Normalize by $br$. The extra tripod saves at least $g(.8,1/4,\theta)$. The old C corner has legs 1 and $v\ge.8$. Write its Simpson length as $S=|e+vf|$ where $e,f$ are unit vectors at angle $120^\circ-\angle BCX$. Then $S\ge\sqrt{1+.8+.8^2}>1.5$. The angle between $e$ and $e+vf$ is at most 30 degrees, since for $\psi=\angle BCX$ the corresponding tangent bound reduces to $2v\cos\psi\le1$, the MST opposite-side inequality. Shortening the unit leg by 1/4 costs no more than
$$
 1/4+\sqrt{S^2-(\sqrt3/4)S+1/16}-S
 \le 1/4+\sqrt{(3/2)^2-3\sqrt3/8+1/16}-3/2<.0396.
$$
The middle expression decreases with S. The other tripod gives $g(.8,1/4,75^\circ)>.0572$. For $60^\circ\le\theta\le75^\circ$, differentiation gives $-\partial_\theta g(.8,1/4,\theta)\ge(.8/4)\sin45^\circ/1.05>.134$ in radians. Hence a common lower bound for the extra saving in both cases is
$$
 mr\,\left(.0175+.134\,(5\pi/12-\max(\theta,\phi))\right).
 \tag{1}
$$
When BC is free this is immediate from the full B gain.

## 4. Scale-integrated probability bound

For fixed normalized shape, let $p=7/2$. The positional Jacobian includes $r^5\,dr$ and (1) supplies one more power of $r$. The void-weighted scale integral is
$$
 I(U)=\int_0^\infty r^6 e^{-Ur^2}\,dr=\frac{15\sqrt\pi}{16U^{7/2}}.
$$
For an additional spoiling point at normalized distance t, the four empty discs and its own empty disc have union area at least $\max(U,\pi t^2)r^2$. Any impossibility from other named points can only reduce the integral. Mecke and the angular bound above therefore bound the spoiled fraction of **this weighted scale integral**, by a union bound, by
$$
 \frac{p\pi}{2U}\int_1^\infty
 \left(\frac{U}{\max(U,\pi t^2)}\right)^{p+1}dt
 =\frac7{4h^2}(9h/8-1),\qquad h=\sqrt{U/\pi}.
$$
The extra area element was $r^2t\,dt$ times the angular measure. This is not a conditional independence assertion. The expression increases up to $h=16/9$, and $h\le\sqrt{1+6/\pi}<1.707$ gives a spoiled fraction less than .554. Thus at least .446 of the weighted contribution survives.

## 5. Shape integration and the limit

Anchor one endpoint per ordered path, use successive edge vectors, and divide by two for reversal. There are three choices of longest edge, a free rotation and two opposite-side choices. The two remaining lengths $x,y\in[.8,1]$ give $xy\,dx\,dy$. Both angle intervals have width
$$
 W(m)=\arcsin(m/2)-\pi/12\ge w(m):=m/2-.252>0
$$
by the cubic lower bound for arcsine. The double integral of the smaller angular deficit from 75 degrees over this square is $W^3/3$. Integrating first over the larger of $x,y$ therefore gives the lower bound
$$
 \underbrace{6\pi\,(.446)\frac{15\sqrt\pi}{16(\pi+6)^{7/2}}}_{> .006}
 \int_{.8}^1 m^2(1-m^2)
       \left(.0175 w(m)^2+\frac{.134}3w(m)^3\right)dm
 > 1.5\cdot10^{-7}.
 \tag{2}
$$
The two factors are checked separately in [check_path.py](check_path.py).

Use whole-plane accepted corners whose triples lie inside a finite square. Perform the above operation for every unspoiled path entirely inside it. Every needed nearest-neighbor or proposal certificate survives deletion of unnamed points. If an accepted C corner reaches outside the square it was discarded, so BC is free and the full B gain suffices. The restriction creates no new selected competitors. For each fixed tuple the relative area of its allowed translations tends to one, and nonnegative integrals give the lower bound in the limit by Fatou. The expected lengths per unit area tend to the given constants. This yields the theorem, without assuming stabilization of the finite-domain selection rule.

# Larger whole-edge improvement inside the original candidate family

The two events below can be combined. They do not require subdivision. Their thresholds and angular tests use [PATH.md](PATH.md), Sections 1, 2 and 4.

**Common conventions.** Work with five vertices, the maximum of four tree-edge lengths $r$, lengths normalized to $[m,1]$ with minimum $m\ge.8$, and no other point within $r$ of any of the five. Each specified angle lies in $(\alpha(m),75^\circ)$, where $\alpha(m)=\arccos(m/2)$. A required internal corner beats any competitor of angle at least $90^\circ$ sharing a leg, since its gain exceeds $.135$ times either incident length. In fact $g(.8,1,75^\circ)>.135$, and $1-\sqrt3/2<.134$.

For an ordered protected edge PQ, where P is the potential competitor's apex, any dangerous incoming edge ZP at distance $tr$ has angle from PQ in $[\arccos(1/(2t)),90^\circ)$, as in PATH. An adjacent interior neighbor at P on a particular side, at one of the specified angles, excludes that side. Likewise, a neighbor at Q on a particular side at such an angle excludes that side for an incoming edge to P, by the endpoint projection argument in PATH. A signed interval contributes at most $\pi/(6t)$. The protection argument applies when the proposed corner at P with an outside leg is impossible. In both events below every non-leaf has two neighbors within $r$, and every leaf's neighbor has another neighbor within $r$. Thus even at a mutual leaf no outside proposal is possible.

For a faithful bounded test one need only screen outside distances $t\le128$. At $t\ge128$ the envelope in [STAR](STAR.md) for a leg $l\le1$ is at most
$$
 l\left(1-\sqrt3/2+\frac1{4(128+\sqrt{128^2-1/4})}\right)<.135l .
$$
We may bound the lost integral by continuing the angular tests to infinity. For k signed intervals, the same weighted Mecke union bound as in PATH now uses $p=9/2$, $U\le\pi+8$ and $h=\sqrt{U/\pi}$. The spoiled fraction is at most
$$
 \frac{3k}{4h^2}(11h/10-1)\le \frac{363k}{1600},
$$
by completing the square in $1/h$. The surviving fractions for k = 2 and 4 are at least .54625 and .0925 respectively. This argument is uniform in the fixed normalized shape.

## I. Four spokes, two open sectors

Require four incoming spokes of lengths $a,b,c,d$ in counterclockwise order starting after the unique largest gap, with the three small angles strictly increasing. Require $a>c,\ b>d$. Also allow this same description in clockwise order. The two senses cannot both qualify. The closing gap lies in $[135^\circ,180^\circ]$. All leaves point to the center since each two-edge chord exceeds both legs, and the only positive internal candidates are the three consecutive pairs. Call their gains $G_1,G_2,G_3$. Then $G_1>G_2>G_3$ by comparing first the common leg and then the other leg and angle.

Gupta rejects the second and third corners. To add the third, only the third and fourth spokes need protection. At either end of the third spoke both signs are excluded by the second and fourth spokes. At either end of the fourth spoke one sign is excluded by the third. Thus k = 2. No original accepted corner can touch these two free edges on the unspoiled event. Add the third corner, for gain above $.135mr$. The first corner may be blocked elsewhere. Its eligibility alone ensures the second was rejected.

## II. Four successive steps, four open sectors

For a path A–B–C–D–E require successive lengths $1,b,c,d$, with $b>\max(c,d)$, successive angles strictly increasing, and consecutive turns alternating in sign. After fixing the first bearing at zero and choosing the first turn positive, the second and fourth bearings are in $[105^\circ,120^\circ]$, and the third in $[0,15^\circ]$. Each step therefore projects at least half its length along the 60 degree direction. Every chord of three or more steps is longer than $r$. Each two-step chord exceeds the two corresponding legs. All four path edges are nearest-neighbor edges. In particular B points to C, C to D, and both endpoints point inward.

Again the three consecutive gains strictly decrease, since the first comparison has $1>c$ and the second $b>d$. The last corner can be added if its two edges are free. Both ends of each of CD and DE have at least one of the signed sectors excluded, giving k = 4. The first step is uniquely the longest, so the enumeration is unambiguous.

## III. Counting

For each fixed five-point set the indicated tree is its unique MST. The two types cannot coincide. Qualifying sets are disjoint, because they are whole connected components at their own radius. Thus perform every unspoiled addition and leave all original accepted corners intact. For a finite square keep only the additions and accepted triples completely inside. These changes require no assumptions on the selected rule at a boundary.

In both types, there are two senses and a free rotation. Angular ordering gives $W(m)^3/6$ where $W\ge w=m/2-.252$. The length Jacobian apart from scale has one normalized maximum and a product of the three other normalized lengths. For type I there are four choices of maximal spoke and a fraction $1/4$ remain by the two length comparisons, since the sum over choices and the bound used are permutation invariant. For type II there is one choice of maximal edge and a fraction $1/3$ remain. Integrating the two lengths above the minimum gives the density $3m(1-m^2)^2/4$ for type I and a third as much for type II. The scale integral is $105\sqrt\pi/(32U^{9/2})$. Therefore the two whole-edge events add more than
$$
 \frac{4\pi\cdot .135\cdot105\sqrt\pi}{32(\pi+8)^{9/2}}
 \frac{3}{4\cdot6}\left(.54625+\frac{.0925}3\right)
 \int_{.8}^1 m^2(1-m^2)^2 (m/2-.252)^3\,dm.
$$
See [check_five.py](check_five.py) for the exact comparison. In particular no rare unbounded empty annulus or knowledge of a global MST is required.

The exact lower expression exceeds $5.1\cdot10^{-10}$ per point. Taking $r<2$ makes the test uniformly local. The removed scale integral relative to its original value is at most $2^{9/2}e^{-2U}$ by halving the exponent. Here $U>4$, for instance the union includes the radius-one discs at both ends of a unit edge. The second disc adds more than 1 by the unit-disc overlap formula. Since $e>2.7$, this loss is below .009 of the original value. To keep the fixed-radius comparison simple, the same proof gives **more than $4\cdot10^{-10}$** at bounded radius, by replacing the two surviving fractions by .537 and .083. The normalization of the absolute bound is the one in PATH.

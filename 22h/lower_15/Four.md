# An essential four-step arc must have chord longer than 3/2

We work on the limiting fourteen-bead polygon with essentiality always taken along an infinite subsequence of the chosen generic approximants. The first part of this argument only uses distances.

## 1. Four distances are strictly shorter

Let $Q,X,Y,U,Z$ be a path of four unit steps, and $PE$ a disjoint unit edge. All seven vertices are at least one apart. Suppose the path contains two points on opposite rays about $p=(1-x)P+xE$, with $0\le x\le1$, and put $D=|QZ|^2\le9/4$. Then **all four squared distances from $Q,Z$ to $P,E$ are strictly below $D$**.

Suppose otherwise. Reverse the path or the supporting edge as necessary so $|ZP|^2\ge D$. Use $t_A=(A-P)\cdot(E-P)$ and $r_A$ for height and cylindrical radius about $PE$. The angular length of the four steps viewed on the sphere about $p$, plus the angular distance between the endpoints, is at least $2\pi$. Indeed the closed spherical path visits antipodes. Put $R_x^2=1-x+x^2$. Every squared radius about $p$ is at least $R_x^2$ by interpolation, and the final one is at least

$$
 (1-x)D+x^2.
$$

### A small spherical comparison

If any of the first four vertices has height outside $[0,1]$, one of its squared distances to $P,E$ exceeds two. Its squared radius about $p$ is therefore at least $R_x^2+\min(x,1-x)$. If $t_Z<0$, then $|ZE|^2>2$ so its own lower bound improves to $(1-x)D+x^2+x$.

There is a sixth case. If $t_Z\ge3/2$ then $|ZP|^2=|ZE|^2+2t_Z-1\ge3$, so $|Z-p|^2\ge R_x^2+2(1-x)$.

In each of these six cases the five angles sum to strictly less than $2\pi$. The [integer comparison](four/sphere.py) uses the same angle routine as [Three](Three.md). On a rectangle $a\le x\le b$, $l\le D\le h$, put

$$
 r=3/4+\operatorname{dist}(1/2,[a,b])^2,\qquad v=\max(r,(1-b)l+a^2).
$$

Start with the five lower squared radii $(r,r,r,r,v)$. For each of the first four comparisons add $\min(a,1-b)$ to the relevant entry. For the fifth add $a$ to the last entry. For the sixth replace the last entry by $\max(v,r+2(1-b))$. Sum the five upper angles $J$ between consecutive radii cyclically, with squared chord bound one for the first four steps and $h$ for closure. Every accepted rectangle passes all six strict comparisons. The cover starts on $[0,1]\times[1,9/4]$. It closes in 60 leaves at depth at most 9. The [second check](four/replay.py) uses the rational rotations and inverse angle test in Three and the alternative final bound $r+(1-b)(l-1)$. It takes 189 leaves at depth at most 16.

Consequently $Q,X,Y,U$ have heights in $[0,1]$ and cylindrical radii at least $\sqrt3/2$, and $0\le t_Z<3/2$. If $t_Z\le1$, its cylindrical radius is also at least $\sqrt3/2$. The [cylindrical comparison](Cylinder.md) now gives a closed projected angular path of length strictly below $2\pi$. The two opposite rays about $p$ project to antipodes since no projected step meets the origin. This is impossible.

## An end beyond the slab

Write $t_Z=1+\delta$, $0<\delta<1/2$, $r=r_Z$, $R=\sqrt3/2$, $\alpha=\arccos(1/3)$. In particular $r^2\ge1-\delta^2>3/4$. Put $d=r_Q$ and let $\gamma_{AB}$ be projected angular distance. Twice the projected dot product of $Q,Z$ satisfies

$$
 2rd\cos\gamma_{QZ}
 \ge |QP|^2-2(1+\delta)t_Q+
   \max(0,r^2+(1+\delta)^2-9/4)\ge-t_Q G,
$$

where

$$
 G=\max(0,\min(2\delta,5/4-r^2-\delta^2))\le1/4.
$$

Here $|QP|^2\ge 2t_Q$ and $0\le t_Q\le1$. For $r\ge6/5$ the closure is at most $\pi/2$, and $\gamma_{ZU}\le\arcsin(5/6)$ by the unit step. Adding $3\alpha$ gives less than $2\pi$. Hence take $R\le r\le6/5$.

We have the joint bound

$$
 \gamma_{QX}+\gamma_{QZ}\le\alpha+\pi/2+\arcsin\left(\frac{G}{2\sqrt3 r}\right).              \tag{1}
$$

For $R\le d\le1$ we have $t_Q/d\le(1-\sqrt{1-d^2})/d$, since $|QE|\ge1$. The right hand side is convex, for instance by writing it as $d/(1+\sqrt{1-d^2})$ and differentiating. Its secant from $R$ to 1 has slope below $7/2$ and starts at $1/\sqrt3$. For $d\ge1$ use $t_Q/d\le1$. Thus the increase of the arcsine correction to $\pi/2$ from its value in (1) is at most

$$
 \frac{7}{2}\frac{1/(8R)}{\sqrt{1-1/(64R^2)}}(\min(d,1)-R)<.52(\min(d,1)-R)
$$

when $d>R$. The step $QX$ costs at most

$$
 C(\min(d,1)),\qquad C(s)=\arccos\left(\frac{s^2-1/4}{\sqrt3s}\right).
$$

Its decrease from $C(R)=\alpha$ is at least $(\min(d,1)-R)/\sqrt3$ by differentiation. This proves (1), including equality of the lower radii.

Write $u=\min(1,r_U)$. The final step gives

$$
 \cos\gamma_{ZU}\ge \frac{r^2+\delta^2+2\delta\sqrt{1-u^2}}{2ru}.             \tag{2}
$$

Indeed for $r_U\le1$ use $1-t_U\ge\sqrt{1-r_U^2}$ in the squared distance. For $r_U\ge1$ use $t_U\le1$ and minimize the resulting cosine at $r_U=1$, valid since $r^2+\delta^2<2$. Also $\gamma_{YU}\le C(u)$. Define the nonnegative loss

$$
 L(u)=\arcsin(1/(2u))+\alpha/2-C(u).
$$

This is nondecreasing on $[R,1]$ with $L(R)=0$. After squaring the derivative comparison the necessary inequality is

$$
 (u^2+1/4)^2(4u^2-1)\ge 3u^2-(u^2-1/4)^2,
$$

equivalently $4u^2(u^2-3/4)(u^2+5/4)\ge0$.

When $\delta\le .09$, the correction in (1) is at most $\arcsin(.09/(\sqrt3 R))<.061$. By (2) and $r^2+\delta^2\ge\max(1,r^2)$ we have $\cos\gamma_{ZU}\ge1/(2u)$. Thus the whole projected variation including closure is at most $\pi+5\alpha/2+.061<2\pi$.

For $\delta\ge .09$, put $v=\max(0,1/r-1)$. By (2),

$$
 \cos\gamma_{ZU}\ge\frac{1}{2u}+v/2+.075\sqrt{1-u^2}.
$$

The arcsine correction in (1) is at most $.073+.08v$, using the derivative bound on the interval of arguments up to $1/(8\sqrt3 R)$. At $u\le.98$ the last term in the cosine estimate exceeds $.014$. At $u\ge.98$ use $L(u)\ge L(.98)>.011$. As arccos decreases with slope of magnitude at least one, the total projected variation is bounded above by

$$
 \pi+5\alpha/2+.073-.011<2\pi.
$$

All projected edges avoid the origin by their radius and length bounds. Opposite rays along the path are therefore impossible.

## 2. Transport of essential secants

Suppose the two points on opposite rays come with essential secants to $p$ on the approximants. The internal radii about $p$ are strictly below $3/2$. Otherwise two incident angles at most $\arcsin(2/3)$, two others at most $\alpha$, and closure at most $2\pi/3$ would sum to less than $2\pi$. The four strict cross-distance bounds in Section 1 give this for both endpoint radii as well.

Move a known essential secant from the path to $p$ along the whole path holding $p$ fixed. At every path vertex the bilinear excess is strictly below $9/4-1+1/4=3/2$, hence below that value on each edge. With a path endpoint fixed, moving $p$ to $P$ or $E$ is safe for the same reason. At a limiting transition the excess would be at least $3/2$ by the [transition argument](README.md). Hence all four cross secants are essential for sufficiently large indices along the subsequence. Each has limiting length strictly less than the original chord.

## 3. Descent in fourteen indices

Suppose an essential four-step vertex arc had chord at most $3/2$. Among the finitely many such arcs that occur essentially along an infinite subsequence of the fixed approximants, choose one of least limiting chord. Take its shortest essential prefix and the corresponding middle $p$ on each approximant. These give the antipodes and essential subsecants in Section 2. The whole supporting edge is disjoint from the four steps. In fact the prefix has length at least $A=2.498$ in the limit and the essential subsecant from its end to $p$ has cyclic length at least $A$. After subtracting the unused tail the complementary distance from the terminal vertex to $p$ is at least $2A-4=.996$. To make this **strictly above one**, use the stronger prefix bound from a vertex $(\pi-.033)/1.231>2.524$, since only one step is partial. Thus the complementary distance is at least $2.498+2.524-4=1.022$. At the start the full $A$ bound applies. These strict gaps also locate the support on the approximants.

Number the path $0,1,2,3,4$ and the support $j,j+1$ on the complementary arc. Each of the four cross secants in Section 2 is essential and strictly shorter. None can have cyclic index distance below four, by the essential length bound and the $5/3$ bound for an essential three-step arc. It follows that $j\ge8$ and $j+1\le10$. If $j=8$ the secant from 4 to 8 gives a shorter essential four-step arc. If $j=9$ use the secant from 10 to 0. Both contradict minimality.

## 4. Simultaneous clipping

For four direct vertices, sliding the middle hits towards $E,Q$ would give an essential four-step arc if the final distance were at most $3/2$ and no transition occurred. At slide fraction $t$ the distance is at most $(1-t)s+tL$ for target distance at most $L$. At a transition it is at least $\sqrt{2+((1-t)d+t)^2}$, where $d=x-y$ by the triangle inequality on $(1/\sqrt2,X-1/2)$ and $(1/\sqrt2,1/2-Y)$. A sufficient condition ruling out a transition for any $t$ is

$$
 3s<L(2+d)+\sqrt{2(3-L^2)}(1-d).
$$

Indeed set $u=t/(1-t)$ and use the supporting line with slope $L$ to $\sqrt{2(1+u)^2+(d+u)^2}$. Equivalently, resolve $(\sqrt2,d)+u(\sqrt2,1)$ along $(\sqrt2,1)$ and its perpendicular and use Cauchy. At $t=1$ use $L<\sqrt3$. For $P,F$ use $d=y-x$. For $E,F$ use $d=x+y-1$, adding the two height deviations instead. Here the three-step lower bound permits $L<5/3$ and hence a weak lower bound $5/3$ by a limit. In particular $s\le1.3$ forces both four-step lengths strictly greater than $3/2$ independently of $x,y$. For the three steps $s<1+(x+y)/3$ suffices to get $|EF|\ge5/3$.

For use on parameter boxes take only $\sqrt2\le L\le3/2$ for four steps or $\sqrt2\le L<5/3$ for three. In that range the right side is nondecreasing in $d$, so a lower endpoint may be used. If $s\le1.3$ the test at $L=3/2$ passes even at $d=-1$, and applies to the three-step chord as well. If just $s<\sqrt2$, a target at most $\sqrt2$ is impossible by strict convex interpolation before reaching the target and the $\sqrt3$ transition threshold at a pair of vertices. See [guard.py](four/guard.py) for checks on the loss at $.98$ and the uniform $1.3$ slide.

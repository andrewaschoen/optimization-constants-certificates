# 1. The volume identity and the local geometry

[Contents](README.md) · [Next](02-charges.md)

## 1.1. Normalization and lattice example

Let $T$ be the convex hull of the four sign vectors in $\mathbb R^3$ with product $+1$. Its volume is $8/3$. The difference body $T-T$ is

$$
 \{z:\ \|z\|_\infty\le 2,\quad \|z\|_1\le4\}.
$$

Indeed its vertices are all permutations of $(\pm2,\pm2,0)$, as can also be seen by truncating the eight corners of the cube. Thus for distinct centers $p,q$ the criterion for disjoint interiors is

$$
 \|p-q\|_\infty\ge2\quad\text{or}\quad\|p-q\|_1\ge4. \tag{1}
$$

The same test holds for the regular cuboctahedron $(T-T)/2$, whose volume is $8-8/6=20/3$. Hence its density for a given set of centers is $5/2$ times the tetrahedron density, up to a vanishing boundary error in finite balls.

For the lower bound take the lattice $(7I-\mathbf1\mathbf1^\top)\mathbb Z^3/3$ of determinant $196/27$. Put $S=\sum n_i$ for a nonzero integer vector $n$ and change sign to have $S\ge0$. The sum of the coordinates of the corresponding displacement is $4S/3$. If both tests failed, $S\le2$ and $|7n_i-S|<6$ for each $i$. Thus $n_i\in\{0,1\}$. A single one gives a coordinate equal to 2 and two ones give 1-norm 4. This proves admissibility and gives $(8/3)/(196/27)=18/49$.

## 1.2. Auxiliary cubes

For an arbitrary set $X$ satisfying (1), put $Q_p=p+(-1,1)^3$ at each center. Uniform separation implies local finiteness and countability. No point belongs to three cubes. Otherwise all three pairwise 1-distances would be at least 4. Their sum in each coordinate equals twice the range of that coordinate, strictly below 4. Summation gives a contradiction.

At $p=0$, a neighbor whose cube overlaps $Q_0$ has absolute coordinates $(2-a,2-b,2-c)$ with $a,b,c>0$ and $a+b+c\le2$. Its signs specify a corner. The overlap is a rectangular box at that corner with lengths $a,b,c$. At most one neighbor occurs per corner by the exclusion of triple coverage. A corner without such a neighbor is **vacant** and all its lengths are set to zero. Write

$$
 P=abc,\quad U=8/27,\quad D=4/27,\qquad W(p)=\sum_{\text{eight corners}}P .
$$

Every $P\le U$ by AM–GM. We will prove, locally at each center,

$$
 \boxed{\displaystyle W(p)-\sum_f G_f(p)/3\le40/27.} \tag{2}
$$

Here $f$ runs over the six signed coordinate faces. Integrate over each face the distance along the outward ray to the next open cube, truncated at $1/2$. Use zero if the ray starts in another cube and $1/2$ if it never meets one. This integral is $G_f$. Only sets of area zero require conventions for projected boundaries.

To see why (2) suffices, take a sequence of radii realizing a positive upper density $\delta$ for $T$. Write $N_R=\#(X\cap B_R)$, $H_R$ for the volume of $B_R$ left uncovered by the cubes divided by $N_R$, and $\langle\cdot\rangle_R$ for the average over these centers. Separation gives $O(R^2)$ points in any fixed-width boundary layer and $N_R$ is of order $R^3$ on this sequence. Inclusion-exclusion for the cubes gives

$$
 \frac{8}{3\delta}=8-\frac12\langle W\rangle_R+H_R+o(1).
$$

On almost every oriented coordinate line a positive gap can be charged only at the forward end of a component of the cube union. Two equal forward endpoints cannot coincide over positive area by (1). In each fixed direction the charged open segments have disjoint interiors and are uncovered. Applying Fubini in the six directions, allowing a boundary layer of bounded thickness, gives

$$
 \Big\langle\sum_fG_f\Big\rangle_R\le6H_R+o(1).
$$

Consequently (2) yields $8/(3\delta)\ge8-20/27=196/27$.

## 1.3. Arrivals and marks

Orient a face in the positive first direction. On this square the four projected rectangles of the incident corner overlaps have disjoint interiors, since a common interior would give triple coverage slightly inside the face. Their areas are $bc$ with $a$ axial. Every other cube that can reduce a gap below $1/2$ arrives from a center

$$
 (2+d,u',v'),\qquad 0\le d<1/2,\qquad u=|u'|<2,\quad v=|v'|<2 .
$$

Its footprint on the face has area $F=(2-u)(2-v)$. We call the face **active** if it admits such a candidate with $F>1$. Select one such candidate per active face, called the cap, and mark the matching corner, using either sign when an offset vanishes. Prefer a positive corner whenever any cap and choice of signs on the face allow one. Here and below positive means that the overlap volume is positive. Different faces may place marks at the same corner. For a cap,

$$
 r=u+v<2,\qquad u,v<3/2,\qquad u+d,v+d<2.
$$

The first inequality follows from $F\le (2-r/2)^2$.

At a positive incident corner choose the transverse coordinate signs to agree with the corner. Write $U',V'$ for the offsets in those signs. The distances to the cap from the corner neighbor are

$$
 a+d,\quad |2-b-U'|,\quad |2-c-V'| .
$$

An axial escape means $a+d\ge2$ and entails $b+c\le d$. A transverse escape means $b\le -U'$ or $c\le -V'$. Otherwise all three distances are below two. A reversal $b+U'>2$ would require $a+d\ge4-b-U'$ by (1), contradicting $a+b\le2$ and $U'+d<2$. The same applies to $c$. Hence without escape

$$
 a+d\ge b+c+U'+V'. \tag{3}
$$

At a mark there is no transverse escape. Thus $s=b+c\le d$ or $a\ge s+r-d$, and in all cases $s\le1+(d-\min(r,1))/2\le5/4$. A comparison with one away sign and one toward sign will be called mixed. For example, if $U'=-u,V'=v$, the alternatives are $a+d\ge2$, $b\le u$ or $a\ge b+c+v-u-d$.

## 1.4. Gap available to a cap

Put $g_f=G_f/3$. Then

$$
 3g_f\ge d\left[F-\max\{d^2,(1-r/2+d/2)^2\}-d^2\right].\tag{4}
$$

Indeed a corner projection common to the cap and original face costs area at most $d^2/4$ in an axial escape. Otherwise common positive area excludes transverse escape. By (3) the common widths $B=b+\min(U',0)$ and $C=c+\min(V',0)$ satisfy $2(B+C)+r=2(b+c)+U'+V'\le2+d$ by $a+b+c\le2$. Sum the resulting area bound over at most four corners. Another arrival at smaller depth with positive common area has both transverse differences below 2 with sum at least $4-d$. Thus the common widths sum to at most $d$, costing at most $d^2/4$ in area. At most four such arrivals are possible. Each absolute difference lies between $2-d$ and 2, and two arrivals in the same relative quadrant would have all three mutual distances below $1/2$. The remaining footprint contributes the full gap. This proves (4).

For $r\le1.5$ insert $F\ge4-2r$ in (4). The resulting lower estimate is decreasing in $r$. For $r\ge1.5$ insert $F\ge1$, obtaining a nondecreasing lower estimate. Their common value gives

$$
 g_f\ge g_0(d):=d(15/16-d/4-5d^2/4)/3\ge d/6.
$$

The same calculation using the upper endpoint $d=1/2$ in the area factor yields

$$
 g_f\ge 7d/12\quad(r\le1/2),\qquad
 g_f\ge d/2\quad(r\le8/15),\qquad
 g_f\ge0.475d\quad(r\le4/5).
$$

## 1.5. Small footprints and the area of the face

Use $\lambda=1/6$. The uncovered part of a face has area $4-\sum bc$. Before accounting for arrivals, it would contribute $\lambda(4-\sum bc)$ to $g_f$. Assign each arrival to a matching corner, breaking ties freely. To bound the loss, at each depth $0\le t\le1/2$ take the area of the union of footprints assigned to the corner whose depths are at most $t$. Integrate in $t$ and divide by 3 to obtain a charge $Q_a$. This overcounts any overlaps with the already covered part or between assignments, safely giving

$$
 -g_f\le -4\lambda+\sum_{\text{corners on }f}(\lambda bc+Q_a). \tag{5}
$$

We can also account separately for a designated arrival by adding its whole $F(1-2d)/6$ and omitting it in the union.

If every footprint assigned at a corner is at most one, their union there has area at most one, so $Q_a\le1/6$. To check this, two such arrivals in a common quadrant must differ by more than $3.5$ in transverse 1-distance, hence by more than $1.5$ on each axis. There are at most two. They cannot have both offsets ordered the same way as the smaller would then have sum below $1/2$, impossible for area at most one. With opposite order, their two narrower widths sum to less than $1/2$, giving the claim.

At a positive corner, a matching arrival with $F\le1$ has $u+v\ge1.5$ by $F\ge4-2(u+v)$. If it escapes axially or satisfies $a+d\ge b+c+u+v$, then

$$
 a\ge b+c+1,\quad b+c\le1/2 . \tag{6}
$$

Call this a strong arrival. Otherwise a reversal is necessary. Both transverse terms cannot reverse since the required lower bound on $a+d$ would exceed $4-b-c$. If just $b+u>2$ reverses, (1) gives $a+d\ge4-b-u+c+v$, hence $2-u\le d-2c-v$. The analogous inequality holds with the coordinates interchanged.

For (7) and (8) assume that **all arrivals included in this charge** have footprint at most one and none is strong. Any designated arrival accounted for separately is excluded from the union. Then, with $m=\min(b,c)$ we have

$$
 Q_a\le Q(m):=(1/2-2m)_+^2/3 . \tag{7}
$$

In fact each arriving footprint at depth at most $t$ is in one of two edge strips of width at most $`(t-2m)_+`$. If two different arrivals realize the widest strips in the two orientations, their widths sum to at most the absolute difference of the depths by (1) and the common signs. That difference is at most $t-2m$. The union therefore has area at most $`2(t-2m)_+`$, proving (7). In particular when $m\le1/4$ we have

$$
 \lambda bc+Q_a\le\lambda m(2-m)+Q(m)\le1/12 \tag{8}
$$

by convexity and the endpoints. Otherwise (7) gives zero loss.

We will use $f(t)=t(1-t/2)^2$ and $g(s)=(2-s)s^2/4$. Then $P\le f(a)$ and $P\le g(b+c)$, with the analogous bounds in all permutations.

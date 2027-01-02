# An improved unrestricted lower bound for the figure-eight

Unrefereed manuscript amendment by Andrew Adams Schoen, 2 January 2027 UTC. This proof uses §8 of [Rational Approximation and the Local Minimum](https://doi.org/10.5281/zenodo.25885625), including the cited results of [the first supplement](https://doi.org/10.5281/zenodo.25746537) with the S151 correction in §8. The [geometric refinements](TiltAndTurn.md) are part of this proof. The diameter of the rope is one.

**Theorem.** $R(4_1)>4\pi+7.84=20.40637061435917\ldots$.

**Proof.** Suppose a thick figure-eight has length $4\pi+\lambda$ with $\lambda\le7.84$. Take the limiting flipped quadrisecant of §8. In the notation there, the marks are in order $a,b,c,d$ on the line and $a,b,d,c$ on the knot. Put

$$
        \lambda=p+u+q+v,\qquad p+v\le3.92
$$

by the same relabeling. Keep all analytic inequalities of §8, replacing its two upper budgets throughout by $7.84,3.92$. Retain all lower bounds in the tables including $3.91$. The initial estimates using $7.85,3.925$ still apply. If $p+v>3.65$, use $q+u<4.19<4.20$ and $q+u-\pi-k<.365<.374$, where $k=\sqrt3-\pi/3$. The double-angle, radial and terminal comparisons are checked below at these budgets.

Use the common-radius bound in §1 of the geometric refinements for (ZF5). For (ZF6) on $Q$ allow the additional $\eta\ge\pi/4,\ T\le3$ case of §3 there. With (RT6) and the old guards the checks exclude all exceptional first-hit orders. This yields the second hit $b,m,x$ as in Theorem S155. For $m\in Q,\ Y\ge1$, include (1) of §2 in the geometric refinements in each update of the upper bound on $d_{\ast}$. This lower bound on the length from $w$ to $c$ is used only where the first essential hit is available and only by taking a maximum with the earlier estimates. For $Y<1$ keep the two-obstacle estimate (C2) and rows (C3), verifying the scalar implication again with upper budget $3.92$. The following three refinements complete the checks of Proposition S161 and the transverse test.

## Changes at the final budget

1. Include the three additional right endpoints $(.650,4.700),(.700,4.650),(.750,4.600)$ in (RT6). Each bound holds on the interval from zero to the stated endpoint. The two concave expressions in the angular variable attain their lower bounds at endpoints, and the two long checks use the upper endpoint for the angular allowance. See the [audit](Details.md) and the [complete table calculation](saved/rt.log). Take the largest available lower bound in the location and first-hit tables.

2. In the transverse test with nonnegative axial component $h=-W\cos\beta$, (C2) and (FL1) imply

$$
             p+v\ge \pi/2+P_2(W,h)+E(r).
$$

Discard a cell if the right side exceeds 3.92. For $W\in[w,o]$ and $h\in[x,y]$, $x\ge0$, the downward bound for $P_2$ is

$$
 \arcsin(x/o)+E(w)+
 \frac{(w^2+x)\sqrt{w^2+2x}+\sqrt{\max(0,w^2-y^2)}}{1+o^2+2y}.
$$

This is termwise and includes $\beta=\pi/2$. No estimate on $p$ has been added twice.

3. In the inside calculation on $Q$ with $Y<1$, apply exactly the proof of (C3) for $1.275\le W\le1.55$, using $3.92<3.925$. On the obtuse branch this permits $f\ge P_2(W,h)-h$ for both expressions there. In the function fknown subdivide this range of axial values at multiples of .001. Use the old monotone $P$ to stop if $\pi/2+P>3.92$, then take the larger of the two lower bounds on $P,P_2$ for the cell and subtract its upper axial endpoint. Take the minimum with the remaining cases. For $W\ge\sqrt2$, (C3) already gives $h<1$. For $1.275\le W<\sqrt2$, $h\ge1.25$ would give

$$
 P\ge\arctan\frac{1.275^2+1.25}{\sqrt{2-1.25^2}}
     +E(\sqrt{1+1.275^2+2.5})+E(1.275)
 >1.34+.90+.12>3.92-\pi/2 .
$$

These comparisons follow by the sine and cosine series through degree 16 with alternating remainder. Thus the loop through 1.25 suffices.

The [revised driver](replay.py) refines transverse prefix 001010110000 to depth 18 and 001010110000000000 to depth 24. Take six bits on part zero with prefixes 001010, 100000, 100010 refined to 14, 12, 10 bits respectively, then use the two further refinements just specified. Take three bits on part one. The task count is $405+60+63=528$. When all four widths are below 12000 lattice units, the two inner steps are reduced to $\lfloor N/1024\rfloor$. The union of the cells still covers both ranges.

The [full computation](run.log) passed. Near and post used 3,569 and 98,509 boxes. Locations used 212,919, (ZF6) 327,611 and the obtuse two-ball scalar test 3,677. The three second-hit branches used 3,381, 5,569 and 57 boxes. Exterior $Q$ used 34,193, 5,849 and 5,805. The two $P,B$ tests used 7,335 outside and 2,711 inside. The 83 inside leaves on $Q$ used 46,125 boxes. Transverse totals were 3,374,679 and 51,995, including 2,186,517 at prefix 001010 of part zero. The [saved checks](saved/) and code are reproduced as specified in the [replay instructions](README.md). Consequently no branch remains, giving the stated strict bound by attainment. $\square$

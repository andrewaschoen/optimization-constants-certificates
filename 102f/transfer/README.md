# An alternative check of the opposite-band transfer

Andrew Adams Schoen · 1 January 2027 · Supplement to [#1746](https://github.com/teorth/optimizationproblems/pull/1746)

This gives a rational proof of the scalar inequality in [§8.1](https://github.com/andrewaschoen/optimization-constants-certificates/blob/ced02874b752487e3ef9768549a2ca190e3c79bc/102f/geometry/08-assembly.md) and accounts for the omitted mixed charge. It works without splitting by the largest coordinate or imposing a cutoff on $ac$. The geometric hypotheses and choice of transfers in the [original proof](https://github.com/andrewaschoen/optimization-constants-certificates/tree/ced02874b752487e3ef9768549a2ca190e3c79bc/102f/geometry) remain necessary. The proposed density is unchanged and awaits outside verification.

## A closed-domain inequality

Let $a,b,c\ge0$, $s=b+c$, $a+s\le2$, $-.37\le h\le1$ and $a\ge s+h$. Put $D=4/27$, $\eta=.0955$, $H(h)=\max(.015,.103-h/8)$ and $t_+=\max(0,t)$. Define

$$
 \Phi=\frac{(1/2-2\min(a,c))_+^2}{3}
 +\max\left(\frac{(1/2-\min(a,b))_+^2}{3}, .04-.1(a+b-c)\right).
$$

Then

$$
 ac(b+1/6)+\Phi\le D+\eta+H(h)-\frac{446989861583}{14155776000000000}.\tag{A}
$$

The first term in $\Phi$ is the strip estimate in Part 1. The maximum dominates $R_c$ in Part 2, since we removed the two .07 caps and the quadratic is nonnegative. This margin belongs only to (A).

### Reduction to five rectangles

Replace $h$ on the right by $a-s$, which can only decrease the right side. The function $H$ stays constant above .704. Each squared positive part in $\Phi$ is convex by composition of a nondecreasing convex function with a convex maximum of affine functions. For fixed $b,c$ the difference between the left and the right sides is convex in $a$ on each side of $a=s+.704$. Test the endpoints of $[\max(0,s-.37),2-s]$ and the kink when present.

Write $b=sx$, $c=s(1-x)$, $0\le x\le1$. This gives the following cases including equality faces.

| $a=A(s)$ | $s$ interval | Accepted rectangles |
|---|---|---:|
| $0$ | $[0,.37]$ | 1 |
| $s-.37$ | $[.37,1.185]$ | 6 |
| $s+.704$ | $[0,.648]$ | 6 |
| $2-s$ | $[0,.648]$ | 6 |
| $2-s$ | $[.648,1.185]$ | 38 |

On each rectangle $H(A(s)-s)$ is affine. The triple $(a,b,c)$ is affine in either variable with the other fixed. Thus $D+\eta+H-\Phi$ is separately concave. Interpolating first along one axis and then the other bounds it from below by its bilinear corner interpolant. Subtract the exact product polynomial

$$
 A(s)s^2x(1-x)+A(s)s(1-x)/6 .
$$

The [checker](corner.py) computes the coefficients of this difference in Bernstein degree $(3,2)$. For each product of affine factors use three slots in $s$ and two in $x$, padding with constant factors. Evaluate the factors at independently chosen endpoints, with right-end probabilities equal to the normalized location in the corresponding interval. The expectation is the value of the product. Conditioning on the two counts of right endpoints gives its Bernstein coefficients by permutation averaging. The weights are nonnegative and sum to one, so the smallest coefficient is a lower bound. For the bilinear term the coefficients are its values on the evenly spaced degree grid.

Bisect the longer side when the minimum coefficient is at most $10^{-5}$. The 57 accepted rectangles have the stated minimum over all coefficients. The program checks the binary tree size and area, and fails explicitly on an unresolved branch. Run **python3 -I -B -S corner.py** with Python 3.10 or later. Compare with [the exact output](checks.txt).

As a cross-check, run **python3 -I -B -S grid.py** with assertions enabled. The [second implementation](grid.py) evaluates the difference at a 4 by 3 grid on each cell. It recovers Bernstein coefficients by inverting quadratic interpolation in the second coordinate and cubic interpolation in the first. Both programs gave the same leaf counts and the same rational minimum in every row. They share the reduction and the choice of subdivisions.

## Application to the two corners

Use [Part 7, §§7.1 and 7.3](../geometry/07-triples.md) with $i\to j$, $x=x_{ij}$, $u=x_{ik}$ and $h=\min(1,u-x-d_i)$. Assume the opposite face uses the band rule as in §8.1, with footprints at most one. If $b>d_j\ge x$ there is no transverse escape in the mixed comparison with $i$. The ordinary comparison yields $a-s\ge u-x-d_i$. Axial escape gives $a+d_i\ge2$ and $s\le d_i$, so $a-s\ge2-2d_i>1$. Either way the required lower bound holds. Capping at 1 leaves $H$ unchanged.

For $h\le-.37$, condition (6) of §7.3 already gives $\sum J\ge H\ge D$, so no transfer is needed. Otherwise $b\ge a+c+1$ is impossible and the non-strong strip estimate applies. At the vacancy the cost is $3D-\sum J$. At the occupied corner it is at most $ac(b+1/6)+\Phi+M_i$. Using (A) and (6), their sum is at most

$$
 4D+\eta+H-(\sum J-M_i)\le4D+\eta .
$$

Thus the retained incidence on $i$ is paid once. The other one on $k$ is already bounded within $\Phi$.

For completeness, if $b\le d_j<1/3$, write $m=\min(a,c)$. Bound $ac$ by $m(2-b-m)$. For $m\le1/4$ the resulting product times $b+1/6$ plus the strip term is convex in $m$ since its second derivative is $8/3-2(b+1/6)>0$. Its endpoint values are bounded by $1/12$ and $(b+1/6)(1-b/2)^2$ respectively. The latter also bounds the range $m\ge1/4$. Subtract $J_j\ge.42b$. In the second bound this leaves at most $1/6+(5/6-.42)b-(7/8)b^2<.216<D+\eta$. The two retained mixed charges are bounded by $J_i+J_k$.

## A finite-window check of the density implication

Assume the local inequality (2) of [Part 1](../geometry/01-geometry.md) at each center. In any radius-$R$ ball let $N$ count centers and $H_0$ be the volume inside the ball outside all auxiliary cubes. Sum over centers in the ball. Separation gives $O(R^2)$ centers in every fixed-width boundary shell, uniformly in the center of the ball, by disjoint unit balls. There is no triple coverage and at most eight overlaps per cube. Hence

$$
 |B_R|=8N-\tfrac12\sum_p W(p)+H_0+O(R^2).
$$

For one oriented axis, discard the null set of projected cube edges. Each positive gap starts at the forward endpoint of an interval component. Two coincident forward endpoints there would have equal axial centers and both transverse differences strictly less than two, violating separation. Touching intervals give zero gap. The charged open gap segments are disjoint in each direction. Those from centers in the ball lie inside its enlargement by $\sqrt3+1/2$. Integrating over lines and summing over the six orientations gives $\sum_{p,f}G_f(p)\le6H_0+O(R^2)$. Consequently

$$
 \tfrac12\sum_pW(p)\le(20/27)N+H_0+O(R^2),
 \qquad |B_R|\ge(196/27)N-O(R^2).
$$

The tetrahedra occupy $(8/3)N+O(R^2)$ in the window. This gives the upper bound $18/49$ conditional on (2), without dividing by the number of centers, even for drifting windows and zero density.

Andrew Adams Schoen directed the project. OpenAI Codex derived and checked this supplement. These are automated checks within the project. No independent human review or formal verification is claimed.

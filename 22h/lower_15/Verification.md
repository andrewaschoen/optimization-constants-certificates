# Reproducing the exclusion

Run from this directory with Python 3.8 or later, its standard library, a POSIX shell and assertions enabled. The first script suffices for all the new lower-bound inequalities. The second uses a C++17 compiler with signed 128-bit integers and trapping overflow, tested with Clang. The last program checks the matching trefoil.

```sh
shasum -a 256 -c SHA256SUMS
sh replay.sh
sh second.sh
python3 -IB upper.py
```

On systems with GNU coreutils one can use `sha256sum -c SHA256SUMS`. Run on a source checkout in a writable directory. The C++ script builds in a temporary subdirectory, then removes just those executables and that directory. No downloads, optimization package, random choices, precomputed mesh or floating-point comparison are required for the Python proof. Some scalar diagnostics are *printed* as decimals.

For the earlier exclusion of at most thirteen vertices, run `python3 -IB constants.py`, `python3 -IB cover.py` and `python3 -IB recheck.py` in the [pinned earlier directory](https://github.com/andrewaschoen/optimization-constants-certificates/tree/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14). That proof is a separate input. The new proof does not infer anything about fourteen vertices by deleting a bead.

## What each computation proves

The [recorded output](checks.txt) is from sequential runs. A node is any processed parameter box. A leaf is a box accepted without further splits. Counts from different programs need not agree.

| Claim | Main comparison | Additional comparison |
| --- | --- | --- |
| Direct count and location of a prefix middle | [extra](pre/extra.py) and [outer](pre/outer.py), with [scalar bounds](pre/constants.py) | The outer lower estimate exceeds 1.594 against 1.564 |
| Three direct vertices | [594 leaves](three/three.py) | [463 leaves](three/review.py) |
| Six spherical cases for four steps | [60 leaves](four/sphere.py) | [189 leaves](four/replay.py) and [scalar checks](four/guard.py) |
| Nine exterior vertices | [11,211 leaves](nine/nine.py) | [16,465 nodes](nine/review.py), both orders of $x,y$ |
| Ten exterior vertices, $1.3\le s\le1.7$ | [11,887 nodes](ten/high.py) | [16,545 nodes](ten/high.cpp), both orders |
| Ten exterior vertices, $1\le s\le1.3$ | [48,567 nodes](ten/low.py) | [51,133 nodes](ten/low.cpp) |

The checks of [Three](Three.md), [Four](Four.md) and [Nine](Nine.md) are described in those chapters. The ten-vertex Python checks use the Taylor angle grid of Three. The low calculation imports the angle, radius and slide functions of the high calculation. The two C++ checks use rational rotations with angle unit $2\arctan(1/48000)$, length and squared-length scale $10^7$, and coordinate scale $10^{18}$ for rotations. Each truncated rotation adds less than two last-place units of Euclidean error. The first negative sine with a strict error allowance brackets $\pi$ between steps 75,398 and 75,399. An upper cosine is computed by adding the error before rounding up. Subtracting two units at scale $10^7$ gives a lower cosine since twice the propagated error at that scale is less than one unit. Floating square roots in C++ supply only a starting guess. Integer comparisons adjust the result and assert both bounding inequalities. The additional implementation uses different splits, interval refinements and terminal bounds. Both proofs use the same geometry.

For either angular table, an **upper angle** is obtained at the first grid point where the upper cosine is no larger than a lower cosine bound, or the first grid point beyond $\pi$. For a **lower angle**, given an upper cosine $c$, take the step preceding the first where the upper cosine is at most $c+2$ in the table's integer units, with a floor of zero. At that preceding step the true cosine is greater than $c$. For an axial bound using $K$ in $[\pi,3\pi/2]$, the upper cosine is evaluated at twice the lower grid index for $\pi$ minus the upper grid index for $K$. This understates the argument of the decreasing cosine on $[0,\pi]$. The same reduction applies to the sum with $J$ in Nine. The programs use the safer large bound if the grid comparison with $3\pi/2$ is inconclusive. Negative sentinels such as $-8$ in a maximum denote impossible alternatives. Each actual terminal vertex is within $1.7+1+4=6.7$ of the observer, and the upper sentinel 4 is safe from the path beyond the outer hit.

## The ten-vertex box check

In [Ten](Ten.md), $l$ now denotes a squared-distance excess, distinct from the direct vertex count. Use closed intervals for $(x,y,s,p,q)$. The high Python domain is $[0,1]^2\times[1.3,1.7]\times[0,10]^2$. Low Python starts with $[0,1]^2\times[1,1.3]\times[0,5]^2$. The two partial ranges meet inclusively. For high C++ use $[0,8]^2$ at the end. For low C++ use $x,y\le.8$ by Ten. The bounds on $p,q$ follow from $|P-c|,|Q-b|\le s+1$ and subtraction of $r'$ or $r$, respectively. The excesses of $X,Y,U$ about $b$ are covered by $[0,36]$, since $|U-b|\le s+y+3\le5.7$ and the earlier vertices have smaller path bounds.

Reflection here reverses **both** the quadrisecant orientation and the knot traversal. It exchanges $a,d$ and $b,c$, swaps $(x,p,A)$ with $(y,q,B)$, and exchanges the arms including $W,W'$. Both $e$ and $W'-W$ negate. Thus one may discard $x>y$ even if the physical necklace lacks any symmetry. This uses no canonical choice of prefix.

1. Compute lower bounds $A_0,B_0,C_0$ on the three excesses of Ten by [simultaneous clipping](Four.md). Only trial lengths at least $\sqrt2$ are used in the monotone interval test. In the low range take $A_0=B_0=5/4$. Python can use the weaker $C_0\ge1$ there. Form a lower bound for $\Delta$ from $16xy/9$ and the sum of the three weighted lower bounds. Intersect with $\Delta=s^2+1-r-r'$. Increase the lower bound for $s$ and use

$$
 p\ge yB_0,\qquad (1-x)p\le\Delta-x((1-y)A_0+yC_0)
$$

and their reflections. Divide only when the coefficient has a positive lower bound. A negative numerator in an upper bound with nonnegative left side already excludes the box. Upper bounds for $l$ follow by retaining its coefficient in $p,q,\Delta$. Low C++ additionally bounds the residual in the central comparison of Ten. All discarded subintervals have been excluded by necessary inequalities.
2. Build each arm with a lower bound on the interpolated crossing excess. In code `D,M` bound $\Delta$ below and above. Use the identities in Nine and Ten for $\delta,\xi$ with outward rounding. For the $P$ obstacle use $-2sxw=p-\Delta-f_0$. For either charge, if the lower coefficient is positive each finite iteration is a valid improvement. For the interior-hit variant with negative coefficient $t$, Python solves $z+f_*\le t\sqrt{r_{\rm high}+z-v(1-v)}$ using $w=-(z+f_*)\ge0$. The condition becomes

$$
 w^2+t^2w-t^2(r_{\rm high}-v(1-v)-f_*)\ge0.
$$

Round the positive root up to get a lower bound for $z$. The root increases with $t^2$ by the unsquared equation. C++ directly tests the unsquared inequality at successive trial values. Both retain the small-distance alternative and the original charge for a late hit.
3. The early alternatives are the angular list of Nine with the refinements of Ten. Subdivide the full possible range of $j_U$ and, in the last alternative, of $j_Y$ below the threshold. Each refinement replaces one full cover by another. The upper angle through $U$ is a bound on $\pi+\angle(-e,U-b)$, so shortening the portion before the hit or bounding the final angle directly is legitimate. The high Python program uses six closed intervals of the remaining step length for late hits. Low Python and both C++ programs use the endpoint formula. For a fixed lower terminal excess, maximize over the early and late alternatives. A large-radius alternative must also respect the unconditional arm bound.
4. The two resulting upper components must sum to at least $s-1$. High Python needs only this unconditional comparison. When the extra terminal restriction is used, the box must have $\Delta<3/2$ or be in the low range where $\Delta\le1.19$. Keep the maximum for the possibility of a large radius on either arm. A lower bound $D_0$ on $h+h'$ gives the closed split of Ten. For any feasible pair choose the bin containing $\min(h,D_0)$, using the last bin at the right endpoint. Round both lower bounds down. The smaller of the original arm bound and a new bound for that bin is safe. Maximize over bins, retaining both escape alternatives. Each improved direction bound uses a completed upper bound on that maximum. If a loop breaks early, the previous complete bound is retained or no rejection can be made from the partial comparison.
5. In the low range the [piercing test](Piercing.md) is available with positive lower endpoints of $x,y$. Bound $\Delta(1,y)$ above using $(\Delta-(1-x)p)/x$, and similarly on the other side. Then $yC\le\Delta(1,y)-(1-y)A_0$ and likewise by reflection. Require the upper bound on $1+C$ to be at most $7/2$ and strictly below the right side of (2) there. The Bernstein test is sufficient for (4). Failure of a sufficient condition only skips that test. If it succeeds, compare the upper bound on $s(e\cdot d)$ with $s(s-V)$ when $s>V$. In low Python this gives 62, 5,616 and 4,277 rejections in consecutive tenth-width bands. A separate [worked-box check and boundary controls](ten/qa.py) checks the inequalities of the example in Piercing, the negative slide controls and some sharp angular comparisons.
6. On every undecided box split a coordinate at an interior integer midpoint, retaining both closed halves. Integer square roots, floor and ceiling division give outward bounds throughout. The split order and the choice of when to refine an arm affect efficiency only. An unresolved box at a resource cutoff fails the check. The printed minimum gaps concern the final axial comparisons only. They are not uniform clearance estimates for necklaces violating the assumptions by a small amount.

## Review scope

The computations check finite inequalities. The slide argument, four-step descent, location of the central edge, interpolation identities and correspondence to the knot problem require mathematical review. Useful checks are to allow $x,y$ equal to zero or one, put a radius exactly at $3/2$ in the large branch, allow either orientation to lose essentiality, and check that the same terminal direction is required by both arms. The proof uses a strict comparison to exclude each possible borderline event. It never uses the result of a local search as an exclusion.

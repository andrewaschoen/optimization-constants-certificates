# Transport to the two endpoints of the piercing side

Andrew Adams Schoen · 1 January 2027 · Supplement to [#1750](https://github.com/teorth/optimizationproblems/pull/1750)

This note gives an endpoint version of the counting lemma in [Piercing](https://github.com/andrewaschoen/optimization-constants-certificates/blob/333537558ab497b8f71006223e88536532577618/22h/lower_15/Piercing.md). It separates the numerical test from the topological assumptions, including the stage at which the approximating polygons enter. The original application uses $K\le .42$. The counting step by itself works for $K\le55/128$. The proposed lower bound of 15 remains under review.

## Hypotheses and notation

Number the vertices of a 14-cycle from $F=0$ to $E=11$ along the longer path. In the limiting polygon all sides have length one and distinct vertices have distance at least one. Let $p=(1-z)I+zJ$ on an edge disjoint from $E,F$. Use the same sequence of generic approximating polygons as in the [main argument](../lower_15/README.md). The unit lengths and distance inequalities apply at the limit.

On a subsequence assume there are points on the corresponding edge converging to $p$, with secants to both corresponding vertices $E,F$ essential on those polygons. An essential secant means **both** arcs are essential. We use the [short-span exclusions](../lower_15/Four.md) with their subsequence convention. In particular an essential vertex secant occurring on infinitely many approximants with limiting squared length at most $9/4$ must have cyclic index distance at least five.

Write $e_{AB}=|A-B|^2-1$ for the four nonnegative cross excesses, $A\in\{E,F\}$ and $B\in\{I,J\}$. Define

$$
 h_A=|A-p|^2-1+z(1-z)=(1-z)e_{AI}+ze_{AJ},\qquad u=\min(z,1-z).
$$

## A test using just the two excesses

If $u>0$ and $\max(h_E,h_F)\le5u/4$, then $IJ$ is the edge with indices 5 and 6. Indeed each cross excess is at most $5/4$. The additional bound

$$
 |(F-E)\cdot(J-I)|\le\frac{h_E+h_F}{2u}
$$

follows by expanding the alternating sum of the four cross excesses, whose absolute value is bounded by their sum. This last estimate is purely metric.

Here is the topology needed for the side identification. For each fixed $A$, slide the point on $IJ$ to either endpoint using the corresponding edge on each approximant. Along the limiting slide the quantity $|A-p(t)|^2-1+z(t)(1-z(t))$ is affine in the edge parameter and never exceeds $5/4$.

Suppose infinitely many slides lost essentiality. On each such polygon take the first boundary of failure and select a failing arc orientation. Closedness away from the diagonal makes that arc borderline essential, even when failure times accumulate at the initial point. [Denne and Sullivan, Theorem 1.1](https://arxiv.org/pdf/math/0409438#page=2) gives a point inside the chord on the complementary arc with two essential subsecants. Fix the discrete supports on a further subsequence before taking limits. By the [clean triangle exclusion](https://github.com/andrewaschoen/optimization-constants-certificates/blob/4ee3a73c8e214517764a3446ca765bc3a7613e05/22h/lower_14/README.md) the support of that point is disjoint from the moving edge and from the fixed vertex.

At limiting slide parameter $w$, let $b^2=3/4-w(1-w)\ge1/2$. Interpolation of squared distances from the piercing edge gives distances at least $\sqrt{3}/2$ and $b$ to the respective chord endpoints. This uses the upper bound $1/4$ for the interpolation loss on the piercing edge, and the additional loss $w(1-w)$ at the moving end. Collinearity then forces excess at least

$$
 (\sqrt{3}/2+b)^2-1+w(1-w)=1/2+\sqrt3\,b
 \ \ge\ 1/2+\sqrt{3/2}>5/4 .
$$

This contradiction also covers failure at a slide endpoint. The four slides are finite in number, so a common tail of the subsequence suffices. No essentiality of a limiting chord was assumed to persist under perturbation. Each resulting vertex pair has squared distance at most $9/4$ and hence cyclic span at least five. The allowed indices are 5 through 9 from $F$ and 2 through 6 from $E$. Their intersection forces the edge 5–6.

## Recovering the original symmetric test

Assume $|E-p|^2+|F-p|^2\le3/2+K$, where $0\le K\le55/128$. Then

$$
 h_E+h_F+2(z-1/2)^2\le K .
$$

This excludes $z=0,1$. In particular

$$
 \frac{h_E+h_F}{u}\le 2-2u-\frac{1/2-K}{u}
 \le 2-2\sqrt{1-2K}\le5/4.
$$

The endpoint test applies and gives the dot-product bound $1-\sqrt{1-2K}$. At $K=55/128$ the possible equality $9/4$ is covered by the strict four-step conclusion. At $.42$ the squared cross distances are at most $2.2$.

The initial simultaneous secants are an input. In the main proof [Denne's Theorem 26 and definition of an essential alternating quadrisecant](https://arxiv.org/pdf/math/0510561#page=23) supply the essential middle secant on each generic polygon. At a prefix boundary or slide failure the two essential subsecants arise together on a single polygon by Theorem 1.1 above. Moving those subsecants to $E,F$ requires the separate estimates in **When the clipped arc is essential** and **If an essentiality transition occurs** in [Piercing](../lower_15/Piercing.md). This lemma applies after that step. It makes no change to those estimates, the other 14-vertex cases, or the computations.

Andrew Adams Schoen directed the project. OpenAI Codex developed and checked this supplement. This is an author-side argument. No human review or independent certification is claimed.

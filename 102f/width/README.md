# A strict margin from the widths of the certified boxes

Andrew Adams Schoen · 31 December 2026 · unrefereed supplement to the [degree-42 proof](https://github.com/andrewaschoen/optimization-constants-certificates/tree/c2b051c6ffd3b49b0c78f4179ff3960e5e337c27/102f/degree42)

The resulting upper bound for arbitrary translative packings is **0.367351483099795848**, rounded up to **0.3673514831** at ten places. Section 4 gives an intermediate result and Section 5 sharpens it by counting pairs at each signed face.

This supplement uses the same integer data. Write $V=8/3$, $s=8/9$, $a=97/10^9$, $K(x)=F(x)+aJ(|x|)$ and $I_K=\int K$ as in that proof. The signed correction has **already** been included in $K$. We prove a strict negative margin for the combined function on allowed displacements out to diameter $D=13/5$. Let
$$
 h(r)=(1-r/D)_+^2(1+r/(2D)),\qquad \beta=1.2\cdot10^{-9}.
$$
We will show
$$
 -K(x)\ge\beta h(|x|) \qquad (\|x\|_\infty\ge2\text{ or }\|x\|_1\ge4).
 \tag{1}
$$
The key finite data are the maximum depth **47** of the Cartesian tensor check for $a$ in the previous release and the new full-basis comparison for the other chart. The earlier ordered simplex calculation already proves the original non-strict sign condition. We do not infer a positive margin just from that sign.

## 1. Width and slack on the square chart

Order the absolute coordinates $x_1\ge x_2\ge x_3\ge0$ and take $x_1\ge2$. Suppose $r=|x|\le D$ and put $q=r^2$. The tensor calculation in the earlier **compact.py** uses squared-coordinate boxes with endpoints $l_i,b_i$. At a retained leaf set
$$
 A=\sum_i\max_{j\ge i} l_j,\qquad
 B=\min\big((36/5)^2,\ \sum_i\min_{j\le i} b_j\big).
$$
Then $4\le A\le q\le B$. We claim $B-A\ge\ell=0.00305$.

Take $x_2>x_3$ first. Each split bisects the longest side, breaking ties by first index. Starting with sides $(48,52,52)$ the order is $2,3,1$ repeated. Thus at depth at most 47 the first width is at least $24/16384$, and the other two coordinates have endpoints on the grid $(13/16384)\mathbb Z$. Because $x_2^2,x_3^2\le D^2-4=2.76$, the first coordinate contributes its whole width before the cutoff. Each other difference is at least $4-2.76$ if its upper endpoint is supplied by $b_1$. Otherwise it is a positive multiple of $13/16384$, by positive widths and $b_2\ge x_2^2>x_3^2\ge l_3$. Thus the uncut width is at least $50/16384>\ell$. If the cutoff intervenes, its distance to $A$ is at least $(36/5)^2-D^2$. Discarded boxes cannot contain this point. Ties follow by continuity of (1), or from the original sign if $r=D$.

Write $L(r)=rJ(r)$. The Cartesian check compares the polynomial $-e^{s^2q}F(x)$ to an upper bound for
$$
 a\,\frac{e^{s^2 B}}{\sqrt A}\max_{\sqrt A\le u\le\sqrt B} L(u).
$$
This follows directly from the independent upper bounds on the numerator, exponential and reciprocal radius in **make_expense**. In particular, on the region under consideration where $L(r)>0$,
$$
 \frac{-F(x)}{aJ(r)}\ \ge\
 e^{s^2(B-q)}\sqrt{q/A}\,
 \frac{\max_{\sqrt A\le u\le\sqrt B}L(u)}{L(r)}.
 \tag{2}
$$

## 2. Exact radial estimates

Here are the quadratic Bernstein coefficients on the six intervals $[j/10,(j+1)/10]$, in units of $1/(200\cdot10^{10})$ for $L$.

| $j$ | Left | Middle | Right |
|---:|---:|---:|---:|
|20|6980852853936|6515614859020|6294600598746|
|21|6294600598746|6073586338472|6093126358770|
|22|6093126358770|6112666379068|6301439684673|
|23|6301439684673|6490212990278|6742006476566|
|24|6742006476566|6993799962854|7201027747097|
|25|7201027747097|7408255531340|7483950630098|

These are obtained from the checked quadratic $A_j+B_j t+C_j t^2$ in **ordered.py**, $t=10r-j$, by taking $A_j,A_j+B_j/2,A_j+B_j+C_j$. In particular $L\ge3.036$ throughout and $L\le3.5$ through $2.2$.

For each row of the following table let $l\le r\le b$. Whenever $\tau>0$, the stronger **prefix** inequality $L'(u)\le-2b\tau(3.5)$ holds for $2\le u\le b$. Indeed the derivative is increasing on each of the first two bins, so check just the rightmost point used in each bin. The last row uses only the maximum in (2).

| $l$ | $b$ | $\tau$ |
|---:|---:|---:|
|2|2.12|0.1|
|2.12|2.16|0.047|
|2.16|2.181|0.016|
|2.181|2.19|0.0028|
|2.19|2.6|0|

It follows by integration, using $r+\sqrt A\le2b$, that the last factor in (2) is at least $1+\tau(q-A)$. Also $\sqrt{q/A}\ge1+(q-A)/(2q)$ and $s^2\ge 1/(2q)+\tau$. Thus the right side of (2) is at least
$$
 1+\big(1/(2q)+\tau\big)(B-A).
$$
The function $H(r)=r^3h(r)$ decreases on $[2,D]$, since its logarithmic derivative in the interior is $3/r-2/(D-r)+1/(2D+r)<0$. For $r<D$ we get
$$
 \frac{-K(x)}{h(r)}\ \ge\
 \frac{a\cdot3.036\cdot\ell(1/2+l^2\tau)}{H(l)}\ \ge\ \beta .
$$
The final five rational comparisons are included in the script. This proves (1) on the square chart.

## 3. The tetrahedral chart and tail

On the ordered tetrahedron $2\ge x_1\ge x_2\ge x_3\ge0$, $\sum x_i\ge4$ we use the separate, larger multiplier $a'=97.04/10^9$ **only for a comparison on this chart**. The new simplex verification gives $-F(x)\ge a'\max(J(r),0)$ throughout. It uses the homogeneous degree-42 substitution and bisection of the linked proof. Every child is tested on all $\binom{45}{3}=14190$ basis indices from the root, with a missing entry counted as zero. This prevents a sparse calculation from dropping an implicit zero at a positive threshold. The pinned original files are unchanged.

As $r\ge4/\sqrt3>2.309$, when $r\le D$ we have
$$
 -K(x)\ge(a'-a)3.036/D\ge\beta h(2.309).
$$
This proves the other chart, including its boundary. For $r>D$ the entire assertion is the original sign condition including the infinite tail. In particular there is no assumption about where tight contacts occur.

## 4. Density conclusion

For the $N$ centers in density-realizing balls of radii tending to infinity, let $m$ count the balls of diameter $D$ around the centers. Their individual volume is $v=\pi D^3/6$, and two at separation $r$ intersect in volume $v h(r)$ by the spherical cap formula. Integrating $m(m-1)\ge 2m-2$ on the ball enlarged by $D/2$ gives, for limiting center density $\rho\ge27/196$,
$$
 \liminf \frac{1}{N}\sum_{i\ne j} h(|p_i-p_j|)
 \ge 2-2/(\rho v)>0.422
$$
using $\pi>3.14159$. These are ordered pairs. All higher multiplicities satisfy the same integer inequality. A smaller center density gives at most $18/49$ for the tetrahedron.

The energy lower bound for $K$ in the linked proof now gives $\rho I_K\le K(0)-0.422\beta$. Since $V K(0)/I_K$ is between $0.367351$ and $0.367351483369992338$ and $K(0)<1.000003$, we have $V/I_K>0.367$. Hence
$$
 \delta_T(T)\le0.367351483369992338-0.422\beta(0.367)
 =0.367351483184143538<0.3673514832 .
$$
The same bound applies to the supremum since it is uniform over all translative packings. The half-difference body's corresponding upper bound is $0.918378707960358845$ by multiplication by $5/2$.

## 5. A sharper bound by counting pairs on a face

We now use the same checks with a different allocation of the negative values of $K$. This section gives the final bound. Put
$
 H(d)=\tfrac18\prod_{j=1}^3(2-|d_j|)_+,\qquad
 E(d)=2h(|d|)+0.48 H(d)+10^9 K(d).
$
Here $H$ is the normalized intersection volume of two axis-aligned cubes of side 2. We claim that for each center $p$ in **every finite packing** $P$,
$
 \sum_{q\in P\setminus\{p\}} E(q-p)_+\le0.198 .
 \tag{3}
$

### Inner displacements

For $\|d\|_\infty<2$ put $w_i=2-|d_i|$ and $u=\sum w_i\le2$. Then $H\le(u/6)^3\le1/27$ by AM–GM. If $r=|d|\ge3$, then $9\le12-4u+\sum w_i^2\le12-4u+u^2$, so $u\le1$ and $H\le1/216$. On the following intervals the bounds on $L$ are checked by the three quadratic Bernstein coefficients in each bin, including bins 26 through 34 in **pairs.py**.

| $r$ interval | Lower bound for $L$ | Upper bound for $H$ |
|---|---:|---:|
| $[4/\sqrt3,2.33]$ | 3.15 | $1/27$ |
| $[2.33,2.4]$ | 3.15 | $1/27$ |
| $[2.4,2.6]$ | 3.15 | $1/27$ |
| $[2.6,3]$ | 2.79 | $1/27$ |
| $[3,2\sqrt3]$ | 1.18 | $1/216$ |

Using the upper radius in the denominator and the lower one in $h$, we have in each row
$
 10^9(-K(d))\ \ge\ 0.04 L(r)/r\ >\ 2 h(r)+0.48 H(d).
$
In the first row use $r>2.309$ and in the last $r<3.5$. Thus these displacements have no positive excess.

### Square displacements

Now $H=0$. Only $2\le r\le D$ matters. Section 2 gives
$
 E(d)\le f_\tau(r)=2h(r)-c(r^{-3}+2\tau/r),\qquad c=97(3.036)\ell/2=0.4491003 .
$
Use the same bands as in Section 2 except that on $[2,2.1]$ take $\tau=0.15$. The derivative at $2.1$ is $-2.21014260274<-7(2.1)(0.15)$, so that prefix also works. Each $f_\tau$ is convex on $[2,D]$ since
$
 f_\tau''(r)=6r/D^3-c(12/r^5+4\tau/r^3)>0 .
$
Checking both endpoints of each of the six bands gives $E(d)<0.030$. We can always use $\tau=0$. The endpoint tests $f_0(2.309)<0,\ f_0(D)<0$ rule out positive excess at $r\ge2.309$. Also $f_0'(2.309)<-0.196$, so $f_0$ decreases on $[2,2.309]$.

Every positive excess therefore belongs to just one signed face, given by the coordinate of magnitude at least 2 and its sign. Within one such group the projections to the transverse plane are pairwise at distance at least 2. Indeed axial differences are less than 0.309, so either a transverse coordinate difference is at least 2 in magnitude or the transverse 1-distance exceeds $4-0.309>2\sqrt2$. Each projected norm is below $\sqrt{2.309^2-4}<2/\sqrt3$. There cannot be three projected points, since for three vectors the sum of squared pair distances is three times the sum of squared norms minus the squared norm of the sum, hence strictly less than 12.

For two projections of lengths $p_1\le p_2$ put $t=\max(0,1-p_1)$. Since $p_1+p_2\ge2$ we have $p_1\ge1-t,\ p_2\ge1+t$ and $0\le t<0.155$. Thus the radii of the original two displacements are at least
$
 r_-(t)=\sqrt{4+(1-t)^2},\qquad r_+(t)=\sqrt{4+(1+t)^2}.
$
Both must be below 2.309. The two excesses sum to less than $0.033$. The following small rational interval check details the last comparison. For each $i=0,\ldots,1549$, on $[i/10000,(i+1)/10000]$ bound the two radii below by $r_-((i+1)/10000)$ and $r_+(i/10000)$ respectively. Round both lower bounds down to multiples of $10^{-12}$ by integer square roots, obtaining $v_-,v_+$. Skip only intervals with $v_+\ge2.309$. In every remaining interval **pairs.py** checks
$
 f_0(v_-)+f_0(v_+)<0.033 .
$
Monotonicity on the stated range proves the assertion throughout each interval. Six groups of cost at most $0.033$ give (3).

### Applying the two overlaps together

The ball estimate of Section 4 with $\pi>3.14159$ gives the slightly sharper lower bound $0.42237$. The analogous calculation for side-2 cubes uses the same integer multiplicity inequality and a window enlarged by $\sqrt3$. It gives a normalized ordered-pair sum per center of at least $2-2/(8\rho)\ge5/27$ in the limit inferior. The two overlaps may occur at the same displacement. Inequality (3) bounds the excess of their **sum** over the available margin. The resulting loss per center is at least $10^{-9}(2(0.42237)+0.48(5/27)-0.198)$. Since $V/I_K>0.3673$ by Section 4, we obtain
$
 \delta_T(T)\le0.367351483369992338
 -\frac{0.3673}{10^9}\big(2(0.42237)+0.48(5/27)-0.198\big)
 <0.367351483099795848 .
$
This implies the upper bound $0.918378707749489620$ for translates of the corresponding cuboctahedron.

For a direct independent calculation of the radial bounds in **pairs.py**, let $P(n)$ be the sum of the first $n$ entries of a weight row, extended by zeros. At an integer scaled radius $k=10r$ the allowed range of the second scaled radial variable for first variable $u$ is $[|u-k|,u+k]$. The integrated row at either endpoint varies linearly on each unit bin. On bin $i$ its endpoint differences therefore contribute
$
 w_i[P(i+k)+P(i+1+k)-P(|i-k|)-P(|i+1-k|)]
$
to $200\cdot 10^{10} L(k/10)$. Sum over all rows and bins. Half the derivative in the local variable $10r-k$ in the same units is $\sum w_i(w_{i+k}+w_{i-k})$ using odd extension $w_{-j-1}=-w_j$ on the second factor. This follows by differentiating the two moving endpoints. These values give the left ordinate and the increment to the middle ordinate, with the right ordinate supplied by the next knot. This also checks the derivative from the next bin.

## 6. Reproduction and credit

Replay the [pinned base and profile release](https://github.com/andrewaschoen/optimization-constants-certificates/tree/c2b051c6ffd3b49b0c78f4179ff3960e5e337c27/102f/degree42) as directed there. Verify the $97/10^9$ Cartesian output from **compact.py** has maximum depth at most 47. Its reported counts are 5,021 nodes, 2,330 accepted leaves and 181 outside. The separate dense **ordered.py** simplex check has 133 leaves. Then, from this supplement's directory in the same checkout, run

```sh
shasum -a 256 -c SHA256SUMS
cp ../degree42/ordered.py ../degree42/verify_profile_grok.py ../degree42/witness.json .
python3 -IBOS -u strengthen.py && python3 -IBOS -u pairs.py
```

Check for `passed` after the full-key simplex proof and `paired arithmetic passed` after the paired comparison. The scalar output of the first script alone is conditional on the subsequent simplex proof. The guarded comparison uses 222 accepted leaves at maximum depth 25. The script verifies hashes and exact code differences, cross-checks the two radial constructions, checks the five interval calculations and runs the strengthened full-key simplex test.

Andrew Adams Schoen directed the work and authorized submission of verified improvements. OpenAI Codex developed the additional box-width argument, derivative refinement, paired overlap estimate and full-key verification, including a separate audit that identified the missing-key issue in a general sparse acceptance test. Grok contributed the original witness, profiles and profile code. The [earlier release](../degree42/README.md#6-provenance-changes-and-license) credits Anders Houlberg, Felix Kamieth and Theo Coleman for the underlying methods, licensed data and scale, and Nakul Tiruviluamala for the external verifier. Copyright (c) 2026 Anders Houlberg. Copyright (c) 2026 Felix Kamieth. This supplement includes a one-line adaptation of Grok's profile verifier, as described in Section 3. The integer witness is unchanged. The supplement retains [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) with the [full license and disclaimer](LICENSE). No upstream endorsement is implied. This is an automated project review with no claim of independent human verification or formalization.

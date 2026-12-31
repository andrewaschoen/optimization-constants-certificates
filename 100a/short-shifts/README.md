# Two hexagons and a three-scale Fourier bound for triangle avoidance

Andrew Adams Schoen, 31 December 2026. Computational result pending third-party verification.

For every Lebesgue-measurable subset of the plane containing no unit equilateral triangle, its square upper Banach density satisfies
$$
 \boxed{d^*\le545068258947/10^{12}=0.545068258947.}
$$
This improves the [merged 0.546240575785 bound](https://github.com/andrewaschoen/optimization-constants-certificates/tree/bc0b837656334703d9a811672311ee9b00c81ea1/100a) by $0.001172316838$. The [continued finite comparisons](../continued) give $0.545068722319$ separately. The argument below uses a short-displacement inequality to recover $463372/10^{12}$ more from the **same** spectral polynomial. It replaces the [previous tail correction](../forced-tail).

## Reproduction

The [finite proof](../continued/README.md) and this proof use the same [Tiruviluamala v4 input](https://github.com/theslyprofessor/opt-certs-2026-12/tree/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4). In the directory of this note use the following commands with Python 3.10 or later, python-flint (tested with 0.9.0), a C++17 compiler with signed 128-bit integers such as Clang or GCC, and curl.

~~~sh
curl -fsSL https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4/certificate.json -o certificate.json
(cd ../continued && sh replay.sh ../short-shifts/certificate.json)
sh pair.sh certificate.json 534317150369
~~~

For an offline replay use an existing copy of the pinned input. Both stages require its SHA-256 to be `f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f`. Check that the first stage prints the same finite cap $534317150369$ supplied in the last command. The smaller of the two density endpoints is the conclusion here. The finite proof gives a second maximization command. The last script runs both phase checks, two versions of the arithmetic and eight rejection controls. The logs record the submitter-side runs of those steps.

## A geometric estimate at every scale

Let $f$ be the indicator of a square-periodic avoiding set, let $d$ be its mean and let $p(s)$ be the product mean at separation $s$, with uniform translation modulo the periods and a uniform orientation. Then
$$
 D(s)=d-p(s)
$$
is the probability of the ordered pattern 10. It is half the probability of disagreement. If a displacement is the sum of displacements of lengths $r_1,\ldots,r_j$, the triangle inequality for disagreement along the path, averaged over uniform rotation and translation, gives $D(s)\le\sum_i D(r_i)$. In particular $D(kr)\le kD(r)$ for positive integers $k$.

Put $c=1/\sqrt3$. Draw six rays at angular intervals of $60^\circ$ from $x$. A ray is good when the center and the sites at radii $c$ and 1 on that ray are all occupied. Adjacent good rays would give a unit equilateral triangle through $x$ and the two outer sites. Three good rays must therefore alternate around the six rays. But then their three inner sites form a unit equilateral triangle. Thus there are at most $2f(x)$ good rays.

Each ray is good with probability at least $d-D(c)-D(1-c)$, by charging the first transition from 1 to 0 along its two steps. Taking expectations gives
$$
 D(c)+D(1-c)\ge 2d/3. \tag{1}
$$
This uses two concentric hexagons. The additional inner sites are essential to the alternating case.

For $0<r\le 1-c$ each displacement of length $s\in\{c,1-c\}$ is a sum of $\lceil s/r\rceil$ vectors of length $r$. If there is more than one step, take all but the last two parallel to the displacement and the last two symmetric about its direction. Thus $2d/3\le(1/r+2)D(r)$. For $r>1-c$ either displacement can be made in two steps of length $r$, so $D(r)\ge d/6$. As $r-2r^2\le1/8$, we obtain for every $r\ge0$
$$
 D(r)\ge\frac{2d}{3}(r-2r^2). \tag{2}
$$
As a check, a randomly translated and rotated stripe set of period $\sqrt3$ and width $\sqrt3/2$ has $D(s)=2s/(\pi\sqrt3)$ on $[0,\sqrt3/2]$. The left side of (1) is $2/(\pi\sqrt3)$, exceeding $1/3$.

## Coupling short translations to the spectral measure

Write $\mu$ for the measure putting mass $|\widehat f(j)|^2$ at $2\pi|j|/P$, where $P$ is the square period and the coefficients use normalized area. By Parseval it has mass $d$, atom $d^2$ at zero and Bessel transform $p(s)=\int J_0(st)\,d\mu(t)$.

Use $T=3960$ and $m=128$. For each positive integer $q$ take $U$ with the gamma law of shape $m$ and rate 1. Given $U$, let $R_q$ be the norm of a centered planar Gaussian of coordinate variance $2U/(qT^2)$ and independent coordinates conditional on $U$. Its vector characteristic function at angular frequency of norm $t$ is
$$
 1-W_q(t)=\left(1+\frac{t^2}{qT^2}\right)^{-m}.
$$
Indeed the Gaussian characteristic function is $\exp(-Ut^2/(qT^2))$ conditionally. Moreover $R_q=2\sqrt{UV}/(T\sqrt q)$ in law for an independent unit exponential $V$. Integrating the powers against the gamma densities gives
$$
 L_q=\mathbb E R_q=\frac{\pi}{2T\sqrt q}\prod_{j=1}^{m-1}\frac{2j+1}{2j},\qquad
 N_q=\mathbb E R_q^2=\frac{4m}{qT^2}.
$$

For each row $(q,k,a,\lambda)$ below, $k$ is an integer, $1/k^2<a<1/k$ and $\lambda>0$. Define $\psi_{q,k,a}=W_q(t)-aW_q(kt)$. Isotropy and the finite mass of $\mu$ give
$$
 \int\psi_{q,k,a}\,d\mu=\mathbb E[D(R_q)-aD(kR_q)]
 \ge \frac{2d}{3}(1-ka)(L_q-46M_{3,q}) . \tag{3}
$$
Here $M_{3,q}=\mathbb E R_q^3=(6m+3)L_q/(qT^2)$. We use $D(kR_q)\le kD(R_q)$ and the [averaged subdivision bound](Pairing.md), which sharpens the direct application of (2) by pairing displacement lengths that sum to a submultiple of one of the two lags. There is no independence assumption on the values of $f$ at different sites.

## Paying for all three scales together

The parameters are as follows. The third column gives the integer numerator of $a$ over $10^8$.

| $q$ | $k$ | $10^8a$ | $\lambda$ |
|---:|---:|---:|---:|
| 535 | 2 | 34593422 | 16850076694 |
| 22910 | 2 | 25211532 | 1998059070 |
| 23552 | 2 | 25205756 | 4975406960 |

A numerical linear program suggested the rows. Its optimization status plays no role. The inputs from the [finite and radial proof](../continued/README.md) are
$$
 1000000000003 d+\int H\,d\mu\le534317150369,\quad
 H(t)=\sum_{r} w_r J_0(rt),\quad H(0)=-19724771957,
$$
and $H(t)\ge-M$ for all $t\ge0$, with $M=19725641835$. The [phase proof](Phase.md) establishes a single inequality for the entire sum,
$$
 H(t)+M\ge\sum_{\rm rows}\lambda\psi_{q,k,a}(t)\quad(t\ge0). \tag{4}
$$
For $t\le3960$ the right side is nonpositive. Two independent fixed-point recurrences bound the Bessel sum on $[3960,1003960]$, accounting for phase, arithmetic and interpolation errors between samples. The absolute envelope covers the remaining infinite interval. The [phase log](phase.log) records both covers.

Every multiplier vanishes at zero. Integrating (4) off zero and applying (3) yields
$$
 \int_{t>0}(H+M)\,d\mu\ \ge\ \frac{2d}{3}\sum_{\rm rows}\lambda(1-ka)(L_q-46M_{3,q})\ \ge\ 833350d.
$$
For the last inequality [clear.py](clear.py) uses $\pi>314159265/10^8$ and $\sqrt q<(\lfloor\sqrt{10^{20}q}\rfloor+1)/10^{10}$. The former follows from Machin's formula by taking eight terms for $\arctan(1/5)$ and three for $\arctan(1/239)$ with the indicated signs. The latter is by squaring. The final floor has a reserve greater than $0.037$. A second [arithmetic check](stress.py) uses the central binomial coefficient $2m\binom{2m}{m}/4^m$ for the product in $L_q$, and the integer square root of the scaled discriminant for the endpoint.

The zero mode contributes exactly $-19724771957d^2$ to $\int H\,d\mu$ and the other modes contribute at least $-M(d-d^2)+833350d$. We conclude
$$
 869878d^2+980275191518d\le534317150369.
$$
For $L=10^{12}$ put $P(n)=869878n^2+980275191518nL-534317150369L^2$. The [arithmetic log](arithmetic.log) gives
$$
 P(545068258946)=-89148754416835604851752,\qquad
 P(545068258947)=891127385386938306875302.
$$
The polynomial increases for $n\ge0$. This proves the periodic bound. For an arbitrary measurable avoiding set take a compact subset of its intersection with a square of side $s$, losing at most one unit of area, and repeat it with square period $s+2$. Different copies have distance at least two. Thus the original area in any such square is bounded by $0.545068258947(s+2)^2+1$. Division by $s^2$ and passage to the upper limit prove the assertion uniformly in the square's position.

## Attribution and licensing

This calculation uses the [continued comparisons and their credits](../continued/README.md#credits-and-scope), including Nakul Tiruviluamala's pinned input. Andrew Adams Schoen directed and authorized the work. OpenAI GPT-6.3 Astra in Codex automated the research, software, mathematical checks, writing and submission. Supplementary OpenAI Codex work under the same direction contributed the two-hexagon argument, Bessel phase estimate, mixture method and displacement pairing. Gemini's separate midpoint suggestions are unused. The automated cross-checks do not constitute independent third-party review. No human verification of the mathematics or references is claimed.

Copyright 2026 Andrew Adams Schoen. This new text is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The included programs are licensed under the [MIT license](../continued/LICENSE.md#mit-license). External inputs retain their own licenses.

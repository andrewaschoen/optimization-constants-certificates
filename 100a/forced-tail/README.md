# A forced Fourier tail for unit equilateral triangle avoidance

Andrew Adams Schoen, 31 December 2026. Proposed bound for problem 100a, pending independent verification.

$$
\boxed{C_{100}\le 545510954243/10^{12}=0.545510954243.}
$$

This note adds an analytic step to the [extended overlap certificate](https://github.com/andrewaschoen/optimization-constants-certificates/tree/639a438dfc5f4100f10bdc45cd29d3f54cc0c78e/100a/extended). Its finite and continuum calculations are unchanged. The Fourier spectrum of a binary avoiding indicator with positive mean must put mass where the Bessel bound has slack. The correction to the linear coefficient is 72050. It lowers the previous upper endpoint by $40095/10^{12}$.

## 1. Inputs and conventions

Take a periodic avoiding indicator $f$ on the plane, with square period $P$ and mean $d$. Use area-normalized Fourier coefficients, and write $\mu$ for the measure putting mass $|\widehat f(k)|^2$ at $2\pi|k|/P$, for $k\in\mathbb Z^2$. Its mass is $d$ and its atom at zero is $d^2$. Let $p(r)$ be the mean product at two points separated by a uniformly directed displacement of length $r$, averaging the first point uniformly modulo the period as well.

The inputs are §§2–3 of the [pinned proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/639a438dfc5f4100f10bdc45cd29d3f54cc0c78e/100a/extended/README.md). Write $H$ for its sum of 294 weighted Bessel functions. Here $M$ is the **positive** magnitude of its negative floor, $M=19725641835$. We use
$$
 1000000000003d+\int H\,d\mu\le534750698708,\quad H(0)=-19724771957,
$$
$$
 H(t)\ge-M\quad(t\ge0),\qquad
 H(t)\ge-19312017673\sqrt{32768/t}\quad(t>0).
$$
The last inequality uses the absolute sum in the [radial log](../extended/radial.log). The estimate $|J_0(rt)|\le\sqrt{2/(\pi rt)}$ used there holds at **every** positive argument, so its value at 32768 scales by the indicated factor, including below 32768.

Set $T=31410$. Since
$$
 TM^2-32768\,(19312017673)^2=703163959877345583778>0,
$$
we have $H(t)+M\ge M(1-\sqrt{T/t})_+$ for $t>0$, where $x_+=\max(x,0)$. We take the positive-part expression to be zero at $t=0$.

## 2. Short translations

Write $D(r)=d-p(r)$. This is half the probability that the bits differ because the two marginals are equal. If a displacement of length $r$ is the sum of displacements of lengths $r_i$, then
$$
 D(r)\le\sum_i D(r_i)
$$
by the triangle inequality, rotating the entire path uniformly and averaging its initial point.

On a uniformly placed unit equilateral triangle, the probability of exactly one occupied site is $3d-6p(1)=6D(1)-3d$. Indeed the count $n$ is 0, 1 or 2, and $n-2\binom n2$ is the indicator of a singleton. Take the two triangles on opposite sides of one unit edge. If the occupation bits at their opposite vertices differ, exactly one of the counts is odd. Hence
$$
 2D(\sqrt3)\le 2(6D(1)-3d).
$$
A unit vector is a sum of two vectors of length $\sqrt3$, so $D(1)\le2D(\sqrt3)$ and $D(1)\ge 6d/11$.

For $0<r<1$ take $m=\lceil1/r\rceil$. A unit vector is a sum of $m$ vectors of length $r$. Take the first $m-2$ steps along it, then two symmetric steps for the remaining length in $(0,2r]$. Consequently
$$
 D(r)\ge \frac{6d}{11}(r-r^2),\qquad D(2r)\le2D(r). \tag{1}
$$
The first follows from $1/m\ge r/(1+r)\ge r-r^2$ and extends trivially to $r=0$ and $r\ge1$.

## 3. A rational spectral multiplier

Take $N=\sqrt8\,T$. Let $U$ have density $e^{-u}$ on $u>0$. Conditional on $U$, take a centered planar Gaussian vector $Z$ of covariance $(2U/N^2)I$. Its length $R$ satisfies
$$
 \mathbb E R=\frac{\pi}{2N},\qquad \mathbb E R^2=\frac4{N^2}.
$$
Indeed $R=2\sqrt{UV}/N$ in distribution for an independent copy $V$ of $U$, and $\mathbb E\sqrt U=\sqrt\pi/2$. The characteristic function at frequency of length $t$ is $\mathbb E e^{-Ut^2/N^2}=1/(1+t^2/N^2)$. The law is isotropic. Thus Parseval and (1) give
$$
 \int \psi(t)\,d\mu(t)=\mathbb E[D(R)-D(2R)/3]
 \ge \frac{2d}{11}\left(\frac{\pi}{4\sqrt2 T}-\frac{1}{2T^2}\right),
$$
where, putting $s=\sqrt{t/T}$,
$$
 \psi(t)=\frac{s^4}{8+s^4}-\frac{4s^4}{3(8+4s^4)}
 =\frac{8s^4(s^4-1)}{3(8+s^4)(8+4s^4)}.
$$
Only bounded multipliers against a finite positive measure are integrated.

For every $t\ge0$,
$$
 \psi(t)\le \frac{22}{25}(1-\sqrt{T/t})_+. \tag{2}
$$
For $0\le s\le1$ this follows by sign. For $s>1$, cancel $s-1$ and multiply by the positive denominators. The required difference is
$$
 66(8+s^4)(8+4s^4)-200s^5(s^3+s^2+s+1)
 =4224+8s^4(8s^4-25s^3-25s^2-25s+330).
$$
With $z=s-3\ge-2$, the inner quartic is $3+14z+z^2(182+71z+8z^2)$. The parenthesis is at least 72, hence the quartic is strictly positive.

## 4. Clearing the bound

Since $\psi(0)=0$, the zero mode can be treated at its exact value while using (2) off zero. We obtain
$$
 \int_{t>0}(H(t)+M)\,d\mu(t)
 \ge \frac{25M}{22}\int\psi\,d\mu
 \ge 72050d.
$$
For the last step use $\pi>3.1415$ and $\sqrt2<1.4143$. The integer difference after clearing denominators is
$$
 50M(31415T-2\cdot14143)-72050\cdot22\cdot11\cdot4\cdot14143 T^2
 =15555151285752000>0.
$$
It follows from §1 that
$$
 869878d^2+980274430218d\le534750698708.
$$
With $L=10^{12}$ define $Q(n)=869878n^2+980274430218nL-534750698708L^2$. Then
$$
 Q(545510954242)=-535966186248643700256808,\qquad
 Q(545510954243)=444309193025312008858022.
$$
The polynomial increases for nonnegative arguments. This proves the claimed periodic bound. Given any Lebesgue-measurable avoiding set, choose translated side-$a$ squares whose fractions tend to its upper Banach density as $a\to\infty$. Inside each take a compact subset of its occupied part losing at most one unit of area. Repeat this subset with period $a+2$ along each axis. The distance between distinct copies is at least two. The resulting periodic avoiding densities have the same limit, so the bound applies.

## Replay and attribution

Use [the pinned version of the input certificate](https://github.com/andrewaschoen/optimization-constants-certificates/tree/639a438dfc5f4100f10bdc45cd29d3f54cc0c78e/100a/extended), or the identical sibling directory at the commit introducing this note. Run `sh replay.sh` there with Python, python-flint, curl and a C++17 compiler. Its README gives the second finite maximizer command. The old endpoint printed by those programs is intentional. Take the three constants of the finite inequality, the spectral floor and the absolute tail sum from that replay, then apply §§1–4 above. The last arithmetic can be reproduced in Python with integers alone.

```python
T, M, L = 31410, 19725641835, 10**12
print(T*M*M - 32768*19312017673**2)
print(50*M*(31415*T - 2*14143) - 72050*22*11*4*14143*T*T)
for n in (545510954242, 545510954243):
    print((869878*n + 980274430218*L)*n - 534750698708*L*L)
```

This uses the overlap proof and its [full list of credits](../extended/README.md#credits-and-scope), including the probes and spectral polynomial from Nakul Tiruviluamala's [v4 certificate](https://github.com/theslyprofessor/opt-certs-2026-12/tree/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4). Andrew Adams Schoen directed and authorized the research. OpenAI GPT-6.3 Astra in Codex automated the derivation, checking, writing and submission. No human or independent third-party verification is claimed. The separate midpoint proposals from Gemini are unused.

Copyright 2026 Andrew Adams Schoen. The new text is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The arithmetic snippet is available under the [MIT license](../extended/LICENSE.md#mit-license). The upstream data and programs keep their respective licenses.

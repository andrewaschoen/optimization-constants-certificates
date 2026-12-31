# An interval check using the leading Bessel phase

This supplement to the [overlap calculation](https://github.com/andrewaschoen/optimization-constants-certificates/tree/639a438dfc5f4100f10bdc45cd29d3f54cc0c78e/100a/extended) checks a stronger pointwise inequality on the positive half-line. It uses the same 294 coefficients. The spectral zero mode is accounted for separately.

For angular frequency $t$ put $H(t)=\sum_r w_r J_0(rt)$, $M=19725641835$, and let
$$
 P(t)=\sum_r A_r\cos(rt-\pi/4),\quad
 A_r=w_r\sqrt{2/(\pi r)},\quad W=\sum_r |A_r|.
$$
For any $t\ge T>0$ we use
$$
 |\sqrt t H(t)-P(t)|\le\sum_r |A_r|/(4rT). \tag{1}
$$
Here is a proof of the phase estimate. Put $Y(x)=\sqrt{\pi x/2}J_0(x)$. As established in the cited calculation, $|Y|\le1$, $Y''+Y=-Y/(4x^2)$ and $Y(x)-\cos(x-\pi/4)\to0$ by the leading Bessel asymptotic. Then
$$
 Y(x)-\cos(x-\pi/4)=-\int_x^\infty \sin(u-x)\frac{Y(u)}{4u^2}\,du.
$$
Both sides solve the same inhomogeneous equation and decay, and the only decaying solution of the homogeneous equation is zero. The integral is bounded by $1/(4x)$, proving (1).

Using the local letter $m$ for mesh density, for a mesh of spacing $1/m$ beginning at $T$ and ending at $B$, the error of linear interpolation of $P$ is at most $\sum_r |A_r|r^2/(8m^2)$. This follows from the two-node interpolation remainder. Each block includes both endpoints. Its minimum sampled integer value less the phase, interpolation and arithmetic errors therefore bounds $\sqrt t H(t)$ from below everywhere on it.

## Complex recurrence

The first implementation uses $Q=2^{50}$. Arb validates an integer approximation within one unit for $A_r$, and for both coordinates of $Q$ times the complex initial phase and the complex unit step. The computation uses the integer approximations even if the preliminary float conversion rounded unexpectedly. A failed enclosure stops verification.

Write $z_i$ for the stored complex phase divided by $Q$. Multiply by the stored step at each iteration, truncating each coordinate towards zero at the same scale. Since each stored coordinate in physical units has absolute value at most two by the guard, the Euclidean error relative to the exact unit phase is at most $(2+6i)/Q$. Indeed it starts below $2/Q$ and grows by at most $(2\sqrt2\cdot\sqrt2+\sqrt2)/Q<6/Q$ at one step, comparing with multiplication by the exact unit step. After amplitude rounding and integer truncation the nodal sum error over $n$ terms at all indices up to $k$ is at most
$$
 W(2+6k)/Q+3n .
$$
Every phase product and sum fits in a signed 128-bit integer since the product sums have size at most $8Q^2$ and the rounded weights have magnitude at most $4\cdot10^{12}$. Each accumulated sum of at most 400 terms of magnitude at most $8\cdot10^{12}$ fits in a signed 64-bit integer.

## Scalar recurrence

The second check uses $Q=2^{60}$ and directly encloses the first two cosines on its own mesh and the cosine of the step. For each radius let $u=r/m$. The scalar recursion is $x_{j+2}=2\cos(u)x_{j+1}-x_j$, with integer-truncated multiplication using the rounded step cosine. The additive error in a single step is at most $5/Q$ since the iterates are guarded by two. In the difference equation the propagation factors are $U_l(\cos u)$ for the Chebyshev polynomials of the second kind. These have magnitude at most $l+1$ by their sum of $l+1$ unit complex numbers, including at endpoints by continuity. Thus the initial errors of at most $1/Q$ and the subsequent errors give a bound $4(k+2)^2/Q$ for every cosine through index $k$, by summing the arithmetic progression. Use the same extra $3n$ for amplitudes and truncation. Products before division are bounded by $8Q^2$, within a signed 128-bit integer, and accumulated sums obey the same 64-bit bound as before.

## From block minima to the multiplier

Use $T=3960$, $B=1003960$, and the three rows $(q,2,a,\lambda)$ in the [short-displacement proof](README.md), with $m=128$ now denoting a gamma shape parameter. For each row set
$$
 \psi(t)=1-a-(1+x)^{-m}+a(1+4x)^{-m},\qquad x=t^2/(qT^2).
$$
Our assertion is the single combined comparison
$$
 H(t)+M\ge \sum_{\rm rows}\lambda\psi(t)\quad(t\ge0). \tag{2}
$$
The derivative of each multiplier in its own $x$ has the sign of $((1+4x)/(1+x))^{m+1}-4a$. It changes sign precisely once from negative to positive. Both checks verify $\psi(T)<0$ by integer comparison. As $\psi(0)=0$, the original floor suffices up to $T$. The positive part is nondecreasing and bounded by $1-a$. Write $V(h)=\sum\lambda\max(0,\psi(h))$ and $V(\infty)=\sum\lambda(1-a)$.

On a closed block $[l,h]$ let $-b\le0$ be the lower bound for $\sqrt t H(t)$ including all errors, truncated at zero if positive. The complex calculation uses a mesh of spacing $1/8$ and blocks of length 16. It takes $H(t)\ge-\lfloor\sqrt{b^2/l}\rfloor-1$. It compares this lower bound plus $M$ with $V(h)$ using exact fractions. In reverse order, a block with floor at least as large as a previously certified later floor follows from monotonicity. For $t\ge B$ it uses $H(t)\ge-W/\sqrt B$ from the all-argument energy estimate and compares with $V(\infty)$.

The separate scalar calculation uses spacing $1/5$, blocks of length 20 and every block individually. It rounds each weighted positive part up to a multiple of $10^{-8}$, sums to $V^+(h)$ and checks
$$
 S=M-V^+(h)>0,\qquad lS^2\ge b^2.
$$
It similarly checks $M-V(\infty)>0$ and $B(M-V(\infty))^2\ge W^2$. Writing $a=A/10^8$, $Q_0=qT^2$, $r=Q_0^{128}$, $y=(Q_0+h^2)^{128}$ and $z=(Q_0+4h^2)^{128}$, the multiplier numerator over $10^8 yz$ is $10^8(y-r)z-A(z-r)y$. The inputs from the trigonometric functions and the error constants are enclosed by Arb. Neither floating-point samples nor approximate optimization determine acceptance.

The [complex verification](phase.py) uses [integer rotations](phase.cpp). The [scalar verification](second.py) uses [a real recurrence](second.cpp) and independently reads the pinned weights and radii. Each verifies (2) in conjunction with the original low-frequency bound. Either recurrence suffices. The [log](phase.log) includes the error bounds and the eight rejection controls.

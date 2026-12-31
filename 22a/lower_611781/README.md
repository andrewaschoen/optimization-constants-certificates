# A lower bound of 6.11781 for the tight knot constant

Andrew Adams Schoen · 31 December 2026 · Unrefereed, AI-assisted

For a knot or finite link of crossing number $c>0$, write $L$ for its total length in units of tube **radius**. The proposed bound is

$$
 C_{22a}=\inf\frac{L}{c^{3/4}}\ \ge\ 6.11781 .
$$

This improves the corrected $6.1156906$ bound of [Schoen, 29 December 2026][base]. It uses the same Fourier and interval certificates. The new step measures the volume on which the angular and spatial derivatives of one curvature test can both be nearly sharp. No additional search over embeddings or test functions is required.

## 1. Inputs and conventions

The definitions of thickness and the reduction to smooth links of reach at least one are given in [the link argument](Links.md). Take $R=(3L/4)^{1/3}$. The open unit tube $U$ has volume $\pi L=4\pi R^3/3$. Write $G_P$ for the unsigned Gauss integral on ordered pairs from different components or at shorter arclength separation at least $\pi$ on one component. We have $4\pi c\le G_P$ by the modified-crossing lemma in [Varlamov and Klotz, §2][vk].

Use [Lower, §§1–7][lower], including the [corrected transform][audit], [Local][local], [Disk][disk], [Gain][gain] and [Mixture, §§1–5][mix] at their pinned revision. Here is the part of their argument needed below.

* For $0<h<\pi$ let $\gamma_h(t)$ be the centered moving average of the original arclength parametrization over length $h$. Set $C_h=\operatorname{TC}(\gamma_h)$, summing over components. With $W_h$ from Lower §3 and $I=\int_0^\pi W_h C_h\,dh$, one has $I>I_0=15.56035$. Gain's extra deduction $.1438$ uses a separate nonnegative weight.
* For a test with outer radius $d_iR$ and inner radius $a_iR$, Mixture (1) bounds $(1-D_h/R^3)C_h$ from below by its spatial term. Here $D_h=b_h^3\sqrt{1+b_h}$ and $b_h=1-h^2/24$. Denote the mixture average of the right side of that equation by $S_h$. Let $Z$ be the radial integral in Mixture §3 before normal-disk averaging. In that notation $\int W_h S_h\,dh\ge Z$, $\int W_h D_h C_h\,dh>14.657$, and $\int W_h S_h/(1-D_h/R^3)\,dh\ge Z/(1-.9298/R^3)$.
* Mixture §4 gives $Z\ge (4P/3)R^2\mathbb E F(s)$ for $P=1.143909$, $s=|z-w|/R$ and independent uniform $z,w\in U$. Its sets 1 and 2 apply from $R=3.88$ and $4$, respectively. The pair term in Lower §6 has prefactor $16R^4/9$. Thus subtracting $m'Z$ amounts to subtracting $\delta F$ from the radial kernel with $\delta=3Pm'/(4R^2)$. Mixture verifies the required monotonicity and continuation for all $\delta$ from zero through $.057$ and $.054$, respectively. Rearrangement on the ball then gives the deduction $m' Q_i R^2$, with $Q_1=1.02142$, $Q_2=1.026101$.

These inputs give the following budget, with $J(R)$ the deduction after rearrangement. We will improve $J$ while keeping the other coefficients.

$$
4\pi c\le G_P\le mR^4+bR^3+tR^2-d+e_0\exp(-4\eta R^2)-J(R),
$$

$$
(m,b,t,d,e_0,\eta)=(1.635843697,.076970327,1.018564514,1.28960161,1.13813712,.091067).
$$

## 2. A joint loss

Suppose $3.88\le R\le5.5$. First $\int W_h\,dh\le2$. Indeed, testing $x=1$ in the minimum of Lower §3 gives $W_h\le2\sin h\,B(2\sin(h/2))$. Its majorant integrates to $2\int_0^2 r B(r)\,dr$. Local gives $B(r)=4\int_0^{\pi/2}\sin^2\theta\,J_0(r\sin\theta)\,d\theta$ where $J_0$ denotes its planar probability density $J$. Hence $\int_0^\infty rB(r)\,dr=2\pi\int_0^\infty rJ_0(r)\,dr=1$.

Fix $h,t$ and put $y=\gamma_h(t)$, $v=y'/|y'|$, $k=|v'|$ and $n=-v'/k$ when $k>0$. For $k=0$ take any unit normal. Derivatives are in original arclength. We have $k\le1$ and $|y'|\ge2/\pi>.636$. Use polar coordinates $y-w=sR\omega$, $u=\omega\cdot v$, and longitude $\phi\in[-\pi,\pi]$ about $v$ measured from $n$. Here $s$ measures distance from $y$.

In the test of Mixture §1 keep the angular cutoff $0<\epsilon<\pi/4$. Its spherical gradient $g_v$ in $v$ is a nonnegative multiple of the projection of $\omega$ on $v^\perp$. The following bounds hold for each member of either mixture.

1. $|g_v|\le1$, and for $s<a_i$ one has $|g_v|\le(1+s/a_i)/2$. For the latter add $(1-a_i/d_i)s/(2a_i)$ to the uncorrected bound $(1+s/d_i)/2$.
2. For $s>a_i$ the spatial derivative along $v$ exceeds the retained estimate by at least $(1-u^2)/(2sR)$. For $a_i<s<d_i$ the added term is $(1-s/d_i)u/2$. Its derivative is $-1/(2d_iR)+(1-u^2)/(2sR)$ and only the first term was retained. For $s>d_i$ the cutoff test has derivative in $u$ at least $1-2\epsilon/\pi\ge1/2$, by the integral in Lower §4 with $p=1$. The retained estimate there is zero. The two spherical boundaries have zero volume.

The angular integral over the ellipsoid $E$ of Mixture §2 vanishes by symmetry about $v$. Its volume fraction is $D_h/R^3\le\sqrt2/R^3<.025$. Outside $E$ the angular estimate spent $k$ in place of $k n\cdot g_v$. Multiplying the spatial saving by $|y'|$ and using $k\le1$, the joint saving there is at least $k\ell$ with

$$
 \ell=1-n\cdot g_v+\frac{.636}{2Rs}(1-u^2)\mathbf1_{s>a_i}.
$$

Put $B_*=2.61$, $T=.021$. For $0<x\le T$, the volume of $\{\ell<x,\ s\le B_*\}$ divided by $|U|$ is at most

$$
 \frac{1.43}{\pi}\left(6a_i^3+\frac{R B_*^4}{.636}\right)x^{3/2}<200x^{3/2}.
$$

Indeed $\ell<x$ implies $\cos\phi>0$ and $1-\cos\phi<x$. Thus $|\phi|<1/4$ and $1-\cos\phi\ge(\phi/1.43)^2$ by the fourth-order cosine bound. For $s<a_i$ we must also have $s>a_i(1-2x)$. The shell has volume fraction at most $6a_i^3x$ and the longitude fraction is at most $1.43\sqrt{x}/\pi$. For $s>a_i$ the fraction in $u$ at fixed $s,\phi$ is at most

$$
 \frac{2Rs}{.636}\big(x-(\phi/1.43)^2\big)_+ .
$$

This uses $1-\sqrt{1-z}\le z$ for $0\le z\le1$ and the trivial bound for $z>1$. The longitude average of the positive part is $(2/3)(1.43/\pi)x^{3/2}$. Integrate against $3s^2\,ds$ up to $B_*$ and use $a_i\le1.70$ in both sets. Bounding by the entire ball allows arbitrary tube directions.

Let $q_{ht}=\Pr_w(s>B_*)$ and $q=\Pr_{z,w}(|z-w|\ge2.24R)$ for uniform tube points. Integrating the complementary volumes over $0<x<T$ gives

$$
 \mathbb E_w[\mathbf1_{U\setminus E}\ell]\ge T(.975-80T^{3/2})-Tq_{ht}>.015-Tq_{ht}.
$$

Every point $z$ of the original normal disk at $t$ satisfies $|z-y|\le1+\pi^2/24<1.412<(.37)R$. Consequently $s>B_*$ implies $|z-w|>2.24R$ throughout that disk. Integrating with its normal Jacobian, whose disk integral is $\pi$, gives $\int kq_{ht}\,dt\le Lq$. Integrate the full derivative over the closed curves, take the mixture average and let the cutoff tend to zero as in Mixture §2. This yields

$$
 (1-D_h/R^3)C_h\ge S_h+.015 C_h-TLq. \tag{1}
$$

All derivatives here precede integration over the ellipsoid. The argument makes no differentiation of a moving domain.

## 3. Paying for the tail before rearranging

For $3.88\le R<4.1$ integrate (1) against $W_h\,dh$ and use §1. This gives

$$
 I\ge Z+14.657/R^3+.015 I_0-2TLq .
$$

For $4.1\le R\le5.5$ divide (1) by $1-D_h/R^3$ first. In the last two terms use $1\le(1-D_h/R^3)^{-1}<1/.975$. In the first term retain the multiplicative estimate of §1. Moving $.015 I$ to the left gives

$$
 I\ge \frac{Z}{.985(1-.9298/R^3)}-\frac{2TLq}{.975(.985)} .
$$

Use set 1 up to $R=4$ and set 2 from $4$ onward. In the second formula the coefficient $\delta$ of §1 is at most $3P/(4(4.1)^2(.985)(1-.9298/(4.1)^3))<.05253<.054$. Starting this stronger formula at the old switch $4.04$ would exceed $.054$.

In either case the constant continuation at $s=2$ in Lower §6 majorizes the adjusted kernel by at least $.0129$ for $s\ge2.24$, now measuring distances between tube points. Indeed $F(2)\le.15470$ and $F=0$ beyond $2.15$. For $2.24\le s\le\sqrt6$ use the unadjusted drop through $2.24$ and monotonicity, and for larger $s$ use the distant bound. The two margins are bounded below by

$$
 \min(.022,.167-.142)-.00022-.057(.15470)>.0129.
$$

Here $.00022$ bounds the Gaussian at $2$ by the two mixture checks. Thus the loss in passing to the majorant is at least $.0129(16/9)R^4q\ge .088R^3q$, while the larger charge is at most $8T R^3q/(3(.975)(.985))\le.059R^3q$. Subtract that loss before applying rearrangement to the majorant. This pays for the tail without a confinement hypothesis.

We can therefore use these deductions $J(R)$ in §1. The outer two ranges retain the old estimates.

| Radius | Deduction |
|---|---|
| $R<3.88$ | $I_0$ |
| $3.88\le R<4$ | $Q_1R^2+14.657/R^3+.015 I_0$ |
| $4\le R<4.1$ | $Q_2R^2+14.657/R^3+.015 I_0$ |
| $4.1\le R\le5.5$ | $Q_2R^2/(.985(1-.9298/R^3))$ |
| $R>5.5$ | $Q_2R^2/(1-.9298/R^3)$ |

## 4. Closing the bound

Dilate a potential counterexample to $L=A c^{3/4}$, $A=6.11781$. This preserves reach at least one. Since $R^{12}=(3A/4)^4c^3$, we have $R<3.857$ through $c=29$ and $R>3.88$ from $c=30$. Put $y=1/R$, $a=.9298$. Divide the right side of the budget by $R^4$.

In the first range the derivative in $y$ of the exact normalized expression is at most $b+2ty-4(d+I_0-e_0)y^3$ by $(1+x/2)e^{-x}\le1$ for $x\ge0$. This cubic and its derivative are negative at $1/3.857$ and the derivative decreases thereafter. It suffices to bound the expression at that endpoint. At this endpoint and in all remaining ranges, $e_0\exp(-4\eta R^2)<.0052$ by the degree-13 Taylor lower bound on the positive exponential.

Put $D=d-.0052$, $H=m+by+ty^2-Dy^4$. For the first endpoint use $H-I_0y^4$. For the two additive ranges use

$$
 H-Q_i y^2-.015 I_0 y^4-14.657 y^7 .
$$

For the multiplicative ranges use $f=.985$ and $1$, respectively, with the upper polynomial

$$
 H-(Q_2/f)(y^2+a y^5+a^2 y^8).
$$

This follows by truncating the geometric series from below. Each polynomial in the last four ranges is concave on $y\ge0$ because the coefficients from degree two on are nonpositive. At the centers below, evaluate the tangent at both ends of the indicated interval and take the larger value.

| Range in $y$ | Center | Upper bound |
|---|---|---|
| First endpoint | $1/3.857$ | $1.648154$ |
| $[1/4,1/3.88]$ | $1/4$ | $1.648085$ |
| $[1/4.1,1/4]$ | $1/4.1$ | $1.648045$ |
| $[1/5.5,1/4.1]$ | $.2205$ | $1.648146$ |
| $[0,1/5.5]$ | $1/5.5$ | $1.647995$ |

All comparisons are strict. Yet $4\pi c/R^4=4\pi(4/(3A))^{4/3}>1.64816$, by cubing and using $\pi>3.14159265$. This contradicts the normalized budget by more than $.000006$. Passing to infima proves the stated non-strict bound.

## Verification and credit

Run **python3 -I -B -S check.py** with Python 3.10 or later. [The exact checker](check.py) verifies the new scalar inequalities with fractions, including the switch, the five bounds and the final comparison. Only integer arithmetic and the standard library are needed. The script assumes the geometric deductions above and the [earlier certificates][base]. In the earlier revision's 22a/lower directory run verify.py, disk_average.py, gain.py and mixture.py following its README. The old integer split in budget.py is superseded here. The two mixture disk gaps exceed $.000390$ and $.000141$ in the [archived replay][receipt].

The method builds on the work of Arseniy Varlamov and Alexander R. Klotz [VK2026][vk] and the [corrected previous lower bound][base], including the [coefficient correction][audit] following [issue 1641][issue]. Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the proof, checked the arithmetic and prepared the submission. Grok Bot replayed the earlier certificates. No human verification of the new argument or references is claimed. This is a proposed starred bound for review.

[base]: https://github.com/andrewaschoen/optimization-constants-certificates/tree/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a
[vk]: https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex
[issue]: https://github.com/teorth/optimizationproblems/issues/1641
[lower]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Lower.md
[audit]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/audit/Lower-audit.md
[local]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Local.md
[disk]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Disk.md
[gain]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Gain.md
[mix]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Mixture.md
[receipt]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/replay_mb14/replay.log

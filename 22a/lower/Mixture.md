# A curvature test with two radii and a cancellation inside the tube

**Research draft for 22a · 29 December 2026 · unrefereed**

The proposed bound in the unit-radius convention is
$$
 \boxed{\displaystyle\inf_{c(K)>0} L(K)c(K)^{-3/4}>6.1156906.}
$$
The proof builds on [Lower.md](Lower.md) and [Local.md](Local.md). It uses the normal-disk averaging argument and the first five mass bounds of [Disk.md](Disk.md), and the independent constant deduction in [Gain.md](Gain.md). Its two new finite checks are [mixture.py](mixture.py) and [budget.py](budget.py). All the constants used in the checks are rational. The last decimal digits measure the precision of this particular argument. No sharpness is claimed.

The two geometric improvements are local. The first keeps track of how much angular derivative is left in a total curvature comparison. A piecewise linear correction spends that allowance where the rope is most concentrated. The second uses an ellipsoid inside the tube where the angular derivative cancels exactly. Its effect is largest at finite length.

## 1. A correction to the test function

Retain $y,v,w,D,r,u,p,B_\theta,\Phi_\epsilon,g$ from §4 of Lower.md. Thus $r=|y-w|/D$, $p=\min(r,1)$ and $u$ is the radial component of the unit tangent $v$. Fix $0<k<1$ and add $f_k(p)u$ to $\Phi_\epsilon$, where
$$
 f_k(p)=\min\left(\frac{1-k}{2k}p,\frac{1-p}2\right).
$$
The added term extends across the center because it is linear in $pu$ near zero. The angular gradient still has norm at most one. Indeed put $a=p\sqrt{1-u^2}$. For $a>0$ its original norm is at most
$$
 \frac2\pi\int_0^{\pi/2}
 \frac{aB_\theta}{\cos^2\theta+a^2\sin^2\theta}\,d\theta
 \le 1-\frac{1-p^2}{2(1+a)}\le\frac{1+p}2 .
$$
The weight with $B_\theta$ replaced by one has total mass one and mean of $\sin^2\theta$ equal to $1/(1+a)$, by substituting $\tan\theta$. Use $B_\theta\le1-(1-p^2)\sin^2\theta/2$. The added angular norm is at most $f_k(p)\le(1-p)/2$. The exceptional cases follow by continuity for the truncated integral.

Inside the ball, differentiation in direction $v$ with $v$ fixed gives an additional spatial derivative
$$
 D^{-1}\left[f_k'(p)u^2+(f_k(p)/p)(1-u^2)\right]\ge D^{-1}f_k'(p).
$$
Use the right derivative at the interior kink. On any radius level of positive arclength measure the radial velocity vanishes almost everywhere there, so the lower estimate also holds on levels. At $r=1$ the added term gives zero almost everywhere on the level. Outside the ball it vanishes. After removing the cutoff, the spatial derivative is bounded below by $D^{-1}$ times
$$
 g_k(r)=
 \begin{cases}
 g(r)+(1-k)/(2k),&0<r<k,\\
 g(r)-1/2,&k\le r\le1,\\
 0,&r>1 .
 \end{cases}
$$
This function is nonnegative and nonincreasing. The integral at zero is interpreted by monotone convergence.

## 2. An ellipsoid of exact cancellation

Set $R=(3L/4)^{1/3}$. Let $y=\gamma_h(t)$ be the centered moving average in Lower.md, $v=v_h(t)$ and $b_h=1-h^2/24$. The speed is at least $\operatorname{sinc}(h/2)\ge b_h$, the second derivative in $t$ has norm at most one and $|\gamma_h-\gamma|\le1-b_h$. Put $b=b_h$ temporarily. For any $z$ with the indicated radius positive, the tube $U$ contains
$$
 B\left(y+zv,\ b-\frac{z^2}{2b^2}\right).
$$
In fact use the point $\gamma(t+z/|\gamma_h'(t)|)$ and Taylor's inequality for $\gamma_h$. Taking $z=bx/(1+b)$ shows that the tube contains the open ellipsoid centered at $y$ with axial radius $b\sqrt{1+b}$ along $v$ and transverse radius $b$. The squared radius available at axial coordinate $x$ is at least
$$
 \left(b-\frac{z^2}{2b^2}\right)^2-(x-z)^2
 =b^2-\frac{x^2}{1+b}+\frac{z^4}{4b^4}.
$$
The ball radius is positive throughout the ellipsoid's axial range.

Now average the derivative of the corrected test function over $w$ uniform on $U$. At each $t$ the vector angular gradient integrates to zero over the ellipsoid by rotation about $v$. The gradient is taken before integration over this region. No derivative of a moving region is involved. The average gradient therefore has norm at most $1-D_h/R^3$ with
$$
 D_h=b_h^3\sqrt{1+b_h}.
$$
For each $h$ integrate the full derivative along the closed curve. For positive cutoff the test function is locally Lipschitz, so the integral vanishes and Fubini applies. Then take the decreasing cutoff limit as in Lower.md. This proves, for $D=dR$,
$$
 (1-D_h/R^3)\operatorname{TC}(\gamma_h)\ \ge\
 \frac{\operatorname{sinc}(h/2)}{R}\int_0^L
 \mathbb E_{w\in U}\left[d^{-1}g_k\left(\frac{|\gamma_h(t)-w|}{dR}\right)\right]dt. \tag{1}
$$
The factor on the left is strictly positive in the range used below.

## 3. Two ways to use the cancellation

Use a probability mixture with triples $(d_i,a_i,\omega_i)$ from the checker. The first two integer entries are divided by $1000$, the last by $10^6$. Define
$$
 G(s)=\sum_i\frac{\omega_i}{d_i}g_{a_i/d_i}(s/d_i).
$$
Write $P=1.143909$, $d\nu=W_h\operatorname{sinc}(h/2)\,dh$ and $I=\int W_h\operatorname{TC}(\gamma_h)\,dh$. The measure $\nu$ here is the one in Disk.md. For any nonnegative nonincreasing function $J$ we have
$$
 \int J\,d\nu \ge P\sum_i p_i J(H_i)
$$
by the cumulative mass bounds there, where $H=(.5,1,1.5,2,\pi)$ and $p=(.147,.287,.232,.097,.237)$. For $r=|\gamma(t)-w|/R$ put $S(r)=\sum_i p_i G(r+B_i)$, with $B_i\ge H_i^2/(24R)$ from the table below. Let $Z= P R^{-1}\int_0^L \mathbb E_w S(r)\,dt$.

* **Additive bound.** Integrate (1) against $W_h\,dh$. Move the angular saving to the right and use Fáry–Milnor on the moving averages. This gives $I\ge Z+14.657/R^3$. Indeed $\operatorname{sinc}(h/2)\le b_h+h^4/1920$ by the alternating series, and $D_h/(b_h+h^4/1920)$ is decreasing. The finite lower sum $4\pi P\sum p_iD_{H_i}/(b_{H_i}+H_i^4/1920)$ exceeds $14.657$.
* **Multiplicative bound.** Divide (1) first by $1-D_h/R^3$. The conservative radial lower estimate $G(r+h^2/(24R))$ and this reciprocal are both decreasing in $h$. Use the cumulative mass bounds, then the nonnegative covariance of two decreasing functions under the five-point distribution. Jensen's inequality for the reciprocal and $\sum p_iD_{H_i}>.9298$ give $I\ge Z/(1-.9298/R^3)$.

Only one of these estimates is used at a time. The gain $.1438$ in Gain.md is separate because it comes from a weight in addition to $W_h$.

## 4. From the tube to a ball

The table gives the parameters for each mixture. The first bound applies from $R_0$ onward and the second from $R_*$ onward. All five entries of $1000B$ in a row are integers.

| Set | $R_0$ | $R_*$ | $1000B$ | $1000/R$ upper bound | $\delta_{\max}$ | $Q$ |
|---|---:|---:|---|---:|---:|---:|
| 1 | 3.88 | 3.92 | 3, 11, 25, 43, 107 | 258 | .057 | 1.02142 |
| 2 | 4 | 4.04 | 3, 11, 24, 42, 103 | 250 | .054 | 1.026101 |

For each row take the continuous piecewise linear $F$ on $[0,2]$ specified by the arrays in mixture.py. Read the abscissas in hundredths and ordinates in hundred-thousandths. Use the final adjusted values, including the increment of 14 for set 2. Extend constantly to the left. To the right of 2 take each successive plateau through its right endpoint and then zero. The step down to zero occurs immediately beyond $2.15$. The check proves
$$
 \frac2\pi\int_{-1}^1(1+x)\sqrt{1-x^2}\,F(r-u x)\,dx\le S(r)
 \qquad (r\ge0,\ 0\le u\le1/R).
$$
By the normal-disk argument in Disk.md,
$$
 Z\ge\frac{4P}3 R^2\,\mathbb E_{z,w\in U} F(|z-w|/R).
$$
Here $z,w$ are independent uniform tube points. Thus in the rearrangement in §6 of Lower.md we subtract $\delta F$ from the radial kernel, with $\delta=3P/(4R^2)$ or that value divided by $1-.9298/R^3$. In each range $\delta\le\delta_{\max}$. The checked kernel is decreasing through 2 and is bounded above thereafter by its value at 2. The ball distance average satisfies $(4P/3)\langle F\rangle>Q$.

**Details of the finite checks.** The disk integral is verified as in Disk.md, using 32 equal intervals for $u$, 256 for $x$, and intervals of width $.001$ for $r$ through $2.415$. Beyond this range the left side vanishes. At a grid argument $i/1000$, for each outer radius $d/1000$, the code evaluates 301 terms of the nonnegative series for $g$ at $1-i^2/d^2$. It rounds the argument, coefficients and Horner products down at scale $10^{18}$. Add the correction $d/(2a)-1/2$ for $i<a$ and $-1/2$ for $a\le i\le d$, rounding down and using zero beyond $d$. The integer weight and dilation combine to the divisor $1000d$. For the disk integral round $F$ up to scale $10^9$ and the bin masses up to scale $10^{12}$ by the square-root tangent estimate in Disk.md. The minimum gaps for the two rows exceed $.000390$ and $.000141$ respectively.

On each linear interval of $F$ put $x=s^2/6$. The check bounds $s^3=(6x)^{3/2}$ above by its endpoint secant, which is affine in $x$. It subtracts this affine function times $\delta_{\max}|F'|$ from the polynomial lower bound on $-s^3K'(s)$ of Lower.md and checks positivity with buffer $.00001$ by the same Bernstein test. Split at $.5$ and use both endpoints of the parameter interval $[0,.6/R_0^2]$. Beyond $2$ use monotonicity of $K$ through $\sqrt6$, testing the cumulative loss at each jump against the drop of the kernel without the Gaussian, less the upper bound $.00022$ on the Gaussian at 2. For the remaining tail use $.142$ as in Lower.md. The ball average follows by integrating the linear pieces against the distribution with cumulative function $s^3-9s^4/16+s^6/32$ on $[0,2]$.


## 5. The integer split

In (6) of Lower.md replace $d_0$ by $d=1.28960161$ using Gain.md. Keep $m,b,t,e_0,\eta$ unchanged. Take the maximum of the following applicable deductions $J(R)$.
$$
 15.56035,\qquad
 Q R^2+14.657/R^3 \quad (R\ge R_0),\qquad
 \frac{Q R^2}{1-.9298/R^3}\quad(R\ge R_*).
$$
The latter two may be used for either row of the table in its stated range. We have proved
$$
 4\pi c\le G_P\le mR^4+bR^3+tR^2-d+e_0e^{-4\eta R^2}-J(R). \tag{2}
$$
Here $G_P$ denotes the retained Gauss integral from §1 of Lower.md. Its subscript refers to the set of retained pairs.

For a trial ratio $A$ dilate a proposed counterexample to length $A c^{3/4}$. The dilation preserves reach at least one and gives $R^{12}=(3A/4)^4 c^3$. The script budget.py brackets the twelfth root to width $10^{-16}$ by integer bisection. It tests (2) directly for $1\le c\le128$, using $\pi>3.14159265$ and the reciprocal of the degree-38 Taylor sum for the positive exponential as an upper bound on the negative exponential. Each deduction uses lower endpoints in numerators of positive powers of $R$ and upper endpoints for reciprocal powers. The following are strict upper bounds on the right side of (2) minus $4\pi c$.

| Trial $A$ | Crossings tested | Largest slack, bounded above | Location |
|---|---|---:|---:|
| 6.1156906 | 1 through 128 | $-0.0000044$ | 49 |
| 6.115691 | 1 through 128 except 49 | $-0.000201$ | 48 |
| 6.115691 | 49 alone | $0.000070$ | 49 |

At 128 crossings $R>5$ and the second row's multiplicative bound applies. For $y=1/R\le1/5$ the right side of (2) with just this deduction, divided by $R^4$, is increasing in $y$. Indeed, with $\alpha=.9298$ its derivative is at least
$$
 b-2(Q-t)/5-4d/125-\frac{5Q\alpha}{625(1-\alpha/125)^2}>0 .
$$
The exponential term has positive derivative. Since $4\pi c/R^4$ is constant at fixed trial ratio, the test covers all higher counts. The strict margins persist on a neighborhood of the first trial ratio, using the same branch at each of the finitely many endpoints. This gives the claimed strict bound on the infimum.

## 6. What the remaining case requires

Suppose a nontrivial unit-thick representative satisfies $L/c^{3/4}\le6.115691$. Then
$$
 c=49,\qquad 113.26417<L<113.26419,\qquad 4.395934<R<4.395936.
$$
For the following estimates dilate it to the trial cap. This preserves knot type and the ordering of the projected strands. The estimates about retained pairs refer to this dilated representative, since the cutoff in the arclength variable has fixed size. A containing ball for the dilation also gives a ball of at most that radius for the original.

* **Bridge number two.** If the bridge number were at least three, each moving average would have total curvature at least $6\pi$ by the mean number of height maxima, as explained in [Near.md](Near.md). These averages preserve knot type. Hence the fixed deduction alone would increase by at least $15.56035/2$. Its slack at the cap before the increase is below $5$, which rules this out.
* **Projection counts.** The mean number of retained crossings is below $49+.000070/(4\pi)$. Each regular direction has at least 49. Therefore fewer than $.0000056$ of directions, in normalized area, retain more than 49. This conclusion allows additional short crossings in the original projections.
* **Confinement.** For $s=|z-w|/R\ge2.24$ the constant continuation of the second kernel loses more than $.0139$ per pair. The drop before the Gaussian is greater than $.022$ through $\sqrt6$ by Lower.md, and the two costs are at most $.00022$ and $.054(.14488)$. For the distant tail use $.167-.00022-.054(.14488)-.142>.0139$. The prefactor is $16R^4/9$, so the probability of such a pair is below $.000008$. Choose $w$ with this bound on its own exceptional fraction. At a farthest centerline point the derivative of the projection onto the outward radius vanishes. If its distance were at least $2.24R+.000003$, the arc of half-length $.002$ there would project beyond $2.24R$, since curvature is at most one. The outward half of each normal disk contributes at least $1/2-2/(3\pi)>.287$ of the disk mass. That gives an exceptional fraction above $.004(.287)/114>.000008$, impossible. The whole centerline thus fits in a ball of radius $9.847$.
* **Secant directions.** The smoothing loss in the last calculation of Near.md gives, with $v=T_x\times T_y$,
$$
 \iint_{\{(x,y)\ \mathrm{retained}:\ |v\cdot(x-y)|\le |v|/4\}}
 \frac{|v|}{|x-y|^3}\,d\mu(x)d\mu(y)
 <\frac{.000070}{.0218}<.00322.
$$

Each of the last three assertions uses the slack in the multiplicative branch of (2). Every discarded term has the required sign in that branch. The approximation and limiting arguments in Lower.md and Near.md apply unchanged.

This is a description of a narrow gap in the lower-bound argument. It gives no existence theorem for a knot in that gap. In particular 49 crossings is a feature of the current test and need not be the crossing number of a global minimizer.

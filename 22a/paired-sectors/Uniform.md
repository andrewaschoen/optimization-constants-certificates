# A joint estimate for the two derivatives in the confinement test

Preliminary proof, 31 December 2026. Conditional only on the corrected analytic and finite inputs listed in [Report.md](Report.md), this gives

$$
                  C_{22a}\ \ge\ 6.11781\ >\ 6.1178
$$

for knots and finite links, with thickness the tube radius. This argument does not need the old integer certificate, the old 49-case slack, or the proof in [Sector.md](Sector.md). It gives a second check on the requested exclusion. All terminating decimals in inequalities denote rationals.

## 1. What is left in the curvature comparison

Use the conventions and link extension in [Links.md](Links.md). Let $L=4R^3/3$ be total length and $U$ the open unit tube. Here we consider $3.88\le R\le5.5$. Set

$$
 I=\int_0^\pi W_h\operatorname{TC}(\gamma_h)\,dh,\qquad
 q=\Pr_{z,w\in U}\{|z-w|\ge 2.24R\}.
$$

The points in this probability are independent uniform tube points. Use the old weight $W_h$, leaving Gain's separate $.1438$ intact. We have $I>I_0=15.56035$, and

$$
 \int W_h\,dh\le\int_0^\pi 2\sin h\, B(2\sin(h/2))\,dh
   =2\int_0^2 r B(r)\,dr\le 2. \tag{1}
$$

Indeed Lower §3 gives the first inequality by testing $x=1$ in $M$. From Local's formula $B(r)=4\int_0^{\pi/2}\sin^2\theta\,J(r\sin\theta)d\theta$, Tonelli gives $\int_0^\infty r B(r)dr=2\pi\int_0^\infty tJ(t)dt=1$. The projected overlap $J$ is a probability density on the plane. The equality at infinity here uses a nonnegative extension of the integral and does not require $B$ to vanish at 2.

Fix $h,t$ and write $y=\gamma_h(t), v=v_h(t), k=|v_h'(t)|$, with $t$ original arclength. Then $k\le1$, $|dy/dt|\ge 2/\pi>.636$. When $k>0$ put $n=-v_h'/k$ and otherwise take any unit normal. Parameterize $y-w$ by radius $sR$ and direction $\omega$. Let $u=\omega\cdot v$ and let $\phi\in[-\pi,\pi]$ be longitude about $v$, measured from $n$. The axis and origin have zero volume.

Write a mixture test with outer radius $d_i R$ and kink radius $a_i R$ as in Mixture §§1–3. All $a_i\le1.70$. Let $g_v$ be its spherical gradient before removal of the cutoff $0<\epsilon<\pi/4$. It is parallel to the projection of $\omega$ on $v^\perp$, with the same sense, since the derivative in $u$ is nonnegative. We use two facts about this **same** test.

1. Its norm is at most one, and for $s<a_i$ it is at most $(1+s/a_i)/2$. Indeed add the inner linear correction of Mixture §1 to the original bound $(1+p)/2$, with $p=s/d_i$ and kink parameter $a_i/d_i$.
2. For $s>a_i$ the spatial derivative in unit direction $v$ exceeds the retained lower estimate by at least $(1-u^2)/(2sR)$. In the outer linear piece $a_i<s<d_i$, the correction has derivative

$$
      -1/(2d_iR)+(1-u^2)/(2sR)
$$

   and only the first term was kept. For $s>d_i$ the uncorrected truncated test has $p=1$ and derivative in $u$ at least $1-2\epsilon/\pi\ge1/2$. Multiply by $(1-u^2)/(sR)$. The old exterior spatial estimate was zero. The two radius levels are null for $w$. The inner uncorrected term uses its truncated value until the cutoff limit.

The ellipsoid $E_{ht}$ of Mixture §2 has tube fraction $D_h/R^3\le\sqrt2/R^3<.025$, and its integral of $g_v$ vanishes. Outside the ellipsoid the old angular estimate spent $k$ per unit tube probability. The actual cost there is $k\,n\cdot g_v$. Since the spare spatial derivative is multiplied by speed at least $.636$, and $0\le k\le1$, the sum of the two savings is at least $k\ell$ there, where

$$
 \ell=1-n\cdot g_v+\frac{.636}{2Rs}(1-u^2)\mathbf1_{s>a_i}. \tag{2}
$$

Here $\ell\ge0$. In particular a small saving requires a small longitude and either a thin inner shell or a direction close to the axis.

## 2. Volume of a sublevel set

Take $B_*=2.61$ and $T=.021$. For $0<x\le T$, even using the whole ball about $y$ of radius $B_*R$, the volume of $\{\ell<x\}$ in that ball divided by $|U|$ is at most

$$
 \frac{1.43}{\pi}\left(6a_i^3+\frac{R B_*^4}{.636}\right)x^{3/2}
             < 200 x^{3/2}. \tag{3}
$$

The normalized polar volume element is $3s^2 ds\,du/2\,d\phi/(2\pi)$. Small loss forces $\cos\phi>0$, $1-\cos\phi<x$, hence $|\phi|<.25$ and $1-\cos\phi\ge (\phi/1.43)^2$ by the fourth-degree cosine bound. Inside the kink it also forces $s>a_i(1-2x)$. The shell has normalized volume at most $6a_i^3x$, of which at most $1.43\sqrt{x}/\pi$ has the required longitude.

Outside the kink the allowed fraction in $u$ at a given $s,\phi$ is at most

$$
 \frac{2Rs}{.636}\big(x-(\phi/1.43)^2\big)_+.
$$

In fact the fraction satisfying $1-u^2<z$ is $1-\sqrt{1-z}\le z$ for $0\le z\le1$, and at most $z$ also when $z>1$. The longitude average of the positive part is $(2/3)(1.43/\pi)x^{3/2}$. Integrating $3s^3$ up to $B_*$, extending the outer integral down to zero only for an upper bound, proves (3). Substitution of $1.70,5.5,2.61,\pi>3.14$ gives coefficient below 197.

Put $q_{ht}=\Pr_w(s>B_*)$. Integrate superlevel measures from 0 to $T$ on $U\setminus E_{ht}$. From (3) we obtain

$$
 \mathbb E_w[\mathbf1_{U\setminus E_{ht}}\ell]
 \ge T(.975-80T^{3/2})-T q_{ht}
 > .015-T q_{ht}. \tag{4}
$$

For the last step even $\sqrt{.021}<.145$ suffices. A negative right hand side causes no difficulty. No assumption on the distribution of tube directions has entered.

As in Sector, every original normal disk point $z$ at $t$ has $|z-y|\le1+\pi^2/24<1.412$. Since $(2.61-2.24)3.88>1.412$, the event counted by $q_{ht}$ forces $|z-w|>2.24R$. The normal Jacobian and $k\le1$ give $\int k q_{ht}\,dt\le Lq$ for each $h$.

## 3. Returning to the existing kernel

Let $C_h=\operatorname{TC}(\gamma_h)$, $z_0=.015$, and let $S_h$ denote the old right side of Mixture (1), averaged over its tests. Integrate the full derivative along each curve. Keep the ellipsoid cancellation exactly once. Equations (2)–(4) apply for every cutoff and test, so removal of the cutoff as in Mixture yields

$$
 (1-D_h/R^3) C_h\ \ge\ S_h + z_0 C_h - T L q. \tag{5}
$$

The spatial and angular terms are integrated before any polar sublevel bound is applied. There is no moving-domain differentiation.

Write $Z$ for the pre-disk radial integral of Mixture §3. Two consequences of (5) suffice.

* For $3.88\le R<4.1$ use the additive branch, set 1 up to 4 and set 2 from 4. Multiply by $W_h$ and integrate. The old proof gives $\int W_h S_h\,dh\ge Z$, $\int W_h D_h C_h\,dh>14.657$. By (1),

$$
  I\ge Z+14.657/R^3+z_0 I_0-2TLq.
$$

  The coefficient of the disk profile in the kernel is unchanged.
* For $4.1\le R\le5.5$ use set 2. Divide (5) by $1-D_h/R^3$ before integrating. The old covariance and Jensen estimate still applies to the original $S_h$ term. For the additional positive term use the reciprocal lower bound 1 and for the negative term the upper bound $1/.975$. Thus

$$
  I\ge \frac{Z}{(1-z_0)(1-.9298/R^3)}
           -\frac{2TLq}{.975(1-z_0)} .
$$

  The disk-profile coefficient is now $3(1.143909)/(4R^2(1-z_0)(1-.9298/R^3))<.05253<.054$, checking the left endpoint. The existing derivative, jump and tail tests allow every coefficient between zero and $.054$.

In both branches the kernel continuation alone pays at least $.0129(16/9)R^4q$. Indeed the larger possible profile height at 2 is $.15470$, the larger coefficient cap $.057$, and

$$
 .022-.00022-.057(.15470)>.0129,\qquad
 .167-.00022-.057(.15470)-.142>.0129.
$$

Use the drop to 2.24 and monotonicity through $\sqrt6$, then the distant bound of Lower §6. Both profiles vanish past 2.15. With $L=4R^3/3$, the coefficient paid per $R^3 q$ exceeds $.088$, while the largest charge above is $8T/(3\cdot.975\cdot.985)<.059$. This comparison covers arbitrary tails, even for separated components.

It follows that in Mixture (2) we may use the deductions

$$
\begin{array}{c|l}
R\text{ range}&J(R)\\\hline
R<3.88 & I_0\\
{[3.88,4)}&1.02142 R^2+14.657/R^3+.015 I_0\\
{[4,4.1)}&1.026101 R^2+14.657/R^3+.015 I_0\\
{[4.1,5.5]}&1.026101 R^2/(.985(1-.9298/R^3))\\
R>5.5&1.026101 R^2/(1-.9298/R^3).
\end{array} \tag{6}
$$

The first and last lines are old estimates. The middle three lines are the new ones. The adjustment to the coefficient of the profile is made **before** rearranging.

## 4. Five scalar checks by hand

Dilate a possible counterexample to the cap $L=A c^{3/4}$, $A=6.11781$. Then $R^{12}=(3A/4)^4 c^3$. Direct powering gives $R<3.857$ when $c\le29$, and $R>3.88$ for $c\ge30$. In fact $(4\cdot3.857^3/(3A))^4>24400>29^3$ and $(4\cdot3.88^3/(3A))^4<26300<30^3$. There is no crossing count to check in between.

Put $y=1/R$, $m=1.635843697, b=.076970327, t=1.018564514$, $d=1.28960161, e_0=1.13813712, \eta=.091067, a=.9298$. Divide the right hand side of Mixture (2) by $R^4$. For $R\ge3.857$ we have $e_0 e^{-4\eta R^2}<.0052$ since $4\eta(3.857)^2>5.4$ and $\sum_{j=0}^{13}5.4^j/j!>221$. Use the following upper polynomials, with $D=d-.0052$.

$$
\begin{split}
 P_0(y)&=m+by+ty^2-(D+I_0)y^4,\\
 P_1(y;Q)&=m+by+(t-Q)y^2-(D+.015I_0)y^4-14.657y^7,\\
 P_2(y;f)&=m+by+ty^2-Dy^4-\frac{1.026101}{f}(y^2+ay^5+a^2y^8).
\end{split}
$$

The last expression uses $1/(1-ay^3)\ge1+ay^3+a^2y^6$. For the first range only, first bound the exact function at the endpoint as explained below.

| Range | Test | Evaluation point | Value below | Derivative at point |
|---|---|---:|---:|---:|
| $R\le3.857$ | $P_0$ | $1/3.857$ | 1.648154 | see below |
| $[3.88,4)$ | $P_1(\cdot;1.02142)$ | $1/4$ | 1.648085 | $<-.044$ |
| $[4,4.1)$ | $P_1(\cdot;1.026101)$ | $1/4.1$ | 1.648045 | $<-.036$ |
| $[4.1,5.5]$ | $P_2(\cdot;.985)$ | $.2205$ | 1.648144 | $0<P_2'<.000046$ |
| $R>5.5$ | $P_2(\cdot;1)$ | $1/5.5$ | 1.647995 | $>.038$ |

Each entry is a substitution into a rational polynomial. For the first row the derivative of the **exact** normalized budget is at most $b+2ty-4(d+I_0-e_0)y^3$ since $(1+x/2)e^{-x}\le1$ for $x\ge0$. This cubic and its derivative are negative at $1/3.857$, and the derivative decreases thereafter. Thus the endpoint exponential estimate suffices. All remaining polynomials are concave on $y\ge0$, as each coefficient beyond degree one is nonpositive. The signs locate the upper bounds at the indicated endpoints, except in the fourth row where the tangent bounds the maximum by $1.648144+.000046(.024)<1.648146$.

The normalized upper budget therefore lies strictly below $1.648154$. On the other hand,

$$
 A^4(1.64816)^3<6271.66<6271.68<(4/3)^4(4\cdot3.14159265)^3 ,
$$

so $4\pi c/R^4=4\pi(4/(3A))^{4/3}>1.64816$. The normalized contradiction has margin greater than $.000006$. Dilating, approximating and taking infima now give the claimed bound. The explicit gap above 6.115691 is $.002119$.

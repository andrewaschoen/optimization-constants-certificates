# A level-curvature bound below 0.69 for the Pleijel constant of the square

**Preliminary estimate, 31 December 2026.** Every real Dirichlet eigenfunction on the unit square of eigenvalue $\pi^2 q$ satisfies

$$
 \nu < \frac{399}{400}\frac{\pi q}{j^2},\qquad
 \boxed{\displaystyle \mathrm{Pl}(Q)\le\frac{399}{400}\frac4{j^2}<0.689932},
 \qquad j=j_{0,1}.
$$

The proof below is self-contained apart from standard theorems cited by name. All numerical comparisons are rational and can be reproduced by [certificate.py](certificate.py). No classification of singular levels or simple-spectrum assumption is used.

## 1. Scaling, fourth moments and the spectral test

Dilate the square by $\pi\sqrt q$ so its area is $A=\pi^2q$ and $-\Delta u=u$. Denote normalized area integrals by $\langle\cdot\rangle$ and set $\langle u^2\rangle=1$. Write

$$
 w=|\nabla u|,\quad H=D^2u,\quad Z=(u_{11}-u_{22},2u_{12}),\quad
 B=|Z|^2-u^2=2(|H|^2-u^2).
$$

Odd reflection gives a finite real Fourier series on the doubled torus with frequencies of Euclidean length one. The even quantities here have the same average on the torus or square. We use

$$
 \langle w^2\rangle=\langle|Z|^2\rangle=1,\quad \langle B\rangle=0,\quad
 \langle u^4\rangle,\langle |Z|^4\rangle\le3,\quad
 \langle w^2|Z|^2\rangle\le1 . \tag{1}
$$

The gradient and Z multipliers have norm one. Every zero-sum quadruple of unit vectors pairs into opposites, since a nonzero pair midpoint uniquely specifies its chord. For moments of order two and four of these fields one may therefore replace the phases for the distinct unoriented frequencies by independent uniform phases. Indeed precisely the same monomials survive averaging. A sum of such real cosines of individual mean squares $p_i$ has fourth moment $3(\sum p_i)^2-\tfrac32\sum p_i^2$. Apply also componentwise Cauchy–Schwarz for $|Z|^4$. For a gradient component and a Z component the single-frequency phases are in quadrature. Their mixed square moment on that frequency is half the product of the two mean squares, and the single-frequency covariance vanishes. Summing independently over pairs gives $\langle w^2|Z|^2\rangle=1-\tfrac12\sum p_i^2$ with $p_i$ the mean squares of the unoriented waves of u.

An additional estimate, with torus frequencies in the scaled coordinates, is

$$
 |\langle g(1+\Delta)B\rangle|\le\sqrt2\,\|\nabla g\|_2 \tag{2}
$$

for every reflected even $H^1$ test function g, with all norms normalized. To prove it, let $k,l$ be independent signed frequencies with probabilities $|\widehat u(k)|^2$, and put $t=k\cdot l,\ x=|k+l|^2=2+2t$. The multiplier for B is $2t^2-2$. A nonzero sum has at most two ordered representations, so

$$
 \sum_{\xi\ne0}m(|\xi|^2)|\widehat B(\xi)|^2\le
 8\,\mathbb E\big[m(x)(1-t^2)^2\big]
$$

for nonnegative m, with the summand at $x=0$ set to zero. The law of t is symmetric. Also $\mathbb E t^2=\operatorname{tr}[(\mathbb E kk^T)^2]\ge1/2$. For $m=(1-x)^2/x=x-2+1/x$, averaging the two signs of t gives $4\mathbb E(1-t^2)\le2$, also valid at $|t|=1$. Parseval and Cauchy–Schwarz prove (2).

## 2. A deficit in each nodal domain

Put $A_0=\pi j^2$. For a nodal domain $D_i$ let $v=|u|$ there, $A_i=|D_i|=s_i A_0$, $d_i=s_i-1$, $r_i=1/s_i$, $M_i=\int_{D_i} v^2$. The first Dirichlet eigenvalue on each domain is 1 by positivity, so $d_i\ge0$ by Faber–Krahn. Suppose for contradiction that

$$
 \varepsilon=1-\nu A_0/A=\langle1-r_i\rangle\le e=1/400 .
$$

Subscripts i on scalars inside an area integral indicate their piecewise constant values.

Within one domain write $a(t)=|\{v>t\}|,\ E(t)=\int_{v>t} v$, and let P be the total length of the level, $P_0=2\sqrt{\pi a}$. For regular positive levels below the maximum, coarea and the divergence theorem give

$$
 L=-a'=\int_{v=t}1/w,\quad E=\int_{v=t}w,\quad E'=-tL,\quad EL\ge P^2\ge4\pi a .
$$

Level integrals use arclength. The critical set has area zero by analyticity, so a and E are absolutely continuous by coarea. Integrating $-(E^2)'\ge8\pi t a$ and using Cauchy–Schwarz gives, with $C_i=E(0)/(2\pi j)$, $c=j^2/4$,

$$
 M_i/A_0\le C_i^2\le c s_i M_i/A_0.\tag{3}
$$

Define the level slope $R=E/P_0$. The following identity separates its squared error and the perimeter excess:

$$
 D=R^2 L-E=D_v+D_h,\qquad
 D_v=\int_{v=t}(w-R)^2/w,\qquad D_h=2R(P-P_0).
$$

Both parts are nonnegative and

$$
 \int D(t)\,dt\le d_i M_i.\tag{4}
$$

Indeed rearrange v decreasingly and radially on a disk of area $A_i$ as $v^*$. Let $-\Delta h=v^*$ there with zero boundary. At radius $\rho$ with $\pi\rho^2=a(t)$, radial integration gives $-h'(\rho)=E(t)/(2\pi\rho)=R$. Thus $\int R^2L\,dt=\int|\nabla h|^2\le s_i M_i$ by the disk eigenvalue $1/s_i$, whereas $\int E\,dt=M_i$. This proves (4).

## 3. The low levels

Write $r=r_i, C=C_i$ locally and take

$$
 \delta=2/5,\quad j_+=2.405,\quad
 z=j_+\delta/2<1/2,\quad k_0=2\delta/j_+,\quad c_+=j_+^2/4,\quad
 T_i=\delta r C,\quad W=(1-v/T_i)_+ .
$$

The elementary bounds $2.4048255<j<j_+$ are checked in §7. For $t=T_i y$, $0\le y\le1$, put $x=a(t)/A_i$, $p=t A_i/E(0)\le zy$, $b=4\pi t/E(0)\ge k_0 r y$. The loss of E is at most $t(A_i-a(t))$, so

$$
 E(t)/E(0)\ge1-p(1-x)>0,\qquad a(t)/E(t)\le A_i/E(0).
$$

In particular $T_i$ lies below the maximum. Since $-a'\ge4\pi a/E(0)$, we have $x\le\exp(-b)$. More precisely

$$
 \frac{E(t)}{E(0)}=1-\frac{\int_0^t a(l)\,dl-t a(t)}{E(0)}
 \ge 1-p(1-\exp(-b))/b+px .
$$

After dividing by $\sqrt x$, this last expression decreases in $0<x\le1$, as $p\le1/2$. Substitute $x=\exp(-b)$ and use the nonnegative series of the two functions below to obtain

$$
 \frac{R}{\sqrt r C}\ge
 (1-p)\exp(b/2)+p\left(2\cosh(b/2)-\frac{\sinh(b/2)}{b/2}\right)
 \ge 1+(1-p)b/2+(1/8+p/12)b^2.
$$

The expressions at zero use their continuous limits. Squaring, the coefficient of $b^2$ is $1/4+p/6+(1-p)^2/4\ge19/48$ for $0\le p\le1/2$. Hence

$$
 R^2\ge r C^2[1+k_0 r y(1-zy)+(19/48)k_0^2 r^2y^2]. \tag{5}
$$

We also have $R^2\le M_i/(4\pi)$ by Cauchy–Schwarz.

Use outward curvature $\kappa$, positive on an outer circle. The vector field $(\Delta v)\nabla v-D^2v\nabla v$ has divergence $v^2-|H|^2=-B/2$, and its outward flux on a superlevel is $-wD^2v(\tau,\tau)=\kappa w^2$ for the unit tangent $\tau$. By $\langle B\rangle=0$, the following two quantities are equal:

$$
 K=\tfrac12\langle (1-r^3+r^3 W)B\rangle
   =\frac1A\sum_i\frac{r^3}{T_i}\int_0^{T_i}\int_{v=t}\kappa w^2\,ds\,dt . \tag{6}
$$

The identity only integrates over regular positive levels, so singular zeros on the boundary create no missing terms. Set

$$
 e_m=\frac1A\sum_i C_i^{-2}\int_0^{T_i}D_m\,dt\quad (m=v,h).
$$

By (3)–(4), $e_v+e_h\le\sum d_i A_0/A=\varepsilon\le e$.

## 4. Lower bound from the turning of the level curves

Every hole of a regular superlevel contains a whole opposite-sign nodal domain. Indeed the signed continuation equal to v on $D_i$ is t on the boundary of the hole and drops below t just inside. An interior positive minimum contradicts the equation, and a nonnegative interior zero contradicts the strong minimum principle. A negative component there cannot cross a positive boundary. Thus each hole has area at least $A_0$. If there are n holes, Gauss–Bonnet gives $\int\kappa\ge2\pi(1-n)$, and isoperimetry on the outer and inner curves gives $P-P_0\ge2\pi j n$. These statements allow disconnected superlevels by summing their boundary curves.

Replace $w^2$ by $R^2$ in (6). Its positive $2\pi R^2$ term contributes at least $\langle m(r) u^2\rangle$, by averaging (5) in y and using $A_0 C^2\ge M_i$, where

$$
 m(r)=m_0r^4+m_1r^5+m_2r^6,\quad
 m_0=2/j_+^2,\quad m_1=m_0 k_0(1/2-z/3),\quad m_2=m_0(19/144)k_0^2.
$$

Put $Y=3c_+/4$ and $T=3c_+ z$. The hole loss is at most

$$
 \frac1{4\delta A}\sum_i r^2\int_0^{T_i}D_h\,dt\le\frac{\sqrt{Y e_h}}{4\delta}.
$$

Indeed $2\pi R^2n\le R D_h/(2j)$, $R/C\le j/2$, and for the Cauchy–Schwarz step

$$
 \sum_i r^4 C^2\int D_h\le\sum_i r^4 c s_i d_i M_i^2/A_0
 \le c\max_{s\ge1}(s-1)s^{-2}\int u^4\le YA.
$$

For the curvature residual, $\kappa w=(v+\zeta)/2$ with $|\zeta|\le|Z|$ by the traceless Hessian. The v part of $\int_{v=t}\kappa(w^2-R^2)$ equals $-tD/2$, so its loss is at most $\sum r^3d_i M_i/(2A)$. For the traceless part use coarea and $\langle1_{v<T_i}(w-R)^2/C^2\rangle=e_v$. Its cost is at most

$$
 \frac{\sqrt{e_v}}{2\delta}\big(\|r^2 w Z\|_{2,\rm low}+\|r^2 R Z\|_{2,\rm low}\big)
 \le R_*\sqrt{e_v},\qquad R_*=\frac{1+\sqrt{z+\sqrt{2T}}}{2\delta}.
$$

Here norms are normalized by A and restricted to $v<T_i$. The first norm is at most one by (1). For the second, write $J=1_{v<T_i}r^4 R^2$. From $R^2L=E+D$ and $T_i E(0)\le z M_i$ we obtain

$$
 \langle J\rangle\le\max_{s\ge1}s^{-4}(z+s-1)=z,\qquad
 \langle J^2\rangle\le3c_+\max_{s\ge1}s^{-7}(z+s-1)=T.
$$

For the second inequality use $R^2\le M_i/(4\pi)$ once and $M_i^2\le A_i\int_{D_i}u^4$. Both maxima are at 1 since $z>1/4$. Thus $\langle J|Z|^2\rangle\le z+\sqrt{2T}$ by centering $|Z|^2$. By Cauchy–Schwarz in $(\sqrt{e_v},\sqrt{e_h})$, this proves

$$
 K\ge\left\langle\left[m(r)-\tfrac12r^2(1-r)\right]u^2\right\rangle-
 \sqrt{e\left(R_*^2+Y/(16\delta^2)\right)}. \tag{7}
$$

## 5. Upper bound by a test with vanishing first derivative at zero

On each domain define $\Psi(v)$ by $\Psi(0)=\Psi'(0)=0$ and

$$
 \Psi''(v)=\frac{r^2}{C^2}W\,F_r(v/T_i),\qquad
 F_r(y)=1-\alpha r y(1-zy),\quad \alpha=7/25,\quad 0\le y\le1,
$$

with second derivative zero beyond $T_i$. On the unit interval $1-\alpha(1-z)\le F_r\le1$. Also

$$
 F_r(y)\ge [1+k_0 r y(1-zy)]^{-1}\ge r C^2/R^2 ,
$$

by (5) and $\alpha[1+k_0(1-z)]\le k_0$. Thus $\Psi''\ge r^3 W/R^2$ on the low layers.

Replace $\tfrac12\langle r^3 W B\rangle$ by $I=\tfrac12\langle \Psi'' w^2 B\rangle$. For the part with $-u^2$, drop the negative term in the upper error. The cost is at most

$$
 \frac1{2A}\sum_i\frac{r^2}{C^2}\int_0^{T_i}(1-t/T_i)t^2 E(t)\,dt\le j_+\delta^3/48
$$

by $E(t)\le E(0)$, the integral $T_i^3/12$ of the polynomial weight, and (3).

For the part with $|Z|^2$, include the coefficient $(1-r^3)/2$ from (6). Since $1-a^2\le2(1-a)$, the resulting upper error is at most $\langle L_* |Z|^2\rangle$, where

$$
 L_*=\tfrac12(1-r^3)+r^3 W(1-w/R) .
$$

Terms containing W are set to zero above the cutoff. The first and second moments share the same deficit. On a level,

$$
 \int_{v=t}(1-w/R)/w=(D_v+D_h/2)/R^2,\qquad
 \int_{v=t}(1-w/R)^2/w=D_v/R^2.
$$

By (4)–(5),

$$
 \langle L_*\rangle\le\tfrac52 e,\qquad
 \langle L_*^2\rangle\le
 \left\langle\tfrac14(1-r^3)^2+r^2(1-r)\right\rangle\le1.01e .
$$

In the second estimate, the cross and square terms integrate on each domain to at most $[(1-r^3)r^3+r^6]d_i A_0/r=r^2 d_i A_0$. Here and below the polynomial bounds are verified in §7. Centering $|Z|^2$ therefore gives

$$
 K\le I-\tfrac12\langle (1-r^3)u^2\rangle+
 j_+\delta^3/48+\tfrac52e+\sqrt{2.02e}.\tag{8}
$$

## 6. Spectral control of I

The piecewise definition of $\Psi$ gives a globally continuously differentiable even extension across the square sides and across the nodal arcs, because both the value and the first derivative vanish there. Its weak Laplacian is its piecewise Laplacian. This also follows by integration by parts on the finite piecewise analytic domains, since no interface term survives. Thus

$$
 2 I=\langle\Psi(1+\Delta)B\rangle+\langle(v\Psi'-\Psi)B\rangle. \tag{9}
$$

For the first term use (2). Let

$$
 L_r(y)=2\int_0^{\min(y,1)}(1-x)F_r(x)\,dx,\quad
 p_r=L_r(1)=1-\alpha r(1/3-z/6),\quad \eta=1-\alpha(1-z).
$$

Then $\Psi'=\delta r^3 L_r(v/T_i)/(2C)$. The function $r^3p_r$ increases on [0,1]. Moreover

$$
 p_r^2-L_r(y)^2\ge\eta^2[2(1-y)^2-(1-y)^4]\quad (0\le y\le1)
$$

by applying $F_r\ge\eta$ to both the difference and the sum. In the gradient norm the constant part uses $\int_{D_i}w^2=M_i$. For the subtracted part use $E(T_i y)\ge E(0)(1-zy)$, $T_i E(0)/C^2\ge k_0 r A_0$ and $\langle r^8\rangle\ge1-8e$. This gives

$$
 \|\nabla\Psi\|_2^2\le\frac{\delta^2}{4}G,\qquad
 G=p_1^2-\eta^2 k_0(7/15-2z/15)(1-8e).
$$

For the second term of (9), $v\Psi'-\Psi=\int_0^v t\Psi''(t)dt$ lies between zero and its plateau

$$
 H_r=\frac{\delta^2}{6}r^4[1-\alpha r(1/2-3z/10)].
$$

This is increasing in r, and $H_1-H_r\le(\delta^2/6)(1-r^4)$. Subtract the constant $H_1$ in (9) since B has mean zero. The nonpositive remaining coefficient permits the upper estimate using $B\ge-u^2$. The plateau difference contributes at most $(\delta^2/12)\langle(1-r^4)u^2\rangle$ to I. Below the plateau also use $H_r\le\delta^2 r^4/6$, $v^2\le\delta^2 r^2 C^2$, and $\sum r^6 C^2 A_i\le c_+ A$. Consequently

$$
 I\le\frac\delta4\sqrt{2G}+\frac{\delta^2}{12}\langle(1-r^4)u^2\rangle+\frac{c_+\delta^4}{12}.\tag{10}
$$

## 7. Closing the inequality

Define

$$
 P(r)=m(1)-m(r)-\tfrac12(1-r^3)+\tfrac12 r^2(1-r)+\frac{\delta^2}{12}(1-r^4).
$$

On $[0,1]$ the following hold, taking polynomial values after division by $1-r$:

$$
 \frac{P(r)}{1-r}<.67,\quad
 \frac{P(r)^2}{1-r}<.023,\quad
 \frac{(1-r^3)^2}{4(1-r)}+r^2<1.01 .
$$

For the first two, the strict inequalities include the limiting values at 1. They imply
$\langle P(r)u^2\rangle\le.67e+\sqrt{.046e}$
by centering $u^2$. Combining (7), (8) and (10) would therefore force

$$
 m(1)\le
 \left(.67e+\sqrt{.046e}\right)+
 \left(\tfrac52e+\sqrt{2.02e}\right)+
 \frac{\delta\sqrt{2G}}4+
 \left(\frac{c_+\delta^4}{12}+\frac{j_+\delta^3}{48}\right)+
 \sqrt{e\left(R_*^2+Y/(16\delta^2)\right)}.
$$

The five groups on the right are strictly below .0124, .0774, .1240, .0063 and .1652, respectively. But $m(1)>.3898$. The contradiction margin exceeds .0045.

[certificate.py](certificate.py) checks these comparisons by exact rationals. For the three polynomial bounds it uses the Bernstein coefficients on the eight equal subintervals, with the power-to-Bernstein formula $b_i=\sum_{j\le i}a_j\binom ij/\binom nj$ after affine substitution. For the positive Bessel zero, $2.4048255<j<2.405$ follows from the alternating $J_0$ series through terms 11 and 12 respectively, starting at term 0. The terms decrease from term 1 onward, and $J_1(x)\ge(x/2)(1-x^2/8)>0$ up to 2.405. Thus $J_0$ decreases there.

This establishes $1-\nu\pi j^2/A>1/400$ with $A=\pi^2 q$. Every index at energy q is $\pi q/4+O(\sqrt q+1)$ by counting positive lattice points in quarter disks. This proves the asserted asymptotic bound uniformly over real orthonormal eigenbases. See [Transfer](Transfer.md) for the exact finite-to-asymptotic identity. The conjecture $\mathrm{Pl}=2/\pi$ remains open.

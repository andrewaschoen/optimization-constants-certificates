# A quantitative bound for real nodal counts on the Dirichlet square

**Proposed proof, 31 December 2026.** Let $j=j_{0,1}$ be the first positive zero of the Bessel function $J_0$. For any nonzero real eigenfunction on the unit square with eigenvalue $\pi^2 q$,

$$
 \boxed{\displaystyle \nu < \frac{249}{250}\frac{\pi q}{j^2},
 \qquad \mathrm{Pl}(Q)\le\frac{249}{250}\frac4{j^2}<0.688894.}
$$

The estimate allows all multiplicities, coefficients, singular zeros and holes. It does not decide the conjecture $\mathrm{Pl}=2/\pi$. This proof is standalone. The exact arithmetic is reproducible with `python3 -B angular.py` using [angular.py](angular.py), [refinement.py](refinement.py) and [certificate.py](certificate.py). Additional regularity details and sign checks appear in [Audit](Audit.md).

## 1. Two angular fourth moments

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

Write $\mathrm{Var}$ for normalized variance. We will use a joint bound

$$
 2\,\mathrm{Var}(|Z|^2)+\|(1+\Delta)B\|_2^2\le8.05. \tag{2}
$$

Let $\theta$ be the direction angle of a signed frequency drawn with probability $|\widehat u(k)|^2$. Write $\mu,\rho,\sigma$ for the squared absolute means of $e^{2i\theta},e^{4i\theta},e^{6i\theta}$ respectively. The multiplier for Z is the negative unit vector at twice the angle. Its covariance matrix C has trace 1 and squared Frobenius norm $\operatorname{tr}(C^2)=(1+\rho)/2$. Expanding the same independent phase moments gives

$$
 \langle|Z|^4\rangle=1+2\operatorname{tr}(C^2)-\tfrac32\sum_i p_i^2\le2+\rho.
$$

In fact the expansion is the sum of the three covariance pairings, with each single-wave fourth moment corrected from $3p_i^2$ to $3p_i^2/2$.

Let k,l be independent signed frequencies with the above law, $t=k\cdot l$, $x=|k+l|^2=2+2t$. The bilinear Fourier multiplier for B is $2t^2-2$. A nonzero sum has at most two ordered representations, and at zero the multiplier vanishes. Thus Parseval and symmetrizing the sign of t give

$$
 \|(1+\Delta)B\|_2^2\le8\,\mathbb E[(1-t^2)^2(1-x)^2]
 =8\,\mathbb E[(1-t^2)^2(1+4t^2)]=5-5\mu-\rho+\sigma.
$$

For the last equality use the double-angle expansion, or the identity
$8\sin^4 v(1+4\cos^2 v)=5-5\cos(2v)-\cos(4v)+\cos(6v)$
for the angle difference v. Finally the unit vectors 1 and $e^{2i\theta}$ in the probability space have Gram matrix with top eigenvalue $1+\sqrt\mu$. The sum of the squared inner products of $e^{6i\theta}$ against them is therefore $\rho+\sigma\le1+\sqrt\mu$. Combining the estimates proves (2) since $\sqrt\mu-5\mu\le1/20$.

## 2. A deficit in each nodal domain

Put $A_0=\pi j^2$. For a nodal domain $D_i$ let $v=|u|$ there, $A_i=|D_i|=s_i A_0$, $d_i=s_i-1$, $r_i=1/s_i$, $M_i=\int_{D_i} v^2$. The first Dirichlet eigenvalue on each domain is 1 by positivity, so $d_i\ge0$ by Faber–Krahn. Suppose for contradiction that

$$
 \varepsilon=1-\nu A_0/A=\langle1-r_i\rangle\le e=1/250 .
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

Set $H_i=A_0 C_i^2/M_i$. We have the exact formula and consequences

$$
 H_i=1+\frac2{M_i}\int_0^{\max v} \frac{t a(t)}{E(t)}D(t)\,dt,
 \qquad 1\le H_i\le1+2d_i\le r_i^{-2},
 \qquad M_i^2\le \frac{A_0 H_i}c\int_{D_i}u^4 . \tag{4a}
$$

Indeed $E(0)^2=2\int t E L$, $M_i=2\int t a$, $4\pi aD=E(EL-4\pi a)$, and $t a\le E$. For the last inequality apply Hölder in the form $M_i^3\le E(0)^2\int v^4$, then use $E(0)^2=4\pi H_i M_i$. Here $c=j^2/4$ uses the true j.

## 3. The low levels

Write $r=r_i, C=C_i$ locally and take

$$
 \delta=83/200,\quad j_+=2.405,\quad
 z=j_+\delta/2<1/2,\quad k=2\delta/j_+,\quad c_+=j_+^2/4,\quad
 T_i=\delta r C,\quad W=(1-v/T_i)_+ .
$$

The elementary bounds $2.4048255<j<j_+$ are checked in §7. For $t=T_i y$, $0\le y\le1$, put $x=a(t)/A_i$, $p=t A_i/E(0)\le zy$, $b=4\pi t/E(0)\ge k r y$. The loss of E is at most $t(A_i-a(t))$, so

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
 R^2\ge r C^2[1+k r y(1-zy)+(19/48)k^2 r^2y^2]. \tag{5}
$$

We also have $R^2\le M_i/(4\pi)$ by Cauchy–Schwarz.

Use outward curvature $\kappa$, positive on an outer circle. The vector field $(\Delta v)\nabla v-D^2v\nabla v$ has divergence $v^2-|H|^2=-B/2$, and its outward flux on a superlevel is $-wD^2v(\tau,\tau)=\kappa w^2$ for the unit tangent $\tau$. By $\langle B\rangle=0$, the following two quantities are equal:

$$
 K=\tfrac12\langle (1-r^5+r^5 W)B\rangle
   =\frac1A\sum_i\frac{r^5}{T_i}\int_0^{T_i}\int_{v=t}\kappa w^2\,ds\,dt . \tag{6}
$$

The identity only integrates over regular positive levels, so singular zeros on the boundary create no missing terms. Set

$$
 e_m=\frac1A\sum_i C_i^{-2}\int_0^{T_i}D_m\,dt\quad (m=v,h).
$$

By (3)–(4), $e_v+e_h\le\sum d_i A_0/A=\varepsilon\le e$.

## 4. Lower bound from the turning of the level curves

Every hole of a regular superlevel contains a whole opposite-sign nodal domain. Indeed the signed continuation equal to v on $D_i$ is t on the boundary of the hole and drops below t just inside. An interior positive minimum contradicts the equation, and a nonnegative interior zero contradicts the strong minimum principle. A negative component there cannot cross a positive boundary. Thus each hole has area at least $A_0$. If there are n holes, Gauss–Bonnet gives $\int\kappa\ge2\pi(1-n)$, and isoperimetry on the outer and inner curves gives $P-P_0\ge2\pi j n$. These statements allow disconnected superlevels by summing their boundary curves.


On these levels $\kappa w=(v+\zeta)/2$ where $|\zeta|\le|Z|$, by decomposing the tangential Hessian into trace and traceless parts. Replacing $w^2$ by $R^2$ inside the integral in (6) separates the turning term from two errors. The trace part of $\int\kappa(w^2-R^2)\,ds$ is exactly $-tD/2$. Coarea writes the traceless part, including the prefactor, as

$$
 \frac1{2\delta}\left\langle1_{v<T_i}\frac{w-R}{C_i}r^4(w+R)\zeta\right\rangle.
$$

For the turning term define

$$
 m_0=2/j_+^2,\quad m_1=m_0 k(1/2-z/3),\quad m_2=m_0(19/144)k^2 .
$$

For $t\le T_i$, Cauchy–Schwarz and the bound for E give

$$
 T_i a(t)/E(t)\ge T_i E(t)/M_i
 \ge (2\delta/j)r (1-z)H_i\ge k r(1-z).
$$

### The main term and both errors

With $m_0,m_1,m_2$ given above, put

$$
 m(r)=r^6(m_0+m_1r+m_2r^2).
$$

Averaging (5) in y, the positive turning term from replacing $w^2$ by $R^2$ is at least $\langle m(r)H_i u^2\rangle$. In each domain the amount from $H_i-1$, before dividing by A, is at least

$$
 2m_0 k(1-z) r^7\int_0^{T_i} (t/T_i)D(t)\,dt .
$$

This offsets part of the trace loss $\tfrac12 r^5\int_0^{T_i}(t/T_i)D(t)\,dt$. Since $2m_0 k(1-z)>.11$, the combined loss is bounded by
$(.5-.11r^2)r^5 d_i M_i$.

Since $D_h=2R(P-P_0)$, the hole loss on the level obeys $2\pi R^2 n\le R D_h/(2j)$. Also $R/C_i\le j/2$ by (3), so after multiplying by $r^5/T_i$ the level loss is at most $r^4 D_h/(4\delta)$. The hole term costs at most $\sqrt{Y e_h}/(4\delta)$ with $Y=.22$. The Cauchy–Schwarz estimate to use here is

$$
 \sum_i r^8 C_i^2 \int D_h\le
 \sum_i \frac{r^8 d_i H_i^2}c\int_{D_i}u^4
 \le \frac{3A}c\max_{0\le r\le1}r^3(1-r)
 <.22 A.
$$

The maximum of $r^3(1-r)$ is $27/256$.

For the traceless part use Cauchy–Schwarz once, leaving the squared norm

$$
 \langle 1_{v<T_i} r^8(w+R)^2|Z|^2\rangle.
$$

Write $z_0=r^8$. For all $w,R\ge0$,

$$
 r^8(w+R)^2\le 4w^2+\tau R (R-w)_+,\qquad
 \tau=8-4z_0-4\sqrt{(1-z_0)(4-z_0)} .
$$

Above R the first term suffices. Below R, dividing the difference by $R(R-w)$ and putting $b=1-w/R$ gives
$8-4z_0-4(1-z_0)/b-(4-z_0)b$, at most $\tau$ by AM–GM. The key scalar estimate is

$$
 3\tau^2(1-r)/r^3\le .24 . \tag{7}
$$

By $R^2\le M_i/(4\pi)$, (4a), and (4),

$$
 \left\langle 1_{v<T_i}\tau^2 R^2(R-w)_+^2\right\rangle
 \le \frac1A\sum_i\frac{\tau^2 d_i M_i^2}{4\pi}
 \le 3\sup_r\tau^2 d_i r^{-2}\le.24 .
$$

This uses $A_0/(4\pi c)=1$. By the two fourth moments in (1) the required squared norm is at most $4+\sqrt{3\cdot.24}<4.849$. Combining the two error terms by Cauchy–Schwarz in the two defect square roots gives

$$
 K\ge \left\langle[m(r)-(.5-.11r^2) r^4(1-r)]u^2\right\rangle
 -\sqrt{e[4.849/(4\delta^2)+Y/(16\delta^2)]}. \tag{8}
$$

## 5. An upper bound from a scalar test

Put

$$
 \alpha=.29,\quad \theta=.12,\quad \gamma=1-\theta^2,\quad \beta=1/(1+\theta).
$$

On each domain define $\Psi(v)$ by $\Psi(0)=\Psi'(0)=0$ and

$$
 \Psi''(v)=\frac{r^4}{C_i^2}W F_r(v/T_i),\qquad
 F_r(y)=1-\alpha r y(1-zy)\quad (0\le y\le1).
$$

Take the second derivative zero above the cutoff. Write $\eta=1-\alpha(1-z)$, so $\eta\le F_r\le1$. Since $\alpha[1+k(1-z)]\le k$, we have

$$
 F_r(y)\ge [1+k r y(1-zy)]^{-1}\ge r C_i^2/R^2
$$

by (5). Use $I=\tfrac12\langle\Psi'' w^2 B\rangle$. In bounding $K-I/\gamma$, for the positive $|Z|^2$ contribution use $1-a^2/\gamma\le 2\beta(1-a)$ for $a=w/R$, by squaring $a-(1-\theta)$. We obtain

$$
 K\le I/\gamma-\tfrac12\langle(1-r^5)u^2\rangle
       +\langle L_* |Z|^2\rangle+E_1,
 \quad L_*=\tfrac12(1-r^5)+\beta r^5 W(1-w/R).
$$

The error from the remaining $-u^2$ terms satisfies

$$
 E_1=\frac1{2\gamma}\langle(\Psi'' w^2-\gamma r^5 W)u^2\rangle
 \le\frac{j_+\delta^3}{48\gamma}(1-\gamma/c_+).
$$

Indeed on each level $L\ge E/R^2\ge E/(c_+ C_i^2)$ by (3) and $R^2\le M_i/(4\pi)$. Thus before summing and dividing by A the error is at most

$$
 \frac{r^4(1-\gamma r/c_+)}{2\gamma C_i^2}\frac{T_i^3 E(0)}{12}
 \le \frac{j_+\delta^3}{48\gamma}r^6(1-\gamma r/c_+)M_i,
$$

using $\int_0^{T_i}(1-t/T_i)t^2dt=T_i^3/12$ and (3). The last r-dependent factor increases since $6>7\gamma/c_+$.

Two level identities control both moments of $L_*$:

$$
 \int_{v=t}(1-w/R)/w=(D_v+D_h/2)/R^2,\qquad
 \int_{v=t}(1-w/R)^2/w=D_v/R^2.
$$

Terms involving W are set to zero above the cutoff. By (3)–(5),

$$
 \langle L_*\rangle\le(5/2+\beta)e,\quad
 \langle L_*^2\rangle\le
 \left\langle\tfrac14(1-r^5)^2+[\beta(1-r^5)+\beta^2 r^5]r^4(1-r)\right\rangle
 \le.971e. \tag{9}
$$

In fact each of the two level terms integrated in t with weight W or its square is bounded by $d_i A_0/r$ on a domain. This also controls the cross term. Polynomial bounds are given in §7. Centering $|Z|^2$ now gives

$$
 \langle L_* |Z|^2\rangle\le(5/2+\beta)e+\sqrt{.971e\,\mathrm{Var}(|Z|^2)} .
$$

## 6. Mean and variance of the spectral test

The value and first derivative of $\Psi$ vanish at zero, so it extends by even reflection to the torus with weak Laplacian equal to its piecewise Laplacian. Integration by parts introduces no seam terms. The domains have finitely many analytic arcs, and small circles about the multiple zeros have vanishing extra flux as their radii tend to zero. Consequently

$$
 2I=\langle\Psi(1+\Delta)B\rangle+\langle(v\Psi'-\Psi)B\rangle. \tag{10}
$$

Write $p_r=1-\alpha r(1/3-z/6)$, $b_r=1/3-\alpha r(1/6-z/10)$. These are respectively the integrals of $2(1-t)F_r(t)$ and $2t(1-t)F_r(t)$ over the unit interval. The function $v\Psi'-\Psi$ increases from zero to $H_r^*=\delta^2 r^6 b_r/2$ and is constant above the cutoff. The plateau is increasing in r and

$$
 0\le H_1^*-H_r^*\le(\delta^2/6)(1-r^6).
$$

Below the cutoff its additional drop is at most $(\delta^2/6)r^6(1-3y^2+2y^3)$ with $y=v/T_i$, by integrating $t\Psi''(t)$ from v to the cutoff. Subtract $H_1^*$ using $\langle B\rangle=0$, then use $B\ge-u^2$, $y^2(1-3y^2+2y^3)\le.14$, and $\sum r^8 C_i^2 A_i\le c_+ A$ by (3). This gives

$$
 \frac1{2\gamma}\langle(v\Psi'-\Psi)B\rangle\le
 \frac{\delta^2}{12\gamma}\langle(1-r^6)u^2\rangle+\frac{.14c_+\delta^4}{12\gamma}. \tag{11}
$$

For the first term in (10) we prove

$$
 \mathrm{Var}(g)\le V=.26,\qquad g=2\Psi/\delta . \tag{12}
$$

For clarity let $\mathbb E_i$ denote uniform area average on a domain. With $x=v/C_i$, $y=v/T_i$,

$$
 g=g_0+\xi,\quad g_0=r^5 p_r x-\delta r^6 b_r,\quad
 \xi=2\delta r^6\int_y^1(t-y)(1-t)F_r(t)dt
$$

with the last term zero for $y\ge1$. We have $\mathbb E_i x=2r/j$, $\mathbb E_i x^2\le r$, so

$$
 \mathbb E_i g_0=\mu_r=r^6(2p_r/j-\delta b_r),\qquad
 \mathrm{Var}_i(g_0)\le r^{11}p_r^2(1-4r/j^2)\le p_1^2(1-1/c_+).
$$

The last polynomial increases in r. Its logarithmic derivative times r is at least $11-2(1-p_1)/p_1-4/(j^2-4)>0$. Also $.64<\mu_1<.65$, and $2p_r/j-\delta b_r$ is decreasing affine with a drop less than .1, so $r^6\mu_1\le\mu_r\le\mu_1$. Thus

$$
 \langle(g_0-\mu_1)^2\rangle\le p_1^2(1-1/c_+)+1.2e
$$

by $.65^2(1-r^6)^2\le1.2(1-r)$.

We recover a strictly positive amount from $\xi$. For $0\le y\le1$ we have $\delta r^6\eta(1-y)^3/3\le\xi\le\delta r^6 b_r$. Consequently

$$
 (g_0-\mu_1)^2-(g-\mu_1)^2
 =\xi(2\mu_1-2g_0-\xi)
 \ge\delta r^6\eta H(y),\qquad
 H(y)=(1-y)^3(1.28-2\delta y)/3,
$$

where H is zero beyond 1. From §3, $\Pr_i[v/T_i>y]\le e^{-k r y}$ on the unit interval. The nonnegative decreasing H therefore has domain mean at least
$\int_0^1 H(y)k r e^{-k r y}dy\ge k r\int_0^1 H(y)(1-ky)dy$
by integration by parts. Since $\langle r^7\rangle\ge1-7e$, the total amount recovered is at least

$$
 \delta\eta k(1-7e)\left[\frac{1.28}{12}-\frac{2\delta+1.28k}{60}+\frac{2\delta k}{180}\right].
$$

Subtracting this from the last affine estimate gives (12), since variance is no larger than the mean squared distance to $\mu_1$.

Now $(1+\Delta)B$ has zero mean. Apply (2) and Cauchy–Schwarz to the two terms that require Fourier information. The joint angular bound gives

$$
 \sqrt{.971e\,\mathrm{Var}(|Z|^2)}+
 \frac{\langle\Psi(1+\Delta)B\rangle}{2\gamma}
 \le\sqrt{8.05\left[.971e/2+\delta^2 V/(16\gamma^2)\right]}. \tag{13}
$$

## 7. Exact endpoint comparisons

Put

$$
 P=m(1)-m(r)-\tfrac12(1-r^5)+(.5-.11r^2)r^4(1-r)+\frac{\delta^2}{12\gamma}(1-r^6).
$$

On $[0,1]$ the following bounds hold, with continuous limits after division:

$$
 P_+/(1-r)<.38,\qquad P_+^2/(1-r)<.0035,\qquad
 \frac{(1-r^5)^2}{4(1-r)}+[\beta(1-r^5)+\beta^2r^5]r^4<.971.
$$

Center $u^2$ after majorizing P by its positive part to obtain
$\langle P u^2\rangle\le.38e+\sqrt{.007e}$.
Combining the lower and upper bounds on K now forces

$$
\begin{split}
 m(1)\le{}&
 (.38e+\sqrt{.007e})+(5/2+\beta)e+
 \sqrt{8.05[.971e/2+\delta^2 V/(16\gamma^2)]}\\
 &+\frac1\gamma\left(\frac{.14 c_+\delta^4}{12}+\frac{j_+\delta^3}{48}(1-\gamma/c_+)\right)
 +\sqrt{e\left(\frac{4.849}{4\delta^2}+\frac{.22}{16\delta^2}\right)} .
\end{split}
$$

The five groups on the right are strictly below .0069, .0136, .1971, .0018, .1688. Their sum is .3882, whereas $m(1)>.3910$. The contradiction margin exceeds .0028.

For (7), rationalize $\tau=4z_0/(2-z_0+\sqrt{(1-z_0)(4-z_0)})$. After cancellation the desired inequality is

$$
 t-h\le 2(2-z_0)\sqrt{(1-z_0)(4-z_0)},\quad
 t=200r^{13}(1-r),\quad h=8-9z_0+2z_0^2 .
$$

It suffices that either $t-h\le0$ or $2(1-r)(2h-t)-r^3/100\ge0$, by squaring and removing the positive factor $100r^{13}$ for $r>0$. At zero use continuity. The arithmetic scripts verify these and the other polynomial bounds by Bernstein coefficients on rational subintervals. After linear substitution to the unit interval, the degree-n Bernstein coefficients of $\sum a_j x^j$ are $b_i=\sum_{j\le i}a_j\binom ij/\binom nj$. Each bounds the polynomial jointly with the others by the convex combination property. For P, intervals where $P/(1-r)$ is nonpositive need no second test. On the other intervals bound $P^2/(1-r)$. The Bessel bracket $2.4048255<j<2.405$ follows from the alternating $J_0$ series through terms 11 and 12 respectively, starting at term zero. The terms decrease from term one onward, and $J_1(x)\ge(x/2)(1-x^2/8)>0$ up to 2.405.

We conclude that $1-\nu\pi j^2/A>1/250$, where $A=\pi^2q$. Every index in the energy-q block is $\pi q/4+O(\sqrt q+1)$ by bracketing a quarter disk with unit lattice squares. This proves the asserted upper bound for every real orthonormal eigenbasis, with no restriction on choice of basis in a multiple eigenspace.

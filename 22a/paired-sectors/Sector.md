# Minimal projection directions already leave angular slack

Preliminary analysis, 31 December 2026. This note takes the corrected mixture estimates as input. It uses the unit tube **radius** throughout. The calculation applies to finite links by [Links.md](Links.md).

## Claim

At the trial cap $A=6.115691$, the 49-crossing case would lose more than $0.031$ in the multiplicative branch of the Gauss integral budget. This is a lower bound on a previously discarded term **restricted to directions retaining exactly 49 crossings**. It contradicts the available $0.000070$. In particular one can take the explicit uniform lower bound $C_{22a}\ge 6.1156913$ using only the old integer split and the calculation below. A separate argument can give more.

## Budget and normalization

For a smooth representative of reach at least one and positive crossing number $c$, dilate to length $L=A c^{3/4}$ if initially shorter. Write $R^3=3L/4$, $U$ for the open unit tube of volume $4\pi R^3/3$, and $N(\omega)$ for the number of retained crossings of a regular projection in direction $\omega$. Retain pairs on distinct components and same-component pairs at shorter arclength separation at least $\pi$. Use ordered pairs for the integral $G_P$ and normalized area $d\omega/(4\pi)$ for directions. Then $N\ge c$ a.e. and $\int N\,d\omega=G_P$. These assertions concern the dilated curve. Set

$$
 p=\Pr_\omega[N(\omega)>c],\qquad
 q=\Pr_{z,w\in U}[|z-w|\ge2.24R],
$$

where tube points are independent and uniform. The null set of irregular directions may be put in the exceptional set. In the second multiplicative branch of Mixture §§3–6, for $R\ge4.04$, put

$$
 B(R)=mR^4+bR^3+tR^2-d+e_0 e^{-4\eta R^2}
          -\frac{1.026101 R^2}{1-.9298/R^3}.
$$

Here and below the parameters are those of Mixture (2). The estimate for the constant continuation of the kernel in Mixture §6 gives

$$
  B(R)-4\pi c\ \ge\ 4\pi p+.0139(16/9)R^4 q+\mathcal E . \tag{1}
$$

The nonnegative $\mathcal E$ below comes from the angular gradient estimate, before kernel rearrangement. The first debit comes from the integer excess in projection counts. The second comes from the pointwise difference between the radial kernel and its majorant, before rearrangement. These are disjoint steps. In particular at $c=49$ the old split gives $B(R)-4\pi c<.000070$, $4.395934<R<4.395936$, $p<.0000056$ and $q<.000008$.

## Recovering an angular term

Write $y=\gamma_h(t), v=v_h(t), k=|v_h'(t)|$ with $t$ original arclength. At $k>0$ put $n=-v_h'/k$. At $k=0$ take any unit normal. Let $E_{ht}$ be the ellipsoid of Mixture §2, of volume fraction $D_h/R^3\le\sqrt2/R^3$. For a fixed cutoff and one corrected test let $g_v$ be its gradient in the unit tangent variable. Mixture §1 gives $|g_v|\le1$. More precisely, writing $\omega=(y-w)/|y-w|$, this vector is a **nonnegative** multiple of $\omega-(\omega\cdot v)v$. Indeed the derivative of the truncated atanh integrand with respect to $u=\omega\cdot v$ is nonnegative, as is the coefficient of the added linear term. The exceptional axis has volume zero. The spatial derivative is unchanged from the lower estimate used in the mixture.

By rotational symmetry $\int_{E_{ht}}g_v\,dw=0$. Thus for each $h,t$, with $\mathbb E$ over the whole tube,

$$
 -\mathbb E_w[g_v\cdot v_h']
 = k(1-D_h/R^3)
    - k\,\mathbb E_w[\mathbf1_{U\setminus E_{ht}}(1-n\cdot g_v)].
$$

Let $A_{ht}$ consist of $w\in U\setminus E_{ht}$ for which $N(\omega)=c$, $|y-w|\le2.6R$, and the angle between $n$ and the projection of $\omega$ on $v^\perp$ is at least $.1$ radians. On this set $1-n\cdot g_v\ge1-\cos(.1)>.0049$, including when the cosine of the actual angle is negative. This estimate is independent of the test parameters and cutoff.

Integrate the full derivative along each closed curve, average in $w$, and remove the cutoff as in Mixture (1). The right side there gains $.0049\int k\Pr_w(A_{ht})\,dt$. Division by $1-D_h/R^3$ can only increase this nonnegative term. Apply the old mixture and five-point bounds to the old term alone. Thus (1) holds with

$$
 \mathcal E=.0049\int_0^\pi W_h\int k\Pr_w(A_{ht})\,dt\,dh . \tag{2}
$$

No differentiation of a moving ellipsoid, angular set or indicator is used.

## Volume and curvature

At fixed $h,t$, in a ball centered at $y$, any set of directions has the same volume fraction as its normalized solid angle. A sector of azimuthal half-width $.1$ about the normal $n$ has fraction $.1/\pi$, with the axis $v$ as polar axis. Therefore

$$
 \Pr_w(A_{ht})\ge 1-\sqrt2/R^3
       -2.6^3(.1/\pi+p)-\Pr_w[|y-w|>2.6R]. \tag{3}
$$

This uses a volume upper bound by the **whole ball**. No isotropy of the tube or secant distribution is assumed. The directions used here are axes of projection of the entire link. We make no assertion that $(y,w)$ is a crossing of that projection.

For each $z$ in the original normal unit disk at $\gamma(t)$, $|y-z|\le1+\pi^2/24<1.412$. For $R\ge4$, $2.6R-1.412>2.24R$. Thus $|y-w|>2.6R$ implies $|z-w|>2.24R$ for **every** such $z$. Averaging over disks with probability density $(1-\kappa\cdot(z-\gamma(t)))/\pi$, then over normalized arclength, gives the uniform tube measure. Also $k\le1$ by the chord estimate in Local.md. Hence

$$
 \int k\Pr_w[|y-w|>2.6R]dt\le Lq .
$$

With $I=\int W_h\operatorname{TC}(\gamma_h)dh>15.56035$ and $\int W_h\,dh\le4$ (use $M(h)\le B(2\sin(h/2))\le1$ in Lower §3), the bound becomes

$$
 \mathcal E\ge.0049\left[(1-\sqrt2/R^3-2.6^3(.1/\pi+p))I-4Lq\right]. \tag{4}
$$

Even for $4.39<R<4.40$, $L<114$, $p<.000018$, $q<.000026$, the coefficient of $I$ exceeds $.415$ by $\sqrt2/R^3<.02$, $2.6^3<17.6$ and $.1/\pi+p<.0321$. Consequently

$$
 \mathcal E > .0049\,[.415(15.56)-456(.000026)]>.031 .
$$

At the stated cap the contradiction has margin greater than $.03093$ in the unnormalized Gauss budget.

## Uniform passage to the infimum

Take $6.115691\le A\le6.1156913$. For each $1\le c\le128$ use the same branch as at the left endpoint. The radius only increases, so every threshold remains valid. Also $R<6$ throughout, by $R^3=(3A/4)c^{3/4}$. Each selected deduction is nondecreasing on its applicable range (differentiate the additive and multiplicative expressions, using $R\ge3.88$). The exponential term decreases. Since $\partial R/\partial A=R/(3A)$, the budget can increase per unit $A$ by at most

$$
 [4m\,6^4+3b\,6^3+2t\,6^2]/18<480.
$$

For $c\ne49$ the old strict slack bound $-.000201$ therefore stays below $-.000057$. For $c=49$ the slack stays below $.000214$, giving the relaxed bounds on $p,q$ used above by (1), since $.0139(16/9)4.39^4>9$. The length and radius remain in the stated ranges. The $128$ endpoint controls all larger counts by the derivative in Mixture §5, independent of the trial ratio. Thus no representative meets the enlarged cap. Approximation and passage to both infima give $C_{22a}\ge6.1156913>6.115691$, without any claim of attainment.

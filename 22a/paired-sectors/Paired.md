# Charging the two polar sectors together

Refined estimate, 31 December 2026. With the corrected mixture inputs and finite-link extension of [the first pass](Report.md), the new bound is

$$
 \boxed{\displaystyle \inf_{K:\,c(K)>0}\operatorname{Rop}(K)c(K)^{-3/4}\ge 6.12025 .}
$$

All lengths use tube radius one. This proof replaces the sublevel estimate and numerical split in [Uniform](Uniform.md). It does not add that estimate a second time. The extension below the old mixture threshold, the final scalar inequalities and reproducible failure tests appear in [Endpoints](Endpoints.md).

## 1. Two sectors of the same tube

Work first with smooth representatives of reach at least one. Use [Links](Links.md) for the normalization, the ordered projection inequality, finite disjoint unions and passage to the original model. Write $L=4R^3/3$. For independent uniform points $z,w$ in the open unit tube $U$, set

$$
 q=\Pr\{|z-w|\ge 2.24 R\}.
$$

At a centered moving average $y=\gamma_h(t)$, write $v=v_h(t)$ for its unit tangent and $k=|v_h'(t)|\le1$ in original arclength. Take $n=-v_h'(t)/k$ if $k>0$, any unit normal otherwise. Parameterize $(y-w)/R=s\omega$ by radius $s$, polar cosine $u=\omega\cdot v$, transverse sine $b=\sqrt{1-u^2}$, and longitude $\phi\in[-\pi,\pi]$ measured from $n$. The normalized volume element is $3s^2 ds\,du/2\,d\phi/(2\pi)$.

At this fixed $h,t$, let $m_+,m_-$ be the fractions of the **entire** tube in $su>1.12$ and $su<-1.12$. Pairs from opposite sectors have axial distance greater than $2.24R$. Both orderings count, hence

$$
                 2m_+m_-\le q,\qquad \min(m_+,m_-)\le\sqrt{q/2}. \tag{1}
$$

Call the less populated sector $D$, breaking ties by the positive sign. It may depend on $h,t$, though the bound in (1) is common to all of them. We never sum a separate pair-tail cost for each axis.

For the old set 1 or 2 of [Mixture](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Mixture.md) let the physical test scale be $S=\max(R,3.88)$. We only use $S>R$ for $3.8566<R<3.8567$, the 29-crossing case at the new cap. In this note $a,d$ denote one test's kink and outer radii **divided by the actual $R$**. They are its old tabulated numbers times $S/R$. Use set 1 below 4 and set 2 from 4. In particular $d\ge1.85$.

## 2. The two derivatives of one test

Let $g_v$ denote the spherical gradient of the corrected test after removal of the cutoff. It points along the transverse radius, so $n\cdot g_v=|g_v|\cos\phi$. The upper bound $|g_v|\le1$ and the inner bound $|g_v|\le(1+s/a)/2$ hold as in Uniform §1. For $a<s<d$, put $p=s/d$. The estimate of Mixture §1 before relaxing $pb$ to $p$ gives

$$
 1-|g_v|\ge\frac{1-p^2}{2(1+pb)}-\frac{1-p}2 b
       \ge \frac{1-p}2(1-b)\ge\frac{1-p}{4}u^2 . \tag{2}
$$

The middle spatial derivative left over in the direction $v$ is $b^2/(2sR)$ by Uniform §1. For $s>d$ the uncorrected test at $p=1$ has derivative in $u$ equal to

$$
 \frac{2}{\pi}\int_0^{\pi/2}\frac{d\theta}{1-u^2\sin^2\theta}=\frac1b.
$$

Thus the exterior spatial term is $b/(sR)$, important near either pole. The axis has zero volume. These statements may be used in the limit of the truncated integral. For each cutoff first integrate the full derivative as in Mixture. The angular integrands are bounded by 1. The uncorrected spatial terms are nonnegative and increase to their limits. The piecewise linear correction is independent of the cutoff with bounded spatial derivative. Null radius levels for $w$ and Fubini justify the identities.

On the complement of Mixture's cancellation ellipsoid, the old angular cost plus the unused spatial term therefore saves at least $k\ell$, where

$$
 \ell=1-n\cdot g_v+
 \begin{cases}
 0,&s<a,\\
 .318b^2/(Rs),&a<s<d,\\
 .636b/(Rs),&s>d .
 \end{cases} \tag{3}
$$

Here $|dy/dt|\ge2/\pi>.636$ and $k\le1$. The ellipsoid itself is used only for the old exact angular cancellation. Its fraction $D_h/R^3\le\sqrt2/R^3<.025$ on all ranges below.

## 3. A joint deficit bound

Use the following constants. In row I the admissible radii are the 29 interval from §1 and $[3.88,4.1]$. Endpoint overlaps are harmless.

| Row | Lower bound $r$ | Upper bound $R_+$ | $B$ | $T$ | $d_{\max}$ | $c_b$ |
|---|---:|---:|---:|---:|---:|---:|
| I | 3.856 | 4.1 | 2.61 | .044 | 2.47 | .60 |
| II | 4.1 | 5.25 | 2.59 | .042 | 2.45 | .70 |
| III | 5.25 | 6.1 | 2.51 | .036 | 2.45 | .70 |

Write $q_{ht}=\Pr_w(s>B)$. In each row $(B-2.24)r>1.412>1+\pi^2/24$. As in Uniform §2, all normal disk points at $\gamma(t)$ lie within $1.412$ of $y$. The tube Jacobian gives $\int k q_{ht}\,dt\le Lq$.

Use a threshold $T_w=2T/3$ in $D$ and $T_w=T$ elsewhere. The elementary inequality

$$
 (T-\ell)_+\le (T/3)\mathbf1_D+(T_w-\ell)_+
$$

charges only one third of the threshold to the smaller sector. With $E$ the ellipsoid, (1) gives

$$
 \mathbb E_w[\mathbf1_{U\setminus E}\ell]
 \ge T(.975-q_{ht})-\frac{T}{3\sqrt2}\sqrt q
       -\frac1{|U|}\int_{|y-w|\le BR}(T_w-\ell)_+\,dw . \tag{4}
$$

Only the last integral uses the entire ball. This is a bound on volume, with no equidistribution assumption.

Whenever the positive part in the last integral is nonzero, $\cos\phi> .95$, $|\phi|<.32$, and $1-\cos\phi\ge(\phi/1.43)^2$ by the fourth-degree cosine estimate. Put $A=(\phi/1.43)^2$. The longitude mean of $(x-A)_+$ for $0\le x\le T$ is $2(1.43)x^{3/2}/(3\pi)<.304 x^{3/2}$ for $x>0$. Set $M=.304\sqrt T$, $j=.237$, $\eta_*=T R_+ B/.636$. Denote mixture means by angle brackets.

We bound the mixture mean of $\int_{|y-w|\le BR}(T_w-\ell)_+\,dw/(T|U|)$ by a sum of four numbers. All lower estimates for $\ell$ involving $A$ below are required only on the set where the deficit is positive. Elsewhere an upper bound by a nonnegative positive part holds automatically.

**Inside the kink.** Equation (3) gives $\ell\ge A+.475(1-s/a)$ on the relevant set. Use $T_w\le T$, integrate over longitude and bound $s^2\le a^2$. The resulting upper bound is

$$
 H_1=M\,(2.55)\langle a^3\rangle T
$$

since $6/(5\cdot.475)<2.55$.

**Between the kink and the outer radius.** By (2) and (3),

$$
 \ell\ge A+(1-u^2)\frac{.318}{R_+d_{\max}}+u^2 j(1-s/d).
$$

More explicitly, with $c=.318/(R_+d_{\max})$, convexity gives

$$
 (T_w-\ell)_+\le (1-u^2)(T-A-c)_+
                     +u^2(T_w-A-j(1-s/d))_+ .
$$

The first term integrates to at most

$$
 H_2=M\,\frac23\langle d^3-a^3\rangle
          \left(1-\frac{.318}{R_+d_{\max}T}\right)_+^{3/2}.
$$

For the second term one hemisphere contributes $1/6$ in the $u^2 du/2$ integral. On the other hemisphere use $2T/3$ everywhere and add a full $T$ contribution on $|u|\le1.12/s$, with weight at most $(1.12/s)^3/6$. The latter contribution requires $s\ge d(1-T/j)$. For each threshold $t_*$ the radial upper integral of $3s^2(t_*-j(1-s/d))_+^{3/2}$ from 0 to $d$ is at most $6d^3t_*^{5/2}/(5j)$. Hence, using $(2/3)^{5/2}<.364$,

$$
 H_3=\frac{MT}{5j}\left[1.364\langle d^3\rangle+
                 \left(\frac{1.12}{1-T/j}\right)^3\right].
$$

**Exterior.** For $d<s\le B$, positive deficit forces $b<T R_+ s/.636$. We have $\eta_*^2+(1.12/B)^2<1$ in every row, and $s\mapsto\sqrt{1-(1.12/s)^2}/s$ decreases for $s\ge1.85>1.12\sqrt2$. Thus $|su|>1.12$ throughout this low-loss set. This is where the two sectors cannot both be filled freely.

For a threshold $x\le T$, $\ell<x$ forces $b<(x-A)_+ R_+ B/.636$. In a specified hemisphere the fraction of the full polar measure satisfying $b<z$, $0\le z\le\eta_*$, is

$$
 (1-\sqrt{1-z^2})/2\le c_b z^2/2.
$$

The table uses $1/(1+\sqrt{1-\eta_*^2})\le c_b$. The longitude mean of $(x-A)_+^2$ is $(1.43/\pi)(8/15)x^{5/2}$. Integrate in $x$ from zero to $T$ for one side and to $2T/3$ for the other. Using the full radial volume of the exterior shell gives

$$
 H_4=C_e\sqrt T\,\eta_*^2(B^3-\langle d^3\rangle),\qquad
 C_e\ge \frac{1.43}{\pi}\frac8{15}\frac27\frac{c_b}{2}
                    (1+(2/3)^{7/2}).
$$

Use $C_e=.0263$ in row I and $.0306$ in II and III.

## 4. Arithmetic for the geometric gain

For reproducibility the raw third moments before rescaling, in units $10^{-15}$, are

$$
\begin{array}{c|rr}
 &d^3&a^3\\\hline
 1&10363259806125000&3393350076000000\\
 2&10149895474625000&3458863921875000 .
\end{array}
$$

They are the sums of each integer weight times the cube of the corresponding integer radius in [mixture.py](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/mixture.py). Multiplying by at most $(3.88/3.856)^3$ gives $10<\langle d^3\rangle<10.6$, $\langle a^3\rangle<3.56$, $\langle d^3-a^3\rangle<7.25$. The following are strict upper bounds for the four contributions, with a lower bound $z_0$ for $T(.975-\sum H_i)$.

| Row | $H_1$ | $H_2$ | $H_3$ | $H_4$ | $z_0$ |
|---|---:|---:|---:|---:|---:|
| I | .0256 | .0474 | .0405 | .0237 | .03685 |
| II | .0238 | .0796 | .0376 | .0374 | .0334 |
| III | .0189 | .0731 | .0295 | .0255 | .0297 |

For instance one can round $\sqrt T$ up to $.210,.205,.190$, $\eta_*$ to $.741,.898,.867$ and the positive three-halves powers in $H_2$ to $.1533,.2639,.2616$, by squaring and cubing. These inequalities are collected with additional checks in [Endpoints](Endpoints.md).

With $C_h=\operatorname{TC}(\gamma_h)$, $S_h$ the old spatial lower bound at physical scale $S$, and $b_T=T/(3\sqrt2)$, integrating (4) gives

$$
 (1-D_h/R^3) C_h\ge S_h+(z_0-b_T\sqrt q)C_h-TLq . \tag{5}
$$

The coefficient of $C_h$ on the right is positive for every $0\le q\le1$.

## 5. Paying for both sectors

First, $\int W_h\,dh<1.30$. From Local's series, all coefficients after the linear term in $B(r)$ are nonnegative. The linear coefficient is $-16/(3\pi^2)$, and the overlap integral at 2 gives

$$
 B(2)=\frac4{\pi^2}\int_0^{\pi/2}\sin^2\theta(\pi-2\theta-\sin 2\theta)\,d\theta
     =1/2-4/\pi^2<.095 .
$$

Thus on $[0,2]$, $B(r)\le1-.5403r+.176(r/2)^3$, since the powers beyond the linear term are all of degree at least three and $.5403<16/(3\pi^2)<.5405$. Integrating gives $2\int_0^2 rB(r)dr\le1.4$. In $W_h=\sin h(2M(h)-E(h))$ use $M(h)\le B(2\sin(h/2))$ from Uniform (1), keeping the subtraction $\int E(h)\sin h\,dh=\lambda(8.84562)(A_{\rm circ}-1/\pi)>.104$. This last bound uses just the first three nonconstant terms of Local's series for $A_{\rm circ}$, namely $(1/\pi)\sum_{n=1}^3[\binom{2n}{n}/4^n]^3/(n+1)$. This proves the stated upper bound.

Keep the old independent gain .1438. On every range here the continuation of the combined kernel pays $.0129(16/9)R^4q$, as in Uniform §3 and the extension in Endpoints. Write $I=\int W_h C_h\,dh>I_0=15.56035$ and $Z$ for the old radial lower bound before the disk comparison, using the physical test scale $S$.

In row I multiply (5) by $W_h$ and integrate. The old ellipsoid cost is still $14.657/R^3$. Then

$$
 I\ge Z+14.657/R^3+(z_0-b_T\sqrt q)I_0-1.30TLq .
$$

After paying the linear tail charge the remaining coefficient per $R^3 q$ exceeds $K=.012$, since $.0129(16/9)r-1.30(4/3)T>.012$. Completing the square in $\sqrt q$ loses at most $I_0^2T^2/(72Kr^3)<.00061I_0$. We can retain **$.0362 I_0$** in addition to the old additive deduction, with the radial term calculated at the allowed profile coefficient.

In rows II and III divide (5) by $1-D_h/R^3$ before integrating. Use the old covariance comparison on the spatial term, the reciprocal lower bound 1 on the positive extra term, and upper bound $1/.975$ on the negative one. Putting $a_0=.9298$, $f=1-z_0+b_T\sqrt q$, we get

$$
 I\ge\frac{Z}{(1-a_0/R^3)f}-\frac{1.30 TLq}{.975 f}.
$$

For the actual tube $f$ is one scalar. It may be frozen for the rearrangement, since the comparison ball is evaluated with the same coefficient. In particular $f>.961$, and $3(1.143909)/(4R^2(1-a_0/R^3)f)<.054$ by direct substitution at $R=4.1$ with $f\ge.9666$ in row II and $f\ge.9703$ in row III. Thus the existing second profile applies. The residual tail coefficient per $R^3 q$ exceeds $K=.016$ in II and $.053$ in III by $.0129(16/9)r-1.30(4/3)T/(.975\cdot.961)$.

With $Q=1.026101$ the radial deduction after rearrangement is $QR^2/((1-a_0/R^3)f)$. Replacing $f$ by $1-z_0$ costs at most $1.2 R^2 b_T\sqrt q$, since $Q/((1-a_0/R^3)(1-z_0)^2)<1.2$. Completing the square against $K R^3 q$ therefore costs at most $R^2[1.2^2 T^2/(72Kr)]$, below $.0006R^2$ in II and $.0001R^2$ in III. Reducing $z_0$ by $x$ reduces the radial deduction by at least $xR^2$ for $0\le x\le z_0$. Consequently the old multiplicative deduction may use an additional denominator factor of **.968** in II and **.971** in III.

Nothing requires compactness of a minimizing family or an upper bound on distance between components. The same $q$ controls the two costs in (5). The completion of the square uses only the remainder left after the linear debit.

# Confinement, total curvature and the crossing integral

**Result.** In the unit-radius convention, for nontrivial knots,
$$
 \inf_K \frac{L(K)}{c(K)^{3/4}}>6.08170,\qquad
 \liminf_{c(K)\to\infty}\frac{L(K)}{c(K)^{3/4}}\ge6.15268 .
$$
These are computer-assisted estimates. The proof uses the analytic lemmas of [Varlamov and Klotz, §§2–6](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex) (VK). All parameter tests for the two displayed estimates are included. Run `python3 -I -B -S -O verify.py` in this directory under Python 3.10 or later. The proof is for **knots**. A componentwise version would require extra work.

The main geometric point is a tradeoff. A curve whose tube packs densely near a center has to turn often, even after smoothing. Spreading out saves curvature but decreases the integral of the crossing kernel. We account for both costs in a single rearrangement. We also retain the angle between the tangent and displacement through two tensor estimates, so its contribution can pay for the error in changing measures.

## 1. A reduction to the tube

Let $\gamma$ have arclength measure $\mu$, length $L$, tangent $T$ and reach at least one. Set
$$
 R=(3L/4)^{1/3},\qquad \rho=\pi^{-1}\mathbf1_U,\qquad
 \sigma(x)=\frac{\mathbf1_{|x|<1}}{\pi^2\sqrt{1-|x|^2}},\qquad
 \rho_\Gamma=\mu*\sigma .
$$
Here $U$ is the open unit tube. It has volume $\pi L$, equal to the volume of $B_R$. By Fáry–Milnor and the curvature bound, $L\ge4\pi$, so $R>2.1$. One can first use smooth curves. Arclength mollification and rescaling by a factor tending to one preserve type and give smooth approximants of reach at least one by the curvature and doubly critical distance criterion (VK §2). In particular lower bounds pass to $C^{1,1}$ curves. The retained integral below also converges, since the cutoff has measure-zero boundary and the chords there stay bounded away from zero. Tube indicators converge almost everywhere by uniform convergence and the null volume of the distance-one surface, which is covered by the unit normal circle bundle. We use these facts also for the stability conclusions.

For ordered pairs $P$ at shorter arclength separation at least $\pi$, write
$$
 G_P=\iint_P\frac{|(x-y)\cdot(T_x\times T_y)|}{|x-y|^3}\,d\mu(x)d\mu(y).
$$
Then $4\pi c\le G_P$ by [VK §2](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L151-L218). In a generic projection take a maximal set of disjoint short crossing arcs greedily in decreasing length. Every short crossing has an endpoint on a chosen arc. The convex hull of each such arc, except its endpoints, lies in its open normal tube. Simultaneous straightening to the projecting chords and rounding therefore eliminates all short crossings without introducing new ones. The number of retained crossings in the original diagram bounds $c$, and the area formula for the secant map gives mean $G_P/(4\pi)$. Pairs in $P$ have distance at least two by reach and Schur comparison.

Let $\Delta$ be the contribution from the complementary pairs in the Gauss integral smoothed in both variables by $\sigma$ as defined in [Local.md](Local.md). The kernel $|v\cdot z|/|z|^3$ is a maximum of two harmonic functions off the origin. Hence the radial smoothing increases its value on retained pairs by subharmonicity. We use the Fourier decomposition and limiting justification in [VK §3](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L266-L392). With $k=|\xi|$, $e=\xi/k$, $D_T=2TT^\top-I$, the multiplier is $2\pi^2/k$ times
$$
 \pi^{-1}|D_T e-D_{T'} e|
 =\lambda-\sum_{l\ge1}\lambda_l P_l(D_T e\cdot D_{T'} e),\quad
 \lambda=\frac4{3\pi},\qquad \lambda_l=\frac4{\pi(2l-1)(2l+3)} .
$$
Write $a_l=\int P_l(2(T\cdot e)^2-1)e^{-ix\cdot\xi}\,d\mu(x)$. Put $\tau=\beta k^2/(1+\beta k^2)$, $\beta=.6$. Retain only the zonal part of each negative mode for $l\ge3$ and of fraction $\tau$ for $l=1,2$. This uses positivity of the omitted squares by the addition theorem. Write $\widetilde\lambda_l=\tau\lambda_l$ for $l\le2$ and $\lambda_l$ otherwise. We obtain
$$
 G_P+\Delta+\Delta_1+\Delta_2
 \le\int\frac{2\pi^2}k\alpha(k)^2
 \left(\lambda |a_0|^2-\sum_{l\ge1}\widetilde\lambda_l|a_l|^2\right)
 \frac{d\xi}{(2\pi)^3},\qquad \alpha(k)=2J_1(k)/k .
$$
The remaining full tensor terms are
$$
 \Delta_j=d_j\int\frac{1-\tau}{k^{2j+1}}
 |\widehat{\operatorname{div}_j M_j}|^2\frac{d\xi}{(2\pi)^3},
 \qquad d_1=8\pi/5,\quad d_2=4\pi/7 .
$$
Here $M_1,M_2$ are the convolutions by $\sigma$ of arclength weighted respectively by $D_T$ and by $(D_T)_{ik}(D_T)_{jl}-\delta_{ij}\delta_{kl}/3$. The divergences contract the last one or two indices with derivatives.

## 2. Fourier comparison using the corrected coefficients

Use the [derivation and audit](../audit/Lower-audit.md) of $\widehat\rho=\sum w_l a_l$. Put
$$
\begin{gathered}
 A=8.84562,\quad a_0^*=.91170,\quad c_0=.941,\quad \eta=.091067,\quad h_0=1.23110,\\
 h(r)=c_0(r^{-2}-(a_0^*)^{-2})_++h_0(\eta/\pi)^{3/2}e^{-\eta r^2}.
\end{gathered}
$$
For brevity let $a_*=a_0^*$ and $B_0=2\pi^2$. Check
$$
 S_\perp=\sum_{l\ge1}\frac{\lambda w_l^2}{\widetilde\lambda_l},\quad
 Z=w_0^2-(1-Ak/B_0)S_\perp>0,\quad
 \frac{(B_0-k\widehat h)Z-(B_0-Ak)\alpha^2}{k}\ge0
 \quad (0<k<B_0/A)
$$
and $k\widehat h\le B_0$ above that interval. It follows that
$$
 G_P\le \lambda\iint \rho(z)\rho(w)(|z-w|^{-2}-h(|z-w|))\,dz\,dw
 +\lambda A\|\rho_\Gamma\|_2^2-\Delta-\Delta_1-\Delta_2. \tag{1}
$$
Indeed, for $k<B_0/A$ the coefficient of $|\widehat\rho|^2$ is positive. Fix $a_0$ and use $\sum\widetilde\lambda_l|a_l|^2\ge\lambda|\widehat\rho-w_0a_0|^2/S_\perp$. Minimizing the resulting sum of two squares in $\widehat\rho$ gives exactly the displayed test, with zero cases by continuity. For $k\ge B_0/A$ the scalar $A$ already dominates $B_0/k$. Use Plancherel and $\widehat{\rho_\Gamma}=\alpha a_0$.

### Verification of the scalar test

In [spectrum.py](spectrum.py), $k=(9/4)z$, $0\le z\le1$. The coefficient of $u^{2j}$ in $q_n$ from the audit is $(-1)^{j+1}\binom nj/(2j-1)$, including $j=0$. The coefficient of $P_l(2u^2-1)$ in $u^{2j}$ is $(2l+1)(j!)^2/((j-l)!(j+l+1)!)$ for $l\le j$, by Rodrigues' formula. We also use
$$
 \widehat h(k)=8\pi a_* c_0\sum_{j\ge0}
 \frac{(-a_*^2 k^2)^j}{(2j+1)!(2j+1)(2j+3)}
 +h_0 e^{-k^2/(4\eta)} .
$$
The code uses degrees through index 20 in each $w_l$ and $\alpha$, 40 for the flat part and 100 for the Gaussian. It cancels the removable factors of $z$ algebraically. Both low-frequency polynomials have certified lower bounds $10^{-8}$.

Here are conservative margins for the truncations. The VK bound for each $w_l$ term of index $n\ge1$ is $4n^2(1.27 z^2)^n/(n!(n+1)!)$ since $(9/8)^2<1.27$. At $n=21$ this is below $10^{-34}z^{42}$ and subsequent ratios are below $.01$. Thus each error is at most $10^{-33}z^{42}(.01)^{(l-21)_+}$, also valid for $\alpha$ taking $l=0$. All $w_l$ and truncations have magnitude below 10 by summing the same majorant. For $l\ge1$ it also gives the factor $z^2$. Summing with weights $(2l-1)(2l+3)/3$ and including $1/(\beta k^2)$ in the first two gives bounds $10^7$ for $S_\perp,Z$ and errors below $10^{-25}z^{40}$ (use $|x^2-y^2|\le20|x-y|$ and the geometric tail beyond 21). The transform errors are below $10^{-35}$ by the first omitted terms, using $k^2/(4\eta)<16$. Since $|\widehat h|\le\widehat h(0)<10$, even after division by $k$ the test error is below $10^{-20}$.

On $[2,8]$ the even flat partial sum through 40 is an upper bound by the alternating tail. Add $10^{-4}$ for the Gaussian and verify $B_0-k\widehat h>0$. For $k\ge8$ the bound on $k\widehat h$ is $4\pi c_0(\pi/2+3/(8a_*)^2)+8\cdot10^{-4}$ by two integrations by parts in the sine integral (VK §5) and decreasing $k e^{-k^2/(4\eta)}$. The intervals overlap at the required threshold.

## 3. Coupling the chord and the tangent angle

[Local.md](Local.md) proves the preliminary cancellation estimate, gives the exact definitions of $B,E,A_{\rm circ}$ and verifies $E(h)\le2B(h)$ for the larger parameter $A=9.28$. In this section use $A=8.84562$ in $E$, which only decreases it. The letter $h$ here denotes a parameter shift.

For $0<h<\pi$ let $\vartheta$ be the angle of the endpoint tangents at $t\pm h/2$, and $d$ their chord length. Then
$$
 2\sin(h/2)\le d\le h-\vartheta+2\sin(\vartheta/2).
$$
The lower bound is Schur comparison. The angles of the two endpoint tangents with the chord direction sum to at least $\vartheta$. Reduce them to $a,b\ge0$ summing to $\vartheta$. The initial length $a$ and final length $b$ are disjoint in their interiors. The tangent can turn at speed at most one. Integration of the deficit of its projection on the chord gives $h-d\ge a-\sin a+b-\sin b\ge\vartheta-2\sin(\vartheta/2)$.

Let $v_h$ be the unit tangent of the moving average $\gamma_h(t)=h^{-1}\int_{-h/2}^{h/2}\gamma(t+z)\,dz$. It is the unit chord, so
$$
 |v_h'|\le 2\sin(\vartheta/2)/d,\qquad
 \sin\vartheta\ge\sin h\,\frac{\cos(\vartheta/2)}{\cos(h/2)}|v_h'|.
$$
In the local calculation retain $|T_+-T_-|^2=2\tan(\vartheta/2)\sin\vartheta$ exactly. The net integrand to deduct is bounded below by
$$
 \sin\vartheta\left[2B(d)-E(h)\frac{\tan(\vartheta/2)}{\tan(h/2)}\right]
 \ge W_h |v_h'| ,
$$
where
$$
 M(h)=\min_{0\le x\le1}\frac{\cos(xh/2)}{\cos(h/2)}
 B\big((1-x)h+2\sin(xh/2)\big),\quad W_h=\sin h[2M(h)-E(h)].
$$
Indeed the bracket is nonnegative and the product of the cosine and tangent ratios is at most one. Since $M\ge B(h)$, $W_h\ge0$. Consequently
$$
 \lambda A\|\rho_\Gamma\|_2^2-\Delta
 \le\lambda A L/\pi-\int_0^\pi W_h\,{\rm TC}(\gamma_h)\,dh . \tag{2}
$$
By [couple.py](couple.py),
$$
 \int W_h\,dh>1.238254,\qquad
 \int W_h\,\operatorname{sinc}(h/2)\,dh>1.143909,\qquad
 \operatorname{sinc} x=\sin(x)/x .
$$
Use 8192 equal bins in $h$ and 512 in $x$. On each rectangle the argument of $B$ is largest at upper $h$, lower $x$, rounding $xh$ down in the decreasing correction $2\sin(xh/2)-xh$. Round the resulting chord up on the grid, capped by upper $h$. The cosine ratio is smallest at lower $h$, upper $x$, rounding the numerator angle up. Integrate $\sin h$ exactly by half-angle values and take the value of the decreasing sinc function at the right endpoint. Subtract the entire $\int E(h)\sin h\,dh=\lambda A(A_{\rm circ}-1/\pi)$ in both tests. By isotopy of $\gamma_h$ and Fáry–Milnor the deduction in (2) exceeds $15.56035$.

## 4. A total curvature inequality for confinement

For any regular closed $C^{1,1}$ curve $y$ with unit tangent $v$, any $w\in\mathbb R^3$ and $D>0$, put $r=|y-w|/D$. Then
$$
 {\rm TC}(y)\ \ge\ \frac1D\int_{r\le1} g(r)\,ds_y,\qquad
 g(r)=\frac2\pi\int_0^{\pi/2}\frac{d\theta}{\sqrt{\cos^2\theta+r^2\sin^2\theta}} . \tag{3}
$$
The value at a single point with $r=0$ is interpreted by monotone convergence.

**Proof.** Set $u=v\cdot(y-w)/|y-w|$, $p=\min(r,1)$ and $B_\theta=\sqrt{\cos^2\theta+p^2\sin^2\theta}$. For $\epsilon>0$ use the function
$$
 \Phi_\epsilon=\frac2\pi\int_0^{\pi/2-\epsilon}
 \frac{\operatorname{atanh}(pu\sin\theta/B_\theta)}{\sin\theta}\,d\theta .
$$
At $r=0$ use $ru=v\cdot(y-w)/D$. For fixed $v$, differentiating along $v$ inside the ball gives exactly $g_\epsilon(r)/D$ with the same cutoff. In fact $D(ru)'=1$ and $DB_\theta'=ru\sin^2\theta/B_\theta$, so the derivative of the argument cancels the denominator from differentiating atanh. Outside, $p=1$ and the spatial derivative of $u$ is $(1-u^2)/(Dr)\ge0$. Almost everywhere on the level set $r=1$ we have $r'=0$, hence $u=0$, and the derivatives agree.

The spherical gradient in $v$ has norm at most one. Indeed for $p>0$, $|u|<1$,
$$
 \partial_u\Phi_\epsilon
 =\frac2\pi\int_0^{\pi/2-\epsilon}\frac{p B_\theta\,d\theta}{\cos^2\theta+p^2(1-u^2)\sin^2\theta}
 \le\frac1{\sqrt{1-u^2}},
$$
by $B_\theta\le1$ and the substitution $\tan\theta$. Multiply by $|\nabla_{S^2} u|=\sqrt{1-u^2}$ and extend by continuity for the truncated integral. Integrating the full derivative around the closed curve therefore bounds the spatial contribution by $\int|v'|ds_y$. Let $\epsilon$ decrease to zero. This proves (3).

For $R\ge4.3$ use $D=2.57R$ on $\gamma_h$. The speed is at least $\operatorname{sinc}(h/2)$, and for any $z$ in the normal disk at $\gamma(t)$,
$$
 |\gamma_h(t)-z|\le 1+h^2/24\le .33R .
$$
Average over that disk with probability density $(1-\kappa\cdot(z-\gamma(t)))/\pi$ and then over $w$ uniform on the tube. The first average followed by arclength integration gives $\rho(z)dz$. Write $s=|z-w|/R$ and $\mathbb E_U$ for two independent uniform tube points. With
$$
 g_*=\frac{4\cdot1.143909}{3\cdot2.57}
$$
the deduction in (2) is at least
$$
 g_* R^2 \mathbb E_U F(s), \tag{4}
$$
where $F$ is the piecewise linear function in [confinement.py](confinement.py), with node abscissas divided by 100 and ordinates by 1000. After $2.04$ take $F=1$ through $2.24$ and zero thereafter. Indeed $F(s)\le g((s+.33)/2.57)$ through $2.24$. To verify it through $2.04$ use
$$
 g(r)=\sum_{n\ge0}\left(\binom{2n}{n}/4^n\right)^2(1-r^2)^n
$$
from the binomial expansion. On intervals of width $.002$ take the first 101 terms at the right endpoint against $F$ at the left. The margin exceeds $.00091$. On the remaining range use $g\ge1$. This method lets the actual distribution of distances decide the curvature cost.

## 5. Using the angular dependence of both tensor penalties

For $j=1,2$ take $\psi_j(s)=\sum c\,e^{-a s^2}$ with scales and **signed** coefficients from [weights.py](weights.py). The alternative [leading.py](leading.py) gives the asymptotic estimate. For each term put $x=a s^2$, $p=2d_j c$. Sum the following contributions, including $p e^{-x}$ in every column.

| $j$ | $H$ | $P_1$ | $Q_1$ |
|---|---|---|---|
| 1 | $1-2x$ | $4x$ | $4x$ |
| 2 | $1-8x/3+4x^2/3$ | $4x(1-2x)$ | $4x$ |

Here $P_1,Q_1$ are radial functions, unrelated to the Legendre notation in §1. For $z=x_0+y$ with $x_0$ on the curve and $y$ distributed by $\sigma$, let $\theta=(T_{x_0}\cdot\widehat{z-w})^2$ and $J=\theta[(1-\theta)P_1+\theta Q_1]$. Write $\int_{\mu,\sigma,\rho}$ for integration over $x_0,y,w$ with those three measures and $\int_{\rho,\rho}$ for $z,w$ with densities $\rho$. Then
$$
 -\Delta_1-\Delta_2\le
 -R^{-2}\int_{\mu,\sigma,\rho}(H(s)+J)
 +R^{-2}\int_{\rho,\rho}(G(s)+\beta G_k(s)/R^2). \tag{5}
$$
To see this, complete the square in each Fourier integral in §1, testing against the convolution by $\rho$ of
$$
 u_1(q)=q\psi_1(|q|/R),\qquad
 u_2(q)=\tfrac12(qq^\top-|q|^2 I/3)\psi_2(|q|/R)
$$
with factor $R^{-2}$. The cross term is $-2d_j R^{-2}\langle\operatorname{div}_j M_j,\rho*u_j\rangle$. The quadratic cost is $d_jR^{-4}\int k^{2j+1}(1+\beta k^2)|\widehat\rho|^2|\widehat u_j|^2\,d\xi/(2\pi)^3$. Integration by parts once or twice gives the table. The second tensor is trace-free in $i,j$, and its contraction gives the additional angular terms $(4x-8x^2)\theta+8x^2\theta^2$. This uses the contractions in [VK §6](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L750-L835) before any minimization over $\theta$. No separate sign condition on the coefficients is needed.

Explicitly, for each ordered pair $(a,c),(b,d)$ from the same $j$, put $\gamma=ab/(a+b)$, $m=2j+1$ and
$$
 C_{ab}=\frac{128\pi^2}{D_j}\frac{cd\,\gamma^{m+1}}{(ab)^{j+3/2}},\quad D_1=5,\ D_2=21,\qquad
 f_m(y)=2\int_0^\infty u^{2m+1}e^{-u^2}\operatorname{sinc}(2uy)\,du
 =\sum_{n\ge0}\frac{(m+n)!(-4y^2)^n}{(2n+1)!}.
$$
Inverting the radial Fourier integrals, with dimensionless frequency $2\sqrt\gamma u$, gives
$$
 G(s)=\sum C_{ab} f_m(\sqrt\gamma s),\qquad
 G_k(s)=\sum 4\gamma C_{ab} f_{m+1}(\sqrt\gamma s).
$$

**Transfer paid for by $J$.** The exact identity of [VK §6](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L838-L873) is
$$
 \rho-\rho_\Gamma=\frac18\int (T\cdot\nabla)^2\eta_T(\cdot-x_0)\,d\mu(x_0).
$$
Here $\eta_T$ averages the pushforward of $4\pi^{-2}\sqrt{1-|y|^2}\,\mathbf1_{|y|<1}$ by compression along $T$ by $\sqrt{1-t^2}$ with probability $2(1-t)dt$, $0<t<1$. It follows by integrating $W_{uu}$ twice. Compression increases the preimage radius and costs a factor $(1-t^2)^{-1/2}$ in the density. Thus
$$
 \eta_T\le 8\sigma\int_0^1(1-t)(1-t^2)^{-1/2}dt=4(\pi-2)\sigma .
$$
[angular.py](angular.py) proves simultaneously, for $n_0=.0331$ (alternative $.034$),
$$
 P_1,Q_1\ge0,\quad H'/s\le n_0,\quad
 H''-7.6P_1\le n_0,\quad H''-7.6Q_1\le n_0.
$$
Consequently the dimensionless directional Hessian $(1-\theta)H'/s+\theta H''$ is at most $n_0+7.6J$. In changing the first integral of (5) to $\rho,\rho$ for $H$, the added error is bounded by $(8R^4)^{-1}\int_{\mu,\eta_T,\rho}(n_0+7.6J)$. Since $7.6\cdot4(\pi-2)\le8R^2$, the $J$ cost is covered by its negative term in (5). Only $n_0L^2/(8R^4)=2n_0R^2/9$ remains.

## 6. Rearranging the combined kernel

Define
$$
 K(s)=\lambda(s^{-2}-R^2 h(Rs))-H(s)+G(s)+\beta G_k(s)/R^2 .
$$
By (1), (2) and (5), the pair term is $L^2 R^{-2}\mathbb E_U[K(s)-\delta F(s)]$ with $\delta=9g_*/(16R^2)$ when using (4), and $\delta=0$ for the Fáry–Milnor estimate. The other terms are $\lambda A L/\pi+2n_0 R^2/9$ and in the latter case the additional subtraction $15.56035$. With (4) we have $R\ge4.3$ and $\delta<.0181$.

We show that the pair kernel through $s=2$, continued constantly at its value there, is a decreasing (nonincreasing) majorant. Its constant tail can be subtracted before applying Riesz rearrangement, then restored. Thus the integral is at most that for the radius-$R$ ball. This avoids requiring global monotonicity of an oscillating Fourier integral.

1. Away from $Rs=a_*$, the inverse-square part with subtraction has negative derivative times $s^3$ at least $8\phi/(3\pi)$ with $\phi=.055$ for $s\le.5$ and $.963$ thereafter. Indeed the fractional losses are $c_0\mathbf1_{Rs<a_*}$ and $h_0\eta(\eta/\pi)^{3/2}(Rs)^4 e^{-\eta (Rs)^2}$. The latter is at most $.004$ inside $a_*$ and below $.037$ globally by maximizing $x^2 e^{-x}$ at 2. Also $a_*/R<.5$.
2. Put $x=s^2/6$ and $p=H-G-\beta G_k/R^2$ in that variable. Thus $-s^3 K'\ge 8\phi/(3\pi)+12x^2p'(x)$. [confinement.py](confinement.py) checks this bound exceeds $.00001+.0181\,u^3 m$ on each of the listed intervals through $2$, with $u$ the right endpoint and $m$ an upper bound on $|F'|$. On $[2,\sqrt6]$ it checks positivity for $K$ alone. Dependence on $\beta/R^2$ is affine, so testing $0$ and $\beta/(2.1)^2$ suffices. For the alternative weights only $\delta=0$ is used, with the check in [joint.py](joint.py).
3. Omitting the Gaussian subtraction, $K(2)>.167$ (alternative $>.162$). The subtraction there is less than $.0027$ and for $R\ge4.3$ less than $.0001$, directly from $\lambda R^2h_0(\eta/\pi)^{3/2}e^{-4\eta R^2}$, decreasing on $R\ge2.1$. Without the Gaussian, drops from 2 to $2.04$ and $2.24$ exceed $.002$ and $.022$ for the main weights. With the Gaussian restored and $R\ge4.3$ these suffice to cover $.04\delta$ and $1.04\delta$. Since $F$ is constant between these jumps and $K$ decreases through $\sqrt6$, the continuation dominates there.
4. For $s\ge\sqrt6$, $H(s)\ge-.042$ (alternative $-.053$) by the angular check. Also $|G+\beta G_k/R^2|<.07/s$. To see the latter, bound the sinc by the reciprocal of its argument **after** collecting the nonnegative spectral density from the two squared transforms in (5). The resulting moment, evaluated term by term, is the sum of $C_{ab}\Gamma(m+1/2)/(2\sqrt\gamma)$ and the analogous terms with $m+1$ and factor $4\gamma\beta/R^2$. It is increasing in $\beta/R^2$ by positivity. The upper endpoint gives less than $.06047$ and $.06540$ respectively. Thus the main kernel is at most $4/(18\pi)+.07/\sqrt6+.042<.142$, below $.167-.0001-1.04(.0181)$ when using (4), and below $.167-.0027$ otherwise. The alternative is below $.153<.162-.0027$.

For independent uniform points in the radius-$R$ ball, $s$ has density
$$
 w(s)=3s^2-9s^3/4+3s^5/16,\qquad 0\le s\le2
$$
by ball overlap. Write $\langle\cdot\rangle$ for this average. Since $L^2/R^2=16R^4/9$, the coefficients needed are
$$
 m_0=\frac{16}{3\pi}+\frac{16}{9}\langle G-H\rangle<1.635843697,\qquad
 m_2=\frac{16}{9}\langle G_k\rangle<.095618547.
$$
The alternative has $m_0<1.635719964$. The confinement subtraction becomes $g_*R^2\langle F\rangle>.80621R^2$ since $\langle F\rangle>1.35848$ by integrating the linear pieces. In the code the primitive of the distribution function on $[0,2]$ is $s^4/4-9s^5/80+s^7/224$.

### Polynomial verification details

[joint.py](joint.py) uses intervals with endpoints in $10^{-130}\mathbb Z$, rounded outwards using integers, rational conversions, integer square roots and Machin's formula. For a polynomial on a positive interval its coefficientwise lower endpoints give a lower polynomial. After shifting and scaling to $[0,1]$, its degree-$n$ Bernstein coefficients are $\sum_{j\le i}a_j\binom ij/\binom nj$ for power coefficients $a_j$. The program uses common positive integer denominators and recursive midpoint subdivision. Strict positivity of all coefficients on every terminal interval proves the inequality.

The $x=s^2/6$ series use degree 344. In $f_m$ the ratio at term $l$ is $24\gamma(m+l+1)/((2l+2)(2l+3))$, and in an exponential it is $6a/(l+1)$. Since $6\gamma\le50$, $6a\le100$, both are below $1/3$ in the omitted tail. The code sums absolute first omitted bounds, including the few exponential terms shifted beyond the cutoff by polynomial factors, and checks their total is below $10^{-20}$. Thus value errors are below $2\cdot10^{-20}$ and first derivative errors below $1000\cdot10^{-20}$ on $[0,1]$ by geometric summation. The two arrays named H in the checker are identical copies. All comparisons have ample room for these remainders, including the $m_0,m_2$ roundings (smallest slack above $10^{-10}$). For the derivative test the explicit buffer is at least $10^{-5}$.

[angular.py](angular.py) checks $P_1/s^2,Q_1/s^2$ by continuous extension, the three Hessian bounds and the bound on $H$ starting at $s^2=6$. In $s^2\in[0,1024]$ it uses 18 intervals, expanding each exponential around the left endpoint through order 99 with Taylor remainder bounded by the absolute term of order 100. The value at the left is enclosed by range reduction to $[0,1]$, alternating sums and squaring. When the left exponent argument is at least 36, each monomial times its exponential already decreases in magnitude, so its value there bounds the entire piece. On the remaining ray, factor out the slowest exponential in the two sign checks. It has a positive constant coefficient there. All remaining errors are bounded termwise at 1024, since the decay rate times 1024 exceeds the polynomial degree. The other four tests use absolute decay directly.

## 7. The length and crossing budgets

The overlap factor for two balls at distance $r$ is $1-3r/(4R)+r^3/(16R^3)$ out to $2R$. Thus the two parts of $h$, integrated against the two ball densities, give $L/\pi$ times
$$
 H_0(1-9a_*/(32R)+a_*^3/(128R^3)),\qquad h_0 I,\quad H_0=8\pi a_*c_0/3 .
$$
With $X=2\sqrt\eta R$, integration of the Gaussian gives
$$
 I=\operatorname{erf}(X)-\frac3{\sqrt\pi X}+\frac2{\sqrt\pi X^3}
 +\frac{e^{-X^2}}{\sqrt\pi}\left(\frac1X-\frac2{X^3}\right)
 \ge 1-\frac3{\sqrt\pi X}+\frac{2(1-e^{-X^2})}{\sqrt\pi X^3}
$$
by the elementary Gaussian tail bound. Put $p_0=16/(9\pi^2)$. The coefficients in front of $R^3,R^2,-1,e^{-4\eta R^2}$ before the curvature deduction can therefore be taken to be
$$
\begin{aligned}
 B&=p_0(A-H_0-h_0),\\
 T&=p_0(9a_* H_0/32+3h_0/(2\sqrt{\pi\eta}))+\beta m_2+2n_0/9,\\
 D_0&=E_0+p_0 H_0 a_*^3/128,\qquad
 E_0=p_0 h_0/(4\sqrt\pi\,\eta^{3/2}).
\end{aligned}
$$
Rounding outward as in [ending.py](ending.py) proves
$$
 \boxed{4\pi c\le G_P\le
 mR^4+bR^3+tR^2-d_0+e_0\exp(-4\eta R^2)-D(R)} \tag{6}
$$
where
$$
\begin{gathered}
 m=1.635843697,\quad b=.076970327,\quad t=1.018564514,\\
 d_0=1.14580161,\quad e_0=1.13813712,\qquad
 D(R)=
 \begin{cases}
 15.56035& R<4.3,\\
 \max(15.56035,.80621 R^2)& R\ge4.3 .
 \end{cases}
\end{gathered}
$$
For the alternative weights the same proof with the fixed total curvature deduction gives $4\pi c\le 1.635719964 R^4+O(R^3)$. In particular $R$ must go to infinity with $c$. Hence the limiting lower bound is at least $(4/3)(4\pi/1.635719964)^{3/4}>6.15268$.

**Integer split.** Suppose there were a representative with $L\le C c^{3/4}$. Dilate it to length exactly $C c^{3/4}$. Reach stays at least one. Thus it suffices to check $R^{12}=(3C/4)^4c^3$. Divide the right side of (6) by $R^4$ and write $y=1/R$. For the constant deduction use
$$
 f_1(y)=m+by+ty^2-(d_0+15.56035)y^4+e_0 y^4\exp(-4\eta/y^2).
$$
For the confinement deduction use $f_2$ with $t$ replaced by $t-.80621$ and $15.56035$ replaced by zero. A contradiction follows if $(4/3)^4(4\pi)^3-C^4 f_i(y)^3>0$.

| Crossings | $C$ | Function | Test radius at endpoint | Lower bound for margin |
|---|---|---|---|---|
| $\le48$ | $6.08175$ | $f_1$ | $4.36522786\ldots$ | $3.20$ |
| $49$ | $6.08170$ | $f_1$ | $4.38777590\ldots$ | $.0148$ |
| $\ge50$ | $6.08175$ | $f_2$ | $4.41000528\ldots$ | $.185$ |

The first line suffices at 48 since $f_1'(y)\le b+2ty-4(d_0+15.56035-e_0)y^3<0$ from there toward larger $y$. Use $(1+x/2)e^{-x}\le1$ for $x\ge0$. The cubic and its derivative are negative at that endpoint and its derivative decreases thereafter. In the last line $R>4.3$ and $f_2'(y)\ge b-4d_0 y^3>0$ through the endpoint. The script encloses the twelfth roots by bisection and bounds $e^{-x}$ from above by the reciprocal of the degree-38 Taylor sum for $e^x$. The strict uniform assertion follows since there are finitely many knot types with 49 crossings and each has a length minimizer by [Cantarella, Kusner and Sullivan](https://arxiv.org/abs/math/0103224). Equivalently use the strict scalar margins and continuity. The unknot places no constraint on $a$.

## 8. What a nearly saturated budget would force

These conclusions concern (6). The optimal universal constant could be substantially higher.

Suppose $L/c^{3/4}\le6.08175$ with $c>0$. Then $c=49$ and $4.3877<R<4.387788$. With the fixed curvature deduction, the upper side of (6) exceeds $4\pi\,49$ by less than $.0065$. This follows by evaluating it at the upper endpoint, since the expression increases there and throughout that interval (differentiate, using $t>4\eta e_0$). In particular,

* The mean number of retained projection crossings is below $49+.0065/(4\pi)$. Since each generic projection retains at least 49, the fraction with more than 49 is below $.00052$. The same applies to diagrams obtained by deleting short loops as in §1. This estimate does not count the original short crossings.
* The pair probability $\mathbb P_U(|z-w|\ge\sqrt6 R)$ is below $.0005$. Indeed with $\delta=0$ the continuation in §6 costs more than $.021$ on these pairs. Its integrated cost is at least $.021(16/9)R^4$ times this probability, and every loss between the two sides of (6) is nonnegative. Thus some ball of radius $\sqrt6 R$ contains more than $99.95\%$ of the tube volume.
* The entire centerline lies within distance $\sqrt6 R+1+.03<11.8$ of that same center. Otherwise a subarc of length $.06$ about a violating point would lie more than one unit outside the ball. Its full normal disks contribute a fraction $.06/L>.0005$ outside, impossible.

The asymptotic result also gives a conditional attainment test. If $a<6.15268$, some finite knot attains it, by finiteness below any fixed crossing cutoff. If no knot attains $a$, every minimizing sequence must escape to unbounded crossing number, in fact $c\to\infty$. The estimates here do not decide which occurs.

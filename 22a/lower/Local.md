# A local cancellation estimate

Let $\gamma$ be a smooth closed curve of reach at least one representing a nontrivial knot, parametrized by arc length, with length $L$. Set $q(u)=4\sin^2(u/2)$ and $\lambda=4/(3\pi)$. Define $s(Q)=S(\sqrt Q)$ where $S$ is the radial density of the convolution of two copies of
$$
\sigma(x)=\frac{\mathbf1_{\{|x|<1\}}}{\pi^2\sqrt{1-|x|^2}}.
$$
Take $A=232/25$. We prove the following refinement of the moving-average estimate in [Varlamov and Klotz, Section 4](https://raw.githubusercontent.com/ArseniyVarlamov/ropelength-crossing-number/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex). With $\rho_\Gamma=\sigma*(ds|_\gamma)$ and $\Delta$ defined below,
$$
 \lambda A\|\rho_\Gamma\|_2^2-\Delta
 \le \frac{\lambda A}{\pi}L-4\pi(1.03759).
$$

Write $P_0$ for ordered pairs of arclength separation below $\pi$. Let
$$
 \Delta=\iint_{P_0}|T_x\times T_y|\Psi(|x-y|;n_{xy},e_{xy})\,ds_x\,ds_y,\qquad
 \Psi(d;n,e)=\int_{\mathbb R^3} S(|de+w|)\frac{|n\cdot w|}{|w|^3}\,dw,
$$
with $n_{xy}$ the unit normal to the two tangents, $e_{xy}=(x-y)/|x-y|$, and the integrand zero for parallel tangents.

## Two Abel identities

Integration of $\sigma$ along a line gives $\pi^{-1}$ on the projected unit disk. The line integral of $S$ at distance $r$ from the origin is therefore the overlap of two such disks divided by $\pi^2$,
$$
 J(r)=\frac1{\pi^2}\int_r^2\sqrt{4-v^2}\,dv\quad(0\le r\le2),
 \qquad J(r)=0\quad(r>2).
$$
Consequently
$$
 S(d)=\pi^{-3}\int_d^2\frac{\sqrt{4-v^2}}{\sqrt{v^2-d^2}}\,dv,\qquad
 s(Q)=\pi^{-3}\int_0^1\frac{(4-Q)\sqrt{1-t^2}}{\sqrt{Q+(4-Q)t^2}}\,dt
$$
for $0<d<2,\ 0<Q<4$. Both vanish beyond their support. Indeed, integrating the first formula along a line exchanges the order of integration and leaves the inner integral $\pi$, giving $J$ again. Uniqueness follows by taking the two-dimensional Fourier transform of the projections. The second formula follows by substituting $v^2=Q+(4-Q)t^2$. Its integrand decreases and is convex in $Q$, including the extension by zero.

Polar coordinates and the symmetry $\omega\mapsto-\omega$ give
$$
 \Psi(d;n,e)=\tfrac12\int_{S^2}|\omega\cdot n|J(d\sqrt{1-(\omega\cdot e)^2})\,d\omega
 \ \ge\ B(d)=4\int_0^{\pi/2}\sin^2\theta\,J(d\sin\theta)\,d\theta.
$$
For the inequality, fix the coordinate perpendicular to a plane containing $n,e$. On the remaining azimuthal circle modulo $\pi$, the two factors have superlevel sets which are arcs centered at the directions of $n,e$. Their intersection has minimum length when the centers are opposite on this circle, giving $n\perp e$. Layer cake proves the claim. In this perpendicular case integration first over azimuth about $e$ gives the expression for $B$. In particular $B$ decreases.

## Cancellation and the exact curvature cost

Use
$$
 K_S(u)=\frac{s(q(u))-s(u^2)}{u^2-q(u)},\qquad
 K=\lambda A K_S.
$$
If
$$
 E(h)=4\tan(h/2)\int_h^\pi(u-h)K(u)\,du\le2B(h)\qquad(0<h<\pi),
$$
then
$$
 \lambda A\iint_{P_0} S(|x-y|)\,ds_x\,ds_y-\Delta
 \ \le\ \lambda L\frac{A}{\pi}-4\pi C,
$$
where
$$
 C=2\int_0^\pi B(h)\sin h\,dh
 -\lambda A\left(A_{\rm circ}-\frac1\pi\right),
 \qquad A_{\rm circ}=2\int_0^\pi S(2\sin(u/2))\,du .
$$

The double integral on $P_0$ is exactly $\|\rho_\Gamma\|_2^2$, by convolution and the fact that pairs of arclength separation at least $\pi$ have distance at least 2. To see the latter, fix one endpoint and minimize distance on the complementary closed arc. Schur comparison handles the endpoints of this arc. An interior minimum of distance below 2 would put one point on the other's normal line at distance below 2, contradicting reach via the open unit normal ball tangent at the latter point.

For $d=|\gamma(t+u)-\gamma(t)|$ we have $q(u)\le d^2\le u^2$ by Schur's comparison. Convexity implies $\lambda A(S(d)-S(u))\le K(u)(u^2-d^2)$. By periodicity
$$
 \int (u^2-d^2)\,dt=\int_0^u(u-h)\int|T(t+h)-T(t)|^2\,dt\,dh.
$$
Since the angle of the tangents is at most $h<\pi$, the inner integral is at most $2\tan(h/2)X(h)$ with $X(h)=\int |T(t+h)\times T(t)|\,dt$. Using both signs of $u$ bounds the excess by $\int E(h)X(h)\,dh$, while $\Delta\ge2\int B(h)X(h)\,dh$. The moving-average lemma of Varlamov and Klotz gives $X(h)\ge4\pi\sin h$. Thus the remaining deduction is at least $4\pi\int(2B-E)\sin h\,dh$. Now $2\tan(h/2)\sin h=2-2\cos h$ and
$$
 \int_0^u (u-h)(2-2\cos h)\,dh=u^2-q(u).
$$
This gives the displayed formula for $C$, using $2\int_0^\pi S(u)\,du=J(0)=1/\pi$. 
For completeness, let $\gamma_h(t)=h^{-1}\int_{-h/2}^{h/2}\gamma(t+v)\,dv$. For $0<h<\pi$, linear interpolation to $\gamma_h$ moves points by at most $h^2/24$ by the unit curvature bound, preserving separation for pairs of arclength separation at least $\pi$. For closer pairs of separation $w\in(0,\pi]$, the dot product of their new chord with the original midpoint tangent is at least $4\sin(w/2)\sin(h/2)/h$ by integrating $\cos(v+s)$ over $|v|\le h/2$, $|s|\le w/2$ and dividing by $h$. The corresponding original dot product is at least $2\sin(w/2)$. The same estimates divided by $w$ in the limit give regularity of the interpolation and $|\gamma_h'|\ge2\sin(h/2)/h$. Hence the smoothed curve has total curvature at least $4\pi$ by Fáry–Milnor. If $\vartheta\le h$ is the angle between the endpoint tangents, its curvature density in the original parameter is at most $|\gamma_h''|/|\gamma_h'|\le\sin(\vartheta/2)/\sin(h/2)$. Multiplying by $\sin h$ bounds the result by $\sin\vartheta$, proving the stated estimate on $X(h)$.

## Finite checks

Put $b_n=\binom{2n}n/4^n$. The Abel formula and beta integrals give
$$
 \int_0^2 d^{2n}S(d)\,dd=\frac{4^n b_n^2}{2\pi(n+1)},\quad
 A_{\rm circ}=\frac1\pi\sum_{n\ge0}\frac{b_n^3}{n+1}.
$$
For the second identity substitute $d=2\sin(u/2)$ and expand $(1-d^2/4)^{-1/2}$. The tail of the sum after $N$ is at most $2/(9\sqrt3 N^{3/2})$ by $b_n\le (3n+1)^{-1/2}$ from induction.

For $0\le d\le2$, expand $J'$ and integrate to get
$$
 B(d)=1+\frac8{\pi^2}\sum_{n\ge0}
 \frac{b_n I_n d^{2n+1}}{4^n(2n-1)(2n+1)},\qquad
 I_n=\int_0^{\pi/2}\sin^{2n+3}\theta\,d\theta .
$$
For $d\ge2$, substituting $r=d\sin\theta$ gives
$$
 B(d)=\frac4{\pi^2}\sum_{n\ge0}\frac{b_n M_n}{(2n+3)d^{2n+3}},\qquad
 M_n=\int_0^2r^{2n+3}\sqrt{4-r^2}\,dr.
$$
Here $I_0=2/3$, $M_0=64/15$, and the ratios are $(2n+4)/(2n+5)$ and $8(n+2)/(2n+7)$ respectively. Each tail after the first term is positive. The script uses the first 36 terms and monotonicity of $B$.

With $Q=q(u)$, convexity and differentiation under the integral give
$$
 K_S(u)\le -s'(Q)\le\frac{1-Q/4+\pi\sqrt Q/4}{\pi^3Q}.
$$
For this bound use $\int_0^1[Q+(4-Q)t^2]^{-3/2}dt=1/(2Q)$ and $\int_0^1\sqrt{1-t^2}\,dt=\pi/4$. The bound decreases with $Q$, and $Q\ge4u^2/\pi^2$ gives the coarser $K_S(u)\le1/(7u^2)$. For $u>2$ the script also uses
$$
 K_S(u)\le\frac{4-Q}{4\pi^2\sqrt Q\,(u^2-Q)}.
$$
Both decrease with $u$. On each mesh bin $[l,r]$ the upper sums for $K$ directly control $E$ with $h$ replaced by $l$ in the integral and by $r$ in the tangent. The last bin of size $\delta$ uses $\tan(h/2)\le2/(\pi-h)$ to get $E\le4\delta\sup K$. The first uses $\tan(h/2)\le h$ and $h\int_h^\delta (u-h)u^{-2}\,du\le\delta$. The checker uses exact rational coefficients, Machin's identity for $\pi$, and alternating Taylor bounds for sine. Interval endpoints round outward on a $2^{-160}$ grid.

Run `python3 -I -B -O check_local.py` in the same directory. On 4,096 bins the calculation gives
$$
 \sup_{0<h<\pi}\frac{E(h)}{2B(h)}<0.156501,\qquad
 2\int_0^\pi B(h)\sin h\,dh>1.165852215447,\qquad
 A_{\rm circ}-1/\pi<0.032563972874.
$$
The resulting certified lower bound is $C>1.037597239244$.



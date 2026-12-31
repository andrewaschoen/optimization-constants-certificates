# How disjointness forces a depth payment

Use the pose and (1) of [Annulus](Annulus.md). The tangential component of \(Q_i=B_i-A_i\) has absolute value \(S_i=r_i\sin x_i\) and its upward component is \(C_i=r_i\cos x_i\). In signed differences below A,B denote just the tangent coordinates. Define
\[
 Z_H=A_1-A_3,\quad X_H=B_3-B_1,\qquad
 Z_L=B_2-B_0,\quad X_L=A_0-A_2.
\]
For each pair on one side of the line, \(X+Z=S_i+S_j\). Write \(D_p\) for its total nearest depth.

## 1. The alternatives

Use distance from the line as the outward coordinate on this side. Continue each gate affinely. In the order defining Z the difference at common distance z is
\(Z-(z-b_i)\tan x_i-(z-b_j)\tan x_j\), where \(b_i,b_j\) are the respective nearest depths. It decreases. Disjointness requires either

* **far**, the difference is nonpositive at the greater near distance, so \(X\ge S_i+S_j-D_p\max(\tan x_i,\tan x_j)\), or
* **near**, it is nonnegative at the lesser far distance. Writing x for the magnitude realizing that lesser far distance and t for the other, this gives
\[
                   Z\ge r_x\sin x+(r_x\cos x-D_p)\tan t.       \tag{2}
\]

Indeed the two distances delimit the overlap. If the intervals do not overlap the distances are reversed, so the two alternatives still cover. In (2) the exact signed depth correction is \((b_x-b_t)\tan t\), bounded below by \(-D_p\tan t\). These are signed inequalities on the indicated rims.

## 2. Both pairs cannot be near

Set \(\sigma=.877,\ \rho=.48,\ g=7.5,\ \Phi(t)=kt+g h(t)\). Use normals of weight \(\sigma\) on each rim displacement along 01 and 23, and tangent weights \(+\rho,-\rho\), respectively. These vectors have norm less than one. The horizontal sum before weighting is
\((Z_H-X_L)+(Z_L-X_H)\). The normal sum is \(\sum C_i+2D\). Use open span on the other edges, and add \(g(\sum h+2D)<g\cdot.055\). If both pairs are near, (2) implies that the sum over pairs of the following expressions is strictly less than \(K+g\cdot.055\)
\[
 \Phi(x)+\Phi(t)+r_x(\sigma\cos x+\rho\sin x+2\rho\cos x\tan t)
    +r_t(\sigma\cos t-\rho\sin t)+2(\sigma+g-\rho\tan t)D_p .   \tag{3}
\]
We show that each expression exceeds 3.615, whereas \((K+g\cdot.055)/2<3.610244\).

**Negative coefficient of \(r_t\).** Use \(r_t<1.96\) by the developed chord and \(r_x\ge1\). First cap the tangent in (2) at \(\tan 1.50\). This is safe for \(t>1.50\) because \(h(1.50)>.03575\), so \(h(x)<.01925\), hence \(x<1.35\) and \(r_x\cos x>D_p\). Here \(h(1.35)>.020\) and h increases from 1.35 onwards. With this cap the depth coefficient in (3) is positive. Write \(\tau\) for the capped tangent, still at least \(\sigma/\rho\). The derivative in x of the remaining bound is
\[
 8.5k-15/(1+\sin x)-(\sigma+2\rho\tau)\sin x+\rho\cos x
 \le 8.5k-11.25+(3.75-3\sigma)\sin x+\rho\cos x<0 ,
\]
using the tangent to \(15/(1+s)\) at one. Substituting \(x=\pi/2\) leaves
\[
 \Phi(\pi/2)+\rho+\Phi(t)+1.96(\sigma\cos t-\rho\sin t).
\]
It is convex, since \(\Phi''(t)=15\cos t/(1+\sin t)^2\). The tangent at 1.45 has positive slope and exceeds 3.625 already at 1. This suffices since \(t>1\) in this case.

**Nonnegative coefficient of \(r_t\).** Here \(0\le t\le\arctan(\sigma/\rho)<1.08\). Drop the nonnegative depth term and take both lengths at one. With \(u=\cos x\), the part
\[
 V_u(t)=\Phi(t)+\sigma\cos t-\rho\sin t+2\rho u\tan t
\]
is affine in u and has second t derivative at least \((3.75-\sigma)\cos(1.08)>1\). In each row \(V_u(z)-V'_u(z)^2/2\) exceeds the last column, a lower bound for all t.

| u | z | lower bound |
|---|---|---|
|0|.910|1.164|
|.25|.757|1.425|
|.50|.677|1.634|
|.75|.606|1.812|
|1|.550|1.970|

Interpolate the last column linearly in u on each interval, writing the result as \(I+(H-\sigma)u\). Put \(y=\pi/2-x\). Including the remaining terms of (3) gives the lower bound
\[
 I+\sqrt3+15F-8.5k y+15\tan(y/2)+H\sin y+.48\cos y.
\]
Use \(\tan(y/2)\ge y/2+y^3/24\) by integration, \(\sin y\ge y-y^3/6,\ \cos y\ge1-y^2/2\). This gives the cubic
\[
 f(y)=I+2.53449+(H-1.87260)y-.24y^2+(.625-H/6)y^3 .
\]

| I | H | z |
|---|---|---|
|1.164|1.921|.389|
|1.216|1.713|.696|
|1.278|1.589|.781|
|1.338|1.509|.823|

In each row put \(l=z-.001,\ r=z+.001\). Direct substitution gives positive leading coefficient, \(f''(l)>0,\ f'(l)<0<f'(r)\). The sole interior local minimum on the positive axis is thus between l and r, at least \(f(l)-.002|f'(l)|>3.615\). Also \(f(0)>3.69\). This finishes the nonnegative case and rules out two near pairs.

## 3. A far pair pays for its angular loss

For a far pair with \(x\ge t\), the tangential difference on its far rim has magnitude at least \((\sin x+\sin t-D_p\tan x)_+\). In the normal direction the sum of both far heights and both intervening near depths is \(C_x+C_t+D\). Together these require
\[
          T/2> 2\cos((x-t)/2)-D_p\tan x .                       \tag{4}
\]
Indeed each of the two paths of that rim between the far endpoints passes a gate on the other side. Reflecting the returning normal increment on each path, applying the triangle inequality and averaging gives
\(
 L/2\ge\sqrt{X^2+(C_x+C_t+D)^2}
\)
as in the [rim ellipse](../lower/gate/rim-ellipse.md). Use the reverse triangle inequality to subtract \(D_p\tan x\).

We have \(x-t<1\). For \(x\le1.50\) use \(t>\pi/6\). For \(x>1.50\) use \(h(1.50)+h(.60)>S\), hence \(t>.60\). Therefore with \(\alpha=\pi/2-x\),
\[
 D\ge D_p>.07\alpha ,
\]
since \(2\cos(.50)-T/2>.07\) and \(\tan x\le1/\alpha\). No limit to a horizontal fold or bound on the number of intervening gates is involved.

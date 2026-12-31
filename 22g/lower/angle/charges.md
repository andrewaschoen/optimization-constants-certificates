# Additional arc charges for folded annuli

Original derivations. Use the model, alternating marks and angular variables of the annular calculation. At each mark \(\theta\) is the angle of transverse ruling \(Q\) from a fixed planar unit vector \(v\), and \(z=|\theta|\in[0,\pi/2]\). Let \(p\) be the longitudinal offset of a ruling, \(u=|p|\), \(r=(1+p^2)^{1/2}\), \(Y=r\cos z\), and take the endpoints of a forced transition of length \(\ell\) as marks 1 and 2. Thus \(2|v\cdot(x_2-x_1)|\ge Y_1+Y_2\).

## Signed endpoint calibration

For \(0\le\eta\le1/\sqrt2\) set \(a=\sqrt{1-\eta^2}\),
\[
 H_\eta(z)=a\arctan(\tan z/a)-\eta\sin z\operatorname{atanh}(\eta\cos z),
 \qquad H_\eta'(z)=1-\eta\cos z\operatorname{atanh}(\eta\cos z).
\]
At \(\pi/2\) take the continuous value \(a\pi/2\), and use the odd extension to negative angles. If the arc visits \(\theta=0\), then
\[
 2\ell\ge\sum_{i=1}^2 \left[
 H_\eta(z_i)+\eta\left(Y_i-\sin z_i\operatorname{arsinh} u_i\right)\right]. \tag{S}
\]

**Proof.** Use angular coordinates where \(v=(1,0)\) and
\(v\cdot d=(p\cos\theta-\sigma\sin\theta)/r\),
\(\theta'=\sigma p'/r^2\), \( |p'|\le2\).
Set \(\lambda=\pm1\) equal to the sign of \(v\cdot(x_2-x_1)\). The pointwise inequality is
\[
 2(1-\eta\lambda v\cdot d)
 \ \ge\ \left|\frac{d}{ds}\left[
 H_\eta(\theta)+\eta\lambda\sin\theta\,\operatorname{arsinh}p\right]\right|.
\]
Indeed by \(|\theta'|\le2/r^2\) it suffices to show
\[
 r^2-\eta\lambda pr\cos\theta+\eta\lambda\sigma r\sin\theta
 \ \ge\ \left|H_\eta'(\theta)+\eta\lambda\cos\theta\,\operatorname{arsinh}p
                 +\eta\lambda\sigma r\sin\theta\right|.
\]
For the first sign this is
\[
 r^2-\eta\lambda(pr+\operatorname{arsinh}p)\cos\theta\ge H_\eta'(\theta),
\]
which follows by minimizing over \(p\) at \(p/r=\eta\lambda\cos\theta\). For the other sign use \(|pr-\operatorname{arsinh}p|\le p^2\), by integration of \(2p^2/r\) from zero, and \(2r\le2+p^2\). A lower bound on the sum of both sides before taking the absolute value is
\[
 1+H_\eta'(\theta)-2\eta|\sin\theta|
       +p^2(1-\eta(\cos\theta+|\sin\theta|)).
\]
The coefficient is nonnegative. Convexity gives \(\operatorname{atanh}(\eta\cos\theta)\le\cos\theta\,\operatorname{atanh}\eta\le\cos\theta\), so the first three terms are at least \(2-\eta(\cos^2\theta+2|\sin\theta|)\ge0\).
Integrate the absolute derivative splitting at any zero. The potential vanishes there, giving (S) by the forced height gap.

## Slope penalty for angular variation

If \(\alpha\) is any lower bound on total angular variation of \(\theta\) along the arc, put \(\gamma_i=\arctan u_i\), \(h(g)=\tan g-g\), and \(g_*=(\gamma_1+\gamma_2-\alpha)_+/2\). Then
\[
  2\ell\ge \alpha+h(\gamma_1)+h(\gamma_2)-2h(g_*).
 \tag{T}
\]
Indeed, writing \(g=|\arctan p|\), we have \(|g'|=|\theta'|\) a.e. and \(2\ell\ge\int\sec^2g\,|dg|\). Let \(\mu\) be the minimum of \(g\) on the arc. The integral with density \(\tan^2g\) is at least
\[
 h(\gamma_1)+h(\gamma_2)-2h(\mu)
  +(\alpha-\gamma_1-\gamma_2+2\mu)_+\tan^2\mu
\]
by splitting at the minimum and using the density \(\tan^2 g-\tan^2\mu\) on both halves. This expression decreases up to \(g_*\) and is nondecreasing afterwards, proving (T). The argument even applies if \(g_*\) lies outside the admissible range of \(\mu\).

## Unequal endpoint weights

Orient a forced transition from low to high intrinsically. If reversing the traversal, also reverse the signs of \(p\) to refer to the new abscissa. Assume each projected upper endpoint lies at height \(Y_i/2\) above its center, as ensured by \(|\theta|\le\pi/2\). Write \(X=r\sin\theta\), the horizontal transverse component of \(Q\). For any \(|\rho|\le1\) and \(0\le k\le1-|\rho|\),
\[
 2\ell \ge \sqrt{(1+\rho)^2-k^2}\,Y_2
       +\sqrt{(1-\rho)^2-k^2}\,Y_1
       +k\,\operatorname{TV}(X)-\rho(p_2-p_1).
 \tag{U}
\]
The two paths of parallel panel edges have respective lengths \(\ell\pm (p_2-p_1)/2\). The upper path rises at least \(Y_2\) and the lower path at least \(Y_1\), using the forced gap. Apply Cauchy's inequality on each edge, pairing the signed vertical component and absolute horizontal component with the indicated root and \(k\), respectively. Summing gives the two length contributions with factors \(1+\rho,1-\rho\). The sum of the horizontal variations bounds the variation of their difference \(X\), proving (U).

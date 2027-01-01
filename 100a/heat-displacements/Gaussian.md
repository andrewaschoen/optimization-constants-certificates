# A monotone Gaussian average for subadditive functions

Let $D$ be bounded and measurable on the positive half-line with $D(x+y)\le D(x)+D(y)$. Set $P(r)=2r e^{-r^2}$ and
$$
 H_D(s)=\int_0^\infty D(sr)P(r)\,dr,\qquad s>0.
$$
Then $H_D(s)/s$ is nonincreasing. This applies to the ordered disagreement function from [Geometry](Geometry.md) by comparing the endpoints along a line segment split into two parts. The inequality holds as well after an independent random scaling of the argument.

To prove this, change to the physical displacement $sr$ and differentiate the density. On a compact interval of positive scales the derivatives have an integrable Gaussian majorant. Thus it suffices to show
$$
 H_D(s)-sH_D'(s)=\int_0^\infty D(sr)(3-2r^2) P(r)\,dr\ge0. \tag{1}
$$
For a nonnegative integrable length density $\rho$, split a parent length into proportions $t,1-t$ with density $30t^2(1-t)^2$ on $(0,1)$. The sum of the two child densities is
$$
 (T\rho)(r)=2\int_0^1 30t^2(1-t)^2\rho(r/t)\frac{dt}{t}.
$$
Subadditivity gives $\int D(sr)(T\rho-\rho)(r)\,dr\ge0$. We construct $\rho$ so the signed density here is exactly the weight in (1).

Put $\beta=\sqrt{71}/2$, $Q(r)=P(r)(6+6r^2+8r^6)$ and
$$
 \rho(r)=\frac1\beta\int_0^\infty e^{-11t/2}\sin(\beta t)Q(re^t)\,dt .
$$
Absolute integrability follows by scaling the integral in $r$. For fixed $r$, the factor multiplying the sine is nonnegative and decreasing. Indeed with $z=r^2 e^{2t}$ it is proportional to $e^{-9t/2-z}(6+6z+8z^3)$, whose negative derivative after removing the exponential is
$$
 27+27z+12z^2-12z^3+16z^4>0
$$
since $12-12z+16z^2>0$. Pair each positive half wave with the following negative half wave. This proves $\rho\ge0$.

For $\Re w=1$ write $\widehat f(w)=\int_0^\infty r^{w-1}f(r)\,dr$. All transforms used below are absolutely convergent. Fubini, the beta integral, the Laplace transform of sine and $\widehat P(w+2)=(w+1)\widehat P(w)/2$ give
$$
 \widehat{T\rho}=\frac{120\widehat\rho}{(w+2)(w+3)(w+4)},\qquad
 \widehat\rho=\frac{\widehat Q}{w^2+11w+48},\qquad
 \widehat Q=(w+2)(w+3)(w+4)\widehat P.
$$
For the last identity the polynomial is $6+3(w+1)+(w+1)(w+3)(w+5)$. Subtracting 120 from this polynomial gives $(w-2)(w^2+11w+48)$. Therefore $\widehat{T\rho-\rho}=(2-w)\widehat P$, the transform of $(3-2r^2)P(r)$. Ordinary Fourier uniqueness in $L^1$ after $r=e^x$ proves equality of these densities almost everywhere. This completes the proof.

## Spectral form

Use $T_0=3960$, $x=t^2/T_0^2$, $W_j(x)=1-(1+x/j)^{-128}$ for $j>0$. For the periodic indicator let $\mu$ be the measure of squared Fourier coefficients pushed to the norms of their angular frequencies. Then $D(r)=\int(1-J_0(rt))\,d\mu(t)$ by angular averaging. Take $R_j=2\sqrt{UV}/(T_0\sqrt j)$ with $U,V$ as in [Geometry](Geometry.md). Conditional on $U$ this is a scale multiple of a variable with density $P$, since $\sqrt V$ has that density. It is also the length of a centered isotropic Gaussian of coordinate variance $2U/(jT_0^2)$. Its characteristic function after averaging over $U$ gives
$$
 \mathbb E D(sR_j)=\int W_j(s^2 x)\,d\mu(t).
$$
Consequently the left side divided by $s$ is nonincreasing. Differentiate the right side divided by $s$ at one, justified by the boundedness of $x W'_j(s^2 x)$ uniformly near $s=1$ and finiteness of $\mu$. This proves
$$
 \int \big[ W_j(x)-2xW'_j(x)\big]\,d\mu(t)\ge0. \tag{2}
$$
Only subadditivity and the radial pair identity are used in this step.

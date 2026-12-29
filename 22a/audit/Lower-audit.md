# An obstruction at a single Fourier frequency

The $6.138$ and $6.128$ arguments both fail a necessary condition of their Fourier comparison at $|\xi|=1$. This refutes a proof step. Both proposed ropelength inequalities remain possible.

## Which function and which basis?

Write $k=|\xi|$, $u=T\cdot\widehat\xi$ for unit tangent $T$, with $\widehat\xi=\xi/k$. Let $\mu$ denote arclength and let $\rho$ be $1/\pi$ on the open radius-one tube and zero outside.

To recover [Varlamov–Klotz, §5](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L564-L635), write tube coordinates $x+v$, $v\perp T$. The Jacobian is $1-\kappa\cdot v$ for curvature vector $\kappa$. The disk average of $e^{-iv\cdot\xi}$ gives $\alpha(k\sqrt{1-u^2})$, where $\alpha(k)=2J_1(k)/k$. Differentiating the disk transform gives the contribution from the linear term in the Jacobian,
$$
 i k^{-1}\frac{2J_2(k\sqrt{1-u^2})}{1-u^2}u',
$$
where prime denotes arclength derivative. Integrate its primitive in $u$ by parts against the centerline phase, whose derivative supplies $-iku$. Thus $\widehat\rho=\int e^{-ix\cdot\xi}W(k,u)\,d\mu(x)$ with
$$
 W(k,u)=\alpha(k\sqrt{1-u^2})
 -u\int_0^u\frac{2J_2(k\sqrt{1-t^2})}{1-t^2}\,dt .
$$
The angular map in the crossing kernel sends $\widehat\xi$ to $(2TT^\top-I)\widehat\xi$. Its scalar product with $\widehat\xi$ is $2u^2-1$. This fixes the zonal basis $P_l(2u^2-1)$. The order-$k^2$ term of $W$ is
$$
 -\frac{1+u^2}{8}k^2=-\frac{3P_0(2u^2-1)+P_1(2u^2-1)}{16}k^2.
$$

The following routines instead integrate $(1-u^2)^n$ against $P_{2l}(u)$ with weight $4l+1$ on $[0,1]$.

* Coleman [V1](https://github.com/c1theo/c22a-tight-knot-certificate/blob/34333b26ac829a56db8104fc65abf5b1eca78f52/verify_c22a_v1.py#L861-L885) and [V2](https://github.com/c1theo/c22a-tight-knot-certificate/blob/34333b26ac829a56db8104fc65abf5b1eca78f52/verify_c22a_v2.py#L925-L951)
* Tiruviluamala [v3](https://github.com/theslyprofessor/opt-certs-2026-12/blob/489ab7ba2192cd5212c917561f0188f4c3336c20/C_22a_v3/verify_c22a_v3.py#L704-L754) and [v2](https://github.com/theslyprofessor/opt-certs-2026-12/blob/059163751e408b5b9ebebb0ce750ddda023480d0/C_22a_v2/verify_c22a_v2.py#L703-L753)

Their recurrence starting at $1/(2j+1)$ with ratio $2n/(2n+2j+1)$ evaluates $\int_0^1 u^{2j}(1-u^2)^n\,du$. The coefficients at order $k^2$ are $(-1/12,+1/12)$ in place of $(-3/16,-1/16)$. Both the disk Jacobian and the basis matter. Independent arithmetic implementations share this error.

## Failure with the correct coefficients

Write $w_l$ for the actual coefficients. In the pointwise quadratic-form comparison, set all higher zonal moments to zero. A necessary condition at $k=1$ is
$$
 (2\pi^2-\widehat h(1))w_0(1)^2\ge(2\pi^2-A)\alpha(1)^2 .
$$
Equivalently, drop the nonnegative subtraction from $w_0^2$ in the [original denominator test](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex#L636-L679), assuming its required positivity. This test of the lemma does not require realizing these moments by a knot.

Expand
$$
 W(k,u)=\sum_{n\ge0}\frac{(-k^2/4)^n q_n(u)}{n!(n+1)!},\quad
 q_0=1,\quad q_n=(1-u^2)^n+2nu\int_0^u(1-t^2)^{n-1}dt .
$$
The constant coefficient averages over $u^2$ uniform on $[0,1]$. For $n\ge1$, $1\le q_n\le2n$ by differentiation, so the series at $1$ alternates with decreasing magnitudes. Hence
$$
 0<w_0(1)\le 1-\tfrac3{16}+\tfrac{17}{9\cdot192}<0.823,\qquad
 \alpha(1)\ge 1-\tfrac18+\tfrac1{192}-\tfrac1{9216}>0.880.
$$
For the flat part $c_0(r^{-2}-a_0^{-2})_+$ of $h$, the first two Fourier terms give $\widehat h(1)\ge (8\pi a_0 c_0/3)(1-a_0^2/30)$ since the Gaussian part has nonnegative transform. The triples $(A,a_0,c_0)$ for Coleman and v3 are $(5.02,.6359,.942)$ and $(5.3,.67,.935)$ respectively. Both give $\widehat h(1)>4.94$. The left side is below $14.8(.823)^2<10.03$ and the right side exceeds $14.43(.880)^2>11.17$. By continuity a neighborhood of $1$ fails.

The v2 parameters are less aggressive. With the original Varlamov–Klotz coefficients restored they yielded $6.03271348$ in a separate run of [verify_lower.py](verify_lower.py). That optional script takes the pinned Varlamov–Klotz source named in its header, checks its hash, and extends the finite radial interval to 18. The stronger [new proof](../lower/Lower.md) is independent of this replay.

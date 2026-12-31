# A one-dimensional phase bound for any forced transition

Use the acute angular chart of the annular proof. The station angle \(\theta\) stays in \([-\pi/2,\pi/2]\), the oriented strip slope p satisfies \(|p'|\le2,\ \theta'=\sigma p'/(1+p^2)\), and the centerline velocity d has
\[
                    v\cdot d=(p\cos\theta-\sigma\sin\theta)/\sqrt{1+p^2}.
\]
For an arc of length \(\ell\) between selected marks with absolute inclinations \(x,y\), put \(\lambda=\pm1\) in the direction of its height displacement. Thus
\(2\lambda\int v\cdot d\ge\sum_{i}\cos(x_i)\sqrt{1+p_i^2}\),
where \(x_1=x,x_2=y\).

## Phase inequality

Set \(u=\arctan(\lambda p),\ z=|\theta|,\ w=z+u\), and \(W=\min(\max w,\pi/2)\). On favorable panel pieces, where \(\lambda\sigma \operatorname{sgn}\theta=-1\), the signed height speed is \(\sin w\) and \(w'=0\). On the others the speed is \(\sin(u-z)\) and \(w'=2u'\). At a positive-length zero set of \(\theta\) the derivative of p vanishes a.e., so one may use either formula. Since \(\sin(u-z)\le\sin(u+z)\), both speeds are at most \(\sin W\). The forced displacement implies \(W>0\) when at least one endpoint has positive height width.

Let \(0\le z_0\le\min z\). One can use
\[
                            z_0=\big[(x+y)/2-\ell\big]_+
\]
since \(|\theta'|\le2\). Define
\[
 h_W(w)=\frac{\sin W-\sin(w-2z_0)}{\cos^2(w-z_0)},\qquad w\le W.
\]
In its use \(w-z_0>-\pi/2\), and the value at \(W=w=\pi/2,z_0=0\) is the continuous limit \(1/2\). On portions where \(w<W\), the loss from the speed ceiling satisfies
\[
  \sin W-\lambda v\cdot d\ \ge\ \tfrac14 h_W(w)\,|w'|.
\]
Indeed on an unfavorable piece \(|w'|\le4\cos^2u\), and the quotient
\[
 \frac{\sin W-\sin(2u-w)}{\cos^2u}
 =\sin W+\sin w-2\cos w\tan u+(\sin W-\sin w)\tan^2u
\]
is nonincreasing up to \(u=w-z_0\). This follows from \(\cos w\ge(\sin W-\sin w)\tan w\), also true for negative w. Substituting \(u=w-z_0\) proves the estimate.

Split at a point attaining the maximum phase. Integrating from both ends to the first level W gives
\[
 2\ell\sin W\ge\sum_i
   \left[\cos x_i\sec u_i+\frac12
         \int_{\min(x_i+u_i,W)}^W h_W(w)\,dw\right].             \tag{1}
\]
An antiderivative at \(v=w-z_0\) is
\[
    \sin W\tan v-\cos z_0\sec v+\sin z_0\operatorname{arsinh}(\tan v).
\]
In minimizing each bracket one may replace negative \(u_i\) by zero because both costs decrease. Formula (1) requires neither an actual peak visit of the ruling nor any hypothesis of monotonicity.

## An elementary unconditional endpoint criterion

At \(z_0=0\) the integral from \(a=x+u\le W\) is
\[
                 \sec a-\sin W\tan a-\cos W
               = \frac{1-\cos(W-a)}{\cos a}.
\]
For fixed \(x,u\ge0,\ x+u<\pi/2\), minimizing the bracket in (1) divided by \(\sin W\) gives
\[
 B(x,u)=\sqrt{(\cos x\sec u+\tfrac12\sec(x+u))^2-\tfrac14}
          -\tfrac12\tan(x+u).
\]
Indeed for \(W\le x+u\) the bracket is constant and the ratio decreases. Beyond that angle the optimizer satisfies
\(\cos W=1/(2\cos x\sec u+\sec(x+u))\).
When \(x+u\ge\pi/2\), the ratio is at least \(\cos x\sec u\ge\cot x\), the limiting value at equality. Therefore
\[
            2\ell\ge B_0(x)+B_0(y),\qquad
            B_0(x)=\inf_{0\le u\le\pi/2-x}B(x,u).
\]
For any fixed \(m\ge0\) a necessary and sufficient test for \(B_0(x)\ge m\), at \(0\le x<\pi/2\), is nonnegativity on \(v\in[0,\cot x]\) of the cubic
\[
   (\cos^2x(1+v^2)-m^2)(1-v\tan x)+1+v^2-m(\tan x+v).
   \tag{2}
\]
Here \(v=\tan u\) and the interval at \(x=0\) extends to infinity. Just square the nonnegative quantities in \(B(x,u)\ge m\) and multiply by \(1-v\tan x\), taking limits at the upper endpoint. For example \(B_0(0)=4/3\).

## Short arcs away from zero

One has \(h_W(w)\ge2\sin z_0\), since \(\sin W\ge\sin w\) and \(\sin w-\sin(w-2z_0)=2\cos(w-z_0)\sin z_0\). Define
\[
   a_x=(\pi/2-x)/2,\quad M(x)=2\tan a_x,\quad R(x)=M(x)\sin a_x .
\]
If \(\sin z_0\ge R(x)\), the x-bracket of (1) is at least
\[
 \cos x\sec u + R(x)(W-x-u)\ \ge\ M(x)\sin W.
\]
To check the second inequality take the supporting tangent of the convex function \(\cos x\sec u\) at \(u=a_x\). Its derivative there is \(R(x)\). Take the upper tangent of \(\sin W\) at \(W=x+a_x\), whose derivative is \(\sin a_x\). These two tangent estimates agree after multiplication by \(M(x)\) and addition of the linear term.

In particular, if
\[
 \sin\!\big((x+y-M(x)-M(y))/2\big)\ \ge\ \max(R(x),R(y))
 \quad\text{and}\quad x+y\ge M(x)+M(y),
\]
then \(2\ell\ge M(x)+M(y)\). Otherwise the indicated lower bound for \(z_0\) would suffice at both ends in (1). The estimate is attained for an ideal single fixed direction \(x=y\) with \(u_i=a_x\) and favorable velocity throughout, whenever \(x-M(x)\) passes the stated test.

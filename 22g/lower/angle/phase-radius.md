# Exact endpoint price for a short separated transition

This sharpens the last part of [phase](phase.md) and the constant in the [earlier phase line](../gate/phase-line.md). It uses the same material equations. For the endpoint estimates alone, gate nonintersection is unnecessary.

## 1. The estimate

Let two gates lie on opposite sides of a separating line with nearest depths \(b_1,b_2\ge0\). Use absolute inclinations \(x,y\ge0\) of the directed rulings to its normal, with true lifts satisfying \(x+y<\pi\), and let \(\ell\) be the arc's core length. Define, for \(0<t<\pi/2\),
\[
 a_t=(\pi/2-t)/2,\quad M(t)=2\tan a_t,\quad
 Z(t)=\arctan(\tan a_t(\sec(2a_t)-1)).
\]
Take \(M(0)=2,\ Z(0)=\pi/2\), and \(M(t)=Z(t)=0\) for \(t\ge\pi/2\). Both functions are nonincreasing. Put \(z_*=\max\{Z(x),Z(y)\}\). Then
\[
  2\ell\ \ge\ \min\{x+y-2z_*,\ M(x)+M(y)+2(b_1+b_2)\}.          \tag{1}
\]
If \(2\ell<x+y-2z_*\), the angle stays strictly between \(z_*\) and \(\pi\) in absolute value throughout the arc, because both endpoints are reached with speed bounded by two. In particular \(0<z_*\le\min(x,y)\), as both endpoints cannot be obtuse.

Apply [phase (1)](phase.md) with \(z_0=z_*\) and with the additional total height \(2(b_1+b_2)\) on its right. For movement beyond \(\pi/2\) the two speed formulas remain ordered since \(\sin z\ge0\). The heights at the ends use absolute cosines. As in that proof, replace each negative endpoint shear angle u by 0 to lower the bracket. An obtuse end contributes at least zero. We show for each acute end \(t=x,y\), with \(a=a_t,\ C=\cos t,\ R=M(t)\sin a\),
\[
   C\sec u + \tfrac12\int_{\min(t+u,W)}^W h_W(w)\,dw
                              \ \ge\ M(t)\sin W .                 \tag{2}
\]
This will prove (1) because \(0<\sin W\le1\).

## 2. Proof of the endpoint estimate

For \(t\le w\le W\) use
\[
          h_W(w)/2\ge g(w)=\sin z_*/\cos(w-z_*) .
\]
This uses \(\sin W\ge\sin w\), and g increases with w. Since \(z_*\ge Z(t)\),
\[
                  g(t+a)=\sin z_*/\sin(a+z_*)\ge R .
\]
Indeed \(R=2\sin^2 a/\cos a\), so this last inequality rearranges to \(\tan z_*\ge 2\tan a\sin^2 a/\cos(2a)\).

Let \(f(v)=C\sec v\). For \(0<v\le a\),
\[
 \frac{d}{dv}\log(f'(v)\cos(t+v-z_*))
   =\frac1{\sin v\cos v}+\tan v-\tan(t+v-z_*)>0 .
\]
The last tangent is at most \(\cot a<1/a\le1/v\). Thus \(f'(v)\le g(t+v)\) up to a, since \(f'(a)=R\). Beyond a, g stays at least R.

If \(u\ge a\), the bracket in (2) is at least \(f(u)+R(W-t-u)\). If \(u<a\) and \(W-t\ge a\), integrate to a using \(f'\), then R. Either estimate gives at least \(f(a)+R(W-t-a)\). If \(u<a\) and \(W-t<a\), the bracket is at least \(f(\max\{u,W-t\})\), again implying this lower bound by convexity and monotonicity. But \(f(a)=M(t)\sin(t+a)\), \(R=M(t)\cos(t+a)\). Concavity of sine on \([0,\pi/2]\) proves (2).

## 3. Cancellation in the four-gate pose

Use the [balanced annular pose](balanced.md), \(x,y,z,w=(-a,-d,b,c)\) in cyclic order. Here \(\kappa=1.10265\), a lower bound on \(k=2\sqrt3/\pi\), and \(F=\max_{0\le t<\pi/2}(kt-\tan t)<.0215\) by [sharp span](sharp-span.md). Hence
\[
                M(t)+\kappa t\ge\kappa\pi/2-2F>1.689             \tag{3}
\]
also on the obtuse interval. For the numeric constants, \(.3100<\arctan\sqrt{k-1}<.3102\) and \(F<.021497\) by the alternating series for arctan at \(\sqrt{k-1}\) through degree 13 with \(3.14159265358979<\pi<3.14159265358980\), and square roots bounded by squaring.
For any lower bounds \(K_{xy},K_{zw}\) on twice the corresponding core lengths put
\[
 H(a,d)=K_{xy}+\kappa(a+d),\qquad H(b,c)=K_{zw}+\kappa(b+c).
\]
The angular test on the other two edges gives
\[
                         2L\ge H(a,d)+H(b,c)-.086 .             \tag{4}
\]
The statement follows from \(|a+c|+|b+d|\ge a+b+c+d\), regardless of signs. For each pair \(s,t=(a,d),(b,c)\) **with \(s,t\ge0\)** one may independently raise the corresponding H price to at least
\[
                \min\{(1+\kappa)(s+t)-2Z(\min(s,t)),\,3.378\},  \tag{5}
\]
by (1) and (3). Thus two pairs qualifying for 3.378 imply \(L\ge3.335\). If H values are raised in this sense, (4) refers to the raised values. The term inside (5) increasing with each variable avoids a loss from rounding angles in opposite directions.

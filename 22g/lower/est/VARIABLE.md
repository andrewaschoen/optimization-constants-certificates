# A variable angular threshold for the annular branch

The threshold in the [endpoint estimate](../angle/phase-radius.md) can be chosen separately for each pair of intervals. This improves the test on twice the core length of an arc. It gives no additional credit for the depths of the endpoints.

## Claim

Use the lifted angles of the [annular reduction](ANNULUS.md). Suppose that two successive selected gates lie on opposite sides of the line and have absolute inclinations
\(x\in[l,r]\) and \(y\in[n,o]\), both intervals strictly inside \((0,\pi/2)\). For any \(0<z<\min(l,n)\), their connecting arc of core length \(\ell\) satisfies

\[
  2\ell\ge\min\{l+n-2z,\ M_z(r)+M_z(o)\}.
\]

The following construction gives a permissible \(M_z(r)\). Apply it separately to \(o\) using the same \(z\). Take \(0<C\le\cos r\) and put
\(f(v)=C\sec v\), \(g(w)=\sin z/\cos(w-z)\).
One may always take \(M_z(r)=C\). To improve it, find \(0<a\le(\pi/2-r)/2\) and \(r+a\le W_0<\pi/2\) satisfying
\[
 R=f'(a)\le g(r+a),\qquad
 R\tan W_0\le f(a)+R(W_0-r-a).
\]
Then \(M_z(r)=\max(C,R/\cos W_0)\) is valid.

## Proof

The lifted inclination has speed at most two. If its absolute value reaches \(z\) or lower, twice the length is at least \(x+y-2z\). If it reaches \(\pi\) or higher, twice the length is at least \(2\pi-x-y>x+y-2z\). These cases give the first entry of the minimum.

Otherwise the absolute value stays in \((z,\pi)\). Use [the phase inequality (1)](../angle/phase.md) with lower cutoff \(z\), as extended to excursions past \(\pi/2\) in [the endpoint estimate, §1](../angle/phase-radius.md). It bounds \(2\ell\sin W\) from below by the sum of two brackets for one common \(0<W\le\pi/2\). After replacing a negative endpoint shear angle by zero, the bracket at \(t\in[l,r]\) is at least
\[
 B=\cos t\sec u+\int_{\min(t+u,W)}^W g(w)\,dw,\qquad 0\le u<\pi/2.
\]
Indeed the phase integrand divided by two is at least \(g(w)\) on this integration interval by \(\sin W\ge\sin w\). In particular \(B\ge C\ge C\sin W\).

For \(W\ge r\), decreasing \(\cos t\) to \(C\) and increasing the lower integration limit to \(\min(r+u,W)\) gives a lower bound. For \(0<v\le a\),
\[
 \frac{d}{dv}\log(f'(v)\cos(r+v-z))
 =\frac1{\sin v\cos v}+\tan v-\tan(r+v-z)>0
\]
since the last tangent is at most \(\cot a<1/a\le1/v\). Thus \(f'(v)\le g(r+v)\) up to \(a\). For \(v\ge a\) with \(r+v\le\pi/2\), monotonicity gives \(g(r+v)\ge R\).

Define \(F(v)=f(v)\) for \(v\le a\), continuing by the tangent at \(a\) for \(a\le v<\pi/2\). It is increasing and \(f\ge F\). If \(u\le W-r\), integration of \(g(r+v)\ge F'(v)\) gives \(B\ge F(W-r)\). If \(u>W-r\), use \(B\ge f(u)\ge F(W-r)\). Consequently
\[
 B\ge f(a)+R(W-r-a).
\]
The inequality also holds for \(W<r\), since its right side is then at most \(f(a)-Ra\le f(0)=C\). By concavity of sine,
\[
 \frac{R}{\cos W_0}\sin W
 \le R\tan W_0+R(W-W_0)
 \le f(a)+R(W-r-a).
\]
This gives both endpoint claims. Sum and divide by the positive \(\sin W\).

## Integer checks

In [check_annulus.py](../check_annulus.py), `m_z0` chooses \(C\) as the downward-rounded cosine of \(r\). The same \(C\) defines both sides of the enclosure for \(R\). It checks the first inequality after clearing positive denominators, rounding the left side up and the right side down. For the second inequality \(W_0-r-a\ge0\), so it uses upper bounds on the left and lower bounds on the right. The returned price uses a lower numerator and an upper denominator. A failed trial can always fall back to \(C\) or zero.

The pair routine tests positive multiples of \(1/2000\) strictly below both lower endpoints. Every accepted trial is a lower bound. Searching only selected trials can reduce the bound without invalidating it, so monotonicity of rounded search results is unnecessary. The maximum is used only in the bound on \(2\ell\). All other annular inequalities are retained.

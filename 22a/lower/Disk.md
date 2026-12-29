# Normal disk averaging sharpens the confinement deduction

This supplement uses the notation and the main weights of Lower.md. It replaces the estimate following (3), while keeping the local and Fourier certificates. The result for every nontrivial knot is
$$
 L(K)>6.09141\,c(K)^{3/4}.
$$
This is a proposed computer-assisted lower bound. The short additional certificate is [disk_average.py](disk_average.py), runnable with Python 3 using only the standard library. It assumes the inequalities proved in Lower.md and Local.md.

## Averaging the normal disks

Put $P=1.143909$, $A_d=2.49$, $R=(3L/4)^{1/3}\ge4.15$. Use (3) with $D=A_dR$ and extend $g$ by zero above $1$. The price of curvature in (2) is at least
$$
 \frac1{A_dR}\int_0^L\!\int_0^\pi
 g\left(\frac{|\gamma_h(t)-w|}{A_dR}\right)\,d\nu(h)\,dt,
 \qquad d\nu=W_h\operatorname{sinc}(h/2)\,dh
$$
for every $w$. The key is to average the possible projected displacement of each tube point and retain some information on small $h$.

For $H_i=(.5,1,1.5,2,\pi)_i$ we have
$$
 \nu([0,H_i])/P\ \ge\ (.147,.434,.666,.763,1)_i.
$$
Indeed $\nu([0,\pi])>P$ by §3. For $0\le h\le2$ the bound $E/(2B)<.156501$ from Local.md and $M\ge B$ give $W_h\ge1.686 B(h)\sin h$. Retaining the linear and cubic terms in the series for $B$ gives $B(h)\ge 1-.5404h+.018h^3$. Multiply this nonnegative lower bound by $1.686(h-h^3/6+h^5/120-h^7/5040)(1-h^2/24)$ and integrate exactly. Both Taylor factors are nonnegative lower bounds on this interval.

Let $p_i=(.147,.287,.232,.097,.237)_i$ be the successive increments, and $b_i=(.003,.011,.023,.041,.100)_i$. Write $r=|\gamma(t)-w|/R$. For $h\le H_i$, $|\gamma_h(t)-\gamma(t)|/R\le h^2/(24R)\le b_i$. By summation by parts and monotonicity,
$$
 \frac1P\int_0^\pi g\left(\frac{|\gamma_h(t)-w|}{A_dR}\right)\,d\nu(h)
 \ \ge\ \sum_i p_i g((r+b_i)/A_d).
$$

Let $z=\gamma(t)+v$ be distributed on the normal disk with density $(1-\kappa\cdot v)/\pi$. Resolve the unit direction from $w$ to $\gamma(t)$ into tangent and normal components, taking any unit direction for $r=0$. Write its normal component as $R\delta e$ with $|e|=1$. Then $0\le\delta\le1/R<.241$. For $X=-v\cdot e$,
$$
 |z-w|/R\ \ge\ r-\delta X,\qquad
 d\mathbb P_X(x)=\frac2\pi(1+\tau x)\sqrt{1-x^2}\,dx,\qquad
 \tau=\kappa\cdot e\in[-1,1].
$$
This marginal follows by integrating on parallel chords of the disk. For a decreasing profile $F$, the mean of $F(r-\delta X)$ is largest at $\tau=1$ by pairing $x$ and $-x$.

Interpolate $F$ linearly through the following nodes with abscissas in hundredths and ordinates in thousandths.
$$
\begin{array}{c|rrrrrrrr}
 100s &0&20&40&60&80&100&120&140\\
 1000F(s)&2352&2118&1884&1704&1548&1435&1346&1265\\
 \hline
 100s&150&155&160&180&190&200&204\\
 1000F(s)&1194&1149&1136&1132&1110&1088&1088
\end{array}
$$
Extend $F$ constantly to negative arguments, by $1$ on $(2.04,2.24]$, and by zero beyond. The additional finite inequality is
$$
 \frac2\pi\int_{-1}^1(1+x)\sqrt{1-x^2}\,F(r-\delta x)\,dx
 \ \le\ \sum_i p_i g((r+b_i)/A_d)
 \qquad (r\ge0,\ 0\le\delta\le.241). \tag{A}
$$
Thus the disk mean of $F(|z-w|/R)$ is at most the weighted curvature integrand divided by $P$. Average over $w$ uniform on the tube and integrate in $t$. The tube Jacobian and $L=4R^3/3$ give (4) with the new $F$ and $g_*=4P/(3A_d)$.

## Verifying (A)

For $r>2.481$ the left side vanishes. Use intervals $[j,j+1]/1000$ for $0\le j\le2481$, the left endpoint on the left and the right endpoint on the right. For $g$ use the first 201 terms of its nonnegative series in §4, rounding each coefficient, the argument $1-u^2$, and each Horner product down to multiples of $10^{-22}$ for $u\le1$. Use zero for $u>1$.

Divide $[0,.241]$ into 16 equal parts and $[-1,1]$ into 256 equal parts. On each rectangle bound $\delta x$ above by its largest corner value rounded up to a thousandth. At all resulting arguments $10^6F$ is an integer. For the mass of each $x$ interval let $a$ be its midpoint and $n=128$ the reciprocal width. By the tangent line bound $\sqrt{1-x^2}\le(1-ax)/\sqrt{1-a^2}$ the mass is at most
$$
 \frac{2\big[1+a-a^2-a(a^2+1/(12n^2))\big]}{\pi n\sqrt{1-a^2}} .
$$
Use $\pi>3.14159265$, round the root down by integer square root and round each resulting mass up to a multiple of $10^{-12}$. Sum these products, taking the largest sum over the 16 parts. The least certified gap in (A) on the tested range exceeds $.0007$.

## Rearrangement and crossing numbers

In §6 the coefficient $9g_*/(16R^2)$ is now below $.0201$. On the intervals with endpoints $0,.5,1.55,1.6,1.8,2$ the slopes in absolute value are bounded by $.9$ times the respective caps $1.3,1,.3,.025,.25$ in the old certificate. Since $.9(.0201)<.0181$, the existing derivative proof applies unchanged. At $R=4.15$ the Gaussian loss at $2$ is below $.0001$ and decreases thereafter. The jumps are covered by $.088(.0201)<.0019$ and $1.088(.0201)<.0219$. The distant tail still satisfies $.142<.167-.0001-1.088(.0201)$. Integrating against the ball distance density gives $\langle F\rangle>1.45736$ and $g_*\langle F\rangle>.89268$.

Consequently (6) holds with $D(R)=\max(15.56035,.89268R^2)$ throughout the range of (6), because the constant wins below $4.15$. Write $Q=.89268$, $C_0=15.56035$, $y_0=\sqrt{Q/C_0}$. Use $f_1$ from §7 and $f_2$ there with $.80621$ replaced by $Q$. On $y\ge y_0$, $f_1$ decreases by the same cubic derivative bound as in §7. On $0<y\le y_0$, $f_2$ increases since $t>Q$ and $b-4d_0 y_0^3>0$. The continuous test at $y_0$ gives $6.09128$.

For the integer split dilate any hypothetical counterexample to length $C c^{3/4}$ with $C=6.09141$, so $y=[(3C/4)^4 c^3]^{-1/12}$. At $c=40$ we have $y>y_0$ and use $f_1$. At $c=41$ we have $y<y_0$ and use $f_2$. The two margins $(4/3)^4(4\pi)^3-C^4 f_i(y)^3$ exceed $.003$ and $.66$ respectively. The certificate encloses each root by integer bisection and bounds $e^{-x}$ by the reciprocal degree-38 Taylor sum for $e^x$. Monotonicity handles all remaining crossing numbers. The margins also allow a small uniform increase in $C$ by continuity.

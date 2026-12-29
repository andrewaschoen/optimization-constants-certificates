# Desk audit and a strengthening of the paired width argument

29 December 2026 UTC. I reviewed [Theorem 15](../diameter/paired.md) as supplied at 10:00 UTC with claimed constant \(16/15\), including the allied [two-price argument](../diameter/two-prices.md) and [asymmetry deduction](../diameter/difference-three.md). This is an independent AI desk review with inherited project context. I used hand algebra only, no program or numerical optimization. I did not check the literature or the classical sector theorem.

**Verdict.** The original argument passes. An additional split of the inscribed diamond below gives \(|K-K|>15/14\) with the same hypotheses. That improvement is my derivation in this audit and warrants a separate check.

## Original proof

1. After fixing the smaller width first, one of the two coordinate orientations realizes the prescribed ordered pair of lines. The same coordinate choice prescribes the appropriate test or its reflected partner. Subsequent placements vary the lines by a common direct rotation. The three lengths sum to one. In fact \(p=A(1-2s^2)/(1-s^2)>0\) and \(l>p\), even at either end of the stated range. Strict failure of (2) gives room for \(A>a\) and \(B>b\) with \(B>A\) even if \(a=b\).
2. Formula (3) has the correct rotation signs. On \([0,\delta]\) the first expression attains \(A\) at the endpoints and stays above it between them, and the second is larger since \(\cos t>0\). The endpoint \(t=\beta-\alpha\) is in range by \(4\alpha\ge\pi/2\). At normal inclination \(+\alpha\) the last link is perpendicular to the normal, and at \(-\alpha\) the first link is perpendicular. The total displacement projection stays positive between by sine interpolation over a span below \(\pi\), hence is concave there. For \(t\in[\delta,\pi]\), the narrow normal has inclination \(\beta+t-\pi\in[-\beta,\beta]\) modulo sign. For smaller \(t\), \(2\gamma\le\delta\). The wide direction is excluded through \(2\gamma\). Thereafter the relevant projection is \(B\cos(t-\delta)+qc\sin(t-\delta)\), whose value at \(2\gamma\) equals its value at argument \(\delta\) by symmetry around \(\gamma\). Its value at the other end is \(B\). Neither ties nor width ordering leave a gap. The positive horizontal projection of every link gives a simple path.
3. The outer edge-length normals of the diamond are the indicated pairs, and support integration against that inscribed polygon gives the claimed bound in the correct direction by mixed-area symmetry. The adjacent hexagon vertex gives \(H\). On \(0\le x\le1/4\), \((y+H)'=\sqrt3/2-3x/(2y)\ge0\). At \(1/6\), \(\sqrt2/2+5\sqrt3/24>16/15\) follows using \(\sqrt2>1414/1000,\sqrt3>1732/1000\).
4. The absolute normalized dot product is \(3/(4rR)\). The extremal values \(3/5,9/\sqrt{209}\) imply \(217/500<s<1/2\). The derivative of \(s(1-2s)/(1-s^2)\) has numerator \(1-4s+s^2<0\); at \(217/500\), \(14s(1-2s)<1-s^2\). As \(J>1\), the inequality with \(J\) multiplying the smaller projection implies both displayed inequalities. For \(1/J\le \rho\le1\), the coefficients solving the two-equation system are nonnegative, and the boundary value squared is \((5/2)/(1+J^2)=490/421\).
5. The derivative of the other branch uses \(r'=-1/r,\ R'=1/R,\ r\rho'=-(1+\rho^2)/R\). On \(0\le x\le1/6\), \(H'=\sqrt3/2-x/(2y)>2/3\), \(rH'\le\sqrt{15}/4<1\), and \(H/R\) is increasing since \(H'R^2>H\). Its endpoint value is below \(19/40\). The convex quadratic \((19/40)(1+\rho^2)-\rho\) is negative already on \([19/25,1]\) by its two endpoint values. The endpoint bounds \(r>9574/10000,\ \rho<761/1000,\ H>596/1000\) at \(1/6\) and the final rational comparison are valid. The factor of four for a centrally symmetric body and the general asymmetry bound follow by the stated mixed-area identity.

## A stronger estimate using the next hexagon vertex

Retain notation from the manuscript. Let \(x_0=7/50,\ x_1=9/50\). The following elementary bounds use \(1732/1000<\sqrt3<1733/1000\), with positive squaring for the other radicals.

**Small \(x\).** For \(0\le x\le x_0\) repeat the original diamond estimate with \(J=1067/1000\). Indeed \(rR\ge\sqrt{14841}/100>12182/10000\) gives \(s>4383/10000\), and at this last value \(s(1-2s)/(1-s^2)<67/1000\). On \(\rho\ge1/J\) we obtain the lower bound \(\sqrt{(5/2)/(1+J^2)}>15/14\). On \(\rho\le1/J\), the previous derivative test remains valid on \([19/25,1]\). At \(x_0\), \(y=12/25,\ r^2=97/100,\ \rho^2=97/153\). Hence
\[
 |D|\ge f(x_0)>
 \frac{9848}{10000}+
 \left(1-\frac{1067}{1000}\frac{7963}{10000}\right)\frac{5777}{10000}>
 \frac{15}{14}.
\]

**Large \(x\).** For \(x\ge x_1\), monotonicity of \(y+H\) gives
\[
 |D|\ge(y+H)(x_1)>
 \frac32\frac{4664}{10000}+\frac{43}{200}\frac{1732}{1000}>
 \frac{15}{14}.
\]

**Middle interval.** For \(x_0\le x\le x_1\) define \(z=(X,Y)=(x/2-\sqrt3\,y/2,\sqrt3\,x/2+y/2)\), the next hexagon vertex after \(v=(x,y)\). Put
\[
 m=(Y,-1-X),\qquad T=|m|=\sqrt{5/4+2X},\qquad W_2=h_D(m)/T .
\]
Insert \(z\) between \(v\) and \(-e_1\) and \(-z\) opposite. This forms an inscribed convex hexagon. Indeed \(H>y\) in this range, so \(z\) lies outside the old side, while \(v\) remains uniquely highest and \(e_1\) uniquely rightmost, with the opposite extrema retained. Price its three opposite edge pairs. The side \(e_1v\) costs \(rU\), the side \(vz\) costs at least \(\det(v,z)=\sqrt3/8\), and the side \(z(-e_1)\) costs \(TW_2\) by central symmetry. Therefore
\[
 |D|\ge rU+\sqrt3/8+TW_2 .
\]
The line separation between \(n_+\) and \(m\) is the angle \(\delta_2\) from \(n_+\) to \(-m\), whose cosine is
\[
 \cos\delta_2=\frac{7/8-x+X}{rT}.
\]
Here \(xX+yY=1/8\). The angle increases on this interval. Indeed \(X'=Y/y,\ Y'=-X/y\), and the derivatives of the arguments of \(n_+\) and \(-m\) are \((x-1/4)/(yr^2)<0\) and \(-(X+1/4)/(yT^2)>0\), respectively. At \(x_0\) one has
\[
 -346/1000<X<-3456/10000,\quad 747/1000<T<748/1000,\quad
 Y>3612/10000.
\]
At \(x_1\), \(4664/10000<y<4665/10000,\ -315/1000<X<-313/1000,\ r^2=89/100\). These estimates give, at the corresponding extrema,
\[
 \frac12<\frac{38/100}{\sqrt{(89/100)(624/1000)}}
 <\cos\delta_2<
 \frac{3894/10000}{(9848/10000)(747/1000)}<\frac{53}{100}.
\]
Thus \(\delta_2\) lies in the allowed range and \(\sin(\delta_2/2)>969/2000\). At this last number the extra coefficient in (2) is below \(1/50\). Both width orders therefore imply
\[
 W_2+J_2U\ge1,\qquad J_2=51/50.
\]
Since \(T/r<21/25\) (the ratio increases, so use \(x_1\)) and \(U\ge y/r\), we obtain
\[
 |D|\ge \Phi(x)= y+\sqrt3/8+T(1-J_2 y/r).
\]

This estimate increases throughout the middle interval. Differentiation gives
\[
 y\Phi'=-x+\frac{Y}{T}(1-J_2y/r)
             -J_2\frac{T}{r}\frac{1-x}{r^2}(1/4-x).
\]
The ratio \(Y/T\) increases since the derivative of \((1/4-X^2)/(5/4+2X)\) has sign \(-(X+1)(X+1/4)>0\). Its lower endpoint gives \(Y/T>482/1000\). We have \(y/r\le1/2\) by \((x-1/4)^2\ge0\), and \((1-x)/r^2\le82/89<461/500\). Hence
\[
 J_2\frac{T}{r}\frac{1-x}{r^2}
 <\frac{51}{50}\frac{21}{25}\frac{461}{500}<\frac{79}{100},
\qquad
 y\Phi'>
 \frac{482}{1000}\frac{49}{100}
 -x-\frac{79}{100}(1/4-x)>0,
\]
the last bound being positive at \(x_1\). Finally \(y(x_0)/r(x_0)<488/1000\) and
\[
 \Phi(x_0)>
 \frac{12}{25}+\frac{1732}{8000}
 +\frac{747}{1000}\left(1-\frac{51}{50}\frac{488}{1000}\right)>
 \frac{15}{14}.
\]
This finishes the strengthening. Every centrally symmetric direct cover consequently costs more than \(15/56\). At area at most \(99/400\) the same mixed-area comparison gives \(s(K)>269/231\).

## Further strengthening by testing both split sides

The following argument improves the audited estimate to
\[
                            |K-K|>43/40. \tag{6}
\]
It still uses only the segment, the equilateral test, and three-link tests from the paired inequality. It gives a centrally symmetric cost \(>43/160\) and \(s(K)>116/99\) at area at most \(99/400\). The numerical steps below consist only of rational comparisons and squaring positive radicals. This is a separate proof found during the audit.

### Extended angle range

The paired inequality holds for \(0<\delta<\pi/2\) in the following form. For \(a\le b,\ \alpha=\delta/2,\ s=\sin\alpha,\ c=\cos\alpha\),
\[
 b+J(s)a\ge1,\qquad
 J(s)=1+\frac{1-2s}{c}\max\{\tan\alpha,\tan(\pi/4-\alpha)\}. \tag{7}
\]
In the original proof replace \(q\) by \(A\max\{\tan\alpha,\tan(\pi/4-\alpha)\}/c\). Strict failure still permits \(A>a,\ B>b,\ B>A\), and \(sq<A\) since both tangents are below one. To cover the middle inclinations, the first expression in (3) is at least \(A\) from \(0\) through \(\beta-\alpha\) because \(qc\ge A\tan((\beta-\alpha)/2)\); the second dominates it there. This proves the same central strip exclusion as before. For \(\gamma=\arctan(qc/B)\), if \(2\gamma\ge\delta\) the wide strip excludes the entire remaining interval. Otherwise the endpoint at \(2\gamma\) in the last comparison of the original proof has value \(B\cos\delta+qc\sin\delta\ge A\) since \(qc\ge A\tan\alpha\). This proves (7) for either choice of handedness of the ordered normals. In the application below all separations are below \(\pi/3\), so both orders of the widths work with any upper bound for \(J\).

### Reduction to the middle interval

For \(0\le x\le1/10\), the original diamond proof works with \(J=1065/1000\), since \(rR\ge\sqrt{609}/20\), hence \(s>442/1000\). The first branch gives \(\sqrt{(5/2)/(1+J^2)}>43/40\). On the other branch the same decreasing function test gives
\[
 f(1/10)>
 \frac{10246}{10000}+
 \left(1-\frac{1065}{1000}\frac{8511}{10000}\right)\frac{5480}{10000}>
 \frac{43}{40}.
\]
For \(x\ge1/5\), \(y+H\ge (y+H)(1/5)=3\sqrt{21}/20+9\sqrt3/40>43/40\). It remains to deal with \(1/10\le x\le1/5\).

The same hexagon insertion applies on this larger interval, since \(H>y>Y\) there. Use \(m_1=(y-Y,X-x)\) and \(m_2=(Y,-1-X)\) as normals, with lengths \(1/2,T\), and put \(W_i=h_D(m_i)/|m_i|\). For \(i=1,2\) write \(\delta_i\) for the angle from \(n_+\) to \(-m_i\), \(s_i=\sin(\delta_i/2)\), and \(J_i=J(s_i)\). Then
\[
 \cos\delta_1=\frac{2(x-X-1/8)}r,\qquad
 \cos\delta_2=\frac{7/8-x+X}{rT}.
\]
Both angles are in \((0,\pi/3)\), as seen by the endpoint values and monotonicity below. The paired tests give
\[
 |D|\ge rU+\tfrac12\max\left\{\frac{\sqrt3}4,\frac{1-U}{J_1}\right\}
                      +T(1-J_2 U).
\]
These inequalities remain valid on increasing \(J_i\) to the upper bounds used below, by applying \(U+J_1W_1\ge1\) and \(J_2U+W_2\ge1\) before rearranging. For either the actual or enlarged coefficients one has \(0<r-J_2T<1/(2J_1)\), since \(921/1000<r<1025/1000,\ 708/1000<T<811/1000,\ 1\le J_1\le1203/1000,\ 1\le J_2\le1036/1000\). The piecewise linear bound is therefore minimized at \(U=1-J_1\sqrt3/4\). Hence
\[
 |D|\ge\sqrt3/8+T+(r-J_2 T)(1-J_1\sqrt3/4).                    \tag{8}
\]

### Short hand interpolation check

Here are explicit bounds for (8). Every entry after the first column is an integer in units of \(1/10000\). The row number \(i=40x\) takes values \(4,5,6,7,8\). The columns \(s_i^-\) are endpoint checks only. The other columns are interpolated linearly on each of the four intervals.
\[
\begin{array}{c|rr|rr|rr|r}
 40x&s_1^-&s_2^-&r^-&T^-&J_1^+&J_2^+&U^-\\\hline
 4&3780&4730&10246&7079&11110&10360&5186\\
 5&3780&4810&10000&7322&11110&10254&5186\\
 6&3565&4875&9746&7573&11380&10167&5069\\
 7&3340&4925&9486&7832&11690&10100&4935\\
 8&3105&4965&9219&8099&12030&10047&4788
\end{array}
\]
For convenience all endpoint claims about \(r,T,s_i\) can be checked by bounding the following three radicals between the given integer and its successor in units of \(1/10^6\), with an exact value allowed at either end. In row order the lower integers are
\[
\begin{array}{c|rrr}
 40x&\sqrt{3(1/4-x^2)}/2&r&T\\\hline
 4&424264&1024695&708146\\
 5&419262&1000000&732444\\
 6&413067&974679&757538\\
 7&405624&948683&783422\\
 8&396862&921954&810107
\end{array}
\]
The \(T\) bounds can be checked directly by squaring twice, using \(T^2=5/4+x-\sqrt{3(1/4-x^2)}\). Only the coarser first table is needed in the argument.

To verify that interpolation is safe, first note that
\[
 \delta_1'=-\frac{1-x}{yr^2},\qquad
 \delta_2'=\frac{-X-1/4}{yT^2}+\frac{1/4-x}{yr^2}.
\]
The first derivative is negative decreasing, since \((1-x)/r^2\) increases. Both terms in the second derivative formula for \(\delta_2'\) are positive decreasing. Indeed their logarithmic derivatives are
\[
 -X'/(-X-1/4)+x/y^2-2X'/T^2,\qquad
 -1/(1/4-x)+x/y^2+2/r^2 ,
\]
negative using \(X'=Y/y>3/5,\ -X-1/4<1/8,\ x/y^2\le20/21,\ r^2\ge17/20\). Thus both \(s_i\) are concave, the first decreasing and the second increasing. The endpoint tests give \(s_1(1/10)<1/2\), \(s_2(1/5)<1/2\), and \(s_1(1/8)<38/100<\sin(\pi/8)\).

On the second angular branch \(s\ge\sin(\pi/8)\), \(J(s)-1=s(1-2s)/(1-s^2)\) is decreasing and lies below \(4(1/2-s)/3\) for \(s\le1/2\). The latter follows by \(2s/(1-s^2)\le4/3\). This verifies the interpolated \(J_2^+\) using the \(s_2^-\) column. On the first angular branch \(s\le\sin(\pi/8)\) write
\[
 J(s)-1=(1-2s)g(s),\qquad
 g(s)=2/(c+s)-1/c,\quad c=\sqrt{1-s^2}.
\]
On \(31/100\le s\le\sin(\pi/8)<383/1000\), this is decreasing and convex. Indeed \(g>0,\ -g'\ge s/c^3\), and
\[
 g''=\frac{2}{c^3(c+s)^2}+\frac{4(1-s/c)^2}{(c+s)^3}
                     -\frac1{c^3}-\frac{3s^2}{c^5}>-2
\]
by \(c>923/1000\). Hence \((1-2s)g''-4g'>0\). The branches agree at \(\sin(\pi/8)\). The bound \(J_1\le1111/1000\) over the first interval follows by monotonicity and \(s_1\ge3780/10000\). On each later interval the composition \(J(s_1(x))\) is convex, so the upper endpoint bounds in the table suffice. They follow by substitution of the lower \(s_1^-\) values into the first branch. Finally \(U^-\le1-J_1^+\sqrt3/4\) follows at the nodes using \(\sqrt3<1733/1000\), and hence everywhere.

The \(r^-\) bounds follow by concavity of \(r\). The nodal \(T^-\) values lie at least \(2/10000\) below the true ones. With \(a=Y/T\) we have \(0<a\le1/2,\ a'=-(X+1)(X+1/4)/(yT^3)<55/100\) and
\[
 T''=a'/y+ax/y^3<5/2.
\]
Use \(y>458/1000,\ T>708/1000,\ X+1<71/100,\ -X-1/4<1/8\). On an interval of length \(1/40\) the interpolation excess is at most \((5/2)/(8\cdot40^2)<2/10000\). Thus \(T^-\le T\) on each interval.

The lower bound
\[
 |D|\ge \frac{2165}{10000}+T^-+(r^- -J_2^+T^-)U^-
\]
now follows from (8), since all coefficients multiplying lower bounds are positive. At each table node the right side exceeds \(10754/10000\) by integer multiplication. To check the interior, the product of two linear interpolants differs from the interpolant of their products by at most one quarter of the product of their absolute endpoint changes. For \(C=r^- -J_2^+T^-\) the resulting error is below \((11/1000)(27/1000)/4\). At consecutive nodes the changes of \(C\) are below \(5/100\), and those of \(U^-\) below \(15/1000\). Thus the right side's interpolation error is below
\[
 \frac{11}{1000}\frac{27}{1000}\frac{52}{100}\frac14
       +\frac5{100}\frac{15}{1000}\frac14
 <\frac3{10000}.
\]
This proves (6) throughout the middle interval and completes the additional argument.

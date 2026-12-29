# Independent desk audit and the five-path area certificate

29 December 2026 UTC. I checked [the contact argument](../strips/contact.md), [the minimal determining family](../strips/minimal.md), and the portions of [the breadth proof](rhombus.md), [the two-cup audit](full-parallelogram.md), and [the segment test](../strips/six.md) that they use. This is a fresh AI desk review with inherited project context, including the intended proof strategy. I did no literature review, numerical search, computer calculation, or unrestricted-cover verification. The five-test proof below and the rectangle counterexample are separate mathematical derivations, subject to further review.

## Review verdict

Both proofs pass. In particular the restriction to the two hands of the optimum is essential to counting tests. The proof does not count a reflection when the corresponding image is already directly congruent.

* For the minimum-width argument, the combined integrand after replacing the horizontal component by its absolute value is \(\cos(d_0-z)+\int_{a_0}^{d_0}(\sin(\theta-z))_+\,d\theta\), for \((|T_x|,|T_y|)=(\sin z,\cos z)\). It has the stated cap and equality interval. Replacing a negative horizontal component strictly improves the sum of the two positive parts. The reverse construction has the advertised mass and moments by \(\tan a_0+(1-\sin d_0)/\cos d_0=\cos d_0\). The upward block followed by the downward block attains each positive variation, since at positive inclinations any decreasing portion is last and at negative inclinations any decreasing portion is first. Equality in the integral fixes the variations at both endpoints of every complementary interval. A positive sinusoid with equal endpoint values \(B\) on an interval of length at most \(\pi/3\) has maximum at most \(B/h\). Thus every broadest path has diameter strictly below \(A\).
* For \(M\ge B\), the two branches in the positive-variation estimate and the strict perturbation in the opposite-vertical argument cover all unsigned inclinations. For \(M<B\), absent a strict fit, the difference of the two variation offsets has strictly opposite signs at the two scan endpoints. The interior crossing forces the three claimed tangents, including nonzero displacement since all three lie strictly in a common half-plane. The range can equal positive variation only if the minimum precedes the maximum, since the negative variation is strictly smaller. This justifies the interval-order argument, including a split exterior block. In the first-family lower cutoff the two choices of normals respect the order modulo \(\pi\), and \(h(A-\kappa B/2)=h-B<B\).
* In the excluding rhombus, the close bound \(hq>15/100\) follows from \(h\kappa A>(2-\sqrt3)(14/25)>3/20\), since \(97^2>3\cdot56^2\). The two listed inclinations differ by \(2\pi/3+2r\), giving the intended line separation. The first net projection is positive since \(\cos(\pi/3+1/32)> 2/5\), \((1+q)/2>1/2\), and \(2hz<1/8\). The second is positive by signs. For the split case the first width uses just the horizontal block, since the initial and final negative contributions have sum smaller in magnitude. Subtracting the two chord projections indeed gives \(2\cos r\,\cos\eta[(D+t/2)\tan\eta-z]\). The cubic bound follows at its displayed maximum, which is less than \(1/1800\). The area comparison follows even with \(2/\sqrt3<7/6\).
* The critical classes of smaller breadth cannot intersect across hands, by the unequal masses and the rigid direction sets. With one such test in a given hand, keeping its narrow normal fixed gives the wide projection \(A\cos D'-hq\sin D'\) on both sides. The sign test and the equality interval when \(hq=A/\sqrt3\) are valid. Every previously strict test remains strict in a common neighborhood for a finite family. The conclusion about the additional test strict at both hands uses the whole excluding rhombus, independently of these local requirements.
* For the upper construction in the minimal-family note, I checked the segment-free larger-angle test (F8). Its narrow interval follows from the horizontal link. The right endpoint of the wide interval obeys the strict bounds in the two regimes \(\eta\le1/10\) and \(\eta>1/10\). On the left, the positive angle term in the latter regime exceeds \((505/1000)(41/100)(55/1000)\), which beats the allowed loss \((55/10000)/h\). The other projection bounds follow from the two chords. In (1), if the actual wide interval ends before \(-\pi/6\), the stated lower bound still follows by interpolation over the longer first interval. In (2), monotonicity of the actual width before using the chord bound is important. It holds here since \(\xi<\pi/6\). This also verifies the needed implication (F1) by the two cases \(\delta\le\chi\) and \(\delta>\chi\).
* At \(x=x_*\), differentiating the two projected widths at fixed \(\delta\) gives \(\eta_{w'}=1/u\), \(\eta_\lambda=-(1+u^2)(1-\sqrt3u)/(4u^2)\), \(\chi_{w'}=v\) and \(\chi_\xi=kv\). These give the two rows in (4), including the signs of the terms in \(p\). The coefficients are regular on a common neighborhood of the compact angle interval. The rational bounds for (5) hold, including \(u>7/(9\sqrt3)>.449\) and \(m>(1+.449^2)(1-1.733\cdot .454)/(4\cdot .454^2)>.30\), with these decimals denoting exact rationals. For the final quadratic its leading coefficient is \(98/125+195/227\), linear coefficient is \(-7/10-1.12\cdot .448-.39-241/454\), and constant \(689/1000\). The discriminant is negative by squaring. At the one endpoint where the second linear coefficient in \(w'\) vanishes, the strict increase of \(R_\xi^2\sin(2\xi)\) gives the required upper bound on \(w'\), excluding the remaining normalized limit. This step is necessary.

## Five actual tests suffice for the sharp area

Write \(B=w,\ A=1-B,\ h=\sqrt3/2,\ K=AB/h\), with \(7/16<B<11/25\). Use exactly these demands, in the notation of [the cup construction](../strips/six.md).

1. A path of breadth \(B\).
2. The unit segment.
3. Both hands of \(C(B,2A/3)\), separately.
4. The symmetric cup \(C(1/2,1-4A/3)\). It has exterior lengths \(2A/3\) and has reflection symmetry.

Suppose a parallelogram of strip widths \(x\le y\) and normal separation \(0<\delta\le\pi/2\) admits these tests by direct motions and has area at most \(K\). Then \(x\ge B\), \(xy\le K\sin\delta\). By the [segment inequality](../strips/six.md) we have
\[
 x<1/2,\qquad \delta<\pi/3+3/100.
\]
For completeness, \(K<285/1000,\ x<54/100\). If \(\cot\delta\le11/20\) the segment forces area at least \(x\sqrt{1-x^2}-(11/20)x^2>285/1000\) by concavity and the endpoints \(7/16,54/100\). Thus \(\sin\delta<20/\sqrt{521}<877/1000\) and \(x^2<1/4\). The angle bound follows from \((\cot\delta)'\le-1\) and \(1/\sqrt3<58/100\).

Define
\[
 d=A/\sqrt3,\quad L=2d=A/h,\quad
 R=\sqrt{B^2+d^2},\quad \chi=\arctan(B/d),\quad
 \psi=\pi/2-\chi,\quad X=\arcsin(x/R),\quad Y=K/R .
\]
In particular
\[
  B=R\sin\chi,\quad K=BL,\quad Y=R\sin(2\psi),\quad
  \pi/6<\psi<\pi/4,\quad \chi\le X<\pi/2.
\]
Useful rational checks by squaring are
\[
 R>544/1000,\quad 645/1000<L<65/100,\quad
 Y<524/1000,\quad C_0=h(1-2A/3)>54/100.
\]
The first uses \(R^2\ge19/64\). We treat two complementary ranges.

**Case \(\delta\ge X\).** In the frame of the selected hand of \(C(B,2A/3)\), let the narrow and wide normal inclinations be \(\theta,\theta+\delta\) modulo \(\pi\), with \(0\le\theta\le\pi\). Its first two-link chord \(P\), last two-link chord \(Q\), and endpoint chord \(E\) satisfy
\[
 P\cdot n_{\pi/3-s}=B\cos s+d\sin s,\qquad
 Q=L n_{-\pi/6},\qquad
 E=((1+2A/3)/2,h(B-A)),
\]
where \(n_\gamma=(\cos\gamma,\sin\gamma)\). Put \(\eta=X-\chi,\ Z=\arcsin(x/L)\). The narrow condition forces
\[
                    \pi/3-\eta\le\theta\le\pi/3+Z .
\]
Indeed \(P\) projects to \(x\) at the left endpoint and to \(C_0>x\) at \(\pi/6\). Here \(0\le\eta<\pi/6\) since the projection at \(s=\pi/6\) exceeds \(x\) and the rising branch starts at \(B\). On \([-\pi/6,\pi/6]\) use \(E\), whose endpoint projections are \(L,C_0\). On the negative side \(Q\) excludes the range from \(-2\pi/3+Z\) to \(-\pi/6\), except the first endpoint. These comparisons follow by positive sinusoidal interpolation.

Subtracting \(\pi\), the wide interval runs from \(a=\delta-2\pi/3-\eta\) to \(b=\delta-2\pi/3+Z\). Here \(a<-\pi/6\), and \(b<0\) because \(Z<9/10\) by \(\sin(9/10)\ge9/10-(9/10)^3/6>(1/2)/(645/1000)\). On \([a,-\pi/6]\) the \(Q\) projection increases from \(L\sin(\delta-\eta)\) to \(L\). On \([-\pi/6,0]\) the \(E\) projection is at least \(L\) by its endpoints. Thus
\[
 y\ge L\sin(\delta-X+\chi),\qquad
 xy-K\sin\delta\ge LR\sin(X-\chi)\sin(\delta-X)\ge0.
\]

**Case \(\delta\le X\).** Now \(y\le K\sin X/x=Y<C_0\), in particular \(x\le Y\) and \(X\le2\psi\). The symmetric cup has two chords \((B,\pm d)\) of length \(R\). For an unsigned inclination \(0\le\gamma\le\pi/6\) its endpoint projection is at least \(C_0\), and for \(\pi/6\le\gamma\le\psi\) its chord projection \(R\cos(\gamma-\psi)\) is also at least \(C_0\). Thus **both** normal lines must have unsigned inclinations strictly beyond \(\psi\). This avoids applying the monotonicity lemma (F2) outside its parameter range. At distance \(v\) from vertical on this remaining interval the chord lower bound is \(R\sin(\psi+v)\), increasing. The narrow line has \(v\le X-\psi\). The wide line therefore has distance at least \(\delta-X+\psi\) from vertical by the triangle inequality for line angles. Since \(0<\delta+2\psi-X\le 2\psi<\pi/2\), we obtain
\[
 y\ge R\sin(\delta+2\psi-X),\qquad
 xy-K\sin\delta\ge R^2\sin(X-2\psi)\sin(\delta-X)\ge0 .
\]
Both cases force area at least \(K\). Attainment follows from the universal placement. This list need not determine the angle and the argument makes no claim that five is necessary. \(\square\)

## Why the same list fails if the segment is deleted

Take a rectangle of widths \(B,L\). The broadest path has diameter at most \(B/h<L\), so aligning a minimum-width direction with the narrow normal gives strict slack on the wide side. The symmetric cup fits with the narrow normal vertical and wide horizontal, needing \(d<B\) and \(1-2A/3<L\), respectively.

For the asymmetric cup put \(Z=\arcsin(B/L)\), so \(\pi/6<Z<\pi/3\). Take narrow inclination \(-2\pi/3+Z\) and wide inclination \(Z-\pi/6\). The narrow width is exactly \(B\) from \(Q\), since only the first link projects negatively and the full displacement projects positively. For the wide normal every link projects positively, giving width
\[
 E\cdot n_{Z-\pi/6}=\sqrt{L^2-B^2}+(B-A/3)B/L<L .
\]
For the last comparison let \(u=B/A\), \(m=(B-A/3)/L=(3u-1)/(2\sqrt3)\). The width is strictly below \(L\) just when \(m<\tan(Z/2)\), equivalently \(2m<(1+m^2)\sin Z\), since \(0<m<1\). After positive multiplication the sign of \(2m-(1+m^2)\sin Z\) is that of
\[
 (u-1)(-9u^2-3u+8)<0
\]
by \(0<u<11/14\) and \(9(11/14)^2+3(11/14)<8\). The mirrored cup fits too by rectangle symmetry. Thus the wide side of the rectangle can be shortened while retaining all four demands, giving area strictly below \(BL=K\). This disproves the particular four-path proposal only.

### A limitation of a possible four-path exclusion

For the balanced cups at the transition \(x=B,\ \delta=\chi,\ y=Y=2B\cos\chi\), a full-isometry argument based on (F4) alone encounters a close exact obstruction. Put \(r=(\pi/3-\chi)/2,\ U=(B+Y)\cos r,\ V=(Y-B)\sin r,\ u=B/A\). Then
\[
 Q=U^{2/3}+V^{2/3}<1.
\]
Indeed the sign of \(1-Q\) is the sign of \((1-U^2-V^2)^3-27U^2V^2\), since the difference of cubes at \(1,Q\) gives the positive factor \(1+Q+Q^2-3(UV)^{2/3}\). Clearing the positive factor \((1-u)^3/[16(1+u)^6(1+3u^2)^3]\) leaves
\[
 16(1+3u)^3-729u^4(1-u)(1+u)^4
  =(9u^3-3u-2)^2(9u^3+27u^2+24u+4).
\]
To assert strictness one needs \(u\) different from the real root of \(9u^3-3u-2\), which follows from the [integrated upper bracket](full-parallelogram.md) \(1/B>2276/1000\). Indeed \(u<1000/1276<98/125\), and \(9(98/125)^3-3(98/125)-2<0\). Thus an attempted lower proof via \(Q\ge1\) at the transition cannot work. This algebra does not extend the range of validity of (F4). If a fourth test blocks both hands at the transition and also blocks the smaller rectangle above, it must at least have diameter \(\ge L\), because its minimum width is always \(\le B\).

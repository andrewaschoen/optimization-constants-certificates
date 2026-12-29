# Independent audit of the full-isometry parallelogram theorem

29 December 2026 UTC. A separate AI reviewer with inherited project context checked [Theorem H and its classification](handed.md), including the appended uniqueness and equality section, by hand. I read the upper breadth inequality in [the rhombus review](rhombus.md) and the explicit four-link construction in [the finite breadth note](../width/finite.md). I did not audit the entire finite-breadth minimization, historical sources, numerical searches, or any unrestricted area certificate. No external sources, proof programs or optimization runs were used.

**Verdict.** I found no gap in Theorem H, its equality classification or angle uniqueness. This solves the area problem within the parallelograms for full isometries. It also gives a necessary inequality for any two widths of an unrestricted cover. Each pair of supporting strips produces a covering parallelogram. In general the area of that parallelogram bounds the area of the cover from above, so its minimum cannot simply be quoted as a lower bound on the cover's area.

## Breadth and the constants

* The four-link example has half-angle tangents \(1/7,23/73\). The half-gap tangent is \(44/267\). Thus its length for width one is \(4879/2136<16/7\), by \(34153<34176\). The tangent lines give support one against the opposite base endpoint and the base has altitude one. Between edge-normal directions the width is a positive sinusoid, bounded below by the smaller endpoint value. This is sufficient for the strict lower bracket, independently of optimality of the four-link example.
* The integrated estimate for the upper bracket at \(d=3/5\) does work without the stationarity equation for the optimal \(d\). Replacing a negative horizontal tangent component by a positive one and using symmetry in the vertical component reduces it to a tangent \((\sin z,\cos z)\) with \(0\le z\le\pi/2\). The pointwise expression is \(\cos(d-z)+\int_{a_0}^d(\sin(\theta-z))_+\,d\theta\). It is at most one on all three intervals. The vertical range is bounded by \(M\) since the endpoints have equal height. With \(\cos d>.825\) and \(\sin d<2\sin(.287)\), this gives \(2(\cos d+d-a_0)>2.276>25/11\). Existence of a broadest path also follows directly by compactness of the 1-Lipschitz relaxation with initial point fixed. A shorter limiting path with maximal positive breadth could be dilated. For the finite-link class use compactness of the list of link vectors, allowing zero lengths.
* The derivatives of \(B(t)\) and \(R(t)\) have the signs of \(1-\sqrt3t^3\) and \(t-\sqrt3\). The quoted parameter brackets check. The relatively close lower bound \(\psi>.377\) follows by \(\sin(.377)<.396\cos(.377)\). At \(\alpha=.5035\) the left side of (H5) is below \(.1273^2(1.235)<.02009\). The right side exceeds \(3.14159/6-.5035>.02009\). At \(.510\) the reverse comparison has slack since \(.125^2(1.2)=.01875\). All trigonometric comparisons in this review can be made with rational Taylor bounds as in [the proposed proof](handed.md). The product \(.634(.843)+7/16=.971962\) suffices for the delicate lower bound on \(A+B\). I give a second set of uniform estimates below.

## Lower bound and angle

For normal line separation \(\delta'\), the squared long diagonal is \((a^2+2ab\cos\delta'+b^2)/\sin^2\delta'\). Solving for \(a\) gives exactly the segment inequality in the proof. For \(\delta'\ge\pi/3\), the comparison function is strictly concave on the interval tested. The lower endpoint bracket gives \(\sqrt{1-.44^2}-.44/\sqrt3>.643\). At the upper endpoint \(.531(.847)-.531^2(.578)>.286\). Also \(.531^2>.44(.640)\). All comparisons are strict. For smaller angles and \(b\ge1/2\), \(1/(2\sqrt3)>.44(.640)\).

For the three-link cup \(p<1/3\) when \(\psi_b<\pi/6\), and its two consecutive chords are exactly as asserted. The inequality \(\cos(\theta-\psi_b)\le\sin(2\psi_b)\) has a second apparent possibility \(\theta\le3\psi_b-\pi/2\), which is negative. This is the reason for treating the endpoint \(b=1/2\) separately. In the metric of unoriented lines, the narrow line is at distance at most \(\psi_b\) from vertical. The triangle inequality therefore bounds the unsigned inclination of the wide line by \(\pi/2-\delta'+\psi_b\) for \(\delta'>\psi_b\), even if the rotation crosses vertical. Either reflection has the same two chord bounds. The smaller endpoint bound is attained at the largest allowed inclination. For \(\delta'\le\psi_b\), the inequality \(b>R_b\sin\delta'\) is strict. The derivative of \(bR_b\) with respect to \(t_b\) is \(2(1-\sqrt3t_b)/(1+\sqrt3t_b)^3\). Thus at a minimizing parallelogram the narrow width is exactly \(B\).

I independently recovered the neighboring-cup argument for angle uniqueness. The two branches of the arccosine constraint stay separated for \(\xi\) near \(\psi\) because \(3\psi<\pi/2\). The choice of endpoint for the wide estimate is strict because \(\cos\psi>\sin\delta'\). The derivative of the lower bound in the proof, divided by \(R\), is
\[
 -k\sin\delta'+(2-k\tan(2\psi))\cos\delta' .
\]
It must vanish. The resulting equation is equivalent to (H5) directly. With \(y=\alpha+\psi\), \(z=\alpha-\psi\), \(h=\pi/6-\alpha\), the identity \(\tan(2\alpha)+\tan(2\psi)=2\tan(y+h)\) becomes \(\tan h\cos^2z=\tan y\sin^2z\). All denominators are positive. Uniqueness here is up to full congruence.

## Placement and the critical paths

* A rightward normal has nonnegative endpoint projection, so the positive variation dominates the width. This is true even for coincident endpoints and for vertical normals. The two possible wide lines at offsets \(\pm\delta\) from a fixed narrow line correspond to the two handed placements. The two rightward representatives differ by \(2\delta\) or \(\pi-2\delta\). In the latter case, if the signs of their inclinations differ, one absolute inclination is at most \((\pi-2\delta)/2\). Otherwise one is at most \(\pi/2-(\pi-2\delta)\). This proves the angular reduction. The positive-variation bound follows by the two branches of the positive part. In the last regime \(k+L=c(C+C^{-1})/2\), and the other branch has exactly this same norm. Subtracting \(2kB\) gives \(Bs+Cc\), with positive derivative in absolute angle throughout the required interval. The estimates give strict wide slack for \(M\ge B\), including equality \(M=B\).
* For \(M<B\), the two scan endpoints have the advertised strict vertical slack. In the absence of a strict fit, the first \(g=B\) has \(f\ge A>B\) by continuity from the left. There must then be a later \(f=B\). Continuity from the right gives the other wide inequality at the last such time. With no weak fit even equality of either wide bound at its crossing would be impossible. This deals with touches and intervals of equality without assuming transverse crossing.
* The positive-part sums of the two symmetric pairs are unchanged by changing the sign of the vertical tangent component in the mean frame. Replacing a negative horizontal component by its absolute value increases both sums whenever the two pairs are strictly rightward. The three-region table and all three norm bounds in (H6) follow. For example, in the middle region the two coefficients before taking the norm are \(2rx+y,\cos(\alpha-z)\).
* For small \(z>h\), the ratio \(r\) is \((1+u)/(1-u)\) with \(u=\tan h/\tan z>.052\), so \(r>1.1\). In comparing the middle term the product \(xy\), rather than \(x\) alone, must be bounded at \(\alpha=.50,z=.24\). The proof does this correctly. The lower comparison is \(.257^2+1.1(.674)(.257)>.256\). The strictly convex secant and cosecant sum has derivative zero at \(z=\alpha-\psi\), and value \(2R\sin(\pi/6+\psi)=1\). This is the only possible equality in the weighted bound. For intermediate \(z\), \(1+4(.73)(.98)(.956)<3.74<4(.9719)^2\). For large \(z\), the upper bounds for the three terms are strictly below \(1.78\). In the last comparison \(\sqrt{.8385}<.916\) gives \(1+1.7(.33+.916)<3.12<1.78^2\). The sign in the identity for \(y=\sin(\delta-(\alpha+z))\) is correct.
* In the equality case the strict middle bound and the extremal sine in the last region force precisely \(\phi=0,\pi/3\) after taking absolute values. There is no further negative-horizontal equality. In the original mean coordinates the wide positive variations are \((1-p_+-p_-)\sin(\delta-\psi)+p_\pm\sin(\delta-\psi+\pi/3)\). Thus \(p_+=p_-=p\), and displacement is nonzero along that frame's horizontal. Each narrow equality then gives \(B=\sin\psi+p(\sqrt3\cos\psi-3\sin\psi)/2\), whose unique solution is \(p=2R\sin\psi/\sqrt3\). This independently verifies the two-by-two system. All three projected velocities in each wide direction are nonzero since \(0<\delta-\psi<\pi/3\). A range equal to total positive variation with strictly positive net displacement requires the minimum before the maximum, all positive times between, and no negative times there. Thus the overlapping intervals in the proof really do force consecutive blocks modulo null sets. The critical cup and the broadest paths are disjoint since the cup's vertical width is \(R\sin\psi<B\).

The earlier fixed-angle theorem (H1) is not needed for Theorem H. I did not undertake a separate complete verification of (H1).

## Audit of the later three-link and handedness additions

The three-link extension appended during this review also passes. I independently obtained the horizontal reflection of the same test by setting \(d=\sqrt5/2\) and using one tangent and two tangents on the two sides of the drape. The first and last sloping sides are at distance one from the opposite endpoints. The middle side is at distance one from the left endpoint, and the altitude is one. The length comparison is exactly \(957^2\cdot 5=4{,}579{,}245<4{,}579{,}600=2140^2\). The upper bracket still follows from the integrated estimate. In the extended range the identity for \(\cot\delta\) follows from the derivative equation above by substituting \(t=\tan\psi\). The rational monotonicity and derivative estimates are valid. For example, \(d(R-C-.634B)/dB>-1+1/.361-.634>0\).

A useful uniform alternative throughout \(.435\le B\le .44\) is
\[
 .503<\alpha<.510,\qquad .844<\sin\delta,\qquad \cos\delta<.5355.
\]
At \(\alpha=.503\), \(\tan^2(\alpha-\psi)\tan(\alpha+\psi)\) decreases in \(\psi\in[.373,.385]\). Its logarithmic derivative is \(-4/\sin(2\alpha-2\psi)+2/\sin(2\alpha+2\psi)<0\). The maximum is below \(.1308^2(1.201)<.02056<\pi/6-.503\). The upper bracket follows from \(.125^2(1.2)>.014\) as before. Finally \(\sin(1.006)>.844\) and \(\cos(1.006)<.5355\).

The handedness example also passes. I checked the cited three-link construction in [the direct proof](../strips/parallelogram.md) for these parameters. The two chord projections and the endpoint comparison cover all rotations modulo \(\pi\), with the wider projected threshold strictly above the narrower. The slack comparison \((1.12/1.733-.641)(.843)>.004\) follows by rational multiplication. The example has a direct placement of the opposite chirality since a full-isometry placement exists but every direct placement of this chirality fails. Below I obtain larger uniform slack.

---

# Further results derived during review

These additions are my own derivations and should receive a separate check before reliance. The first one lets the lower proof of Theorem H use just **two fixed paths**. The second gives a necessary and sufficient condition on an open range of angles and strip widths, including the optimum.

## Two fixed tests suffice for the sharp area lower bound

Choose \(0<\psi<\pi/6\), set \(R=(\cos\psi+\sqrt3\sin\psi)^{-1}\), \(B=R\sin(2\psi)\), and take just one fixed cup \(C_\psi\) with the angles and lengths of Theorem H at this \(B\). Let \(P\) be a parallelogram of narrow width \(b\ge B\), wide width \(a\ge b\), and line separation \(0<\delta\le\pi/2\). If \(P\) contains any congruent copy of this cup, then
\[
                       |P|\ge BR.                                    \tag{F1}
\]
This holds for every such \(\psi\) without the narrow numerical brackets of Theorem H. Taking the other test to be one path of breadth \(B=w\) or \(w_n\) proves the sharp lower bound, since that test forces \(b\ge B\). Different placements of the two paths are allowed. Neither the segment nor a family indexed by the unknown width of the parallelogram is needed for (F1).

**Proof.** The exact directional width of the cup at unsigned inclination \(0\le\theta\le\pi/2\) is
\[
 W_\psi(\theta)=
 \begin{cases}
 (1-p)\cos\theta,&0\le\theta\le\pi/6,\\
 R\cos(\theta-\psi),&\pi/6\le\theta\le\pi/2.
 \end{cases}                                                        \tag{F2}
\]
In the first range all link projections have the same sign. In the second, the last link has nonpositive projection and the full displacement has nonnegative projection, so the first two links give the width. The formula is strictly decreasing, and the two-link chord bound \(W_\psi(\theta)\ge R\cos(\theta-\psi)\) holds everywhere.

If \(b\ge R\) then \(|P|\ge R^2>BR\). Otherwise set \(\chi=\arcsin(b/R)\ge2\psi\) and \(\eta=\chi-2\psi\). If \(\delta\le\chi\), use \(|P|\ge b^2/\sin\delta\ge bR\). Suppose \(\delta>\chi\). The narrow inclination is at least \(\pi/2-\chi+\psi\), since at that inclination the chord bound equals \(b\) and (F2) is strictly decreasing. Thus the narrow line is within \(\chi-\psi\) of vertical. By the triangle inequality for unoriented lines the wide inclination is at most \(\pi/2-\delta+\chi-\psi\). Applying monotonicity of the actual width first and then the chord bound yields
\[
 a\ge R\sin(\delta-\eta).
\]
This avoids any need to choose the better of two chord endpoints at large angles. Hence
\[
 |P|\ge \frac{bR\sin(\delta-\eta)}{\sin\delta}
      = BR+R^2\,\frac{\sin\eta\,\sin(\delta-\chi)}{\sin\delta}.       \tag{F3}
\]
Here \(b=R\sin\chi\) and \(B=R\sin(\chi-\eta)\). This proves (F1), including strictness when \(b>B\). \(\square\)

Every equality case has \(b=B\), \(\delta\ge2\psi\) and \(a=R\sin\delta\). For the universal problem, revisit neighboring cups only to prove uniqueness of the angle. The monotonicity argument is valid for those too, since \(\delta\ge2\psi>\psi\). The bound from the neighboring-cup derivative in [Theorem H](handed.md) follows for the entire remaining range, and \(\delta=\pi/2\) is excluded by its nonzero derivative. This yields the same unique angle.

A further consequence for **any** convex full-isometry or direct cover is (F3) for any pair of widths satisfying its hypotheses. Take one supporting strip in each line direction. This consequence uses no assumptions on the boundary of the cover.

## Exact width criterion on an interval of angles

Write \(.435\le b\le.44\), \(.503\le\alpha\le\pi/6\), \(\delta=2\alpha\), \(h=\pi/6-\alpha\), \(z_0=\alpha-\arcsin b\), and
\[
 S=\sin(2\alpha-\arcsin b),\qquad
 Q(a)=\big((a+b)\cos h\big)^{2/3}+\big((a-b)\sin h\big)^{2/3}.
\]
Define
\[
 A=\begin{cases}
 S,&\tan h\le\tan\alpha\,\tan^2 z_0,\\
 \text{the unique root of }Q(A)=1\text{ with }A>b,&\tan h>\tan\alpha\,\tan^2 z_0.
 \end{cases}                                                       \tag{F4}
\]
Then a parallelogram of widths \(a\ge b\) and normal line separation \(\delta\) contains by full isometries **every unit path of minimum width at most \(b\)** if and only if \(a\ge A\). At \(a=A\) the critical paths in this class are the paths of breadth \(b\), together with just one further shape up to congruence, traversal reversal and arclength parametrization. This shape is the segment in the first branch and a symmetric three-link cup in the second.

Consequently for unrestricted paths, or a link budget \(n\ge3\), the exact criterion on this parameter range is \(b\ge w\) or \(b\ge w_n\), respectively, together with \(a\ge A\). In particular the second branch of (F4) gives the equation of the boundary on an open neighborhood of the universal optimizer.

### Construction of the two obstructions

We have \(0<z_0<.074\), and \(S>b\). The segment forces \(a\ge S\) by the long diagonal, or by its two projections. In the second branch \(Q\) is strictly increasing, \(Q(b)<1\) and \(Q(1-b)>1\). For the last strict inequality, \(1-2b>\sin^2 h\). In either branch \(A+b<1\), since \(S+b=2\sin\alpha\cos z_0<1\).

For \(0<z<\pi/2\), let
\[
 G_a(z)=(a+b)\cos h\sec z+(a-b)\sin h\csc z.
\]
For \(a>b, h>0\) its minimum is \(Q(a)^{3/2}\) and occurs at
\[
 \tan^3 z=\frac{a-b}{a+b}\tan h.
\]
This follows by differentiation. Also \(G_S(z_0)=1\) since \(S=\sin(\alpha+z_0)\), \(b=\sin(\alpha-z_0)\). The derivative \(G_S'(z_0)\) is nonnegative exactly in the first branch of (F4), since \((S-b)/(S+b)=\tan z_0\cot\alpha\). In that branch \(G_S(z)\ge1\) for \(z\ge z_0\), with equality only at \(z_0\), also when \(h=0\). In the second branch \(G_S\) has minimum below one, so \(A>S\), and the minimizer \(z_*\) of \(G_A\) exceeds \(z_0\). There
\[
 \cos^3z_*=(A+b)\cos h,\qquad \sin^3z_*=(A-b)\sin h.
\]
In particular \(\sin^3z_*<.13(.021)\), so \(z_*<.15\).

In this second branch put \(\lambda=\alpha-z_*\), \(\mu=\alpha+z_*\). Then \(.353<\lambda<\arcsin b\) and \(\mu<\pi/3\). Use a cup with exterior lengths \(p\), middle length \(1-2p\), and directions \(\pi/3,0,-\pi/3\). Choose \(p\) by
\[
 X\sin\lambda+Y\cos\lambda=b,\qquad X=1-3p/2,\quad Y=\sqrt3p/2 .
\]
There is a unique \(p\in(0,1/3)\). The expression is affine increasing there, starts below \(b\), and ends at \(\sin(\lambda+\pi/6)/\sqrt3>.44\) by \(\lambda>.353\). For the weights \(r_1,r_2\) of (H6) at \(z_*\), we have
\[
 r_1\sin\mu+r_2\sin\lambda=1,\qquad
 r_1\cos\mu+r_2\cos\lambda=\sqrt3,\qquad r_1 A+r_2 b=1 .
\]
Since \(X+\sqrt3Y=1\), this yields \(X\sin\mu+Y\cos\mu=A\). The exact cup width (F2) is strictly decreasing. Its values at inclinations \(\pi/2-\lambda\) and \(\pi/2-\mu\) are \(b,A\). Thus a narrow line admitting it must be within \(\lambda\) of vertical, and its wide line is at least \(\delta-\lambda=\mu\) from vertical. These two facts force \(a\ge A\). The cup's own minimum width is \(Y<\sqrt3/6<b\), as required for this class.

### Uniform bounds for the placement proof

On the entire range,
\[
 A+b>.974,\qquad A>.5355>\cos\delta.
\]
In the segment branch, \(h\le\tan\alpha\tan^2 z_0<.0033\) using \(\tan z_0<.075\), so \(\alpha>.520\) and \(S+b=2\sin\alpha\cos z_0>.990\). In the cup branch, if \(A+b\le.974\) then \(A-b\le.104\) and
\[
 Q(A)\le1-\tfrac23(.026)+(.104\cdot.021)^{2/3}<1
\]
by concavity of the first power and \((.104\cdot.021)^2<.017^3\). For the bound on \(A\), test \(Q(.5355)\). Its upper bound \((.5355+b)^{2/3}+(.021(.5355-b))^{2/3}\) increases on this range because \(.5355-b>.021^2(.5355+b)\). At \(b=.44\) it is below \(1-\tfrac23(.0245)+.016<1\). Also when \(\alpha\ge.510\) the stronger \(A+b>.9775\) holds. In the cup branch \(\sin^2 z_*<(.13\cdot.0136)^{2/3}<.015\), so \(A+b\ge\cos^3 z_*>1-1.5(.015)\).

The large-variation proof of Theorem H applies to each path of minimum width at most \(b\). For separation \(2\delta\) use \(A>\cos\delta\). For separation \(\pi-2\delta\), the small-inclination estimates in its three-link extension apply with \(C=\sqrt{1-2b}\). In the last range the resulting wide bound \(b\cos\delta+C\sin\delta\) is strictly below \(A\), since
\[
 b(1+\cos\delta)+C\sin\delta
 \le .435(1+\cos(1.006))+\sqrt{.13}\sin(1.006)
 < .435(1.5355)+.361(.845)<.974.
\]
The function on the left decreases in both \(b,\delta\) here, since \(1+\cos\delta-\sin\delta/C<0\) and \(-b\sin\delta+C\cos\delta<0\).

For \(M<b\) use the two crossings of (H6) and suppose there is no strict fit. The weak version of that inequality holds. Since the pointwise wide mean is at most \(\max\{1/2,\sin(\alpha+z)\}\), we have \(z\ge\arcsin A-\alpha\ge z_0\). In particular \(z>h\), since \(z_0>.503-.456>.021\). For \(z\le.24\) use the same weights as in (H6), now allowing \(r=1\) when \(h=0\). For \(\alpha\le.510\) the earlier middle-term bound works. For \(\alpha\ge.510\) use \(r\ge1\) and \(y(y+rx)\ge y(y+x)>.266(.266+.681)>1/4\), by testing the minima of \(y\) and \(xy\) at \((.510,.24)\). Thus the first and third bounds remain the largest, both equal to \(2/r_2\). The weak form of (H6) now requires \(G_A(z)\le1\). It forces equality by the construction of (F4).

For \(z\ge.24\), the estimates of Theorem H apply unchanged when \(\alpha\le.510\). When \(\alpha\ge.510\), use the following modifications.

* On \([.24,.30]\), take \(r=1\). The middle square is at most \(1+4(.734)(.956)<4(.9775)^2\). Indeed \(x(x+y)\) is increasing in both variables there and \(\sin(\pi/6+.30)<.734\). The other two bounds are at most \(2\cos(.24)\).
* For \(z\ge.30\), take \(r=.85\). The required left side exceeds \(2(.85(.9775)+.15(.435))>1.792\). The first candidate bound is below \(1.85(.956)\) and the last square is at most \(1+.85^2+1.7\cos(.60)\). The middle square is at most \(1+1.7(.35+\sqrt{.8725})<1.792^2\) by \(\cos\delta\ge1/2\) and the same amplitude inequality as in (H6).

No strict inequality on the left of (H6) is possible. A weak fit therefore exists for every path in the asserted class. If no strict fit exists, the equalities above force \(z=z_0\) in the segment branch or \(z=z_*\) in the cup branch. In the first case the wide mean equals its maximum \(x=A>1/2\), attained only by the horizontal tangent in mean coordinates. In the second case the equality proof in Theorem H applies with \(\alpha-z_*=\lambda\) and \(\alpha+z_*=\mu\). The maximizing tangents remain \(0,\pm\pi/3\) in mean coordinates, and the narrow equation determines precisely the \(p\) above. The overlapping positive-time intervals force the cup. These obstructions really are critical by their lower bounds. This completes (F4).

## A uniform handedness gap near the optimizer

Restrict (F4) to \(.503\le\alpha\le .510\). Then \(.0135<h<.021\) and only the cup branch occurs. Write \(s=\sin\alpha\), \(g=(1+4s)/3\). We obtain
\[
                         (1-b)g-A>.0083.                            \tag{F5}
\]
Indeed put \(L=A+b\), \(e=((A-b)\sin h)^{2/3}\). We have \(A-b=L-2b>.094\), \(e<(.13\cdot.021)^{2/3}<.02\), and
\[
 L\cos h=(1-e)^{3/2}\le(1-e)(1-e/2)<1-1.49e.
\]
Thus \(1-L>1.49e-.00023\), using \(1-\cos h\le h^2/2\). Also
\[
 (1-b)(1-g)=\frac{1-b}{3}\big(2(1-\cos h)+2\sqrt3\sin h\big)<.657h.
\]
Since \(\sin h>.9999h\), the difference in (F5) exceeds
\[
              1.49(.09399h)^{2/3}-.657h-.00023 .
\]
This concave expression can be tested at \(.0135,.021\). The fractional powers there exceed \(.0117,.0157\), respectively, by cubing. Both comparisons give strictly more than \(.0083\).

In the final handedness construction of [the reviewed note](handed.md), now use \(U=b+.0041\), \(W=(1-U)g\). By (F5), \(W>A+.0042\), since \(g<1\). Use the three specified directions and lengths \(U-sq,q,W-sq\), where \(q=2(1-U)/3\). At every direct placement the narrow width is at least \(U\) or the wide width at least \(W\). This excludes the prescribed chirality even after **both strip widths are increased by \(1/250\)**. If \(b\) is at least the maximum breadth for the given class of paths, including in particular Theorem H, its mirror has a direct placement at the original widths by (F4). This improves the exclusion in the reviewed note.

## Quantitative near-equality for the area

For a parallelogram as in (F1), the two fixed tests give
\[
              |P|-BR\ge\frac{2}{\pi^2}(b-B)^2.                       \tag{F6}
\]
For \(b\ge R\) use \(b^2-BR\ge(b-B)^2\). Otherwise let \(d=b-B\). If \(\delta\le\chi+d/(2R)\), then \(\sin\delta\le(b+d/2)/R\) and \(|P|\ge Rb^2/(b+d/2)\ge BR+Rd/2\). In the other case \(\eta\ge d/R\), \(\delta-\chi>d/(2R)\), and (F3) proves the result by \(\sin t\ge2t/\pi\) on \([0,\pi/2]\).

For a universal parallelogram with \(B=w\) or \(B=w_n\), \(n\ge3\), write \(\delta_B\) for its optimal angle in Theorem H and \(\varepsilon=|P|-BR\). A stronger local estimate is
\[
 \varepsilon\le .0008\quad\Longrightarrow\quad
 \varepsilon\ge .16(b-B)+.00035(\delta-\delta_B)^2 .                 \tag{F7}
\]
Angles are in radians. It suffices that \(b\ge B\) and all the symmetric three-link cups fit, with arbitrary independent placements.

**Proof.** For \(B\le u\le.445\), define \(\psi_u,R_u\) by the same parameterization as in Theorem H, allowing an arbitrary trial breadth \(u\). Write \(k_u=\tan(\pi/3-\psi_u)\) and define \(\delta_u\in(0,\pi/2)\) by \(\tan\delta_u=2/k_u-\tan(2\psi_u)\). The previously checked derivative and monotonicity formulas give
\[
 .392<\tan\psi_u<.415,\quad .373<\psi_u<.40,
 \quad R_u>.62,\qquad \frac{dR_u}{du}>-1.
\]
In particular \((uR_u)'>.175\). If \(b\ge.445\), (F1) applied with the cup for \(u=.445\) gives a gap greater than \(.175(.445-B)>.000875\). If \(\delta\le.70\), then \(|P|\ge .435^2/\sin(.70)>.293\), while \(BR<.44(.641)\). We may therefore take \(b<.445\), \(\delta>.70\).

Write \(\rho(\xi)=(\cos\xi+\sqrt3\sin\xi)^{-1}\), \(k(\xi)=\tan(\pi/3-\xi)\), \(\chi(\xi)=\arcsin(b/\rho(\xi))\). For \(|\xi-\psi_b|\le.01\), the same decreasing-width argument as (F2) gives
\[
 |P|\ge f(\xi)=\frac{b\rho(\xi)}{\sin\delta}
                    \sin\big(\delta+2\xi-\chi(\xi)\big).
\]
Here \(.36<\xi<.42\), \(.60<\rho<.66\), \(.7<k<.9\), and \(\xi<\chi<.85\), so the reduction uses \(0<\chi-\xi<\delta\). At \(\xi=\psi_b\) the value is \(bR_b\) and the derivative is
\[
 f'(\psi_b)=bR_b k_b\,\frac{\sin(\delta_b-\delta)}{\cos\delta_b\sin\delta}.
\]
In particular \(|f'(\psi_b)|>.10|\delta_b-\delta|\) for nonzero angle difference. Throughout the stated neighborhood \(|f''|<6\). To verify the latter, use \(\rho'/\rho=-k\), \(\rho''/\rho=1+2k^2\), \(\chi'=k\tan\chi\) and \(\chi''=(k^2\tan^2\chi-1)\tan\chi\). Since \(b/\rho<.75\), one has \(\tan\chi<1.14\), \(|2-\chi'|\le2\) and \(|\chi''|<1.15\). The second-derivative bound is therefore at most
\[
 \frac{.445(.66)}{.64}(2.62+2(.9)(2)+4+1.15)<6.
\]
The angle \(\delta_b\) exceeds \(.8\), since \(2/.9-\tan(.8)>\tan(.8)\). Thus \(|\delta_b-\delta|<1\). Taylor's inequality at \(\xi=\psi_b+(\delta_b-\delta)/100\) yields \(|P|\ge bR_b+.0007(\delta_b-\delta)^2\), including the zero difference by direct substitution.

Finally \(|d\delta_u/du|<33\). Indeed \(du/d\psi_u=R_u(2\cos(2\psi_u)-k_u\sin(2\psi_u))>1/3\). Differentiating the tangent of \(\delta_u\) with respect to \(\psi_u\) gives absolute value at most \(2\csc^2(\pi/3-\psi_u)+2\sec^2(2\psi_u)<11\). Therefore
\[
 \varepsilon\ge .175d+.00035(\delta_B-\delta)^2-.0007(33)^2d^2,
 \qquad d=b-B<.01.
\]
This implies (F7). \(\square\)

## Four fixed tests for the direct optimum

I also obtained a reduction of [the six-test argument](../strips/six.md) to four tests counted up to handedness. This uses that argument's projection coordinates and changes the thresholds and choice of tests. It is a further derivation, not part of my verdict on Theorem H.

Let \(h=\sqrt3/2\), \(\sqrt3/4\le B\le .44\), \(A=1-B\), \(K=AB/h\). Let \(C(X,q)\) have successive tangents \((1/2,h),(1,0),(1/2,-h)\) and respective lengths \(X-q/2,q,1-X-q/2\). A zero link is suppressed. In addition to a path of breadth \(B\), use exactly
\[
                  C(B,2/7),\qquad C(.478,.26),\qquad C(B,2B).          \tag{F8}
\]
For each of these three tests include its mirror independently. Thus at most seven paths are required, including the broadest test. Every parallelogram directly covering these paths has area at least \(K\), with equality only for widths \(B,A\) and angle \(\pi/3\). The segment is unnecessary. For \(B=w\) or \(w_n\), \(n\ge3\), the placement theorem in [the direct proof](../strips/parallelogram.md) attains that bound.

**Proof.** Write \(x\le y\) for the widths and \(0<\delta\le\pi/2\) for their normal line separation. Assume \(xy/\sin\delta\le K<.285\). Thus \(B\le x\le\sqrt K<.534\). Take the handedness for which the narrow and wide normals have inclinations \(\theta,\theta+\delta\) modulo \(\pi\) in test coordinates. This fixes the choice between each test and its mirror without identifying their placements. For each selected test use
\[
 Y=1-X,\qquad d=hq,\qquad x=X\cos\eta+d\sin\eta,
 \qquad b_0=Y\cos\eta-d\sin\eta=\cos\eta-x,\quad
 v_0=Y\sin\eta+d\cos\eta .
\]
The first two-link chord projects to \(X\cos t+d\sin t\) at inclination \(\pi/3-t\), and the last two-link chord projects to \(Y\cos t+d\sin t\) at inclination \(-\pi/3+t\). The full displacement is \(((1+q)/2,h(X-Y))\).

**Angles up to sixty degrees.** Here \(x^2\le AB<1/4\). Use the first test for \(x\le B+.021\), the second for \(x\ge B+.021\). In the first case \(.2474<d<.2475\) and one can choose \(0\le\eta<.093\). Indeed the gain at \(.093\) is at least \(.2474(.093-.093^3/6)-.44(.093^2/2)>.021\). In the second case \(.2251<d<.2253\) and \(-.098<\eta<.112\). At the endpoints the expressions for \(x\) are respectively less than \(.454\) and greater than \(.5\). These comparisons use \(1-t^2/2\le\cos t\le1-t^2/2+t^4/24\) and \(t-t^3/6\le\sin t\le t\) for positive \(t\). The defining function is increasing in both ranges.

In either case the narrow line must obey
\[
                   \pi/3-\eta\le\theta\le2\pi/3+\eta .               \tag{F9}
\]
For \(\pi/6\le\theta<\pi/3-\eta\) use the first two-link chord, whose projection at the left endpoint is \(h(X+q/2)>x\) and at the other is \(x\). On the negative side use the last chord and \(Y\ge X\). In between use the full displacement on \([-\pi/6,\pi/6]\), whose projections at the two ends are at least \(h(X+q/2)\). For the first test \(x\le.461\), and for the second \(x<.5\), justifying these comparisons. Throughout use concavity of positive sinusoidal projections, or sine interpolation between positive endpoint values at distance below \(\pi\).

Set \(D=\pi/3-\delta\). The wide line now lies in \([-\pi/3-D-\eta,-D+\eta]\) modulo \(\pi\). At the left endpoint the last two-link chord projects to
\[
 Z=b_0\cos D-v_0\sin D
   =b_0\sin\delta/h+(b_0/\sqrt3-v_0)\sin D.                          \tag{F10}
\]
Both cases have \(v_0<b_0/\sqrt3\). For the first use
\[
 v_0\le .567(.093)+.2475<.301,\qquad
 b_0\ge .56(1-.093^2/2)-.2475(.093)>.534 .
\]
For the second use
\[
 v_0\le .522(.112)+.2253<.284,\qquad
 b_0\ge .522(1-.112^2/2)-.2253(.112)>.493 .
\]
We next check \(xb_0\ge AB\). For the first case use
\[
 xb_0=XY+(Y-X)d\sin\eta\cos\eta-(XY+d^2)\sin^2\eta .
\]
Here \(\tan\eta<.094<.12(.2474)/(.25+.2475^2)\), giving strict inequality unless \(x=B\). For the second case use \(xb_0=x(\cos\eta-x)\) and the following comparisons.

* When \(\eta\ge0\), \(.478\le x\le.5\). The concave lower bound \(x(1-.112^2/2-x)\) exceeds \(.2464\ge AB\) at both ends.
* When \(\eta<0\) and \(B\le.436\), \(x(1-.098^2/2-x)\) increases up to \(.478\). At \(x=B+.021\) its excess over \(AB\) is at least \(.021(.107)-.457(.098^2/2)>0\).
* When \(\eta<0\) and \(B\ge.436\), use \(x\ge.457\) to get \(\eta>-.087\), since \(.478\cos(.087)-.2251\sin(.087)<.457\). Now \(x(1-x)-AB\ge.021(.099)>.478(.087^2/2)\).

Thus \(xZ\ge K\sin\delta\), strictly unless \(x=B\) and \(D=0\). On the portion of the wide interval through \(-\pi/6\), interpolate this chord to the value \(h(Y+q/2)\) there. For the first case this is greater than \(A\ge K\sin\delta/x\). For the second it is greater than \(.564>.2464/.454\ge K\sin\delta/x\). On the remaining portion interpolate the full displacement from \(-\pi/6\) toward \(\max(0,\eta)\). At the latter endpoint it exceeds \(.62(1-.112^2/2)-.117(.112)>.60>A\) in both cases. This proves the assertion up to sixty degrees.

**Larger angles.** Take the last test, so \(X=B, Y=A, d=\sqrt3 B\) and \(.75\le d<.763\). This time \(0\le\eta<.15\), by testing \(B\cos(.15)+d\sin(.15)>.534\). Its horizontal link has length \(2B\), giving (F9) immediately. The last two-link chord is the full displacement. Write \(r=\delta-\pi/3\in(0,\pi/6]\). At the left endpoint (F10) gives
\[
 xZ-K\sin\delta=(xb_0-AB)\sin\delta/h+x(v_0-b_0/\sqrt3)\sin r .
\]
Here \(v_0-b_0/\sqrt3\ge .75\cos(.15)-.567/\sqrt3>.41\).
If \(\eta\le .1\), the same product identity gives \(xb_0\ge AB\) since \(\tan(.1)<.101<.12(.75)/.831\), and the second contribution is strictly positive. If \(\eta>.1\), then \(x>.505\) by the defining equation. From the area hypothesis,
\[
 \sin\delta\ge x^2/K>.505^2/.285,\qquad
 \sin r\ge2(\sin\delta-h)>.055.
\]
Meanwhile
\[
 AB-xb_0\le.15\big(.831(.15)-.12(.75)(.98)\big)<.0055.
\]
Since \(.505(.41)(.055)>.0055/h\), the total is again strictly positive.

At the right endpoint the full displacement is projected at inclination \(r+\eta\). For \(\eta\le.1\) its projection exceeds \(.933(1-.624^2/2)-.117(.624)>.66>A/h\). For \(\eta>.1\) it exceeds \(.933(1-.674^2/2)-.117(.674)>.63>.285/.505\). Both exceed \(K\sin\delta/x\). Interpolation contradicts the area hypothesis throughout the interval, finishing the proof. \(\square\)

### A linear stability estimate for the direct problem

The same four tests (F8) and the breadth assumption give, in the notation of their proof,
\[
 \varepsilon=|P|-K\le10^{-5}
 \quad\Longrightarrow\quad
 \varepsilon\ge .09(x-B)+.026\,|\delta-\pi/3| .                       \tag{F11}
\]
All decimal coefficients in (F11) are exact rationals. The linear angle term contrasts with the quadratic estimate obtained for full isometries in (F7).

Here are details to track the slack. Still \(K+10^{-5}<.285\), \(x<.534\), and \(x<.5\) for \(\delta\le\pi/3\). The endpoint estimates away from \(Z\) in the proof of (F8) all strictly exceed the area cap on \(y\). For the first and second tests respectively this cap is at most \(A+10^{-5}/.433\) and \(.24641/.454\). For the last test it is at most \(.285/.433\) if \(\eta\le.1\), and \(.285/.505\) otherwise. Thus any feasible placement must have \(y\ge Z\). The second test range is excluded since its three product comparisons give \(xb_0-AB>.00005\) even in the closest comparison \(.021(.107)-.457(.098^2/2)\). In the last test \(\eta>.1\) is still impossible. Indeed \(\sin\delta\ge x^2/(K+\varepsilon)>.505^2/.285\), and the already derived surplus is at least \(.505(.41)(.055)-.0055/h>10^{-5}\). The common bound \(AB+d^2<.831\) for this test follows from \(AB\le1/4\) and \(d^2\le3(.44)^2\).

In the two remaining cases put \(D=\pi/3-\delta\). Then
\[
 \varepsilon\ge
 \frac{\sin\eta\cos\eta}{h}
  \left((1-2B)d-(AB+d^2)\tan\eta\right)
   +x|b_0/\sqrt3-v_0|\frac{|\sin D|}{\sin\delta}.
\]
The signs follow from (F10). Since \(d\sin\eta\ge x-B\), the first coefficient of \(x-B\) is initially greater than \(.0016\). For the first test use
\[
 \frac{.995}{.867(.2475)}
       \big(.12(.2474)-(.25+.2475^2)(.094)\big)>.0016,
\]
and for the last test use \(.995(.12(.75)-.831(.101))/(.867(.763))>.0016\). The angular coefficient exceeds \(.0016\) by \(|\sin D|\ge 2|D|/\pi\) and \(x|b_0/\sqrt3-v_0|\ge .433(.534/1.733-.301)\). Consequently \(x-B+|D|\le.00625\).

Now \(\eta<.028\) in the first test and \(\eta<.009\) in the last, by substituting those values into the defining equation for \(x\). Replace the tangent bounds \(.094,.101\) in the last two coefficient comparisons by \(.029,.010\). Both lower bounds exceed \(.09\). In the first test \(b_0>.552, v_0<.264\), and the last test already has \(v_0-b_0/\sqrt3>.41\). Using \(\sin\delta<.873\) and \(|\sin D|\ge.999|D|\) gives the common angular coefficient \(.433(.552/1.733-.264)(.999)/.873>.026\). This proves (F11).

## Six actual paths suffice for the sharp direct area bound

A last simplification combines (F1) with a modified first direct test. It recovers the exact **area** with only six actual demands. For uniqueness and stability retain (F8). Keep the notation of (F8) and use a path of breadth \(B\), both hands of \(C(B,2B/3)\), both hands of \(C(B,2B)\), and the one symmetric cup \(C(1/2,1-4B/3)\). Its mirror is already directly congruent. Set
\[
 R=\sqrt{A^2+B^2/3},\qquad \psi=\arctan(B/(\sqrt3 A)),\qquad x_*=K/R.
\]
Then \(R(\cos\psi+\sqrt3\sin\psi)=1\) and \(R\sin(2\psi)=x_*\). The symmetric cup has exterior lengths \(2B/3=2R\sin\psi/\sqrt3\). Thus for every \(x\ge x_*\), (F1) immediately gives \(|P|\ge x_*R=K\) at every angle.

For \(\delta>\pi/3\) the final test of (F8) still applies. Suppose \(\delta\le\pi/3\), \(B\le x\le x_*\) and \(|P|\le K\). Take the prescribed hand of \(C(B,2B/3)\), so \(d=B/\sqrt3\). Put \(\eta_*=\pi/6-\psi\), which lies in \((0,.12)\) by the stated range of \(B\). As \(\eta\) increases from zero to \(\eta_*\), \(x=B\cos\eta+d\sin\eta\) increases from \(B\) to \(x_*\). At the upper endpoint \(b_0=A\cos\eta-d\sin\eta=hR\), so \(xb_0=AB\) at both endpoints. Throughout the interval \(xb_0\ge AB\), since
\[
 (1+\tan^2\eta)(xb_0-AB)=(1-2B)d\tan\eta-(AB+d^2)\tan^2\eta
\]
is concave in \(\tan\eta\). Also \(v_0/b_0=\tan(\psi+\eta)\le1/\sqrt3\). These are precisely the two estimates needed in (F10). For (F9), \(h(B+q/2)=B/h\ge1/2>x\). For the wide endpoint checks, \(h(A+q/2)>.60\) and the displacement projects at \(\eta\) to more than \(.64(1-.12^2/2)-.117(.12)>.60>A\). Thus the same interpolation proves \(|P|\ge K\). This six-path argument establishes the exact minimum by the direct placement result. The non-strict comparisons at \(x_*\) do not prove uniqueness for this smaller list. \(\square\)

# Desk review of finite forcing and a smaller list

29 December 2026 UTC. Independent mathematical review of [the six-test proof](../strips/six.md) in its original form with the segment hypothesis. I checked its angles, constants, endpoint cases and use of direct placements. I did not run a computation or check any external priority claim. The shorter construction below is my own derivation and should receive a further review.

**Verdict.** The original proof passes. I found no lost rotation, sign error or incorrect strict inequality. The three tests for \(\delta\le\pi/3\) can be replaced by **two** that are fixed once \(B\) is chosen. This change is independent of how the large-angle case is handled. In conjunction with a separate proof that drops the segment, the list would have four shapes up to reflection, namely one breadth test, two smaller-angle cups and the large-angle two-link path. For a fixed unoriented list demanding both hands, count each of the three asymmetric cups twice.

## Two cups suffice on the entire smaller-angle range

Retain all notation of the original proof. In the range \(0<\delta\le\pi/3\), the area hypothesis alone gives
\[
 B\le x\le\sqrt{AB}\le\sqrt{(11/25)(14/25)}<497/1000.
\]
Use the following tests in the prescribed frame and their mirrors for the opposite frame:
\[
 \begin{array}{c|ccc}
 \text{range}&X& q & d=h q\\ \hline
 B\le x\le456/1000 & B & 2B/3 & B/\sqrt3\\
 456/1000\le x<497/1000 & 19/40 & 23/(50\sqrt3) & 23/100.
 \end{array}                                                     \tag{R1}
\]
They have positive link lengths. For either row define
\[
 x=X\cos\eta+d\sin\eta,\quad b_0=Y\cos\eta-d\sin\eta,\quad
 v_0=Y\sin\eta+d\cos\eta.
\]
In particular \(b_0=\cos\eta-x\). The goal is
\[
 xb_0\ge AB,\qquad v_0<b_0/\sqrt3,\qquad |\eta|<13/100.             \tag{R2}
\]

**First row.** Put \(R_X=\sqrt{X^2+d^2}, R_Y=\sqrt{Y^2+d^2}\), and \(\alpha=\arctan(d/X)=\pi/6,\ \beta=\arctan(d/Y)<\alpha\). As \(\eta\) goes from zero to \(\alpha-\beta\), \(x=R_X\cos(\alpha-\eta)\) strictly increases from \(B\) to
\[
 x_R=\frac{2AB}{\sqrt{3A^2+B^2}},\quad
 x_R^{-2}=\frac{3}{4B^2}+\frac1{4A^2}
 \le4+\frac1{4(14/25)^2}< (1000/456)^2 .
\]
Hence the required \(\eta\) exists and lies strictly below \(\alpha-\beta\). Also
\(\sin(\alpha-\beta)=(A-B)/(2R_Y)<12/100<\sin(13/100)\).
Here \(b_0=R_Y\cos(\beta+\eta)\), \(v_0=R_Y\sin(\beta+\eta)\). This gives the strict ratio bound. Finally
\[
 xb_0=\tfrac12R_XR_Y\{\cos(\alpha+\beta)+\cos(\alpha-\beta-2\eta)\}
 \ge AB,
\]
with equality only at \(\eta=0\) on the range used.

**Second row.** The equation for \(x\) is strictly increasing in \(\eta\) on \([-1/12,27/250]\). Its endpoint values lie strictly outside the assigned range using
\[
 \frac{19}{40}-\frac{23}{100}\left(\frac1{12}-\frac1{6\cdot12^3}\right)<\frac{456}{1000},\qquad
 \frac{19}{40}(1-t^2/2)+\frac{23}{100}(t-t^3/6)>\frac{497}{1000},
 \quad t=27/250 .
\]
Throughout, \(b_0\ge (21/40)(1-t^2/2)-(23/100)t>497/1000\) and \(v_0\le(21/40)t+23/100=2867/10000\). Since \((1733/1000)(2867/10000)<497/1000\), the ratio in (R2) is strict. For \(x\le19/40\), \(\eta\le0\) so
\[
 xb_0\ge x(1-1/288-x)\ge (456/1000)(1-1/288-456/1000)>(11/25)(14/25).
\]
For \(x\ge19/40\) use
\[
 xb_0\ge x(1-t^2/2-x)\ge (19/40)(1-t^2/2-19/40)>(11/25)(14/25).
\]
Both lower polynomials increase on the intervals used, as \(1-t^2/2>994/1000\).

**Angular coverage.** In each row \(h(X+q/2)=hX+d/2>x\). The first value is at least \(1/2\), the second exceeds \(52/100\). Also \(h(Y+q/2)=hY+d/2>A\), since the first is at least \(h(14/25)+1/8\) and the second at least \((866/1000)(21/40)+23/200\). The full endpoint displacement projects to at least
\[
 (63/100)(1-(13/100)^2/2)-(867/1000)(134/1000)(13/100)>A
\]
at \(\max(0,\eta)\), since both tests have \(q>26/100\). The narrow-line exclusion (3) and the wide-line interpolation in the original proof now apply unchanged. In particular with \(D=\pi/3-\delta\ge0\),
\[
 xZ=x(b_0\cos D-v_0\sin D)\ge xb_0\sin\delta/h\ge AB\sin\delta/h.
\]
If \(D>0\) the first step is strict. Otherwise equality requires the first row and \(x=B\), forcing \(y=A\). This proves the reduction.

## Checks on the original six-test proof

* The long diagonal has squared length \((x^2+2xy\cos\delta+y^2)/\sin^2\delta\). Its necessary lower bound one gives the displayed segment inequality. The concave function used there has endpoint values \(\sqrt{39}/16-33/320\) and \((27/50)\sqrt{1-(27/50)^2}-(11/20)(27/50)^2\), both above \(285/1000\) by squaring. The upper bound \(AB/h<285/1000\) uses \(AB\le154/625\). From the strict cotangent bound, \(\sin\delta<20/\sqrt{521}<877/1000\) and the product \((285/1000)(877/1000)<1/4\). Since \(1/\sqrt3<58/100\) and the derivative of cotangent is at most \(-1\), the claimed upper angle bound follows.
* In the frame of each path the ordered normals are \(\theta,\theta+\delta\) modulo \(\pi\), with the opposite order treated by the reflected test. The first two-link displacement is \((X/2+3q/4,h(X-q/2))\) and the last is \((Y/2+3q/4,-h(Y-q/2))\). These give the two positive signs of \(d\sin t\) in (1). The endpoint displacement and both projections at \(\pm\pi/6\) are correct. To exclude the complementary inclinations to (3), strictness away from an endpoint follows from the larger endpoint projection and sine interpolation. This remains true for negative \(\eta\), with \(Y\ge X\) on the second side.
* On the first row of (2), the increase at \(2/25\) is at least \((866/4000)(2/25-(2/25)^3/6)-(11/25)(2/25)^2/2>3/200\). For the next row the decrease at \(-1/20\) exceeds \(1/100\), and the increase at \(1/20\) exceeds \(9/1000\) after subtracting at most \((465/1000)/800\). In the third row \(z/2<17/500\) and \(\sqrt3 z<\sin(12/100)\). The derivative \(d\cos\eta-X\sin\eta\) is positive over all three intervals.
* For the first two rows the lower narrow endpoint bound is \((866/1000)(433/1000+1/8)>474/1000\). The corresponding wide bound is \((866/1000)(535/1000+1/8)>567/1000\). For the third they both equal \(1/\sqrt3\). After subtracting \(\pi\) the wide interval has the endpoints stated, even for \(D\) large enough that its right endpoint is below \(-\pi/6\). In that case interpolation on the longer interval up to \(-\pi/6\) remains valid. The full displacement bound at the other end exceeds \(61/100\) by the given sine and cosine bounds. Interpolation of these signed projections is valid after positivity of \(Z\) is established, as every interval used has length less than \(\pi\).
* In the first two rows \(v_0\le(567/1000)(2/25)+1733/8000<27/100\), and \(b_0\ge(535/1000)(1-(2/25)^2/2)-(1733/8000)(2/25)>51/100\). For the symmetric row the ratio follows directly by rotating the vector \((Y,Y/\sqrt3)\) through a nonpositive angle. In the first row \((1-2B)d/(AB+d^2)\ge(12/100)(866/4000)/(154/625+3/64)>81/1000\), which exceeds \((2/25)/(1-(2/25)^2/2)\). The second-row loss is bounded by \(174/10^5<19/8000\) since \(Y-X<9/100\) and \(XY+d^2<3/10\). In the last row the strict lower endpoint for \(\eta\) gives \(\sin^2\eta<3z^2\). Thus equality requires the first row with \(x=B\), then \(D=0\) by the strict ratio there, and finally \(y=A\).
* For the original large-angle step, the angle \(1/10\) gives more than \((433/1000)(199/200)+(3/4)(1/10-1/6000)>1/2\). The horizontal chord alone forces (3) by its absolute cosine. The ratio threshold in (4) is at least \((12/100)(3/4)/(154/625+3(11/25)^2)>102/1000\), and \(v_0\ge(3/4)(199/200)>b_0/\sqrt3\). The sign reverses correctly because \(D<0\). At the right endpoint the whole displacement projects to at least \((933/1000)(1-(13/100)^2/2)-(867/1000)(134/1000)(13/100)>4/5\). The required bound is at most \(A/h<7/10\). No equality survives in this case.

## Separate audit of the exact anchored extension

I inspected [the result](../proofs/exact/result.md), [the updated verifier](../batches/multi2/mini-input/anchor/check.py), its local arithmetic and anchor modules, the headers of the four records, and the [logged output](../batches/multi2/multi208/anchor/details) with exit status zero. I relied on [the original arithmetic audit](exact.md) for the unchanged machinery. I did not rerun a certificate or independently sum the quartics.

* The strict interior predicate is exactly \(\max F_i>0\) after every coefficient was proved nonnegative. Every basis term is positive inside the interval. At either end only the respective extreme term remains. In the exact composite coordinate \(q+t\) the two quadrant charts have only the common seam at 1. The selected root is interior to its quadrant and cannot be that seam. Thus the logged angle predicate excludes every other angle modulo the half-turn.
* The endpoint test \(\mathrm{low}<\mathrm{basis}<\mathrm{top}\) is equivalent to a strictly fractional multiplier there, since division is by the positive difference. In the positive-part majorization, any nonzero excess under such a multiplier gives a strictly positive loss. All further offset substitutions only lower the certificate. Thus exact area equality forces each of these excesses to vanish in the real placement. The cross-product test uses the correct normal directions. Omitting the common positive denominator on moving normals has no effect on independence. The two equations therefore give a unique translation at this angle. The half-turn of the moving parallelogram is a translate, which proves uniqueness of the placed hull. The two flags are **reported** rather than required by the checker. Both are true on all four logged records, as the result explicitly requires.
* The D and N records have exactly the same monic quadratic and the same isolating interval in their JSON root fields. The two reduced coefficient lists in the receipt coincide. This proves equality of the exact values. For citation precision, the log itself prints the exact reduced coefficients and approximate root seeds. Cite the [D record](../batches/multi2/multi208/anchor/D.17.7.json) and [N record](../batches/multi2/multi208/anchor/N.17.7.json) directly for the exact defining polynomial and bracket.
* The D table retains all original N constraints, so \(D\subset N\). For an optimal placement in N the nested convex hulls for D and N are compact with interior and have equal area, hence coincide. For every intermediate convex set, its hull at that placement lies between those same equal sets. Any other minimizing placement for the intermediate set would attain the D optimum too, already unique. This proves the new corollary even for a nonclosed intermediate set. The conditional nature of the unrestricted-cover bound remains essential.

## Reducing the number of handed tests as well

There is a second two-cup construction in which the second cup is symmetric. It saves one more individual path at the cost of several close inequalities. All terminating decimals in the following proof denote **exact rational bounds**. This is a separate alternative to (R1).

**Proposition.** For \(0<\delta\le\pi/3\), the two tests
\[
 C(B, .28/h),\qquad C(1/2,.34/h)                                      \tag{R3}
\]
suffice in the prescribed frame. Only the first needs its mirror to cover both choices of frame. Thus, if the large-angle obstruction needs only \(C(B,2B)\) and its mirror, there is a list of **six individual paths** for arbitrary direct placements, counting one path of breadth \(B\), two asymmetric pairs, and the symmetric cup. The path of breadth \(B\) enters only through its minimum width, so one hand always suffices for that condition.

Write \(z=1/2-B\), \(x=B+kz=1/2-p\), \(p=(1-k)z\), and \(T=\tan(\pi/3-\delta)\). The area hypothesis implies
\[
 .06\le z\le .067,\qquad 0\le k<1,\qquad
 x^2\sqrt{1+T^2}\le AB(1-T/\sqrt3),\qquad
 0\le T\le \sqrt3\frac{p-p^2-z^2}{AB}<8p.                            \tag{R4}
\]
For each test let \(\eta_i,b_i,v_i\) have the meanings of \(\eta,b_0,v_0\) in the original proof. Define
\[
 G_i=x b_i-AB+xT(L-v_i),\qquad L=\frac{AB}{\sqrt3 x}.
\]
Then \(G_i\cos(\pi/3-\delta)=xZ_i-AB\sin\delta/h\). It suffices to show one \(G_i>0\), except at \(x=B\), \(T=0\), where equality is allowed.

The original angular argument applies each time we use this criterion. Indeed \(hX+d/2\) exceeds \(.51\) in both tests, \(hY+d/2\) exceeds \(.60>A\), and both \(q\)'s exceed \(.32\). The angular ranges below give \(|\eta_i|<.15\). The full displacement projection at \(\max(0,\eta_i)\) is at least \(.66(1-.15^2/2)-.867(.134)(.15)>A\). Thus if \(G_i\ge0\), its associated \(Z_i\) is positive, and the same signed chord projections and interpolation suffice. In the symmetric case reversing the traversal and rotating by a half-turn gives a direct copy of its mirror.

### Two elementary estimates

For the first test use \(k\le .41\) and set \(t=\tan(\eta_1/2)\). There is a solution \(0\le t<.055\) because
\[
 kz=\frac{2t(.28-Bt)}{1+t^2}
\]
increases to more than \(.41(.067)\) on that range. Hence \(x\le .4646\), and
\[
 \begin{aligned}
 xb_1-AB&=z^2-p^2-x(1-\cos\eta_1)\ge z^2 f_1(k),&
 f_1(k)&=2k-4.57k^2,\\
 v_1&\le .28+2.16kz .
 \end{aligned}                                                     \tag{R5}
\]
In fact \(x(1-\cos\eta_1)/(kz)^2=x(1+t^2)/(2(.28-Bt)^2)<3.57\) for \(k>0\). Moreover \((v_1-.28)/(kz)=(A-.28t)/(.28-Bt)\le (.567-.28t)/(.28-.44t)<2.16\), using monotonicity in \(t\) of the last ratio. At zero use the exact unperturbed values.

For the second test take \(k\ge .24\) and set \(t=\tan(-\eta_2/2)\). We have \(0<t<.075\) since
\[
 p=\frac{2t(.34+.5t)}{1+t^2}\le .76(.067)
\]
and the right-hand expression in \(t\) is increasing through the required value. The following identities give the needed estimates:
\[
 \frac{x(1-\cos\eta_2)}{p^2}=\frac{x(1+t^2)}{2(.34+.5t)^2},\qquad
 \frac{.34-v_2}{p}=\frac{.5+.34t}{.34+.5t}>1.39.                  \tag{R6}
\]
If \(k\le .41\), then \(p\ge .59(.06)\), \(t\ge p/.755>.0465\) and \(x\le.4646\). Therefore the first ratio in (R6) is less than \(1.78\), and
\[
 xb_2-AB\ge z^2 f_2(k),\qquad f_2(k)=1-2.78(1-k)^2 .
\]

### The overlapping central range

For fixed \(k\), \(L=(1/4-z^2)/(\sqrt3(1/2-(1-k)z))\) is concave in \(z\), by two differentiations. At \(z=.06\) and \(z=.067\) respectively,
\[
 L\ge .32255-.0402k,\qquad L\ge .3264-.0456k.
\]
To check these linear bounds multiply by \(x\) and take the maximum of the resulting concave quadratic, using \(1/\sqrt3>.5773\). The two maxima are \(.141922+.001665^2/(4\cdot.002412)\) and \(.1413312+.002124^2/(4\cdot.0030552)\), each below the corresponding \(.5773 AB\).

Thus lower bounds \(u_i\) on \(L-v_i\) are obtained by linear interpolation in \(z\) of these endpoint rows, using (R5) and (R6):
\[
 \begin{array}{c|cc}
 z&u_1&u_2\\ \hline
 .06 & .04255-.1698k & .06595-.1236k\\
 .067& .0464-.19032k & .07953-.13873k
 \end{array}
\]
For \(k\le.24\), \(u_1>0\), so (R5) alone gives the claim, including strictness unless \(k=T=0\).

Throughout \(.24\le k\le.41\) we have \(f_1>0\), \(u_2>0\), and
\[
 H(k)=f_1(k)u_2(k)-f_2(k)u_1(k)>0 .
\]
For this last check it suffices to use each endpoint row. In ascending order the coefficients of the two cubics are
\[
 \begin{array}{c|rrrr}
 .06 &.075739&-.406922&.5137855&.092808\\
 .067&.082592&-.4376936&.5462591&.1049065 .
 \end{array}
\]
Both are convex for \(k\ge0\). At \(k=.36\) the values exceed \(.00015,.0006\) respectively and the absolute derivatives are below \(.001,.004\). The tangent bounds prove positivity since \(|k-.36|\le.12\). Now if \(u_1\ge0\) the first test works. Otherwise
\[
 u_2G_1-u_1G_2\ge z^2 H(k)>0,
\]
so at least one test works.

### The upper range

Let \(k\ge .41\). If \(p\ge.03\), then \(x\le.47\) and \(t\ge .03/.755>.0397\) in (R6). Thus \(x(1-\cos\eta_2)<1.84p^2\), giving
\[
 xb_2-AB\ge z^2-2.84p^2\ge z^2(1-2.84(.59)^2)>0 .
\]
Moreover \(L-v_2\ge .5773(.245511)/.47-.34+1.39(.03)>0\).

Finally if \(p\le .03\), (R6) gives \(x(1-\cos\eta_2)<2.2p^2\), and
\[
 x(L-v_2)>.141-(.5-p)(.34-1.39p)\ge -.029+.98p .
\]
If this last lower bound is nonnegative we already have \(G_2\ge .0036-3.2p^2>0\). Otherwise (R4) gives
\[
 G_2\ge .0036-3.2p^2+8p(-.029+.98p)
       =.0036-.232p+4.64p^2\ge .0007>0 .
\]
This proves (R3), with strictness outside the required geometry.

## Why six individual tests are necessary for the area and its equality case

Here I consider the unrestricted link budget, \(B=w\), and **individual directly placed paths**, so prescribing both hands costs two tests unless a direct motion identifies them. A finite family forces both conclusions if every parallelogram covering it has area at least \(AB/h\) and equality implies the precise geometry from Theorem 14. The following lower count applies even if the finite family is allowed arbitrary rectifiable paths without any symmetry condition.

**Claim.** Such a family has at least six individual paths. Moreover at least four are critical paths of breadth strictly below \(B\), two for each handedness of the optimum. At least one path has breadth \(B\), and at least one further path is strictly subcritical at **both** optimal parallelograms. With (R3) and the segment-free large-angle lemma this gives the exact forcing number for the area together with uniqueness. The argument below does not give the same lower count for forcing the value alone without uniqueness.

Use the [unequal-strip classification and minimum-width lemma](rhombus.md) at the endpoint \(B=b_*\). In the frame where the narrow and wide normals are \(u=(1/2,h),v=(1/2,-h)\), every critical path other than a maximum-breadth path is either \(C(B,q)\) with \(\kappa A\le q<2B\), \(\kappa=4/\sqrt3-2\), or the split endpoint with \(q=2B\), a single horizontal link of length \(2B\) between two \(v\)-links whose lengths sum to \(A-B\). This interchanges the wide and narrow frame used in that review by reflection. Reflection permutes these two handed families without any common member. For three directions the two unequal outer masses must be interchanged, impossible by rotation of the tangent set. For two directions the two masses \(2B,A-B\) must be interchanged. Reversal is already absorbed by a half-turn as far as tangent masses are concerned.

**A breadth test is necessary.** Otherwise every member of a finite list has breadth at most \(B-\epsilon\) for some common small \(\epsilon>0\). The placement proof at angle \(\pi/3\) uses only this individual width hypothesis and \(B-\epsilon>2/5\). Thus strips of widths \(B-\epsilon,A+\epsilon\) suffice, at strictly smaller area.

Every breadth-\(B\) path has diameter strictly below \(A\). To see this use the unrelaxed diameter bound of [Theorem 14](../strips/parallelogram.md), with endpoint displacement horizontal, vertical range \(V\ge B\) and absolute vertical chord displacement \(Y\le V\). Equality at diameter \(A\) would require \(V=B\) and \(Y=V\), since the endpoint bound \(1-4V^2\) is strictly below \((1-V)^2\) for \(V>2/5\) and the quadratic in \(Y\) is strictly convex. The diameter subarc has length at least \(A\) and its complement at least \(Y=B\). Both must be equalities. The diameter subarc is straight, and both complementary pieces have vertical tangents almost everywhere. Perpendicular to the diameter the total projection variation is then at most \(B\sqrt{A^2-B^2}/A<B\), a contradiction. Thus a breadth-\(B\) member allows a fixed strict margin in the wide strip while the narrow strip stays at \(B\), at any line separation.

**Two nonbreadth critical members are needed in each hand.** Work at one optimum and keep its narrow width \(B\) fixed. If every nonbreadth path is strict, the wide strip can be narrowed. If just one nonbreadth path is critical, vary \(\delta=\pi/3+s\) on both sides of the optimum. In its displayed frame keep the narrow normal fixed at \(u\) and rotate the wide normal to angle \(-\pi/3+s\). Its required width there, for either of the displayed orders, is
\[
 y(s)=A\cos s+h q\sin s .
\]
Indeed near zero the positive projections in that normal are exactly from the horizontal and \(v\) links, which form a single interval in the cup and the whole path in the split case. Their total exceeds the negative variation. All other members still fit, by strictness or the diameter argument and finiteness. Now
\[
 y(s)-A\sin(\pi/3+s)/h=(h q-A/\sqrt3)\sin s .
\]
If the coefficient is nonzero, one sign of \(s\) decreases area. If it is zero, a continuum of inequivalent optimizers results. Both contradict the forcing hypotheses. The two handed critical families are disjoint, giving four distinct nonbreadth members.

**Even the entire critical family fits a smaller rhombus.** This forces one additional member. Take \(E=1/20\), normal line separation \(\delta=\pi/3-2E\) and equal widths \(239/500\). Its area is strictly below \(AB/h\), since
\[
 \sin\delta/h=\cos(1/10)-\sin(1/10)/\sqrt3>.937,
 \qquad AB>.2455,\qquad (239/500)^2<.937(.2455).
\]

First, every maximum-breadth path has both widths \(B\) at inclinations \(\pm(\pi/6-E)\) in the frame of its displacement. Indeed the integrated estimate of the minimum-width lemma is an equality for any such path. All its continuously varying positive variations on the two angular ranges there must equal the lower bound \(B\), so their actual widths also equal \(B\). The lemma's upper angle \(d_*\) lies between \(\pi/6\) and \(\pi/4\) by evaluating its defining equation at both ends. The lower angle is \(\arcsin(\sin d_*/2)<.4<\pi/6-E\), as required.

For the other critical paths write \(g=A-B\), \(d=h q\), \(C=\cos E\), \(S=\sin E\). Rotate the two normals to
\[
 \pi/3-(t-E),\qquad -\pi/3-(t+E),\qquad
 \tan t=\frac{g}{\tan E+2d},\quad 0<t<\pi/2.
\]
Their line separation is the required \(\delta\). Since \(.12\le g<.134\) and \(.149< (2-\sqrt3)A\le d\le\sqrt3 B<.763\), one has \(E<t<.39\) and \(t+E<\pi/6\). Consequently the positive variations are
\[
 B\cos(t-E)+d\sin(t-E),\qquad
 A\cos(t+E)-d\sin(t+E).
\]
The negative variations do not exceed \(A/2\) and \(B\) respectively, by projecting the opposite exterior links. The positive variations are equal by the definition of \(t\), and their sum simplifies to
\[
 \frac{\cos t}{C}-\frac{gS}{\sin t}
 \le\frac{1-\tfrac32(gSC)^{2/3}}{C}<2(239/500).
\]
For the first inequality use \(\cos t\le1-\sin^2t/2\) and \(u^2/2+v/u\ge 3v^{2/3}/2\) for positive \(u,v\). For the strict comparison use \(C\ge.99875, S>.0499\) and \(gSC>.18^3\). Thus both one-sided variations in both directions are below the proposed strip width. These calculations are unchanged for the split endpoint. The rhombus admits both hands by its reflection symmetry.

This one smaller rhombus covers **all** critical paths of either optimum, so the list of breadth and critical witnesses alone cannot force area. The extra strictly subcritical path brings the count to six. The breadth plateau argument here is for the unrestricted problem. No finite-budget lower count is inferred from that step.

## Closing the six-member result against the new notes

After developing the reduction and lower count above I read [four.md](../strips/four.md) and [contact.md](../strips/contact.md). The former supplies the missing large-angle lemma, and the latter independently reaches the same lower count. Thus my combined conclusion is unconditional within these arguments. For the unrestricted direct problem among parallelograms, the smallest number of individual tests forcing **both** area and optimizer geometry is exactly six. A concrete list consists of one maximum-breadth path,
\[
 C(B,.28/h),\quad \overline{C(B,.28/h)},\quad C(1/2,.34/h),\quad
 C(B,2B),\quad\overline{C(B,2B)}.
\]
A bar denotes reflection of the test itself. For \(B=w_n\) the same six-member list with an appropriate breadth witness still proves the upper count for the finite-budget version. The matching lower count here uses the unrestricted breadth lemma.

I checked the segment-free larger-angle section of four.md separately. The bound \(x<.534\) follows by squaring. At \(\eta=.15\), \(.433(1-.15^2/2)+.75(.15-.15^3/6)>.534\). At \(\eta=.10\) the same expression with that argument exceeds \(.505\). The two right endpoints admit the stated lower bounds because \(.933(1-s^2/2)-.867(.134)s\) exceeds \(.66,.60\) at \(s=.63,.68\) respectively. On the left, \(v_0-b_0/\sqrt3\ge(.75-.567/1.732)(1-.15^2/2)>.41\). The derivative in (4) is negative from \(.10\) to \(.15\), since \(.8(.2-.2^3/6)>.104\). The endpoint bound on the deficit exceeds \(-.006\). The increased sine forced by \(x>.505\) implies \(e>.055\) as claimed, and \(.5(.41)(.054)>.006/h\). These are exact rational comparisons. Thus the large-angle step requires no segment.

The critical-path and perturbation arguments in contact.md agree with my independent derivation. Either smaller rhombus suffices. In its alternative cubic comparison the substitution \(u=D+1/64\) gives \((.014+.03/64-.03u)u^2\), whose maximum is \(4(.014+.03/64)^3/(27(.03)^2)<.236(.06)^2\). In the broadest-path argument \(d_0<\pi/4\) gives \(a_0<\arcsin(\sqrt2/4)<\pi/8\), so the stated two inclinations really are on the plateau. My count and (R3) were derived independently of the proof in contact.md. The closer rational comparisons of (R3) have been checked by hand here but merit their own fresh review.

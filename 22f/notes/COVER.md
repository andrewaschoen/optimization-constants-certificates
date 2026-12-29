# A five-variable interval proof attempt at length 2

This file specifies the coverage calculation and its proof obligations. No conclusion about the full domain follows from any sample or incomplete subdivision.

## 1. Domain

Normalize width to one. If a smooth knotted example has \(L\le 2\), [NONATTAINMENT](NONATTAINMENT.md) gives one strictly shorter than 2. Narrow it about its center, preserving the knot by the isotopy through narrower strips, and rescale to obtain a positive trim with \(L=2\). Use [RULINGS](RULINGS.md) and [LOWER185 §§1–2](LOWER185.md). In particular the trimmed band has a disjoint ruling foliation, and a coplanar perpendicular pair
\[
 A=(-x,0),\quad B=(y,0),\quad C=(0,H),\quad D=(0,v),\quad H=K+v,\quad K=\sqrt{1+\beta^2}.
\]
Their plane is our projection plane. Let \(t\) be the overhang of \(AB\), \(a=\sqrt{1+t^2}=x+y,\ h=2-t\). Upper lengths \(AC,CB\) are \(p,q=(2+t)/2\pm\delta\), lower lengths \(BD,DA\) are \(l,l_-=h/2\pm(\delta+\beta)\), and \(x,y=a/2\pm\omega\). Put \(r=p-t\). Reflect the labels if needed so the **maximum projected ordinate of the entire lower arc is attained on \(BD\)**. In particular no sign constraint on \(\delta,\omega,\beta\) is imposed. A reflected tuple used internally to compute the left contribution need not have this maximum on the right.

The variables are
\[
 t,\quad f=(2+t)\delta-a\omega,\quad j=(2-t)\delta+a\omega,\quad\beta,\quad v .
\]
Thus \(4\delta=f+j,\ 4a\omega=(2+t)j-(2-t)f\). Let \(E=H^2-1=\beta^2+v(2K+v)\), \(C_0=\delta^2-\omega^2-E\). The following four quantities are nonnegative by the chord and developed diagonal inequalities:
\[
\begin{array}{ll}
 F=p^2-x^2-H^2=t-.25+C_0+f,&
 G=q^2-y^2-H^2=t-.25+C_0-f,\\
 J=1+r^2-y^2-H^2=.75-t+C_0+j,&
 J_-=1+(q-t)^2-x^2-H^2=.75-t+C_0-j.
\end{array}
\]
The diameter bound gives \(x,y\le .75\). From \(2+t\ge\sqrt{4H^2+a^2},\ h\ge a\) it follows that \(.25\le t\le.75,\ E\le t-.25\), so \(x,y>.28,\ |\omega|<.236\). The sum of the smaller upper and diagonal excess on each side is
\(.5+2C_0-\max\{|2t-1|,4|\delta|\}\ge0\). Hence
\(|\delta|\le (2-\sqrt3)/2<.134\), the large root being excluded by \(p,q\ge1\).
Moreover
\(\omega^2+|h\delta+a\omega|\ge\delta^2\): for \(|\omega|\ge|\delta|\) immediate, otherwise use \(h\ge a>|\delta|+|\omega|\). Thus \(E\le .75-t\) as well. It follows that
\[
 |f|,|j|<.54,\quad |\beta|\le .5,\qquad 0\le v\le\sqrt{1.25}-1<.13 .
\]
The small slack in each non-dyadic initial endpoint exceeds the binary64 conversion error. Endpoints with \(v=0\) are included for convenience. Each tested box only needs to exclude actual knotted data. The argument never assumes that a degenerate tuple realizes a strip.

In data.h, 'set' repeatedly intersects the above ranges and inequalities, including \(l\ge\sqrt{y^2+v^2},\ l_-\ge\sqrt{x^2+v^2}\). The identity \(r=h/2+\delta\) identifies 'r' with \(b_0\) of [DUAL](DUAL.md). Flipping interchanges \(F,G\) and \(J,J_-\), and negates \(f,j,\delta,\omega,\beta\). All subsequent inequalities are tested with the resulting enclosures. The only trimming of a box before subdividing it is by intersections with these necessary conditions.

## 2. Polar test

For a trial point \(O=(u,r_O)\), the determinant tests in polar.h put \(O\) strictly inside triangle \(ABC\), above \(D\), with positive spacings along \(A,D,B,C\). For side lengths \(l_-,l,\max(p,\sqrt{1+(q-t)^2}),\max(q,\sqrt{1+(p-t)^2})\), require all four strict sums-of-radii inequalities. Apply [POLAR (P)](POLAR.md) using \(AB\) and the two diagonals as cuts. If \(d\) is the tested length, \(R,S\) the radii, put \(f_i=(\pi-\Phi_i)/2\). Then
\[
 \sin f_i=\sqrt{(R+S-d)(R+S+d)/(4RS)}.
\]
For each of the three full spacings \(\theta_i\) the sufficient inequality is \(\sum f_i>\pi-\theta_i\), with the tested side allowed to use its own actual boundary length instead of the maximum. This is the expression in (P) since the four positive spacings sum to \(2\pi\). A lower bound on each sine clipped to \([0,1]\) gives a lower angle in \([0,\pi/2]\). Form the unit complex numbers for **half** these lower angles by two square roots and division. The real part of the product must be strictly smaller than \(\sin(\theta_i/2)=\sqrt{(1-\cos\theta_i)/2}\). This is sufficient since the sum of four half angles is at most \(\pi\). The non-interval trigonometric search in 'findpolar' only selects trial points. All three tests are redone using interval arithmetic.

## 3. Vertical test

Use [vertical variation](../../independent/vertical-variation.md), [VARIATION](VARIATION.md), [its review](VARIATION-REVIEW.md) and [DUAL](DUAL.md). Slopes \(m,n\in(0,1]\) are exact dyadic numbers. For \(m\le .577\) the ordinary angular test suffices; the binary literal is strictly below \(1/\sqrt3\). Otherwise let \(\lambda=\arctan(1/m)\) and let \(\theta\) be the spacing on \(AC\) at an allowed origin \((u,z)\), \(z\) just above the maximum height \(Z\) on the base. The strict supports put it strictly inside \(ABC\), outside the upper ellipses, with \(\theta\ge\lambda\). If \(\theta+2\lambda\ge\pi\) use POLAR directly. Otherwise \(\theta<\pi/2\) and \(u>0\) since the dot product is \(u(x+u)-z(H-z)>0\). Thus the two radii have product at least \(x(H-z)\), and \(\sin(\theta+\lambda)\ge\sin\lambda\). By POLAR §3 it suffices to have
\[
 F(1+m^2)<4x(H-Z).
\]
Use \(G,y,n\) on the right arc. Both tests use an upper bound for \(Z\) on \(BD\). The auxiliary reflected data used for the second test do not change the location of the maximum.

The coarse price bound 'price' is obtained by maximizing
\[
 V_R-l+k c\le\sqrt{l^2-c^2}-l+kc,\qquad c=2Z-v,
\]
with an upper bound on \(c\), using monotonicity in \(l\) and truncating \(c\) at \(kl/\sqrt{1+k^2}\). For the height cap use VARIATION §3 and the elementary vertical variation estimate, taking their minimum:
\[
 Z\le v+\frac{J/2+\beta_+(l-v)}{K+|\beta|},\qquad
 2Z-v\le\sqrt{l^2-y^2}.
\]
Indeed at the peak at label \(r_*\), the decreasing deficit \(V(r_*)\le J/2\) is at least \(K(Z-v)-\beta(l-r_*)\), with \(r_*\ge Z,\ l-r_*\ge Z-v\). In 'maxPrice' split at arbitrary trial \(z>v\). Use the coarse bound clipped to \(Z\le z\) and the better of the coarse and VARIATION §5 prices above \(z\). For \(Z\ge z\), the lower bound \(V_0\) from §5 and \(U V\le F/4\) force
\[
 X_{\rm peak}\ge X_0=y+(tz-F/(4V_0))/a,\qquad
 r_*\le l-\sqrt{(X_0)_+^2+(z-v)^2}
\]
when \(V_0>0\). If the last upper bound is below \(z\) this branch is empty. Otherwise for \(0\le b\le k\), use the two prices \(k+b,k-b\) on the pieces separated by the peak. With \(g_b=\sqrt{1+b^2}\) this gives the bound
\[
 (g_{k-b}-1)l+(g_{k+b}-g_{k-b})r_*-bv
\]
on \(V_R-l+kc\).

For the rest write \(D_a,D_g\) for the arc and diagonal losses of DUAL, and retain all notation there. Initially \(\mathcal L\le\max(D_a,D_g)\) on each side. If a better estimate is sought, it suffices to handle \(\Pi\) above the **upper** bound on \(D_a\); the other range costs at most this bound, with nonnegative low penalty and the coarse or refined price already applied on the high side. To see that one need only search \(e<a\), use either [VARIATION-REVIEW §2](VARIATION-REVIEW.md) or the independent check in the constructor of 'Cut' using [NEXTPOLAR §1](NEXTPOLAR.md). In the latter check, any \(e\ge a\) gives \(w\ge d\), \(U\le F/(2d)\), but \(U\ge (aH/(H+my)+(t+\mu r)/R)a-\mu J/2\). If the check does not give a strict contradiction, revert to the initial estimate.

For a half-interval \(\Pi\ge P\) use lower bounds for \(e=(\Pi-mH+y)/2\) and \(W=Rw=(\Pi+mH-y)/2\), the first clipped at zero. Then
\[
 Q^2=F(a-e)/W+R^2 F^2/(4W^2)
\]
is bounded above by substituting these lower bounds. An insufficiently positive \(W\) disables exclusion. Function 'q' discards a range only for \(e>a\) or if the lower bound in DUAL (2) with \(s=e/R,\ V=0\) exceeds that upper bound on \(Q\). Thus 'bound' can reduce the upper bound on \(\Pi\) by bisection, keeping the larger of the new effective bound and the arc bound.

In 'bounds', \(s_0\le s\le s_1\) come directly from (2). A lower bound \(\gamma_0\) on \((a-e)/W\) can be increased by a lower bound on \(FR^2 u_0/(2W^2 Q)\) with \(u_0\ge0\) a lower bound on \(U\), by VARIATION-REVIEW (H). If the denominator is too small the improvement is omitted. Thus
\[
 V\le\min\{J/2,(Q-c_0-(t+\mu r)s_0)/(\mu+\gamma_0)\}.
\]
The ordinate bounds are from \(U-V\le Q\), \(U+(t/r)V\le Q+(t/r-\gamma_0)_+ V_{\max}\), and \(K(Y-v)\le V+\beta_+(l-s)\) from the distance to \(D\). If infeasible, discard. On the low side partition the remaining range and subtract at least \((v-2Y_{\max})^2/(2l)\) when \(Y_{\max}<0\), from \(1-\sqrt{1-x}\ge x/2\). On the high side use DUAL §§2–3 over the remaining range with forced minimum \(M\). The two possible time orders are individually excluded; failure of either test calls for subdivision or abandons that trial. The directions \((\alpha,\eta)\) in (3) are binary64 pairs in the unit disk as checked by assertions, and \((0,1)\). The same directions are used in both tests. Empty ranges close only by a necessary inequality. Additional early returns for insufficient margin are failures to certify by that trial.

## 4. Staggered and bent tests

These are the two tests of [STEP §§2–5](STEP.md) as justified by [STEP-REVIEW](STEP-REVIEW.md), using the diagonal as left crosscut. Choose a binary \(w\) strictly larger than \((h-a)/2\), and require \(w<x\). In the straight version the tangent of the trial width is \((N-n)/(1+nN)\), and in (3) use \(H^2/4\) to bound the maximum. The optional finite split of \([0,w]\) uses the bound of STEP §4. In the bent version both extra margins \(d_L,d_R\) are evaluated by rationalizing.

In either case 'actual' tests the upper left arc with proposed threshold \(S\) first by the arc ellipse and then by STEP §3. Write \(T=H+nx,\ B=1+(p+\beta)^2-x^2-v^2\). The affine lower bounds simplify to
\[
 B_*(u)=a(2H(x-S)-nF)/T+2(anp/T-t)u,\quad
 D_*(u)=B+(2xK(x-S)-(nx+v)F)/T-2(\beta+Kp/T)u.
\]
Intersect the allowed interval for \(u\ge0\) with \(B_*\le J,\ D_*\le B\), using lower bounds on both coefficients after subtracting the respective right hand side. Small divisors can be skipped. If the entire lower line has positive value the interval is empty. For the remaining interval apply the product and positivity tests at both of its enclosing endpoints, using log concavity on the intervening segment.

## 5. Arithmetic and termination

The intended execution uses IEEE binary64 round-to-nearest, elementary operations and correctly rounded square root, with fast math and contraction off. Arithmetic used to select parameters, subdivisions and witnesses is immaterial provided the resulting binary values pass the tests. Guards enforce assertions enabled, expected precision, finite bounded elementary endpoints and round-to-nearest. Binary64 numbers passed as witness coordinates or planar slopes are interpreted as exact reals equal to those binary rationals. Sums, differences and halves of the small prescribed dyadic slopes are exact. Interval endpoints are inflated after each elementary operation by adding or subtracting \((1+|x|)2^{-44}\), far above the one-step rounding error even allowing rounding of the inflation itself. For example a nearest rounded result \(x\) differs from the real value by at most \(2^{-52}(1+|x|)\). The computed inflation before final addition or subtraction is at least \((1+|x|)2^{-45}\), and the final rounding loses less than \(2^{-51}(1+|x|)\). Zero clipping in squares is exact. The square root primitive evaluates the nonnegative part, which loses no feasible value whenever the mathematical quantity is nonnegative. No interval claim depends on the quality of a library trigonometric function.

The initial \(t\) slices are closed with shared binary endpoints covering \([.25,.75]\). On each live box 'set' can certify inconsistency. Otherwise a successful test excludes all knotted tuples in the box. On failure split the contracted box at an interior binary value on one axis; the two closed child boxes cover it. A budget or depth cutoff leads to OPEN, never to CLEAR. A complete finite binary tree also checks that the node count is twice the terminal count minus one. Test numbers in the leaf histogram are those in main.cpp, beginning with 0 for data inconsistency. The program is a reproducible interval calculation. It has no proof-assistant formalization.

## 6. Additional leaf tests and complete record

The final sweep uses two further estimates.

- [SPLIT](SPLIT.md) evaluates both time orders with a joint height and ordinate cost. Its §3 gives a refined unconditional peak cost using the two maximum-time bounds of [VARIATION-REVIEW](VARIATION-REVIEW.md). These are in split.h, peak.h and the two priceFail calls in dual.h. The choice of representative low-side slope in fast.h ranks candidates by a heuristic. The proof uses only the selected slope's interval upper bound, conditional on its angular test having passed. Each high-side trial has its own checked angle. No interval is discarded for having an unfavorable score.
- [TENT](TENT.md) places the vertex locally and pays both horizontal penalties. In tent.h the trial corner is an arbitrary abscissa for (4). It is required to lie below \(y\) by a margin and to be positive. When the corner is unavailable or the tested nominal width lies beyond it, use just the global cap. The extra loss reduction on either side is clipped at \(1/8\), so 'verify' requires each nominal width at least \(1/16\). The allocation search is heuristic and the two interval inequalities in (1), both in (3), both width bounds and the strict lower width sum are all checked anew. For the brace in (3), the derivative test only sharpens an unconditional lower bound. The cap for (3) is the larger of the two caps from (4), verified below or equal to \(H/2\) before use. Neither of the local height tests assumes that the full base stays below the vertex.

**Record.** Job [249e5c0194c5](../results/249e5c0194c5/run.log) on the private mini, exit 0. The matching [source snapshot](../results/249e5c0194c5/mini-input/) is self-contained C++17. The command in [batch.sh](../results/249e5c0194c5/mini-input/batch.sh) builds with Apple clang and calls
~~~sh
"$TMPDIR/test" tree 64 0 64 1000000 25
~~~
The last two arguments are limits on nodes and CPU seconds per slice. They can be increased for a slower system. Keep the assertions, round-to-nearest and compiler flags, including disabled contraction. Replaying this one sweep suffices. No diagnostic or narrower sweep need be assumed. All 64 slices returned CLEAR in 25.56 total CPU seconds. Node and leaf totals are 1,285,536 and 642,800. Leaf counts by code follow.

| Code | Reason | Leaves |
|---|---|---:|
|0|Incompatible T-data|3,788|
|1|Ordinary vertical test|18,664|
|2|Vertical test with equal-level ruling|4,761|
|3|Polar, first centers|169,854|
|4|Staggered or bent rays|91,880|
|5|Split variation, Fast dispatch|142,517|
|6|Polar, additional centers|6,792|
|7|Additional staggered or bent rays|12,990|
|8|Moving vertex with local heights|186,316|
|9|Polar, finer search|5,238|
|10–12|Deep search|0|

It follows, subject to the listed geometric lemmas and arithmetic model, that **every smooth embedded width-one flat Möbius strip with knotted boundary has length strictly greater than 2**. This yields 2 as a lower bound on the infimum. The same calculation gives no optimality or attainment conclusion on its own.

## 7. Review status

This is a model-generated, computer-assisted proof. Independent model reviews covered [parameter, angular, STEP, polar and subdivision logic](BOX-REVIEW.md), [the scalar dual and interval exclusions](DUAL-REVIEW.md), [SPLIT and the accelerated dispatch](SPLIT-REVIEW.md), and [the moving vertex and clipped penalty](TENT-REVIEW.md). The last review used the live cover source, verified identical to the final archived source. Earlier reviews used the intermediate archives, with relevant changes inspected in the later reviews. In particular two assertion risks discovered in the diagnostic version had already been guarded before the first subdivision run. The reviews are by source and mathematical inspection. They do not constitute a second implementation or a human review.

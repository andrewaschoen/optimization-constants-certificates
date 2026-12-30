# Problem 22b. A stronger lower bound from rectangular grids

For every nontrivial knot \(K\), the unit-radius ropelength satisfies
\[
R(K)\ \ge\ \frac{2121064200658120590739097}{1164193319461383226880000}\,\alpha(K).
\]
This uses the cited rectangular-grid reduction and the estimates below. Since \(\alpha(K)\ge c(K)+2\) for nontrivial alternating knots, the same exact rational is a lower bound for \(b_*\), including in the limit of large crossing number. It exceeds **1.8219175159**, an increase of more than **0.0008575159** over 1.82106.

The arithmetic certificate passed using exact rationals and integer square roots. The analytical proof inherits the unrefereed grid-to-open-book reduction. The resulting bound remains a proposed starred bound pending independent review. [Prior submission and certificate](https://github.com/teorth/optimizationproblems/pull/1667) · [Rectangular-grid reduction at pinned revision](https://github.com/andrewaschoen/alternating-ropelength-22b/blob/1040b829ad4c3ffb90f80dd906f83b4e5f72b52c/source/note.tex)

## Replay

From the lane directory, run the following with Python 3.

~~~sh
nice -n 19 python3 -I -B verify.py
~~~

The verifier uses one process and the Python standard library. Its inputs are the rational constants in the script. Numerical optimization supplied the candidate weights. The replay certifies the rounded weights independently of the optimizer.

| Replay item | Result |
|---|---|
| Angular cover | 1,252 accepted intervals, maximum bisection depth 10 |
| Upper bound for the switch escape test | 3.999982030, strictly below 4 |
| Smallest extra volume debit per side | \(101/250\) |
| Upper bound for the integrated partner kernel | \(21223367/125000000\) |
| Wider grid control | Rejected at the switch escape inequality |
| Excess central debit control | Rejected by the late-exit integral |
| Uniform 10% decrease in the kernel weights | Rejected near the exact-contact endpoint |
| Claim of \(b_*>1.823\) from this certificate | Rejected by rational comparison |

## 1. Thick curves and inherited page counting

Write \(\gamma\) for an analytic unit-speed representative of length \(L\) and thickness at least 1. Write \(T_q\) for the tangent at \(q\) and \(d_\gamma\) for the shorter arclength separation. The normal tube has embedded open unit disks, \(|\gamma''|\le1\), and
\[
 |p-q|\ \ge\ 2\sin\left(\frac{\min(d_\gamma(p,q),\pi)}{2}\right).                 \tag{1}
\]
For a short arc this follows by projecting its tangent onto the middle tangent and integrating the cosine bound. A distance minimum among pairs with intrinsic separation at least \(\pi\) is either on the boundary, where the short-arc inequality applies, or a doubly critical chord, whose length is at least 2 by the thickness formula. Analytic representatives suffice. Periodic smoothing preserves knot type for small smoothing times and gives curvature at most \(1+o(1)\). A doubly critical chord of a smoothing spans intrinsic separation at least \(\pi-o(1)\), as seen by projection onto the initial tangent. The separation estimate and uniform convergence bound its length below by \(2-o(1)\). Rescaling and taking an infimum gives the result for ropelength. [Thickness formula](https://arxiv.org/abs/math/0103224) · [Smoothing and chord replacement](https://github.com/andrewaschoen/alternating-ropelength-22b/blob/1040b829ad4c3ffb90f80dd906f83b4e5f72b52c/source/note.tex)

Choose a Haar-random orthonormal frame \((X,Y,Z)\) and uniform independent shifts of an \(XY\)-grid. The local coordinates of a cell are \([0,a]\times[0,B]\), with
\[
 a=1.75295,\qquad B=1.92577,\qquad d=.539823,\qquad V=.335700,\qquad m=a/2 .
\]
Here \(V\) is the strip width in the switch proof. The verifier checks \(a^2+B^2/4<4\), \(d^2+B^2<4\) and \((a-d)^2+(B-V)^2<4\). By coarea and \(\mathbb E|T\cdot X|=\mathbb E|T\cdot Y|=1/2\), the original wall count \(h_0\) has expectation
\[
 \mathbb E h_0=L\left(\frac1{2a}+\frac1{2B}\right).                            \tag{2}
\]

Use Sections 1–5 of the pinned reduction. The specific hypotheses and resulting page-count statements used here are as follows.

1. Bisect each coarse cell at \(y=B/2\). A visit to a fine half is a *leg*. If distinct legs share a height in a half, original points there are within distance 2. Join them by a horizontal chord of their shorter source arc, of length less than \(\pi\) by (1). The chord is a section over its source arc in the embedded open normal tube, so replacements with disjoint source interiors preserve knot type. The join erases at least two fine crossings. The nonreturn argument uses \(L>4\pi\) and the fine diameter bound. It lets each leg be made weakly height-monotone by replacing excursions above its running minimum by horizontal chords. The resulting fine leg ranges in each half are disjoint.
2. A coarse *pass* can contain several legs. If original points on distinct passes at a common level are intrinsically closer than \(\pi\), join them by the chord of their shorter source arc. This chord crosses the middle wall once, continues the surviving legs at the same height and erases coarse crossings. Older chords inside its source interval are absorbed. Disjoint fine leg ranges and monotonicity persist. At termination, at most two distinct passes meet any level in a column. On a common interval they lie on single legs in opposite fixed halves. At every shared level, all pairs of original points from the two passes have intrinsic separation at least \(\pi\) and distance at least 2. Original endpoints are available at horizontal chord levels because these shared levels miss the middle wall.
3. A nested pair has the height range of its short pass strictly inside the range of its long pass. The short pass is a single leg with original coarse-wall crossings at both ends. When the sign of its \(x\)-order relative to the long partner changes, call the pair a *switch*. Otherwise the sign and the fine half fix a corner near which both ends of the short pass request placement. On an \(x\)-wall, requests are consistent because the fine half fixes the corner. On a \(y\)-wall, a crossing requested at opposite corners denies one request. Thus the number \(W\) of nested pairs with a denied request is bounded by the number of disagreeing crossings.
4. A small polygonal perturbation makes legs strictly monotone, preserving the relevant overlap ranges and wall heights. Slide the granted crossings into the quarter nearest the requested corner and sort by increasing height away from the corner. Repair each still-obstructing pair by cutting its long pass through an empty wall slot and back. The remaining ordinary passes lift in descending order of their minima. In the partial-overlap case their common interval is in opposite halves. In the nested case the long partner's high end is outside the short corner interval by the height sort. The upper part of the partner is isolated above the short pass in the unlifted core, where it can be straightened to miss the short pass's plan. Disjoint collar ramps preserve the crossings during lifts. The checkerboard contraction puts the flat arcs in two disks, with one track per crossing in their complementary annulus. Mapping the annulus to a latitude band gives one page per track. The two crossings of a cut slot give adjacent pages sharing the return's binding point. Merging their arcs in the empty sector costs one page per cut.

These operations give \(\alpha(K)\le h+S+W\), with \(h\) the surviving original count and \(S\) the number of switches. The following geometry proves \(h+S\le h_0\) at the stated grid parameters. [Local isotopies, ordering, disk construction and page accounting](https://github.com/andrewaschoen/alternating-ropelength-22b/blob/1040b829ad4c3ffb90f80dd906f83b4e5f72b52c/source/note.tex)

## 2. Switches and the wider grid

Every original pair at a shared level has \(|\Delta x|>d\), since \(d^2+B^2<4\). If both signs of the \(x\)-order occur, they occur at a common level. In fact the levels realizing each sign are closed by compactness and the uniform separation in \(x\), and their union is a connected interval. At that level one original point \(q\) lies between two original \(x\)-coordinates of the other pass. Its horizontal path contains a constituent chord \(AC\) straddling \(x_q\). Both of its original endpoints differ in \(x\) from \(q\) by more than \(d\) and less than \(a-d\).

Reflect \(y\) if needed so \(q\) is in the lower half. The endpoint distances to \(q\) and \((a-d)^2+(B-V)^2<4\) force both \(A\) and \(C\) into the upper strip \(B-V<y\le B\). Put \(v=|y_A-y_C|\le V\) and \(l=|x_A-x_C|\ge2d\). At \(x=x_q\) the chord line has \(y\)-coordinate \(y_c\le B-(d/a)v\), since both barycentric weights are at least \(d/a\). Its slope has normal projection factor \(c=l/\sqrt{l^2+v^2}\).

The source arc has length \(\Delta<\pi\), and \(|AC|^2\le a^2+v^2\). Projection along any unit direction perpendicular to the chord has equal endpoint values. At a nonzero maximum absolute excursion the corresponding tangent component vanishes. At arclength \(s\) from this extremum its absolute component is at most \(\sin s\) on the way to the nearer endpoint. Integration up to \(\Delta/2\) and (1) bound the perpendicular distance of every source point from the chord line by
\[
 w(v)=1-\sqrt{1-(a^2+v^2)/4}.
\]
Take an original source point \(P\) with \(x_P=x_q\). If \(P\) lies in the column, set \(z=z_P-z_q\). Then \(z^2+c^2(y_P-y_c)^2\le w(v)^2\). For \(y_P<y_q\) its squared distance to \(q\) is at most \(B^2/4+w(v)^2<4\). For \(y_P\ge y_q\), use \((y_P-y_q)^2\le y_P^2\) and the monotonicity in \(y_P\ge0\) of \(y_P^2-c^2(y_P-y_c)^2\) to obtain
\[
 |P-q|^2
 \le B^2+w(v)^2-c^2(B-y_c)^2
 \le B^2+w(v)^2-Kv^2,\qquad K=\frac{4d^4}{a^2(4d^2+V^2)} .
\]
The derivative of \(w(v)^2\) with respect to \(v^2\) is \(w(v)/(4(1-w(v)))\). Already at zero this exceeds \(K\). The last expression is therefore bounded above by \(B^2+w(V)^2-KV^2<4\).

The point \(q\) is outside the open source interval of \(AC\), and both endpoints have intrinsic distance at least \(\pi\) from \(q\). The connected source interval is consequently outside the open intrinsic \(\pi\)-neighborhood of \(q\). By (1), \(P\) must lie outside the column. At most one endpoint is on a coarse wall because the crossing heights are distinct. From an interior endpoint to \(P\) the source loses a coarse-wall crossing in its open interval. Distinct switches use distinct chords with disjoint source interiors. This yields
\[
 \alpha(K)\le h+S+W\le h_0+W.                                                \tag{3}
\]

## 3. Angular cost of a disagreement

At a disagreeing \(y\)-wall crossing \(q\) there are original partners at its height to both its left and its right. Its \(x\)-position is \(d+t\) or \(a-d-t\) where \(0\le t\le m-d\). Count the partners \(p\) toward the nearer side with \(d_\gamma(p,q)\ge\pi\), \(|\Delta x|\le d+t\) and \(|\Delta y|\le B\). Write
\[
 D=|p-q|=2+u,\quad n=(p-q)/D,\quad e=1-(T_p\cdot T_q)^2,\quad
 \tau=T_q\cdot n,\quad h_D=\sqrt{D^2-B^2}.
\]
Only \(0\le u\le .116\) matters. For each allowed sign of \(\Delta y\) with \(\Delta x\) toward the nearer side, the angle element is \(dx/y\) with \(x=|\Delta x|\in[h_D,d+t]\) and \(y=\sqrt{D^2-x^2}\).

Move signed arclength \(s\) from \(q\) with the sign of \(\tau\). The squared distance to \(p\) is at least \(4-s^2\) by (1) and the intrinsic triangle inequality. The unit-speed displacement bound and the tangent Lipschitz estimate bound it above by \(D^2-2sD\tau+(1+D)s^2\). Taking \(|s|=\sqrt u\), with a limit at \(u=0\), gives
\[
 \tau^2\le M(u)=u(D+2)^2/D^2.                                                 \tag{4}
\]

Let \(J\) be the equatorial average of \(|T_p\cdot Z|\,|T_q\cdot Y|\) over \(Z\perp n\) with the planar components of \(n\) fixed. Set
\[
 b_e=(1-e)/\pi+e/2,\quad c_e=(1+e)/\pi-e/2,\quad t_q=\tau^2,\quad
 A_0=|\tau|y/D,\quad B_0=\sqrt{1-t_q}\,x/D.
\]
In \(n^\perp\) take the first axis along the projection of \(T_q\). The squared second component \(\rho\) of \(T_p\) satisfies \(\rho\le e\), since that axis is perpendicular to \(T_q\). Write \(Z=(\cos\beta,\sin\beta)\) there. Averaging opposite \(Z\) replaces \(|T_q\cdot Y|\) by \(\max(A_0,B_0|\sin\beta|)\). If \(A_0\ge B_0\), then \(J/y\le 2\sqrt{t_q}/(\pi D)\). Otherwise let \(\xi=(A_0/B_0)^2\). The quadrant average gives
\[
 J/B_0\le H(\xi)=\frac{2}{\pi}\int_0^{\pi/2}
 \max(\sqrt{1-\rho}\cos\beta,\sqrt\rho\sin\beta)\,
 \max(\sqrt{\xi},\sin\beta)\,d\beta .
\]
The derivative \(\pi H'(\xi)\) averages the nondecreasing function \(\max(\sqrt{1-\rho},\sqrt\rho\,z/\sqrt{1-z^2})\) on \([0,\sqrt\xi]\). Thus \(H\) is convex. Its endpoints are \(H(1)=2/\pi\) and
\[
 H(0)=\frac{\sqrt{1-\rho}+\sqrt\rho\arcsin\sqrt\rho}{\pi}\le b_e .
\]
The last expression is increasing and convex in \(\rho\), as seen from its derivative \(\arcsin\sqrt\rho/(2\pi\sqrt\rho)\). Its endpoint chord gives the inequality. The secant bound \(H\le b_e+c_e\xi\) on \(A_0\le B_0\) yields
\[
 J/y\le g_e(t_q,x,D)=\frac1D\left(
 b_e\,\frac{x}{y}\sqrt{1-t_q}
 +c_e\,\frac{y}{x}\frac{t_q}{\sqrt{1-t_q}}\right).
\]
Here \(g_e\) is convex in \(t_q\) when \(c_e(y/x)^2\ge b_e/4\). Its second derivative has a positive term with factor \(1-t_q/4\) and a negative term with factor \(1-t_q\), after using the common denominator. The two endpoint checks in the verifier establish the condition for \(0\le e\le1\) and \(x\le m\).

Write \(z_D=D\sqrt{M(u)}\) and \(f_{\rm flat}=2\sqrt{M(u)}/(\pi D)\). The branch changes at \(t_q=x^2/D^2\), where \(g_e\) agrees with the flat bound evaluated at that \(t_q\). Thus we can use the upper bound \(F_e=\max(g_e(0,x,D),g_e(M(u),x,D))\) when \(x>z_D\), and \(F_e=\max(g_e(0,x,D),f_{\rm flat})\) when \(x<z_D\). At equality take the maximum of all three. Each candidate is convex in \(x\) by convexity of \(x/y\) and \(y/x\) on this range. Each is affine in \(e\), so \(F_e\) is convex in \(e\).

For averaging, the \(y\)-shift contributes \(|T_q\cdot Y|/B\) by coarea and the \(x\)-shift contributes \(dt/a\) for each of its two choices. Equatorial coarea contributes \(|T_p\cdot Z|/(2D)\) per unit length of \(p\). Indeed the area Jacobian for \((p,\beta)\mapsto Z\in n^\perp\cap S^2\) is \(|T_p\cdot Z|/D\), by differentiating \(n\cdot Z=0\). Dividing by \(4\pi\) and integrating the equatorial angle gives the factor \(1/(2D)\). The remaining planar angle is uniform on \(2\pi\), with two allowed intervals for the two signs of \(\Delta y\). Integrating in \(t\) first produces the triangular weight \(m-x\). Set
\[
 A_e(u)=\frac{2}{D}\,2\int_{h_D}^m (m-x)F_e(x,D)\,dx
\]
when \(h_D<m\), and zero otherwise. The factors give
\[
 \mathbb E W\le \frac1{4\pi aB}\int_\gamma
 \int_{\substack{d_\gamma(p,q)\ge\pi\\0\le u\le .116}} A_e(u)\,dp\,dq .        \tag{5}
\]
The pair count is defined by necessary conditions on the original curve, so the expectation needs no measurable choice of reductions. [Prior angular and coarea derivation](https://github.com/andrewaschoen/optimization-constants-certificates/blob/917ca595a831d340be58dbabdc8822931bb92750/22b/source/note.tex)

## 4. Ellipsoid moments and the extra local debit

Fix a source point \(q\), a threshold \(\mathcal T>4\) and anisotropy \(k>0\). Put
\[
 A=I+kT_qT_q^\top,\quad \lambda=1+k,\quad
 P(s)=(\gamma(s)-q)^\top A(\gamma(s)-q),\quad C=1+k/2.
\]
The spatial integral of \((\mathcal T+C-x^\top Ax)_+/\pi\) is \(\frac8{15}(\mathcal T+C)^{5/2}/\sqrt\lambda\), by a linear change of variables and radial integration. Restrict it to the disjoint normal disks at bases where \(P<\mathcal T\), and drop the positive part on those disks. The normal Jacobian is \(1-\gamma''\cdot v\ge0\), with disk second moment \((I-TT^\top)/4\). Integrating the quadratic gives
\[
 \int_{P<\mathcal T}\left(\mathcal T-P+\frac{k e}{4}+\frac{P''}{4}\right)ds
 \le \frac8{15}\frac{(\mathcal T+C)^{5/2}}{\sqrt\lambda}.                    \tag{6}
\]
Specifically, the linear term in \(v\) times the Jacobian adds \((\gamma-q)^\top A\gamma''/2\), and \(P''=2T^\top A T+2(\gamma-q)^\top A\gamma''\). The integral of \(P''\) is the sum of the nonnegative outward derivatives at the sublevel endpoints. Each transversal exit followed in either direction contributes its outward derivative once.

In each direction from \(q\), use positive arclength \(s\). Put \(s_0=\sqrt{\mathcal T/\lambda}\), \(s_1=s_0+\delta\) and \(\delta=.34\). The verifier checks \(1<s_0<s_1<\pi\). Define \(f(s)=\sqrt{P(s)}\) and \(g(s)=s-f(s)/\sqrt\lambda\). The speed bound gives \(0\le g'\le2\), with \(g(0)=g'(0+)=0\). The Hessian term when differentiating \(f\) twice is nonnegative. Put \(b=A(\gamma-q)/(f\sqrt\lambda)\). Then \(|b|\le1\), \(b\cdot T=1-g'\), and the other term in \(f''/\sqrt\lambda\) is \(b\cdot\gamma''\). Since \(\gamma''\perp T\) and \(|\gamma''|\le1\), we get \(g''\le\sqrt{2g'-(g')^2}\le\sqrt{2g'}\). Integrating the derivative bound for \(\sqrt{g'+\epsilon}\) and taking \(\epsilon\downarrow0\) yields
\(\sqrt{g'(s-j)}\ge(\sqrt{g'(s)}-j/\sqrt2)_+\) for \(0\le j\le s\). The choice \(j=s\) shows that the support of the lower bound lies within this interval. Integrating its square gives
\[
 g(s)\ge\frac{\sqrt2}{3}g'(s)^{3/2},\qquad
 \frac{d}{ds}g(s)^{1/3}\le6^{-1/3}.                                         \tag{7}
\]
The integrated cube-root bound across zeros follows by continuity or regularization.

On each \([0,s_0]\) the standard debit is \(\int_0^{s_0}(\mathcal T-\lambda s^2)ds=2\mathcal T^{3/2}/(3\sqrt\lambda)\). Deduct an additional \(\eta\) using both cases below.

- If there is a first exit at \(s_E\le s_1\), then \(g(s_E)=s_E-s_0\le\delta\). By (7), \(g'(s_E)^3\le9\delta^2/2\). The exit is transversal and contributes
  \[
  P'(s_E)/4\ge\frac{\sqrt{\mathcal T\lambda}}2
         \left(1-(9\delta^2/2)^{1/3}\right).
  \]
  This is a term of the total outward derivative sum in (6).
- If there is no exit by \(s_1\), then \(g(s_1)\ge\delta\). With \(x=s-s_0\), (7) gives
  \[
  g(s)\ge G(x)=\left(\delta^{1/3}-(\delta-x)/6^{1/3}\right)_+^3.
  \]
  For \(-1\le x\le0\) the excess over the standard debit density is at least \(\lambda G(x)(2(s_0+x)-G(x))\), using \(0\le g(s)\le s\). For \(0\le x\le\delta\) the density is at least \(\lambda(G(x)-x)_+(2s_0+x-G(x))\). The positive part is valid since the interval remains inside the sublevel. All these points have intrinsic distance less than \(\pi\) from \(q\). The verifier lower-bounds these two integrals on intervals of length \(1/1000\).

Take \(\eta\) for each kernel as the smaller of the two certified gains rounded down to a multiple of \(1/1000\). The two directions from \(q\) have disjoint excluded initial arcs. They can be debited independently, including when one uses an exit flux and the other uses a density integral. The remaining \(\mathcal T-P+ke/4\) contributions on \(P<\mathcal T\) are nonnegative. From (4), \(P\le D^2+ku(D+2)^2\). Define
\[
 Q_{\mathcal T,k,e}(u)=
 \begin{cases}
 \mathcal T-D^2-ku(D+2)^2+ke/4,&D^2+ku(D+2)^2<\mathcal T,\\
 0,&D^2+ku(D+2)^2\ge\mathcal T .
 \end{cases}
\]
For every \(q\), (6) yields
\[
 \int_{d_\gamma(p,q)\ge\pi} Q_{\mathcal T,k,e}(u)\,dp
 \le
 \frac{\frac8{15}(\mathcal T+C)^{5/2}-\frac43\mathcal T^{3/2}}{\sqrt\lambda}
 -2\eta .                                                                  \tag{8}
\]

## 5. Exact interval certification

With the positive rational weights \(w_i\) and pairs \((\mathcal T_i,k_i)\) listed in the verifier, the main scalar inequality is
\[
 A_e(u)\le\sum_i w_i Q_{\mathcal T_i,k_i,e}(u),\qquad 0\le e\le1 .              \tag{9}
\]
The left side is convex in \(e\) and the right side is affine. It suffices to check \(e=0,1\).

On each trial interval \([u_0,u_1]\) the verifier bounds the right side using \(u_1\), including the strict test at each cutoff. For the left side, put \(x=h_D+(m-h_D)t\) and divide \(0\le t\le1\) into 24 equal intervals. At fixed \(t\), both \(x\) and \(y\) are nondecreasing in \(D\) through the nonempty angular range. For \(y\), differentiate \(y^2=D^2-x^2\) and use \(m/h_D<2\), which implies \((1-t)x/h_D\le1\). The endpoint boxes enclose \(x\) and \(y\), using \(y\le B\). On each subinterval use every branch permitted by the box for \(x\) and \(z_D\), then take a secant of the resulting convex majorant. For endpoints \(t_0,t_1\) with bounds \(F_0,F_1\), the integral of this secant against \(2(1-t)\,dt\) is
\[
 \frac{t_1-t_0}{3}
 \big((2(1-t_0)+(1-t_1))F_0+((1-t_0)+2(1-t_1))F_1\big).
\]
Multiply the sum by an upper enclosure of \(2(m-h_D)^2/D\). Roots are bracketed by adjacent multiples of \(10^{-13}\) using integer square roots. Machin's formula and alternating series certify the two bounds on \(\pi\). Adaptive bisection covers \([0,.116]\) by closed intervals for which (9) passes. Empty angular intervals have cost zero.

The weighted sum of the budgets in (8), rounded upward, is at most \(21223367/125000000\). By (2), (3), (5) and (9),
\[
 \frac{\alpha(K)}{L}
 \le\frac1{2a}+\frac1{2B}
    +\frac{21223367/125000000}{4\,(3.14159265358979)\,aB}
 =\frac{1164193319461383226880000}{2121064200658120590739097}.
\]
Taking the infimum over unit-thick representatives and applying the arc-index inequality for alternating knots proves the claimed bound. [Arc-index references](https://knotinfo.org/descriptions/arc_index.html) · [Problem 22b definition](https://teorth.github.io/optimizationproblems/constants/22b.html)

The gain comes from the joint horizontal and vertical switch estimate, tighter angle bounds, the extra local debit and a positive sum of ellipsoids. The rectangular raw wall count with \(a^2+B^2/4\le4\) and \(B\le2\) gives at most \(4\sqrt3/(2+\sqrt3)\) even with zero repair cost. Reaching 2 by this approach would require savings in the wall count itself or a different decomposition. [Grid-count ceiling](https://github.com/andrewaschoen/alternating-ropelength-22b/blob/1040b829ad4c3ffb90f80dd906f83b4e5f72b52c/source/note.tex)

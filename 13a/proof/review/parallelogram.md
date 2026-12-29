# Independent desk review of the least universal parallelogram

I reviewed [Theorem 14](../strips/parallelogram.md), the positive-variation bound in [the rhombus note](../strips/rhombus.md), and the applicability of [the width theorem](../width/finite.md) on 2026-12-29 UTC. I found no substantive gap. All arithmetic below is by hand. I ran no optimization, formal proof or checker. This review concerns mathematical validity, with no assessment of priority. The result is for parallelograms and does not establish the unrestricted convex-cover optimum.

## Upper bound and compactness

Fix the starting point at zero when taking the relaxed compact path class. Projection width changes by at most twice the uniform distance, as does its minimum over directions. The 1-Lipschitz class is compact, and a positive-breadth maximizer has length one by scaling. With a finite link bound one can instead use a compact list of step vectors of total length at most one. The equilateral test has breadth \(\sqrt3/4\). The upper-end equality \(1/2\) for a projection perpendicular to the displacement forces unit velocity parallel to that projection almost everywhere and hence a collinear path of zero breadth. This proves \(w<1/2\) including the zero-displacement case.

In the diameter estimate the complement of the chosen time interval has vertical variation at least \(Y\), since the two endpoint heights agree. Also \(z+z'\ge 2V\). Taking absolute values only in the vertical velocity before applying the triangle inequality gives the claimed lower bound on the traversed length. The derivative of the intermediate expression in \(z'\) is \(4V-2\) up to \(2V\) and \(2(z'-1)\) thereafter. Both are nonpositive. The endpoint difference after the convexity step is
\[
 (1-V)^2-(1-4V^2)=V(5V-2)>0
\]
in the relevant range. This covers \(V=a\) as well as \(V=1/2\). Once the diameter bound holds any minimum-width direction works with either choice of the second normal line.

For \(V<a\) both directed normals have nonnegative endpoint projection throughout the scan, and \(u_t,v_t,u_t+v_t\) are unit vectors. The sum of the two positive variations is bounded by length, including for curves with repeated points or closed curves. At the left endpoint the wide projection is vertical and strictly fits. At the right endpoint the narrow projection strictly fits. The indicated crossing, including the possibility of immediate fit at the first endpoint, is valid. The two midline conditions are independent linear equations for translation. The direction of the ordered pair of normal lines does matter. Reflecting the whole test family in the argument for the opposite handedness gives proper motions by conjugation, since reflection is used twice.

## Smaller angles and the three-link obstruction

The determinant of the two normals has absolute value \(2sc\). Under the area cap, \(2sc\ge3\sqrt3/8>4\sqrt2/9\), so \(s>1/3\) by monotonicity on the specified interval. The failure of (3) allows \(A>a\) with \(B>b\) and \(B>A\) by continuity even when \(a=b\). For \(s\le1/2\), \(B\le1-A\) gives \(A<1/2\). The lengths sum to one since \(p+q+l=A+B+(1-2s)q\). They are strictly positive, and every tangent has positive horizontal component. Thus the test is simple even under a simple-arc convention.

Both projection formulas in (4) have the **positive** sine term. The identity
\[
 C\cos t+D\sin t-C=\sin t\big(D-C\tan(t/2)\big)
\]
verifies the endpoint-inclusive inequalities, since \(2(1-s^2)-(1+4s)s=(1-2s)(2+3s)\ge0\). On \([0,\delta]\) the wider test uses \(Q\). On \([\delta,2\delta]\), \(R_t u=-R_{t-\delta}v\), so \(Q\) excludes the narrower strip as well. On \([\pi-\delta,\pi]\), \(R_tu=-R_{-(\pi-t)}u\), and \(P\) excludes the narrower strip. Simultaneous negation of the two normals exhausts direct rotations on this half-turn interval. The reflection of the prescribed test is available when the frame is negatively oriented. This would not by itself exclude a reflected placement of the same test.

On the residual interval the narrower line angle modulo \(\pi\) ranges from \(-\pi/2+3\alpha\) to \(\pi/2-3\alpha\). The full endpoint displacement has coordinates \(s+(1-s)q,c(A-B)\), so (5) is a valid lower bound with the minus sign. The residual interval collapses to one direction when \(s=1/2\), which is harmless. The derivative estimate can be checked with
\[
 \sin(3\alpha)=3s-4s^3\ge23/27,\qquad
 2(2\sqrt2/3)\sqrt{1-(23/27)^2}=80/81<1 .
\]
At \(A=B\), \(q=1/(2(1+s))\). The ratio displayed in the manuscript is correct, and the quadratic \(16s^2-12s+3\) has discriminant \(-48\). Hence the endpoint check has strict slack even at the limiting value of \(A\). The tangent-line inequality (6) follows from the derivative \(1/\sqrt3\) at \(s=1/2\) and the strictly negative second derivative \(s(2s^2-3)/(1-s^2)^{3/2}\). The area equality conditions follow since \(a(1-a)\) is strictly increasing below \(1/2\).

## Larger angles and the two-link obstruction

For \(1/2<s\le11/20,\ a<s\), we have \(0<q=A/s<1\), \(B=A+1-q>A\). Both projection formulas retain the same signs. The close constant follows from
\[
 \sqrt3(9+\sqrt{279})>(12/7)(9+50/3)=44.
\]
Thus \(qc>B\), which suffices through \(t=\pi/2\) on both half-intervals of the rotation test. The product derivative \(1-2(1-s)a/s\) is at least \(2s-1>0\). At \(a=w\) the strict comparison with the smaller-angle tangent bound follows from \(w/s\ge5\sqrt3/11>2/3\). If \(a\ge s\), the separate area argument is strict.

For \(s>11/20\), the inverse Gram matrix of \(u,v\) gives the stated longer diagonal, including the rectangular case \(\delta=\pi/2\). Completing the square uses \(b+a\cos\delta\ge0\), so the asserted inequality for \(b\) has the correct sign. We have
\[
 \cot\delta<79/(11\sqrt{279})<11/25,\qquad
 a\le\sqrt{1/(2\sqrt3)}<27/50.
\]
For a quick rational check of the last concave bound, at \(\sqrt3/4\) its value is \((25\sqrt{39}-33)/400>122/400\) using \(\sqrt{39}>31/5\). At \(27/50\) it is at least \(27\cdot42/2500-(11/25)(27/50)^2\) using \(\sqrt{1771}>42\). Both exceed \(29/100>1/(2\sqrt3)\).

## Finite budgets and the breadth input

I would write \(w_n=b_n\) explicitly to match the width note. No finite-link formula is needed for the proof of Theorem 14, only the definition and the two elementary bounds on breadth. The single-segment test, two-link test and three-link test are legal for every \(n\ge3\). The argument does not give (3) for \(n=2\). The width note's explicit convex reduction covers \(n\ge4\), and its limiting value gives \(w\). It does not by itself compute \(w_3\). The identity at \(n=3\) remains exact in terms of that separate three-link breadth. The fixed-angle criterion uses no area cap at \(s=1/2\), because the only use of the cap in that obstruction was to establish \(s>1/3\).

As an immediate consequence, if \(A^\parallel_n,A^\parallel\) denote only the respective parallelogram optima, the width asymptotic in the [previously reviewed note](width.md) gives
\[
 A^\parallel-A^\parallel_n=
 \frac{4w^2(1-2w)\gamma_*^3}{3\sqrt3\,(n-2)^2}+O((n-2)^{-4}).
\]
This is a positive inverse-square deficit in the restricted class. Its transfer to arbitrary convex bodies would need a separate argument.

## Further check of handedness and a strict separation

The following two deductions expose where the restriction to direct motions matters. They are additional derivations from this review and have not had a further independent audit.

At \(a=w,\ b=1-a,\ s=1/2\), set \(q=2b/3,\ p=1-2q\). The limiting three-link test \(u,e,v\) of lengths \(p,q,q\) has widths exactly \(a,b\) at the prescribed orientation. The exclusion intervals above, now with \(A=a,\ B=b\), show this orientation is the only fit modulo \(\pi\). Indeed the wider chord is strictly too large in the interior of \([0,\delta]\), the narrower fails on \([\delta,2\delta]\) since \(b>a\), and the first chord is strictly too large on the last interval except at \(\pi\). But for the mirrored assignment, use the narrow normal \(R_{-t}v\) and the wide normal \(R_{-t}u\), \(0\le t\le\pi/6\). Positive variations are respectively
\[
 b\cos t-qc\sin t,\qquad a\cos t+qc\sin t .
\]
Both endpoint projections are nonnegative, since the displacement points slightly downwards, its projection on \(u\) is \(p>0\), and turning \(u\) down increases that projection here. The first expression decreases from \(b\) to \(b/\sqrt3<a\). At its crossing of \(a\) the second is strictly below \(b\) because the sum is \(\cos t<1\). Increasing \(t\) slightly gives a strict fit of the mirror.

In fact allowing reflections permits **strictly smaller** area within the parallelogram class, even with the narrow width fixed at \(a=w\). The following argument works equally with \(a=w_n\) for \(n\ge3\). If no uniform saving in the second width were possible, choose obstructing paths for \((a,b-\epsilon_k)\), with \(\epsilon_k\downarrow0\), at separation \(\pi/3\) under both assignments. Start at zero, align each endpoint displacement with the nonnegative horizontal axis, and pass to a uniformly convergent subsequence of 1-Lipschitz paths. The limit has length at most one. Denote its vertical range by \(V\).

If \(V<a\), the limit admits a strictly feasible fit for one of the two assignments. Otherwise, on the scan from \(-\pi/6\) to \(\pi/6\), at the first boundary of the open set where the \(u_t\)-width is below \(a\), the two widths must be \(a,b\), since their sum is at most one and a strict joint fit is excluded. The boundary is interior because the \(v_t\)-width is strictly below \(b\) at the left end and the \(u_t\)-width is strictly below \(a\) at the right end. Reversing the scan with the roles swapped gives an interior parameter with widths \(b,a\). At either parameter the sum of the positive variations equals one. Thus almost every unit tangent belongs to the three directions at \(t-\pi/3,t,t+\pi/3\), by pointwise equality in the positive-variation bound. Two distinct interior parameters have difference strictly between zero and \(\pi/3\) in absolute value, so their direction sets are disjoint. The same parameter cannot give both width pairs because \(a<b\). This contradiction supplies a strict fit, which persists for all large \(k\).

If \(V\ge a\), choose a minimum-width normal for each approximant and pass to a converging subsequence of these normals. Both wider normal lines at offsets \(\pm\pi/3\) must have limiting widths at least \(b\), since the narrow one already fits each approximant. The diameter estimate for the limiting path forces \(V=a\) and diameter \(b\). Equality in its chord bound requires \(Y=V\), because the other endpoint of the convex quadratic is strictly smaller. Every diametral subarc has length at least \(b\), and its complementary portions have combined length at least \(V=a\). Hence the diametral subarc is straight, occupies a time interval of length \(b\), and has speed one throughout up to null sets. Two such intervals overlap in positive length since \(b>1/2\). They cannot give two different unoriented diametral directions. Yet the two distinct limiting normal lines of width \(b\) would each require a diametral chord parallel to that line. This contradiction proves the claimed uniform saving. No explicit size of that saving is asserted.

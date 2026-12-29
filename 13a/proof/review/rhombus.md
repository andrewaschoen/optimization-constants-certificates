# Desk audit and an unequal-strip extension

29 December 2026 UTC. I checked [the rhombus argument](../strips/rhombus.md) by hand, including both directions of the critical-path classification. I ran no computation and made no external literature or priority check. The additional theorem below is an analytic derivation by the reviewer. It has not received a further independent review.

## Verdict on the rhombus

I found no substantive gap. The only equality case of the lower area estimate has \(\tan\alpha=1/\sqrt3\) and strip width \(1/2\). Indeed the square of the two-term lower bound on width is at least four times the product of the two terms, and the sine divisor is positive. At equality the diagonals of the rhombus are \(q/\sin\alpha=1\) and \(q/\cos\alpha=1/\sqrt3\). For \(p=1/3\) the second projection function has its maximum at \(\pi/6\), hence decreases up to the specified \(\beta\). Thus the one test works uniformly for all rhombus angles, including the square. Congruence of the optimizer implies equivalence by direct motions too, since the rhombus itself has a reflection symmetry.

For a nonclosed path needing full scale, at the left endpoint the vertical variation is strictly below half. The other variation must therefore be at least half. Opposite inequalities hold at the right endpoint. The sign change of the difference is strict and gives an interior zero. Equality of both variations at half follows from (2), since if both were smaller then the actual widths would be smaller. The only maximizing tangents are the three stated unit vectors by the pointwise maximum formula. At the crossing the vertical component of displacement vanishes only at \(t=0\) once the two outer masses coincide.

The small-angle derivative calculation is correct. If the central mass vanishes, both variations decrease on either side. Otherwise the two strictly decreasing sides are opposite. Hence slack in either actual width at the crossing would permit strict fit. The range can equal the strictly larger positive variation only with its minimum attained before its maximum. All positive velocity must be between those times and all negative velocity outside. There are no zero projected velocities. The two positive-time sets are therefore intervals modulo null sets, with nonempty overlap and nonempty exclusive parts when \(p>0\). This forces exactly three consecutive blocks. Reversing traversal and applying a half-turn swaps the order of those blocks, preserving direct equivalence of the image. The projected trapezoid formula and its two endpoint inequalities give precisely the threshold in (1), including equality. If \(p\) exceeds it the two lines at \(\pm\pi/6\) give strict fit. The path with \(p=0\) is the segment and the closed case cannot be critical. The draft mentions references at the end, which were absent when I read it.

## An exact range for unequal widths at line angle 60 degrees

Let the wide and narrow widths be \(A\ge B>0\), normalized by \(A+B=1\). Choose the handedness for which the wide and narrow normal lines, in that order, differ by \(+\pi/3\) modulo \(\pi\). Write
\[
 u=(1/2,\sqrt3/2),\quad d=(1,0),\quad v=(1/2,-\sqrt3/2),\quad
 \kappa=4/\sqrt3-2.
\]
The ordered lines of \(u,v\) have the required separation. Reflect all listed paths for the other handedness. This transfers the theorem by conjugating a direct isometry with a reflection.

**Theorem.** For
\[
 1/\sqrt5\le B\le1/2
\]
the exact worst scale for the two strips is one. The critical unit paths, up to direct motion, reversal and zero links, are precisely the following.

* For \(\kappa A\le q<2B\), take successive directions \(u,d,v\) with lengths \(A-q/2,q,B-q/2\).
* For \(q=2B\), take successive directions \(u,d,u\) with lengths \(z,2B,A-B-z\), for **every** \(0\le z\le A-B\).

For unnormalized widths \(a\ge b\) with \(b/(a+b)\) in this range the exact scale is \(1/(a+b)\). In particular among such parallelograms at this separation the smallest area is
\[
 \frac{2}{\sqrt3}\frac1{\sqrt5}\left(1-\frac1{\sqrt5}\right)
\]
at the smaller endpoint of the indicated range. This does not assert optimality over other ratios or angles.

### Universal placement and equality at the variation step

Make the displacement horizontal and nonnegative. For the vertical unit vector \(e_y\) put \(M=F(e_y)=F(-e_y)=\tfrac12\int|T_y|\), with \(F\) as in the rhombus note. If \(M\ge B\), put the narrow normal horizontal and the wide normal at \(-\pi/3\). The horizontal width satisfies
\[
 w(0)\le\int |T_x|\le\sqrt{1-4M^2}\le B
\]
by the triangle inequality applied to \((|T_x|,|T_y|)\). The wide width is at most \(F(v)\le1-M\le A\) since \(v,e_y\) have angle \(5\pi/6\) and \(|v+e_y|<1\). Thus the pointwise inequality (2) applies to this pair too. Both inequalities are strict if \(M>B\).

If \(M=B\) and the wide bound is attained, equality in the pointwise inequality for \(v,e_y\) forces only those two tangents. The horizontal variation is \((1-B)/2<B\). A small common rotation decreases \(F(v)\) strictly since the other tangent remains negatively projected and the positive term is multiplied by a cosine. If \(M=B\) and only the narrow bound is attained, equality in the horizontal estimate requires \(B=1/\sqrt5\), \(|T_x|=B, |T_y|=2B\) almost everywhere, and \(T_x=B\) almost everywhere because the horizontal displacement is nonnegative and the range uses the entire absolute variation. A small common rotation by \(s\) keeps all horizontal projections positive and changes their width to \(B\cos s\). These rotations give strict fits. Hence a critical path has \(M<B\).

For \(M<B\), use \(u_t=R_t u, v_t=R_t v\) on \([-\pi/6,\pi/6]\). The narrow variation starts below \(B\) and the wide one ends below \(A\). If either endpoint gives both strict inequalities we are done. Otherwise the continuous difference
\[
 (F(u_t)-A)-(F(v_t)-B)
\]
changes sign. Where it vanishes both offsets are nonpositive by (2). In the critical case both offsets vanish. The equality in (2) gives only tangents \(R_t u,R_t d,R_t v\) of masses \(p=A-q/2,q,p'=B-q/2\), where \(0\le q\le2B\). Rotate the coordinates to suppress \(R_t\). Displacement in these coordinates is \(((1+q)/2,\sqrt3(A-B)/2)\). Both normal projections of displacement are strictly positive because the crossing was interior and displacement is nonzero. Indeed zero displacement is impossible for these three tangent directions.

At small angular increment \(s\) the two positive variations are
\[
 A\cos s-\tfrac{\sqrt3}2 q\sin s,\qquad
 B\cos s+\tfrac{\sqrt3}2 q\sin s.
\]
As above, criticality requires \(q>0\) and both widths equal to their respective positive variations. If \(p'>0\), the two overlapping intervals of positive velocity force the first listed order, or its reverse followed by a half-turn. If \(p'=0\), the narrow positive interval forces all \(d\) times consecutive. The \(u\) times can split freely around it. This explains the additional family at the endpoint.

### Exact test for each order

For the first order and also its degenerate endpoint with all \(u\) times together, the four vertices are
\[
 0,\quad pu,\quad pu+qd,\quad pu+qd+p'v.
\]
At normal inclinations \(\pi/6\) and \(-\pi/6\) the widths are \(\sqrt3(2A+q)/4\) and \(\sqrt3(2B+q)/4\), respectively. These are projections of the entire endpoint chord, since the three projected velocities are nonnegative. The vertical width is \(\sqrt3 p/2\).

If \(q<\kappa B\), choose narrow inclination \(-\pi/6\) and wide inclination \(\pi/2\). Both give strict fit. If \(\kappa B\le q<\kappa A\), use wide inclination \(\pi/6\) and narrow inclination \(\pi/2\). The vertical width is at most \(\sqrt3(A-\kappa B/2)/2<B\) because \(B>\sqrt3/4\). These are admissible ordered line pairs.

If \(q\ge\kappa A\), every direction in \([0,\pi/3]\) has width at least \(A\) and every direction in \([-\pi/3,0]\) has width at least \(B\). For the central interval \([-\pi/6,\pi/6]\) use the endpoint chord projection and its concavity on each side of zero. Its value at zero is \((1+q)/2\ge A\), since \(\kappa A\ge A-B\) on this range. For \([\pi/6,\pi/3]\) use the projection of \(pu+qd\), concave there with endpoint values at least \(A\). For \([-\pi/3,-\pi/6]\) use \(qd+p'v\) in the same way with threshold \(B\). If the narrow normal is outside \([-\pi/3,\pi/3]\) modulo \(\pi\), then the wide normal lies in \([0,\pi/3]\) modulo \(\pi\). Hence both strict inequalities are impossible.

For the split family, let the two normals be \(R_su,R_sv\), taking \(-\pi/3\le s\le2\pi/3\) modulo \(\pi\). For \(0\le s\le2\pi/3\), the narrow projection of the single \(2B\)-link is \(B(\cos s+\sqrt3\sin s)\ge B\). For \(-\pi/3\le s\le0\), the wide projection of the endpoint chord \((A-B)u+2Bd\) is \(A\cos s-\sqrt3 B\sin s\ge A\), by concavity and \(3B\ge A\). These estimates are independent of the split. This proves the classification and supplies the lower test for the claimed exact scale.

## Stronger interval and strict separation from reflection

The preceding exact result and **both families** of critical paths remain valid throughout
\[
 \boxed{\qquad B_0=\frac{7\sqrt{41}}{102}\le B\le\tfrac12 .\qquad}
\]
Indeed \(\sqrt3/4<B_0<1/\sqrt5\) by squaring. Thus the projection tests for the two orders still hold, including \(\kappa A\ge A-B\) and \(3B\ge A\). It suffices to replace the proof for \(M\ge B\). The least area within the enlarged ratio interval at the specified angle is now \(2B_0(1-B_0)/\sqrt3\).

Choose \(0<\eta<\pi/6\) by \(\sin\eta=3/7,\ \cos\eta=2\sqrt{10}/7\), and let \(F_\pm\) be the positive variations in directions \(\pm\eta\). Then
\[
 37 M+7(F_++F_-)\le \frac{7\sqrt{41}}2. \tag{7}
\]
To check this put \(x=|T_x|,\ y=|T_y|\). Increasing the horizontal component to \(x\) can only increase both projections. The sum of their positive parts is at most
\(x\cos\eta+\max(x\cos\eta,y\sin\eta)\).
Because \(M=\frac12\int y\), the combined integrand on the left of (7) is bounded above by
\[
 \frac12\max\{8\sqrt{10}\,x+37y,\ 4\sqrt{10}\,x+43y\}.
\]
Both coefficient vectors have squared length \(2009=49\cdot41\), proving (7).

For either candidate narrow normal \(\pm\eta\) the wide normal at \(\pm\eta-\pi/3\) has nonnegative displacement projection and makes angle strictly greater than \(2\pi/3\) with the upward vertical. Its positive variation is therefore at most \(1-M\). If \(M\ge B\ge B_0\), (7) gives a narrow candidate with variation at most \(B\). When this is strict, the wide inequality is also strict or can be made so by a sufficiently small rotation. In the latter case equality in the pointwise bound for the wide normal and upward vertical forces precisely those two tangent directions. Their mutual projection is negative, so the wide positive variation decreases by a cosine factor under either small change.

The remaining case has \(B=M=F_+=F_-=B_0\). Equality in (7) forces \((x,y)\) to be one of the two normalized coefficient vectors almost everywhere. Neither has \(x=0\), so equality in the wide bound is impossible, since that would require a positive mass of upward vertical tangents. Neither has \(x/y=\tan\eta\). Hence no possible tangent is perpendicular to a candidate narrow normal, and only finitely many tangents occur. Locally the narrow positive variation is a single sinusoid at positive level, so a small rotation makes it strictly smaller while keeping the wide inequality strict. This proves that only paths with \(M<B\) can be critical and completes the extension.

**A chirality consequence.** For every \(B_0\le B<A\) the full-isometry worst scale of this same normalized parallelogram is strictly below one. In the first critical family all three tangent directions have positive mass. Reflection across the horizontal exchanges \(u\) and \(v\) and thus exchanges the two unequal masses. The three-direction set admits no nonidentity rotational automorphism. Reversing traversal is absorbed into a common half-turn for the tangent multiset. The reflected path therefore cannot be critical. In the split family there are two positive tangent masses of different sizes, \(2B\) and \(A-B\). Rotating the reflected two-direction set to the original one necessarily exchanges these two masses. Again the reflected path cannot be critical. This uses the whole classification and works even if a split piece vanishes.

Finally maximize the smaller of the two direct costs of a path and its mirror over the compact set of 1-Lipschitz paths starting at zero. The costs are continuous by the strip formula. If that maximum were one, both costs would be one and the maximizing path would have length one by homogeneity, contrary to the preceding exclusion. This proves strict separation for each such **fixed** parallelogram without claiming a gap between the two unrestricted covering constants.

## Exact worst scale for every width ratio at this angle

The interval restriction can be removed from the **scale formula**. Here is a self-contained derivation, including the classical maximum minimum-width problem as a lemma. I have not checked its historical source. This last extension does not rely on the preceding numerical ratio bounds.

Let \(0<d<\pi/2\), \(a_0=\arcsin(\sin d/2)\) satisfy
\[
 1-\sin d=\frac{\cos d}{2\cos a_0}.
\]
An interior solution exists because \((1-\sin d)/\cos d\) decreases strictly from one to zero, while the right side after division by \(\cos d\) increases from half. Put
\[
 b_*=[2(\cos d+d-a_0)]^{-1}.
\]
Here \(d\) denotes an angle, separate from the horizontal vector above. For any widths \(a\ge b>0\) with normal lines separated by 60 degrees,
\[
 \boxed{\quad \rho=\max\{1/(a+b),\ b_*/b\}.\quad}
\]

**Minimum width lemma.** The greatest minimum width of a unit path is \(b_*\). With horizontal displacement as before and \(F_\theta\) the positive variation, we have
\[
 2M\cos d+\int_{a_0}^d(F_\theta+F_{-\theta})\,d\theta\le1.
\]
Indeed for each tangent write \((|T_x|,|T_y|)=(\sin z,\cos z)\). The combined integrand is bounded by
\[
 \cos d\cos z+2\sin z(\sin d-\sin a_0)
        +\int_{a_0}^d(\sin(\theta-z))_+\,d\theta .
\]
It equals \(\cos(z-a_0),1,\cos(z-d)\) on the three consecutive ranges cut by \(a_0,d\). All corresponding widths are bounded by their positive variations, proving the upper bound.

For the reverse bound prescribe the following distribution of \(z\) over the path:
\[
 2b_*\left(\tan a_0\,\delta_{a_0}+{\bf1}_{(a_0,d)}dz+
                    \frac{1-\sin d}{\cos d}\delta_d\right).
\]
Give half of each mass to each tangent \((\sin z,\pm\cos z)\). Traverse upward tangents in increasing \(z\), then downward ones in decreasing \(z\). The total integrals of \(|T_y|,T_x\) with these prescribed masses are \(2b_*,b_*/\cos a_0\), respectively, by the defining equation. For \(0\le\theta\le\pi/2\) the projection is increasing then decreasing, with nonnegative final displacement, so its width equals its positive variation. By symmetry negative inclinations have the same widths. Twice this width is
\[
 2(b_*/\cos a_0)\cos\theta+\int(\sin(\theta-z))_+\,d\mu(z)
\]
where \(\mu\) is the displayed distribution. It is at least \(2b_*\) up to \(a_0\), identically \(2b_*\) from \(a_0\) to \(d\) by integration, and concave from \(d\) to \(\pi/2\) with endpoint values \(2b_*\). The distribution has total mass one because the preceding integrated upper estimate is equality pointwise on its support, and the combined integral is \(2b_*(\cos d+d-a_0)=1\). This proves the lemma. In particular \(b_*\ge\sqrt3/4>5/12\) by the equilateral example, and \(b_*<1/2\) by the integrated estimate with any small positive upper angle and its corresponding lower angle.

**Universal placement.** Normalize \(A+B=1\) with \(B\ge b_*\). When \(M<B\) the previous crossing proof applies. When \(M\ge B\), *every* width is at most \(A\). For absolute inclination at least \(\pi/6\), pair its rightward normal with the opposite vertical in (2), obtaining \(1-M\). For smaller absolute inclination put \(s=|\sin\theta|, c=\cos\theta\). For any \(k\ge0\),
\[
 F_\theta\le\max\{\sqrt{c^2+k^2},k+s\}-2kM.
\]
Indeed to the positive projected velocity add \(k|T_y|-T_y\sin\theta\), treating the positive and zero branches separately. For \(s\le1/4\) use \(k=2\), giving at most \(9/4-4B\le A\). For \(1/4\le s\le1/2\) use \(k=(1-2s^2)/(2s)\), obtaining \(2Bs+(1-2B)/(2s)\). Its maximum occurs at an endpoint by convexity, and both endpoint values are at most \(A\). Hence the minimum-width direction supplied by the lemma can be used as narrow normal with either prescribed handedness.

The split two-link witness above forces the full normalized scale for \(B\ge b_*\). If \(b/(a+b)<b_*\), dilate by \(b_*/b\). The new widths dominate \((1-b_*,b_*)\), and the lemma forces at least this dilation. This proves the formula and yields minimum area \(2b_*(1-b_*)/\sqrt3\) at fixed 60 degrees, uniquely in the ordered widths.

**Critical paths across the enlarged range.** For \(b_*<B<1/2\) the two-family classification and strict mirror separation above still apply. Indeed in the case \(M\ge B\), choose the narrow direction with width strictly less than \(B\), possible by the lemma. The wide inequality can be made strict without losing that slack. For \(s<1/2\) the estimates just given are strict since \(B>5/12\), with a strict bound at \(s=1/4\). At \(s=1/2\) perturb toward that open range. For \(1/2<s<1\) equality in the opposite-vertical argument forces just the wide tangent and that opposite vertical, so either sufficiently small rotation lowers the wide positive variation. At \(s=1\) the width is at most \(M\le1/2<A\). Thus a critical path must have \(M<B\), where the earlier proof applies unchanged. At \(B=b_*\) the same argument applies whenever minimum width is strictly below \(b_*\). Every path of minimum width exactly \(b_*\) is automatically critical at that endpoint. For a ratio strictly below \(b_*\) these minimum-width extremizers are the only critical paths at the optimal scale because the dilated wide strip has additional slack.

# Desk review of the spatial contact law and diameter test

29 December 2026 UTC. I read [the pressure theorem](../extremal/pressure.md) and [the short-diameter theorem](../extremal/short.md) as supplied at 08:08 UTC, checked their arguments on paper and compared them with [2612.08871, lines 1227–1382](../refs/drape.tex) and [2612.09032, lines 312–399](../refs/tight.tex). This is an independent AI mathematical review with inherited project context. I did not run any computation, replay a cover certificate, assume a numerical upper bound, check priority, or conduct a formal proof.

**Verdict.** Both proofs pass. The area premise in Theorem 7 remains explicit. A further analytic argument below improves the strict cutoff from \(9/10\) to \(\sqrt3/2\) under the same premise. That further argument is newly derived in this review and should receive its own check.

## Contact law

* **Separation.** The normalized inradius bound makes the record space compact even when zero weights are padded. The cost is continuous under uniform perturbations. At any limiting tight placement the active translation-rotation gradients have zero in their convex hull. Otherwise strict separation gives an actual improving motion by uniform slack on the complement of a neighborhood of the active set. Four pairs suffice in the three-dimensional gradient space. In the finite case constraints at the knots suffice throughout. Separation of attainable test averages from their upper bounds gives nonnegative coefficients on the concave tests. The equality tests have free coefficients and the shift by a constant times the support function translates both sides by that constant after normalization. The sign in (5) is correct.
* **First variation of area.** For fixed \(u\), the new constraint is a convex sublevel set since \(f\) is concave in position. The fixed ambient ball is inactive for sufficiently small perturbations by the uniform sandwich. The gauge is Lipschitz by the inner disk. On the radial boundary almost every point has a unique normal, and the polar area calculation uses \(ds=r\,d\theta/(u\cdot e)\). The inradius and outradius bound the denominator away from zero. This justifies the integrated upper derivative even with flat sides. In fact one obtains equality in (6). At \(r_\epsilon e\) some constraint \(u_\epsilon\) attains equality by compactness and inactivity of the ball. Any accumulation point supports \(re\) and thus agrees with the unique old normal almost everywhere. Since \(h(u_\epsilon)\ge r u_\epsilon\cdot e\) the active new equation gives the matching lower derivative. The uniform sandwich provides domination. The weaker statement already suffices.
* **First variation of path and placement.** The displayed length bound follows from \(2|z|\le1+|z|^2\) and works for speeds below one. Interpolating the perturbed knot values consumes no extra length, and repeated knots cause no issue. A shorter curve, after rescaling and arclength reparametrization, is covered inside the asserted dilate. The escaping original curves have a single fixed subsequential limit \(X_*,O_*,z_*\) before the trial rates \(v,\omega\) are chosen. For each such pair of rates the failed normal and time may converge along their own subsequence. This proves exactly the quantifier order in (7). Continuity of \(f\) suffices because it already carries the factor \(\epsilon\). Subtracting the inequality for the fitting perturbed curve gives \(f+u\cdot O_*B-c h\) on the left. The torque of the translation drops out by balance. Composition on the left with a small rotation stays in the prescribed isometry component.
* **Extraction of a record.** A strict separating functional positive on the compact convex hull and nonpositive on the downward ray would have last coefficient \(\ge0\). If positive, the negatives of the first three coefficients divided by it contradict (7). If zero, a sufficiently large negative multiple works by compactness. The lowest intersection lies on a supporting hyperplane, so four points suffice in the four-dimensional lift. Their support normalization is strictly positive before division. This proves per-record zero torque, which is stronger than a mean torque conditioned on the path.
* **Disintegration.** Path and record spaces are compact metric spaces. For each smooth test, scalar continuous multipliers of the path isolate the conditional identity almost surely. Intersect the full-measure sets for a countable \(C^1\)-dense list before extending by continuity. The distributional sign is correct, including the endpoint impulses from the zero extension. The conditional measure is bounded and thus gives bounded variation of the extended tangent. Integration against the Lipschitz path coordinates is valid by integration by parts, with balance canceling the translation. It yields exactly \(\mathbb E[O^\top M O\mid X]=\int X'X'^\top\). Affine functions of position and their negatives are admissible, so the divergence theorem gives \(\mathbb E M=I/2\). The torque equation removes the skew part of \(M\).
* **Flat sides.** Normal cutoffs localize (3) to each positive-length face. The negative hinge is concave, so \(\int(b-s)_+\,d\mu\ge b^2/2\), in the stated direction. The endpoint mass estimate uses \((b-s)_+\le b\,1_{[0,b)}\). Piecewise linear interpolation on a finite support has excess integral \(d^3/6\) on a gap of length \(d\), proving (9). If a straight interior interval bears contacts, its pulled-back normals are all perpendicular to that interval, with a common sign determined by the rest of the noncollinear path. Positive contact mass cannot cancel. Excluding a straight whole path from this sign argument is appropriate.

The first cited paper matches normal marginals and conditional path forces. Its three-contact records do not include per-record rotational balance. The second paper assumes rotational balance and the additional spatial moment identity for its probability estimate. The pressure theorem provides those assumptions for an actual minimizing-cover law. The concave tests additionally give convex order along every side.

## Original diameter estimate

The determinant formula for \(M\) is valid even if some weights vanish or several contacts share a normal or a position. Distinct support points follow the cyclic order of distinct normals, so both signed determinants have the same sign or one is zero. Trace one, symmetry and nonnegative determinant give \(M\succeq0\). The determinant of any pair of chords of \(K\) is bounded in modulus by \(2A\), since the two triangles on the first chord to opposite support lines have disjoint interiors. Chord directions are modulo \(\pi\). Pairwise angular diameter less than \(\pi/3\) implies containment in a common interval of that same length by lifting relative to one direction. The conditional quadratic form can be evaluated at any diameter direction after the matrix identity has been obtained pointwise in \(X\). Cauchy–Schwarz gives at least the diameter squared. The reverse triangle inequality for \(M^{1/2}\) gives the claimed positive part. Above the zero region the displayed scalar function is affine minus a positive multiple of \(\sqrt{x(1-x)}\), matching with zero derivative at the junction. Jensen therefore applies in the asserted direction. The positive root of \(l^4-l^2/2-A=0\) is the stated \(\lambda(A)\). Compactness at the endpoint and the last rational comparison are valid.

## A stronger diameter estimate from two chords

For \(A\le1/4\), the law places mass at least
\[
 1-\frac{1}{2B}>0,\qquad B=\frac12+\frac{\sqrt5}{12}-\frac7{40},
\]
on tight paths of diameter **strictly below** \(\sqrt3/2\). The proof applies with either motion convention and the same finite budgets.

Write \(H\) for the convex hull of the placed path. Select a diameter chord \(D\) of this path of length \(d\ge\sqrt3/2\), orient it by traversal and use the frame with \(D=(d,0)\). For any other path chord \(V\) also oriented by traversal, take unit vectors \(U,W\) separated by \(120^\circ\). We have
\[
 U\cdot D+W\cdot V\le1.
\]
Indeed integrate the scalar product of the path derivative with \(U\,1_{I_D}+W\,1_{I_V}\) on the two traversal intervals. The multiplier has norm at most one, including on the overlap since \(|U+W|=1\). Maximizing over common rotation and either relative sign of the angle gives \(|D+R_{\pm 2\pi/3}V|\le1\) for both signs. Squaring gives \(d^2+|V|^2-dV_x+\sqrt3d|V_y|\le1\). Consequently every difference of two points in \(H\), regardless of orientation, satisfies the relaxed inequality
\[
  \left(\frac{|V_x|}{d}-\frac12\right)_+^2+
  \left(\frac{|V_y|}{d}+\frac{\sqrt3}{2}\right)^2\le\frac{1}{d^2}. \tag{10}
\]
Replacing \(V_x\) by its absolute value in the linear term weakens the bound, as does clipping the first square at zero on the left of its center. The resulting sublevel set is convex and symmetric, so it includes the convex hull of the path differences, exactly \(H-H\).

Write \(M=\left(\begin{smallmatrix}a&c\\ c&1-a\end{smallmatrix}\right)\) in this frame and \(x=a-1/2\). For every \(z\in K\) the point \(\sum p_i h(u_i)Y_i-Mz\) is in \(H\) by the nonnegative weights \(p_i(h(u_i)-u_i\cdot z)\) summing to one. In particular \(MD\in H-H\). Applying (10) with \(V=d(a,c)\) gives
\[
 x_+^2+(|c|+\sqrt3/2)^2\le4/3,
 \qquad |c|\le\frac1{2\sqrt3},\qquad
 |c|+\frac{x}{5}\le \sqrt{\frac{104}{75}}-\frac{\sqrt3}{2}<\frac5{16}.
\]
The last line is Cauchy–Schwarz with \((1/5,1)\), followed by squaring using \(\sqrt3>173/100\).

All chords of \(K\) of length at least \(\sqrt3/2\) have directions in a common interval of length \(\psi=\arcsin(2/3)<\pi/3\) modulo \(\pi\), by the same area argument as in the original proof. Let \(e\) be its center direction. With \(h_0\in[0,\psi]\) twice the angle from the selected diameter to \(e\), taken in absolute value modulo \(\pi\),
\[
 e^\top M e\ge \frac12+x\cos h_0-|c|\sin h_0
 \ \ge\ \frac12+x\cos\psi-\left(\frac5{16}-\frac{x}{5}\right)\sin\psi. \tag{11}
\]
For \(x\ge0\) the second inequality follows by the bounds above. For \(-1/2\le x\le0\), replace \(|c|\) in the middle by \(1/(2\sqrt3)\). For each fixed \(h_0\) the remaining comparison is affine in \(x\), so it suffices to check the endpoints. At zero use \(1/(2\sqrt3)<5/16\). At \(-1/2\) the middle expression minus \(1/2\) is at least \(-1/\sqrt3\) by Cauchy–Schwarz, while the right side minus \(1/2\) equals \(-\sqrt5/6-11/40<-1/\sqrt3\).

For almost every path of diameter at least \(\sqrt3/2\) fix a diameter in its own frame. The conditional matrix identity gives \(\mathbb E[x\mid X]\ge d^2-1/2\ge1/4\). Thus (11) gives \(\mathbb E[e^\top M e\mid X]\ge B>1/2\). All other records contribute nonnegatively. Since the unconditional mean is \(1/2\), the probability estimate follows. If there are no long chords the claim is immediate.

The proof never orients one worm by reflecting it. Both trial signs of the \(120^\circ\) angle are choices of test vectors for one and the same oriented traversal.

## Supplement on the outermost chord argument

At 08:14 UTC I checked [the subsequent Theorem 8](../extremal/chordframe.md) independently by hand. I found no flaw. Differences of the two convex combinations give \(M(K-K)\subset H-H\). The two cross determinants are \(\det(t_-,Mt_+)=c+w/2\) and \(\det(t_+,Mt_-)=c-w/2\). The same formulas work for \(W=0\). For \(r=|c|\) the derivative of the upper comparison in (14) is nonnegative up to \(W\) when \(2r\ge w\), strictly positive on the interior for \(W>0\). Otherwise the Cauchy bound is strictly below \(w^2/2\) since \(\cos W>0\). The conditional expectation step uses a fixed path-frame direction and a common container-frame middle direction. Completing the square and passing to the root by compactness are valid. The rational comparison follows from \(4\cdot36^2\cdot23>49^3\). No external covering theorem was checked.

**Strictness at the root.** One can strengthen the consequence for \(A\le1/4\) to positive mass of diameters *strictly below* \(\sqrt y\). Use \(l=\sqrt y,\ s=2A/y\), so \(b=1/2\). Suppose almost every path has diameter at least \(l\). The same expectation argument gives \(\mathbb E[x\mid X]\ge0\) almost surely. Since \(\mathbb E x=0\), equality holds throughout for almost every path and almost every conditional record. Thus \(w=s>0\), \(d=l\), and the selected diameter visits are the endpoints of the entire path. Equality in Cauchy–Schwarz forces longitudinal velocity \(d\) along that oriented diameter, with transverse speed of absolute value \(\sqrt{1-y}\) almost everywhere. Equality in (13)–(14) requires \(r=w/2\) and \(|h_0|=W\), with \(c\) having the sign of \(h_0\). Indeed \(r\le w/2\) since \(w=s\), the smaller case has strict Cauchy bound as above and for \(r=w/2\) the derivative is strictly positive up to the endpoint.

For the positive end direction, orient the coordinate frame so the traversal displacement is \(D=lt_+\). The differences \(D\) and \(MD\) are in \(H-H\) and both maximize the linear functional \(V\mapsto\det(t_-,V)\) there, since both values are \(lw\) and \(l^2w=2A\). For the negative end use the negative determinant with \(t_+\). The derivative of that projection along the placed path is bounded below by
\[
 \sqrt y\,\sin W-\sqrt{1-y}\,\cos W>0.
\]
Indeed \(\sin^2W=2y-1\), so strict positivity is equivalent to \(y>2/3\). A segment and the half-unit equilateral test force \(A\ge\sqrt3/8\) by triangles on a diameter, hence \(4A^2\ge3/16>4/27\), which gives this strict inequality by the root equation. The projection is therefore strictly increasing along the path. Its extremal points on the hull are uniquely the two endpoints, so the only maximizing difference is \(D\). This forces \(MD=D\) almost surely. The conditional mean of the diameter quadratic form is now one, contradicting equality at \(y<1\). This argument uses a signed coordinate frame to measure projections and changes no placements.

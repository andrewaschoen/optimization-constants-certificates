# Independent review and extension of the fixed-normal theorem

I reviewed [the fan argument](../lower/fan.md) mathematically, including the two directions of linearization, both rank claims and degeneracies in enumeration. I used [the pressure argument](../extremal/pressure.md) for the extension below. No numerical search, certificate evaluation or literature priority check was part of this review.

## Finite tests

The equivalence and the rank inequality are valid. In the statement say that **the origin is in the interior** of the polygon. The enumeration bound counts solutions **at which the selected equations are independent on the tangent space to the circle constraints**, as is correctly used in the proof. The claim needs this qualification if “independent” could be read as independence of the ambient linear equations.

* The normalized positive dependencies of the normals form a polytope. A translation exists exactly when the inequalities hold for all its extreme points, with all possible supporting vertices. Vanishing row values cannot create constant active angular branches because each active value equals a strictly positive weighted offset. With no strictly positive slope, a small positive rotation makes even the zero-slope branches strictly smaller. The negative direction handles the opposite case. This argument requires finiteness.
* The tangent inequalities of a selected angle exclude exactly those offset velocities detected by one stationary row. Equality of first derivatives on an active branch does permit a finite perturbation, since its scalar second derivative is negative for a moving angle, and a fixed angle makes the inequality affine. The mixed area identity with the old polygon then rules out tangency of the area objective in any nontranslation direction. In the converse, use angle representatives in a common open interval around each limit. One active row of each slope sign bounds the angle displacement by a constant times the norm of the centered offset displacement. This proves the compactness step even when angles can jump from one branch to another.
* Full column rank after removing translations follows because a kernel vector and its negative are both weakly feasible. Counting the angular column once per test gives the stated inequality. For enumeration choose a slice defined over the input field, for instance by setting two offsets for independent normals equal to zero. A full-rank selection leaves an ambient linear space of dimension \(m\), and regular common zeros of the \(m\) quadratics on it are isolated also over the complex numbers. Their number is bounded by \(2^m\), even in the presence of other components, by a small generic perturbation preserving any given finite subset of regular zeros near their original locations. At most one of each antipodal pair has positive pairing with a strictly positive balanced dependency, available for instance from the original edge lengths. This gives the stated halving.

### Why ambient independence alone would fail

Use axis-aligned rectangles with width \(x\) and height \(y\). Test one is a segment of length \(\sqrt5\). Test two is the convex hull of \((0,0),(1,2)\) and the square \([0,1]\times[1/2,3/2]\). A \(1\)-by-\(2\) rectangle is minimizing. Indeed \(x,y\ge1\) by the square, \(x^2+y^2\ge5\) by the segment, and \((x^2-1)(y^2-1)\ge0\) gives \(x^2y^2\ge4\). At this optimum select the four diagonal equations
\[
 x=\sqrt5 c_1,\qquad y=\sqrt5 s_1,\qquad
 x=c_2-2s_2,\qquad y=2c_2+s_2 .
\]
They are active and linearly independent in the six ambient variables. The two circles impose the same equation \(x^2+y^2=5\) on their solution space. For every sufficiently small negative angle of test two the rotated square has all vertices inside the new rectangle, with the rotated diagonal as its diagonal. Indeed the left vertices move strictly to the right of zero, the right vertices stay to the left of \(c_2-2s_2\), and all vertical margins persist. Test one follows the same diagonal. All these covers are feasible, have positive area, and both tests remain tight. Only the original one in this one-sided neighborhood minimizes area. The selected equations lack full tangent rank. Other choices of active rows supply that rank at the optimum, as the theorem requires.

## A necessary condition for the entire path class

Here is a version of independent selection that survives passage to infinitely many tests. It gives a closed convex hull condition. Interior and the linear growth estimate have not been established in this generality.

Let \(P=P(h)\) be a local minimizer with fixed genuine normals for the full direct problem. Use the compact class of 1-Lipschitz paths based at zero, as in [the angular argument](../extremal/angular.md). Write \(F(X)\) for the compact set of **all** direct placements \((O,z)\) in \(P\). These sets lie in the compact space \(SO(2)\times P\). Call a pair \((X,B)\) admissible when \(X\) is tight and there exist paths \(X_k\to X\) uniformly with \(F(X_k)\to B\) in Hausdorff distance. Then \(\varnothing\ne B\subseteq F(X)\). The approximants need not be tight.

For each admissible pair select **any** \(g=(O,z)\in B\), independently across the pairs. At the selected placement a stationary record consists of up to four contacts \((s_j,i_j)\) with
\[
 n_{i_j}\cdot(OX(s_j)+z)=h_{i_j},\qquad
 p_j\ge0,\quad \sum p_j n_{i_j}=0,\quad
 \sum p_j n_{i_j}\cdot JOX(s_j)=0,\quad \sum p_j h_{i_j}=1.
\]
Here \(J\) denotes the positive quarter-turn. Let \(r_i=\sum_{j:i_j=i}p_j\) be its side masses.

**Proposition.** For every such selection, \(l/(2|P|)\) belongs to the closed convex hull of the side-mass vectors from the selected placements. More precisely, for every vector \(a\) there is a single admissible pair such that **at every placement in \(B\)** some stationary record satisfies
\[
                   a\cdot r\ \ge\ \frac{a\cdot l}{2|P|}.             \tag{1}
\]
The pair may depend on \(a\). In particular each side \(i\) has a pair forcing a stationary mass of at least \(l_i/(2|P|)\) at all retained placements.

**Proof.** Put \(b=a\cdot l/(2|P|)\) and \(v_k=(b-1/k)h-a\). The first area derivative \(l\cdot v_k=-2|P|/k\) is negative. Choose \(0<t_k<1/k\) sufficiently small that \(P(h+t_kv_k)\) has smaller area and lies in the neighborhood of minimality. It misses some path \(X_k\). Pass to limits \(X_k\to X\), \(F(X_k)\to B\). A strict placement of \(X\) would fit the approximants in the smaller polygons, so \(X\) is tight.

Fix any \(g\in B\), and choose \(g_k=(O_k,z_k)\in F(X_k)\) converging to it. For each fixed translation velocity \(u\) and angular velocity \(\omega\), the placement
\[
                R_{t_k\omega}O_k X_k+z_k+t_k u
\]
fails some inequality in the smaller polygon. After passing to a subsequence, that side is fixed and the violating times converge. At the limit they give an active pair \((s,i)\). Subtracting the old feasible inequality at those same times gives
\[
          n_i\cdot u+\omega n_i\cdot JOX(s)\ \ge\ b h_i-a_i.
\]
Thus the convex hull of \((n_i,n_i\cdot JOX(s),b h_i-a_i)\) over the active pairs meets the downward last-coordinate ray from zero. Otherwise strict separation would give \(u,\omega\) violating the last display at every pair, using a large multiple if the separating functional has last coefficient zero. Its lowest intersection point lies on a supporting hyperplane, so four terms suffice. Normalizing by the positive weighted support gives (1). The argument is valid for each \(g\) in the same \(B\). The closed convex hull assertion follows by separation. \(\square\)

Two clarifications sharpen the use of this criterion.

1. For a polygon, \(B\) contains every feasible translation at each retained angle. Indeed, suppose \((O_k,z_k)\to(O,z)\) as above and \((O,z')\in F(X)\). For \(0<\eta<1\), the translation \(z_k+(1-\eta)(z'-z)\) still fits for all sufficiently large \(k\). The displacement can only help on facets where its normal projection is nonpositive. On every other facet the limiting interpolated placement has a positive margin. Use finiteness of the facets and let \(\eta\downarrow0\). Thus it suffices to take Hausdorff limits of angle sets and then restore all translations. If the angle correspondence is continuous at every tight path, the pairs reduce to the full angle sets. Without such continuity, allowing only the full angle sets would omit the possibility that a branch disappears along perturbations.
2. Suppose \(P\) minimizes among **all** convex covers. At any vertex \(p\), a single admissible pair forces \(p\) to lie on the placed path at every retained placement, and the translation at each retained angle is unique. To see this, take a strictly exposing functional for \(p\) and cut off caps of depth decreasing to zero. Each cut polygon misses a path. Take limits of these paths and all their original placement sets as above. A strict placement again contradicts nonfit for large indices. Every limiting placement contains \(p\) because the removed caps shrink to \(p\). If two translations fit at a retained angle, their midpoint also fits and belongs to \(B\) by the first clarification. The image point at \(p\) in that midpoint placement would be the midpoint of two distinct points in \(P\), impossible. For a finite family the same argument uses a constant subsequence of tests, so one test must hit the vertex in **all** its placements.

## Simultaneous pressure refinement

For a polygon minimizing among all convex covers, the law in [Theorem 6](../extremal/pressure.md) can be required to live on the **closure of the stationary records of the independently selected placements** above, with normals confined to the genuine facet normals. The closure is taken in the full record space, including path, placement and contact data. No measurable selection or probability law on the admissible pairs themselves is needed.

Here are the changes to that proof. Apply its compact separation argument to this closed subset of the compact record space. Each selected placement has stationary records by the same balance argument in dimension three. In the perturbation defining \(K_\epsilon\) impose only the inequalities at the finitely many facet normals. The radial area estimate still holds, since almost every boundary point is in the interior of a side. The inradius sandwich uses exactly the original finite inequalities. For the unsupported path \(X_\epsilon\) take the same perturbation \(Y_\epsilon=X_\epsilon+\epsilon B_{X_\epsilon}\) and length bound \(q_\epsilon\). Replace \(Y_\epsilon/q_\epsilon\) by its constant-speed parametrization starting at zero. It is in the compact path class and is uniformly \(O(\epsilon)\) from \(X_\epsilon\) when \(X_\epsilon\) is parametrized at unit speed. One may choose unit speed witnesses since shortening a path by scaling about a placed point preserves fit. For the uniform estimate, every prefix length of \(Y_\epsilon\) differs from its parameter by at most \(\epsilon\|W\|_\infty\), by the triangle inequality for length. The total length has the same estimate. This proves the assertion also for a fixed link budget after chord interpolation between knots, with marks transported by arclength.

Pass to a common limit \(X\) and a Hausdorff limit \(B\) of the placement sets of these reparametrized paths. The unsupported paths have the same limit, which is tight. Use the pose prescribed by the chosen selector at \((X,B)\), and approximate it by poses of the perturbed paths in \(P\). These same poses place \(Y_\epsilon\) into \(q_\epsilon P\) when their translations are multiplied by \(q_\epsilon\). The subtraction argument of Theorem 6, equations (5)–(7), now gives a contradicting stationary record at the prescribed pose itself. Its active normals belong to the original finite list. This proves the pressure refinement. In the fixed-budget case use pairs defined on the corresponding marked path class throughout.

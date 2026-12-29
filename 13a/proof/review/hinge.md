# Review of the four fixed-polygon exclusions

29 December 2026 UTC. Review by a separate AI agent with inherited project context. This is a mathematical and source-code audit. I did not run the search, run a new verification job, or recompute the signs of the 230 quartic coefficients by hand. I read the [replay log](../batches/replay1/independent03/run.log) and [negative controls](../batches/replay1/mini-input/controls.py). They record 46 accepted intervals and 44 rejected alterations. The large universality computations for the source polygons are immaterial to the four exclusions and outside this review.

**Verdict.** I found no mathematical error in the claimed strict bound \(99/400\) for each specified polygon together with the given directly placed zigzag. This gives no such bound for an arbitrary direct cover unless inclusion of an appropriate polygon can be forced separately.

## Inputs

I compared [anchors.py](../proofs/first/anchors.py) with the archived primary texts.

* [Keller](../refs/keller.html), equation (4.1) and its following table, uses parameters \(-631/58,-1,7/16,37/56\). Multiplying each inequality by \(1+t^2>0\) gives the row used here, including the correct offset.
* [Correia](../refs/correia.tex), lines 112–121, gives all six rows of the full-isometry polygon \(K_E\). Coefficients and signs agree. The next table concerns a different hexagon.
* [Choi](../refs/choi.tex), lines 62–73, gives the nine integer rows of \(N\). The same nine rows occur in [the later paper](../refs/tight.tex), lines 704–720.
* The latter source's six additional cuts, lines 721–737, amount in the unscaled integer coordinates to subtracting 4,910,000 twice, 1,500,000 twice, then 1,400,000 twice from the indicated weighted offsets. The first two use weight 495/1000 on the second row. The subsequent weights are halves. The cyclic order places each new normal strictly between its two parents.

The original normals go once around the circle in all four inputs. This fact and the feasible adjacent intersections in the checker justify the shoelace and full edge normals. For an arbitrary externally supplied polygon one should additionally check a single winding or distinct vertices. Repeating the same cyclic sequence twice could otherwise count the area twice. The present four input tables are fixed and have distinct rays.

Put \(u=33/50\) and \((x,y)=(17/100)(51,140)/149\). The path order is \(0,(x,y),(u+x,y),(u+2x,2y)\). Its three links have lengths \(17/100,33/50,17/100\). The checker uses the counterclockwise **hull** order, which is different. The determinant of the two adjacent generating vectors is \(uy>0\). Opposite pairs sum to \((u+2x,2y)\), giving half-turn symmetry up to translation. The independent reflected test uses \((X,-Y)\) before a proper rotation. Reversing a traversal has no such effect on the hull.

## Area, rotation and arithmetic

For \(H=\operatorname{conv}(P\cup Q)\) the area identity in [the note](../notes/hinge.md) follows by subtracting the two equal mixed-area cross terms. The integrand against \(S_H\) is zero whenever \(h_H=h_P\), including a bridge edge. Where positive, the exposed face is exactly the face of \(Q\), so the edge measure on that set is the measure of \(Q\). Parallel edges tied in support are harmless. Both families of positive parts in (1) have the sign \(h_Q-h_P\).

With \(R=Z/r\), an edge normal \(n\) of the zigzag transforms to \(Rn\). The numerator of its excess is
\[
(Zn)\cdot t + r h_W(n)-h_P(Zn).
\]
The numerator on a fixed edge is \(rn\cdot t+h_W(Z^T n)-rh_P(n)\). These give lines 61–67 in [the checker](../proofs/first/check.py). Dividing the weighted inequality by the positive scalar \(rB\) is valid.

The three-point interpolation of weights works because every determinant divided by \(r\) is a polynomial of degree at most two. Within the moving family this uses \(\det Z=r^2\). Balance holds identically by \([b,c]a+[c,a]b+[a,b]c=0\). The three sampled balance checks alone would not certify a quartic identity. A common sign, even when a pivot determinant changes sign, does not affect the identity. Subtracting a common polynomial preserves it by the telescoping of full edge normals in each closed polygon. The minimum and maximum of the weights' Bernstein coefficients in each position give genuine lower and upper polynomials by nonnegativity of the basis.

For the moving family the checker takes coefficientwise minima **after** subtraction, bounding the true minimum from below. For the fixed family any selected vertex gives a lower bound over the entire interval. The product routine returns coefficients in the basis \((1-v)^{4-i}v^i\) without binomial factors in the basis itself. Thus it returns the ordinary degree-four Bernstein coefficients multiplied by \(1,4,6,4,1\), respectively, with signs unchanged. The strict inequalities include both endpoints.

The parameter \(s\) of each quadrant sweeps it once since the angle added is \(2\arctan s\). I checked the dyadic partitions in [K](../proofs/first/K1.json), [E](../proofs/first/E1.json), [N](../proofs/first/N1.json) and [D](../proofs/first/D1.json) for contiguity. They contain respectively 7, 11, 14 and 14 leaves. The two quadrants suffice by the zigzag's half-turn symmetry. No reflected placement enters the exclusion.

**Objection addressed.** An early checker accepted JSON integers written as floats for the sector. A malicious alteration could then round the interval accumulator, even though the four original records contain ordinary integers. The revised checker explicitly requires integer sectors and quadrant, a nonempty list of distinct indices, and the declared full two-family mode. I reread those guards. The recorded controls cover gaps, repetitions, invalid pivots, mirror translation and other alterations. They do not themselves test every possible malformed record.

## A quantitative consequence for changes of shape

The following argument uses only the fixed-anchor exclusion. It works with every congruent placement of an anchor, including its reflection, because the direct cover must contain the zigzag and its mirror independently.

For compact convex bodies \(P,K\), write \(S=P\cap K\) and \(H=\operatorname{conv}(P\cup K)\). For \(X=P\) or \(K\), let \(r_X\) be the largest scale of a translated positive homothet of \(X\) in \(S\), taking zero for empty intersection. The elementary inner-parallel-body estimate is
\[
 |S|\le(2r_X-r_X^2)|X|.
\]
To prove this, take any polygon \(T\subset S\) of positive area and set \(T_t=\{z:z+tX\subset T\}\). Translate the entire configuration so that the origin is interior to \(X\). Up to its last nonempty time \(r_T\), the feasible regions are given by the original half-planes of \(T\) shifted inward by \(t h_X(n)\) for unit normals \(n\). Between the finitely many changes of active faces, the edge strips swept out give
\[
 -\frac{d}{dt}|T_t|=2V(T_t,X)\le 2(1-t)|X|.
\]
The inequality follows from \(T_t+tX\subset T\subset X\) and mixed-area monotonicity and additivity. At the final time the area is zero, as an interior disk of feasible translations would allow increasing the scale. Integrate, use \(r_T\le r_X\le1\), and approximate \(S\) in area from within. The zero-area case is immediate.

If \(0<r_X<1\), a maximizing homothety taking \(X\) into \(S\) has its fixed point in \(S\) by iterating on a point of \(X\). It therefore also takes the other body \(Y\) into itself. In particular it takes \(H\) into \(Y\), so \(r_X\le \sqrt{|Y|/|H|}\). For \(r_X=1\), \(X\subset Y\) by equality of areas for nested convex bodies, giving the same inequality. Consequently
\[
 \frac{|X\setminus Y|}{|X|}\ge \left(1-\sqrt{|Y|/|H|}\right)^2.
\]
For an arbitrary finite-area direct cover \(K\), use its closure. It is bounded since it contains a nondegenerate triangle and has finite area. Its boundary has area zero. For each congruent anchor \(P\), the certificate gives \(|H|>B=99/400\). Since \(|P|<B\), it follows that
\[
 \frac{|K\setminus P|}{|K|}>\left(1-\sqrt{|P|/B}\right)^2.
\]
Whenever \(|K|<B\) one likewise has
\[
 \frac{|P\setminus K|}{|P|}>\left(1-\sqrt{|K|/B}\right)^2.
\]
For example, \((99967/100000)^2 B>24733579/10^8\), so every direct cover at or below this latter threshold omits more than \((33/100000)^2\) of each anchor's area in every relative position. It also cannot contain a translated copy of the anchor at scale \(99967/100000\), since rescaling the cover would still cover every unit arc and would contradict the certificate. The threshold is a comparison, independent of whether any published upper computation succeeds.

A directional distance bound follows directly. If \(P\) has an inscribed disk of center \(c\) and radius \(r\) and \(P\subset K+\epsilon\mathbb B\), then support comparison gives \(c+(1-\epsilon/r)(P-c)\subset K\) for \(0\le\epsilon\le r\). Each anchor permits \(r=19/100\), using center \((17/100,39/200)\) for Keller and Correia and \((21/25,39/200)\) for the nonagon and its clips. For Keller use the original unit normals. For the other two original tables divide the rows by \(10^{10}\). The original normal lengths are at most \(1001/1000\) by squaring. The original slacks at those centers exceed \(191/1000\), and the three nonagon slacks used in forming the additional cuts exceed \(244/1000\). The cuts reduce those convex combinations by less than \(1/1000\) in total along any chain of dependencies. Thus the directed distance from each placed anchor to a direct cover of area at most \(24733579/10^8\) exceeds \(627/10^7\). In the other direction, if \(K\subset P+\epsilon\mathbb B\), the Steiner formula forces \(|P|+\epsilon\operatorname{perim}(P)+\pi\epsilon^2>B\).

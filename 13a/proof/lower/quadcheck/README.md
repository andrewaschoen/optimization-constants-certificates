# A separate integer proof checker for the four-sided cap

We use [Cutler's two charts and finite tests](https://hexagonmath.org/2612.06216v1) from [the public archive](https://doi.org/10.5281/zenodo.25544530). An [instrumented copy](mini-input/emit.cpp) of the search proposes spatial subdivisions, test directions, path IDs and interval witnesses. The [standalone checker](mini-input/check.cpp) reads those witnesses, the [path coordinates](mini-input/Chains.h), and nothing else from the search. In particular it evaluates the two charts by direct rational formulas, performs exact angle comparisons with a quadratic polynomial, and verifies the entire partition from the two roots. The producer and the verifier share no code for their geometric or arithmetic calculations.

**Implication of acceptance.** Write \(S=2^{20}, B=531629, W=459725\). If the checker accepts, every convex polygon of at most four sides covering the specified finite family by independent direct placements has area strictly above
\[
                                  B/(2S).
\]
The family includes the unit segment, the six-vertex strip test in the checker, the paths in the coordinate file and their reflection closure. The coordinates of all tests except the segment have denominator \(S\). The verifier upper-bounds each open path length by summing the ceilings of the lengths of the integer links, using binary search for each ceiling. A shorter path can be dilated to unit length and contracted back about a placed vertex by convexity. For the strip test every chord normal is checked. A direction attaining minimum width of a polygon is normal to one of its edges, since between successive changes of exposed vertices the width is a positive sinusoid and has negative second derivative. Thus every candidate has width above \(w=W/S\) in every direction.

## The parameter boxes

If a smaller candidate exists we may expand it to area \(B/(2S)\) about an interior point. Its diameter \(d\) has vertex endpoints and satisfies \(1\le d < B/W <38/32\). Indeed triangles on that chord have total area at least half \(d\) times the transverse width. Put the endpoints at \((0,0),(d,0)\). The other vertices have abscissae in \([0,d]\). Reflections of the entire configuration are valid here. If \(J\) is a reflection and \(f\) is the direct placement of \(JX\) in the original body, then \(JfJ\) gives a direct placement of \(X\) in its mirror.

* When the diameter is a diagonal put the taller vertex above the diameter in the left half by these symmetries. The other two points are \((dq,(1-r)g)\) and \((dp,-rg)\), where \(g=B/(Sd)\), \(0\le p\le1\), \(0\le q,r\le1/2\). Triangles are included by \(r=0\) and an extra point on the diameter.
* When the diameter is a side arrange that the taller vertex immediately follows the right endpoint in counterclockwise order. The last two points are \((dq,g)\) and \((d(pq-r),pg)\), with \(0\le p,q\le1\). Taking the determinant of their position vectors gives \(dgr\ge0\) by convexity. The area identity gives \(g=B/(Sd(1+r))\). As \(g>w\) and \(d\ge1\), we have \(0\le r<6/32\). The abscissa constraint gives \(pq-r\ge0\).

Each chart is partitioned by closed midpoint subdivisions in a selected coordinate. On every parameter box, each scalar vertex coordinate has its extreme values among the 16 corners. This follows by varying one parameter at a time, since the functions are affine or monotone in that parameter when the others are fixed. With integer numerators \(D,P,Q,R\) for \(d,p,q,r\) on the scale \(S\), the scaled non-diameter vertices in the two charts are
\[
\begin{aligned}
 &\left(DQ/S,B(S-R)/D\right),\quad (DP/S,-BR/D),\\
 &\left(DQ/S,BS^2/(D(S+R))\right),\quad
 \left(D(PQ-RS)/S^2,BPS/(D(S+R))\right).
\end{aligned}
\]
The checker encloses each scalar at a corner by its two neighboring integers, retaining exact integers unchanged. The coordinatewise span of these enclosures contains every vertex throughout the box. Hence each lower distance from the axis-aligned rectangles and each upper projected width are valid. We can discard a box if some lower distance exceeds the largest possible diameter, some upper width is less than \(w\), the greatest possible height \(g\) is less than \(w\), or the last abscissa is forced to be negative.

## Proof at a path leaf

Four supplied integer directions give a choice of cyclic triples \(n_0,n_1,n_2\). Require the weights \(z_i=\det(n_{i+1},n_{i+2})\) with indices modulo three to be nonnegative and not all zero. The program checks \(\sum z_i n_i=0\). The necessary translation-free inequality for a rotated test with selected scaled vertices \(v_i\) is
\[
                      \sum_i z_i \langle n_i,R_\theta v_i\rangle
                              \le \sum_i z_i h_{SK}(n_i).
\]
For a fixed triple, compute the maximum \(H\) over the 16 parameter corners of the weighted sum of upper support bounds at that *same* corner. This upper-bounds the right side everywhere on the feasible portion of the box.

For the latter assertion fix a direction, and omit any vertex whose vertical contribution has negative sign on the interior of the full parameter domain. Its horizontal contribution at any feasible point is dominated by one of the diameter endpoints. The retained projections are separately convex on the whole box, including its infeasible portion. Their horizontal parts are multi-affine, and their vertical contributions are products of nonnegative factors affine or reciprocal-affine in disjoint variables. The maximum of the retained projections, and the subsequent nonnegative sum in the three directions, preserve this separate convexity. Apply the convex bound one coordinate at a time. Restoring omitted vertices at the corners and rounding coordinates outwards can only increase the bound. In particular no clipping to the feasible portion is needed in this corner maximum.

For each rotation piece use one fixed triple and three specified vertices of the chosen path. Put
\[
             A=\sum_i z_i\langle n_i,v_i\rangle,\qquad
             C=\sum_i z_i\det(v_i,n_i).
\]
For each prior quarter turn replace \((A,C)\) by \((C,-A)\). Parameterize the current quadrant by the half-angle tangent \(t/T\), \(T=2048\), with \(0\le t\le T\). The strict comparison to check is exactly
\[
                (A-H)T^2+2CTt-(A+H)t^2>0.
\]
Two endpoint comparisons suffice. If \(A+H\ge0\) the polynomial is concave. Otherwise \(A<-H\le0\), and positivity at either endpoint forces \(C>0\), as \(T^2-t^2\ge0\). In that case the polynomial is increasing. Thus every rotation in the piece fails on the designated vertices.

Each piece has positive integer length in the local \(t\) parameter and starts at its predecessor's end. A quadrant boundary may be reached but never crossed by a single piece. Starting at zero and reaching the end of four quadrants is required for each path leaf. There are no separately adjustable rotation parameters for the three terms of an inequality. The selected path may change from one spatial leaf to the next. Each such leaf excludes placement of a single demand, which suffices.

## Arithmetic and proof format

The absolute value of every scaled parameter is below \(2S\). The corner numerators have magnitude below \(2^{61}\) as \(D\le38S/32\), \(P,Q\le S,\ R\le S/2\), \(B<S\). All denominators are positive. Signed integer division plus inspection of the remainder gives exact outward rounding even at a negative abscissa. Every resulting coordinate has magnitude less than \(2S\). Each direction component is bounded by \(4096\), so the projections have magnitude below \(2^{34}\) and the determinant weights are at most \(2^{25}\). A weighted sum of three projections has magnitude below \(2^{61}\). The endpoint polynomial uses signed 128-bit integers throughout, with magnitude below \(2^{88}\). Squared width comparisons also use 128-bit integers. The simple coordinate differences, dot products, length ceilings, overlap gaps and counters fit in signed 64-bit integers. No floating-point comparison enters the checker.

The raw file is the preorder encoding of the diagonal root followed by the side root. Each node begins with an unsigned byte. A word consists of two bytes, least significant first. A direction is two words with \(4096\) subtracted from each component.

| Node code | Following data |
|---|---|
| 0 through 3 | Lower and upper subtrees after splitting the respective coordinate \(d,p,q,r\) at its grid midpoint rounded down |
| 4 | Geometry exclusion |
| 5 | One direction for a width or geometry exclusion |
| 6 | Path index as a word, four directions, then the angular pieces |

A piece is one word with three 3-bit vertex indices in bits 0–8, the starting index of the cyclic triple in bits 9–10, and the base-two exponent of its \(t\)-length in bits 11–15. Starting at the chosen direction, take the next two directions cyclically. The parser imposes the model's vertex limits and an exponent of at most 11. Spatial splits require a strictly interior midpoint, both child trees, depth at most 64 and no more than ten million nodes per chart. Unexpected end of file and trailing bytes are errors.

The [driver](mini-input/run.sh) produces the stream once, records the digests, runs the independent checker with undefined-behavior sanitization, and requires rejection of an incorrect root and a truncated prefix. A saved compressed tree can instead be checked by compiling only [check.cpp](mini-input/check.cpp) as C++20 with [Chains.h](mini-input/Chains.h) beside it, decompressing the tree, and passing the raw file as sole argument. Require exit zero and the line "QUADRILATERAL ACCEPTED above 531629/2097152". The producer has no role in this latter verification. This proves only the four-sided input to the mixed-area argument. The other cap and the placement searches are distinct computations.

# Independent check of the bare tree argument

This checker addresses the shorter bound \(9749/40000\) in [Cutler, 2612.06216v1](https://hexagonmath.org/2612.06216v1). It uses a different implementation and rational test paths on a finer grid. That bound already exceeds the reported 13C upper bounds. A proof requires all roots and the width calculation. The larger bounds use a different program and require additional work. See the [project status](../../STATUS.md).

## Logical scope

Suppose a compact convex direct cover \(K\) has area at most \(9749/40000\). Fix in it the equilateral triangle with vertices \((-1/4,0),(0,\sqrt3/4),(1/4,0)\) by taking two of its sides as a test. Also place the unit segment. Use the triangle symmetries, segment reversal and if necessary reflection of the **entire body** to put the segment angle \(\theta\) in \([0,\pi/6]\). A reflection \(J\) of a direct universal cover covers \(X\) by a direct motion because the original covers \(JX\) directly, and conjugation by \(J\) preserves the direct group. For a finite family take all mirror partners before normalizing.

The [five-link width check](../caps/mini-input/broad.py) gives minimum width \(>w=4384384/10^7\) by integer length and edge-normal tests. Every chord has length below \(D=1.114\) since its length times the transverse width is at most twice area by two triangles. Write \(\delta=9749/20000\), a bound on twice area. The projection of the triangle perpendicular to the segment has length \((\sqrt3\cos\theta+\sin\theta)/4\), increasing on the indicated range. Its upper bound \(\delta\) gives \(\theta<20/64\). The horizontal coordinate \(x\) of the segment midpoint has \(|x|+1/4+\cos(\theta)/2<D\), so \(|x|<27/64\). All of \(K\) lies in
\[
 [-7/8,7/8]\times[7/32-5/8,7/32+5/8]
\]
by the distance to the base vertices and the vertical extent bound \(\delta+D\theta<0.836\), comparing with the apex and base. A centrally symmetric test with horizontal endpoint chord of length at least \(0.77\) can be given angle in \([-11/16,1]\). The sine of the difference from the segment angle has magnitude at most \(\delta/0.77\) by the transverse width, and half-turn symmetry makes angles modulo \(\pi\) sufficient. Other paths get the interval \([-101/32,101/32]\). These comparisons follow from \(\sqrt3>1.732,\ \sin t\ge t-t^3/6,\ \cos t\ge1-t^2/2\) on the indicated intervals.

The difference body contains the disk of radius \(w\) by the width bound. Every prescribed half-chord \(v\) of length at most \(w/2\) therefore has a translate of \(\{-v,v\}\) in \(K\). For \(\theta<1/25\) the vertical extent is less than \(0.533\). When also \(v_y>0.20999\), comparing the two endpoints with the base and apex gives the tighter midpoint interval \([7/32-1/8,7/32+1/8]\).

Verify that the grid covers the whole rectangle and that all runs use the stated roots. The actual input paths are the rational lists in the generated file points. The verifier checks their lengths by integer ceiling square roots, their origins by vanishing endpoint or whole-list sum, and the required symmetry and chord length whenever using a narrow angular interval. Hence [points.py](mini-input/points.py) needs no floating accuracy guarantee. Shorter paths can be extended. A reflected code introduces a separate test, with its own direct placement.

## Arithmetic and tree rules

Read [strict.cpp](mini-input/strict.cpp) as C++20. See the [independent review](../../review/strict.md) for detailed arithmetic ranges. The square-root candidate is checked by squaring in a wide integer on both sides. Use \(1/S,\ S=2^{51}\) as unit. The bound on twice area is \(9749/20000\).

For sine or cosine at \(|x|\le4\), use the Taylor recurrence \(v_j=d_j+xv_{j+1}/(j+1)\) through degree 40. The entries \(d_j\) are the derivatives at zero. Round each step toward zero. Propagated error is at most \(e^4/S\) and Taylor error at most \(4^{41}/41!\). The sum is below \(56/S\). For a model vector of norm at most one this gives a central rotated representative \(y\) with error below \(120/S\) including rounding. The equilateral apex uses the lower grid endpoint with error at most \(1/S\).

For angular displacement \(|s|\le h\) put \(z=\sin(s)/h\), or zero for \(h=0\). With \(f\) the upward rounding of \(h^2/4\), approximate the rotated point before translation by
\[
 y-\lfloor fy\rfloor_S+z\lfloor hJy\rfloor_S,
\]
where now \(J\) is the quarter-turn. Since \(1-2f\le\cos s\le1\), bound the radial error by \(f\) times an upper bound on the exact norm. Add \(120(1+h+f)/S\) for the central approximation and \(8/S\) for vector rounding. With translations each point is \(p_i+A_i z+e_i\), with \(|e_i|\le\epsilon_i\) and \(|A_i z|+\epsilon_i\le R_i\).

Use Cutler's cyclic-list lemma for lengths at most five, and otherwise check at most two changes of projected sign including either choice at a single uncertain step. Drop any unverified list. Bound the shoelace terms involving errors below by
\[
 -\sum_i\epsilon_i(|p_{i+1}-p_{i-1}|+R_{i+1}+R_{i-1}).
\]
Terms with constant centers combine by antisymmetry. Products of two errors are overcounted harmlessly. Collect exact quadratic coefficients before using the monomial ranges. Each linear coefficient rounded downward costs one further grid unit from the constant if the rounding was inexact. Round the final constant downward.

At every leaf the weighted sum of retained constants less the one-norm of the weighted gradient must strictly exceed the sum of weights times the threshold. Splits verify both closed halves. In contractions minimize all other terms to bound each term separately. Enlarge each normalized angular interval by \(h^2/6\) at both ends to return to \(s/h\). Widen proposed clips until they contain the inferred ranges. Recenter and round to the \(2^{-24}\) grid with an explicit enclosure test. An already empty box permits any narrowing. Inserted paths and chords use the domains above. Check exact end of input and one more terminal than split nodes. Compile with undefined-behavior sanitization and reject diagnostics.

# Independent desk audit of the bare-tree checker

I reviewed [strict.cpp](../lower/strict/mini-input/strict.cpp) and [points.py](../lower/strict/mini-input/points.py) against Cutler's [sections on placement, rows and the bare trees](../refs/cut.tex). Target \(q=9749/40000\). This was a review of proof rules and source. I ran no code on any tree, computed no widths and did not verify the eventual archive driver or numerical receipts. **No mathematical defect found in the reviewed rules.** A successful combined replay still needs the conditions below.

## Input and domains

The proof can use any rational models passing the checks. They need not reproduce the generator, the published parameters, or one another between trees. The checker bounds vertex norms by one and link lengths by integer ceilings in units \(1/S=2^{-51}\) with total budget \(S\). A shorter path is admissible by scaling up and contracting about a placed point. The checked endpoint or full sum puts the origin in the hull. Narrowing requires opposite pairs and a horizontal chord of length at least \(77/100\). The initial quarter-turn flag is applied only to the full-angle model. A negative key supplies a separate test, never a reflected placement.

Assume a universal cover of area at most \(q\). Its closure is compact by finite area and nonempty interior. The triangle of side \(1/2\) is forced by two successive links. The external width input \(w=4384384/10^7\) should be verified separately, e.g. by the integer link ceilings and edge projection tests on Cutler's broad chain 1. The triangle argument on four endpoints gives \(|\det(a,b)|\le\delta=2q\) for any two chords. Thus all chords have length at most \(\delta/w<1.114\).

Triangle symmetries, segment reversal and reflection of the entire configuration put the segment angle in \([0,\pi/6]\). A reflected universal direct cover is again a universal direct cover. For a finite family statement, include its mirrors too. Triangle width across the segment, \((\sqrt3\cos\theta+\sin\theta)/4\), increases there and exceeds \(\delta\) at \(20/64\). For this and the narrow-angle test, use \(\sqrt3>1.732,\ \cos t\ge1-t^2/2,\ \sin t\ge t-t^3/6\) at the positive arguments. The segment midpoint satisfies \(|x|+1/4+\cos\theta/2<1.114\), hence \(|x|<27/64\). All abscissae have magnitude below \(7/8\) by the base vertices. Vertical extent is at most \(\delta+1.114(20/64)<0.836\). Comparing heights with the base and apex gives \(7/32\pm5/8\).

A chord of length at least \(0.77\) differs from the segment direction by at most \(11/16\) modulo \(\pi\), since \(0.77\sin(11/16)>\delta\). Half-turn symmetry gives the representative interval \([-11/16,1]\). The full interval \([-101/32,101/32]\) covers a full turn. The auxiliary chord \(2t\) exists since the difference body contains the disk of radius \(w\) and the checker verifies \(2|t|\le w\). For \(t_y>20999/100000\) and \(\theta<1/25\), vertical extent is at most \(\delta+1.114/25<0.533\). Comparing both ends with the base and apex puts the midpoint in \(7/32\pm1/8\). The angle restriction is tested on the whole box.

## Error and exclusion rules

The Horner recurrence evaluates the degree-40 complex exponential polynomial, truncating toward zero. A unit truncation at stage \(k\) costs at most \(4^k/k!\) units, with sum less than \(e^4<55\). The Taylor remainder per component is at most \(S4^{41}/41!<1\). Thus 56 units per component suffice. After complex multiplication by a point of norm at most one and flooring both components, the norm error is below \(57\sqrt2<120\) units. The cache checks the full angle key.

Let \(\eta=h/S\) denote angular halfwidth and \(F=f/S\) the rounded-up value of \(\eta^2/4\). Put \(\xi=\sin s/\eta\) for angular displacement \(|s|\le\eta\), or zero at zero halfwidth. Then \(|\xi|\le1\) and \(|\cos s-(1-F)|\le F\). For computed rotated vector \(y\) in grid units, the true vector has norm at most the code's checked bound \(L=\operatorname{top}(|y|^2)+120\). A valid error in grid units is
\[
 FL+120(1+\eta+F)+2\sqrt2.
\]
The last term covers flooring both scaled vectors. The code rounds upwards and pays eight units for these floors. Its motion radius includes the linear terms as well. The fixed apex is enclosed by its checked square-root floor with one unit of error.

For lists longer than five, the projection test combines coefficients when vertices share a model, and otherwise bounds them separately. Both signs of the sole undecided step must give at most two cyclic changes. Deleting any zero preserves this condition. For shorter lists Cutler's cycle lemma also permits repeated vertices. The constant, linear and quadratic terms agree with expansion of the cycle. For centers \(p_i\) and the two error bounds \(e_i,r_i\), the loss due to remainders is at most
\[
 \sum_i e_i\bigl(|p_{i+1}-p_{i-1}|+r_{i+1}+r_{i-1}\bigr).
\]
This may charge products of remainders twice, which is safe. Diagonal terms use \([0,1]\) and mixed terms use \([-1,1]\). Each inexact linear floor costs an additional unit in the constant to allow negative coordinates. Leaves use a strict weighted lower bound after subtracting the absolute combined coefficients.

## Coverage and arithmetic

Contractions take the minimum of each row on the current box and allow rounded-up displacements from the minimizing end in each coordinate. If the minimum exceeds the threshold, subsequent clipping of that empty box is harmless. Otherwise \(|\xi-s/\eta|\le\eta^2/6\) explains the angular expansion. Requested byte intervals are widened to include these bounds and rounded outward again to the center and radius grid. A split gives two closed children of radius \(\lceil r/2\rceil\) shifted by that amount in either direction. The space is copied by value, so the first child cannot alter the second. Model and chord insertions require existence of some independent placement in the ranges already justified. Both children are parsed, every terminal needs a valid exclusion and the checker requires exact end of file.

I recommended guarding the last signed product with `c>0`, checking coordinates before evaluating absolute values, and constraining integer arguments before conversion. These changes were present on my second reading. C++20 gives the required arithmetic right shifts.

* A split increases the farthest endpoint by at most one grid unit. Contraction adds at most twice `step` through rounding center and radius. In fewer than 500 levels this adds less than \(2^{-14}S\). Translation centers and halfwidths stay below \(S\) in magnitude and angles and angular halfwidths below \(4S\).
* With normal IEEE binary64 square-root behavior below \(2^{116}\), `top` lies at most 128 units above the true root. The lower inequality is checked by integers. I suggested also checking the upper margin. The center and angular coefficient have norm below \(5S\), the error below \(5S\), and motion radius below \(12S\). The three coefficient norms sum to less than \(7S\). Horner intermediates stay below \(56S\) per component by the factorial bound.
* For at most 31 points, the absolute sum for the row constant before division is bounded by \(31(25+5(10+24)+49)S^2+15S<2^{116}\). Each linear coefficient is bounded by \(31\cdot5\cdot10 S^2\). Rounded row entries have absolute value below \(2^{61}\) by a runtime check. Contraction slack stays below \(2^{117}\) in absolute value. At most 32 weights of at most \(2^{43}\) give each combined coefficient below \(2^{109}\) in magnitude. Subtracting 15 magnitudes stays below \(2^{113}\) in absolute value. Only a positive remainder is multiplied by 20,000, so the product is below \(2^{124}\). The right side is below \(2^{114}\).

**Combined claim.** Verify the width input and check that successful command rectangles cover every one of the \(20\cdot54\) grid cells. Record model files, input trees, compiler flags and statuses. With those conditions this checker establishes the bare-tree threshold independently of Cutler's original implementation and stronger polygon-cap computations. It does not verify the stage 3b extension.

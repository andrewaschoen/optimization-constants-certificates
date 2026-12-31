# A lower bound of 1031/500 for the shortest knotted paper Möbius band

The proposed bound is \(C_{22f}\ge1031/500=2.062\). It applies to smooth isometric embeddings of the flat strip with the Möbius identification, unit width and a knotted boundary, with no restriction on the core or framing. This is a computer-assisted argument with AI review. It retains the verification marker \(*\). The C++ proof program is the one used for [2.060](https://github.com/andrewaschoen/optimization-constants-certificates/tree/bdd59a6957bdd900d8849c39afa2be1e34cfc086/22f/lower_2060). The target, subdivision plan, receipts and checking tools change.

## Which competitors must be excluded

Let \(B=1031/500\). If there is a competitor of aspect ratio \(0<L_0<B\), retain the centered substrip of width \(w=L_0/B\) before dilating by \(1/w\). The reflection in the quotient preserves each centered substrip. The two edge lines together trace one embedded circle, varying by a smooth isotopy as the width decreases continuously from 1 to \(w>0\). Dilation preserves this knot type. The new band has width 1, length exactly \(B\), and extends smoothly and isometrically past both edges. This suffices for a lower bound on the infimum. No exclusion of an untrimmed example at equality is required.

## From a trim to five parameters

[Foundations](proof/1-foundations.md) derives the characteristic lines and the T-pattern. This is the T-pattern method of [R. E. Schwartz](https://arxiv.org/abs/2308.12641), with an interior trim used to keep the endpoints disjoint. The frame equations imply straight lines across every nonflat point. A horizontal characteristic would continue as a straight line in the periodic lift, which is impossible. Distinct characteristics meeting the core have slope difference bounded by twice the label difference on the original unit strip. Extend their slope by linear interpolation across flat gaps. For each retained transverse coordinate the label map is strictly increasing with a uniform positive lower slope. A point not on a nonflat characteristic has zero frame derivatives, so the extended lines are straight there too.

The configuration cylinder of two consecutive labels modulo a period has a sphere as its two-end compactification. The oriented dot and scalar triple products in RULINGS negate under exchanging the labels and advancing the earlier one by a period. If they never vanished simultaneously their argument could be lifted on the sphere. Its change between poles would be both an odd multiple of \(\pi\) and its own negative. Thus disjoint, coplanar perpendicular crosscuts exist. At least one stays strictly on one side of the intersection of the supporting lines. Use it as the stem.

Take \(L=B\), and write the other segment as \(A=(-x,0),B'=(y,0)\) and the stem as \(D=(0,v),C=(0,H)\) in their plane. The notes call the right endpoint \(B\). Reflect the whole figure if needed to place a maximum of the base height on \(B'D\). Both signs of all signed coordinates are retained. Write
\[
 a=x+y=\sqrt{1+t^2},\quad h=L-t,\quad
 K=H-v=\sqrt{1+\beta^2},\quad x,y=a/2\pm\omega .
\]
The trapezoid after cutting the band gives upper arc lengths \(p,q=(L+t)/2\pm\delta\) and base lengths \(l,l_-=h/2\pm(\delta+\beta)\) from the respective right and left ends to \(D\). In the development the first quadrilateral has vertices \((0,0),(t,1),(p+\beta,1),(p,0)\). Its reflected companion reverses \(\delta,\omega,\beta\). The two developed diagonals to \(C\) are proper cutting arcs, since their longitudinal displacements have magnitude less than \(L\).

Put \(r=p-t, E=H^2-1, f=(L+t)\delta-a\omega, j=h\delta+a\omega\). The chord and diagonal slacks are
\[
 F,G=F_0+\delta^2-\omega^2-E\pm f,\qquad
 J,J_-=J_0+\delta^2-\omega^2-E\pm j,
\quad F_0=(L^2+2Lt-5)/4,\quad J_0=(L^2-2Lt-1)/4 .
\]
All are nonnegative. In particular \(F=p^2-x^2-H^2, J=1+r^2-y^2-H^2\). Summing the two chord inequalities and then the two diagonal inequalities as vector lengths gives \((L+t)^2\ge a^2+4H^2\) and \(h^2\ge a^2+4E\). The latter uses \(p-t,q-t>0\), since \(h\ge a\) first gives \(t\le T=(L^2-1)/(2L)<1\) and \(p,q\ge1\). Hence
\[
 .748156/4.124\le t\le 3.251844/4.124,\quad
 E\le\min(F_0,J_0)\le .312961.
\]
For any two rim points with shorter boundary separation \(d\le L\), two developed paths bound the chord by \(\min(d,\sqrt{1+(L-d)^2})\le (L^2+1)/(2L)\). Thus \(|x|,|y|\le T\), and \(a\ge1\) forces both above \(1/8\) and \(|\omega|<3/8\). Since \(f+j=2L\delta\), the nonnegative slacks give \(2L|\delta|\le(L^2-3)/2+2\delta^2\). The larger branch is impossible by \(p,q\ge1\). Consequently \(|\delta|\le(L-\sqrt3)/2\) and both \(|f|,|j|<1\). Also \(|\beta|<1,0<v<.22\). In particular using a binary literal for .22 leaves ample slack.

This is exactly the initial domain of [data.h](data.h). Its intersections use these inequalities, inverse linear substitution for \(\delta,\omega\), and the two chord bounds \(l\ge\sqrt{y^2+v^2}, l_-\ge\sqrt{x^2+v^2}\). The interval called E in the side test in doubleh.h instead denotes the side excess \(l^2-y^2-v^2\). Flipping the data for a local calculation preserves the original maximum convention for tests that need it.

## Why a leaf excludes a knotted competitor

The seven appendices reproduce the relevant earlier derivations with their local variable names and equation numbers. Older special numerical examples or intermediate implementations do not define the target. The bounds above and STRETCH supply the domain throughout. Only the tree path of [main.cpp](main.cpp) is used. The argument combines the following facts.

* A proper strand in a truncated cell that misses a cutting arc is boundary-parallel. Intersect the band with the cell sphere transversely and open along the cut. The strand and the sphere arc bound a disk. Remove residual intersection circles by innermost disks away from both endpoints. This works for a nonconvex polygonal prism as well. Where every cell has this property, straighten the arcs relative to their endpoints into disjoint projected interiors, obtaining a simple projection. See [STEP §1](proof/2-rays.md#step).
* On matched rims the kernel \(1+(u-s)^2-|P(u)-Q(s)|^2\) in longitudinal coordinates is nonnegative and vanishes with its gradient at a ruling. Its mixed derivative is \(-|P'-Q'|^2\). Thus each endpoint deficit is monotone between matched labels. The two full deficits have product at most the opposite arc excess when that excess is at most four. The ellipsoid maximization and the equal-height perturbation proving this are in [LORENTZ](proof/1-foundations.md#lorentz). In the half-deficit notation the product bound is divided by four. The two orientations use different excesses.
* A regular base level between the exterior endpoints has odd multiplicity. If no single crossing is possible in a window, almost every level there costs at least one extra crossing in each direction. Coarea therefore bounds the combined lengths of such windows by \((h-a)/2\). The available amount decreases when a prefix outside the counted windows or a vertical excursion is accounted for. The same principle in angular coordinates selects the other faces. A boundary arc and a cutting arc have separate clearance requirements.

| Return codes | Exclusion and derivations |
|---|---|
| 0, 13 | Empty T-data after contraction, or an impossible opposite half at a prescribed abscissa. See [STRETCH](proof/1-foundations.md#stretch) and [OVERSHOOT](proof/2-rays.md#overshoot). |
| 1, 2, 5 | [Vertical variation](proof/2-rays.md#vertical-variation), [equal-level cuts, DUAL and SPLIT](proof/3-variation.md). Bound the two support losses and charge horizontal variation at the base peak. The Fast dispatch chooses a trial pair before checking the same inequalities. |
| 3, 6, 9, 11, 19 | [POLAR and ORBIT](proof/2-rays.md). Unfold absolute angular speed. Test the resulting angular budgets by half-angle products. ORBIT improves just one rim arc, keeping its diagonal separate. |
| 4, 7, 15, 16, 18 | [STEP, WINDOWS, ANNULAR, SLOPING-ANNULAR, QUADRANT, DISK-CODE](proof/2-rays.md). A unique level permits two ray origins. Disk clearance controls an actual arc. A separate support supplies the requisite cut. Code 15 can also use the local test. |
| 8, 14 | [TENT, LOCAL-COST and PAID-HEIGHT](proof/3-variation.md). Retain the deficit before and after the marker. For the improved post-marker estimate the implemented guard includes both \(2m\beta_+\le K\) and \(\lambda K\ge\beta_+\). Negative slope permits bounding the residual term by zero. |
| 17 | The two widths can differ. See [prefix costs](proof/4-prefix.md), [contacts and signed widths](proof/5-contact.md) and [reflections, travel and separate supports](proof/6-support.md). The final paired branch uses two complete eligible arm choices with a common price. |
| 20 | [SINGLE-GATE](proof/7-gates.md#single-gate) spends forced return travel on the opposite arc by unfolding at its mate. This requires the positive-factor and product guards. The second vertical alternative uses the section argument below. |
| 21, 22 | [DOUBLE-HORIZONTAL](proof/7-gates.md#double-horizontal), DOUBLE-PRICE and the refinements below. Both orientations and every cut-level bracket must succeed. Code 22 records a successful call with the refinement flag set. |

Codes 10 and 12 have no dispatch. A return of zero from the predicate dispatcher means subdivision is still needed. Leaf counter zero is reserved for an unsuccessful data contraction.

### Signed widths and the tilted prefix

In each side's outward coordinate write \(h_i\) for the infimum of regular positive levels with one base crossing, or the side radius if none. Up to the first hit of \(h_i\) a discarded prefix cannot enter the open counted windows. For any shorter time \(s\), put \(D(s)=s+X(s)-y\). The cost
\[
 D(s)+\int_s^l(1-|X'|)\,ds
\]
is nondecreasing, with derivative \(X'+|X'|\). Write \(D^*\) for its value at the first hit. The remaining positive travel is half of \(l-y\) minus half the cost. Thus \(\sum_i(h_i+D_i^*/2)\le (h-a)/2\). A successful nominal width rules out \(h_i+D_i^*/2<w_i\), including for asymmetric widths. Strict interval sums certify the final contradiction.

A tilted prefix can collect its price through a later point with height at least \(v\), including the end. It need not have collected it at the prefix itself. In [the tilted calculation](proof/4-prefix.md#tilted-null-review), the lower-arc inequality follows by integrating \(C|X'|+SY'\le1\). The height terms cancel. The residual potential is subtracted on the original low-cost branch. The arctangent uses a lower endpoint followed by the alternating lower polynomial through degree eleven at the half-angle argument in \([0,1)\). In Asym the first reduction already bounds the scarce level under the nominal-width hypothesis. The next trial time is fixed from that bound before improving any price. An early height supplier is covered by the separate direct chord bound. In the two-arm calculation the unreduced bracket is restored before choosing the time and the full suffix to D is available. These uses retain one prefix price at a time.

## The three refinements used by the two-arm test

Use local outward coordinates on each side, so the upper arc has endpoints \((y,0),(0,H)\), length \(q\), and excess \(G=q^2-y^2-H^2\). Its paired base half is on the opposite side. The local base half from \((y,0)\) to \((0,v)\) has length \(l\) and pairs to the opposite upper arc, with excess \(F\). This distinction determines the indices in [doubleh.h](doubleh.h).

### 1. Sloping exterior rays

Fix the regular unique level \(u\) and take \(\eta=Y-\lambda(X-u)\), \(\lambda\ge0\). The other orthogonal coordinate before normalization is \(X+\lambda Y\). Integrating the absolute speed in the first coordinate and the signed speed in the second gives
\[
 \operatorname{Var}(\eta)^2+(y-\lambda H)^2\le (1+\lambda^2)q^2.
\]
Endpoint difference is \(D=H+\lambda y\). The excess variation is at most \(2b\), with
\[
 b=\frac{(1+\lambda^2)G}{2(\sqrt{D^2+(1+\lambda^2)G}+D)}.
\]
A band of levels strictly between the endpoint values of width greater than \(b\) contains a regular level crossed just once, by parity and coarea. Positive levels below \(H\) are between those endpoint values. On \(X\le u\), a hit at \(\eta\le z\) would have \(Y\le z\). Clearance of that closed quadrant therefore forces the hit onto the exterior ray. In this chart the opposite upper arc reaches at most
\[
 R=G_*/[2(\sqrt{y_*^2+G_*}+y_*)]
\]
past the axis. Indeed its horizontal variation must pay its displacement plus twice any overshoot, with vertical displacement \(H\) still required. For a bracket \([a_0,a_1]\) containing the limiting unique level, the opposite ceiling includes \(\lambda(R-a_0)_+\). The exterior base bound subtracts \(\lambda(X-a_1)\). This preserves convexity of the reciprocal and affine branches of DOUBLE-HORIZONTAL §6 up to the exterior endpoint. Beyond it the relaxed affine bound is nonincreasing. The code checks the bracket start, the reciprocal switch and the exterior endpoint or uses the coarser global bound. A switch outside the range only weakens the maximum.

A small increase of the certified ceilings is permitted by strict arc clearance and compactness. This provides the strict extra width above \(b\) and allows actual regular unique cuts tending to the two infima from above. The upper arcs must clear the respective verticals up to both the horizontal connector and ray origins. The central strand lies below a common connector chosen just above its actual maximum. This works even if the two calls used distinct upper bounds for that maximum. Each exterior cell misses the stem by abscissa. The upper cell misses the base ruling since all three levels are positive. Truncation gives four balls including the one above the stepped graph, to which STEP §1 applies. If the central strand is nontrivial, every ruling must hit its convex cell, leading to the common section below.

### 2. Coupling arclength and horizontal variation

The positive variation available from the opposite half is at most \(\Delta_*-f_*/2\), with \(\Delta_*=(l_*-y_*)/2\) and any certified prefix price \(f_*\) outside both windows. Thus the side infimum \(h_i\) forces an extra horizontal variation \(e=2(h_i-\Delta_*+f_*/2)_+\) on its own half, at positive levels. On the exterior portion this travel must be in the suffix by uniqueness. Interchanging capacities instead forces \((h_i-\Delta_i+f_i/2)_+\) of return travel on the other half, at negative local levels there. These are separate consequences of the same count. The latter feeds the [unfolding argument](proof/7-gates.md#single-gate). All bracket substitutions decrease these required travels, and the prices are established before tightening the brackets.

At a base point \((X,Y,Z)\) of arclength \(s\), let \(d=y-X, x_0=|X|\) and let \(d_B,d_D\) be the prefix and suffix squared-length slacks relative to their spatial chords. The half-deficits
\[
 U=a d+t s+d_B/2,\qquad V=K(Y-v)-\beta(l-s)+d_D/2
\]
satisfy \(V\le J/2\) and \(4UV\le F\). Suppose \(Y\ge Y_0\ge v\). For the inner portion, horizontal variations at least \(d+\alpha,x_0+\nu\) imply
\[
 s\ge\sqrt{(d+\alpha)^2+Y_0^2},\quad
 l-s\ge\sqrt{(x_0+\nu)^2+(Y_0-v)^2},\quad
 d_B/2\ge d\alpha+\alpha^2/2,\quad
 d_D/2\ge x_0\nu+\nu^2/2 .
\]
These follow by integrating absolute horizontal speed together with both signed transverse speeds. Here \(d>0\). For \(X\ge0\) the total excess is at least \(e\). At \(X<0\) the required return from the negative half-line cannot count as any of the positive-window crossings. Thus on the charged side one still has \(\alpha+\nu\ge e\). On the opposite side, using only full variation \(y+e\), the required excess is \((e+2X)_+\) at negative \(X\). The lower endpoints of the search in innerBelow follow by requiring the sum of horizontal variations to be at most \(l\). Reducing the extras to their required sum weakens every exclusion. The full allocation interval \([0,1]\) and the full position range are covered by closed subdivisions. The prefix lower bound is multiplied by \(t\ge0\). For the signed suffix term use the prefix lower bound for \(\beta_+\) and the suffix lower bound for \((-\beta)_+\).

In outerBelow use \(X\ge0,\nu=e\) and the actual prefix displacement \(|d|\), including \(X>y\). The variation lower bound gives \(X\le(l+y-e)/2\). Write \(k=Xe+e^2/2\) and
\[
 s_0(Y)=\frac{l^2+y(y-2X)+v(2Y-v)}{2l},
 \qquad (d_B-d_D)/2=l(s-s_0(Y)).
\]
Set \(b=l(s-s_0(Y_0))\). Since \(v\ge0\) and the ordinary cap bounds \(Y\), lower bounds on the two slack halves are
\[
 \max(0,k+b)-v(Y_{\rm cap}-Y_0)_+,\qquad \max(k,-b).
\]
This explains the asymmetric subtraction, including on an inclined exterior where the minimum threshold is taken at the left end. Split the allowed arclength interval at the clipped value \(s_0(Y_0)-k/l\). On each piece the factors are affine. If both are positive at both ends the product is log concave, so its minimum is at an endpoint. The alternative test \(V>J/2\) needs only the two lower bounds on \(V\). The numerical intervals for the clipped turn enclose it for each actual tuple. Strict tests against these lower bounds are sufficient. An unsuccessful internal search confers no exclusion.

### 3. A common focal section

When the central strand is nontrivial, a slightly enlarged smooth convex body meets the interior of every ruling, with the upper rim still outside. The first-hit curve from that rim is a simple sphere arc. Its seam chord closes it to a core, since a graph in the ruling coordinates closed by its jump at the seam can be rounded in a narrow seam neighborhood to a continuous interior section and contracted along the fibers. This core is unknotted. The normal line winding relative to a spanning disk is the absolute azimuth change along the arc divided by \(\pi\). See [LOCAL-SPHERE and the framing comparison](proof/1-foundations.md#local-sphere). This argument is confined to the localization branch. There is no initial assumption on the knot type of the core.

In [single.h](single.h), section checks both extension exclusions from SECTOR-GATE (1) and the two zero-slope supports. In particular the first-hit homotopy and the two material triangles avoid the supporting line of the base except along the seam. At a single common \(X=\tau\), the lower tests in SECTOR-GATE (2) ensure the material-disk covering at a positive height \(c\). It remains to put intersections of the four paths from exterior endpoints to the apex above that same height. For horizontal separation \(d\) from one exterior endpoint to this plane, a hit at height \(Y\) requires length at least
\[
 D(Y)=\sqrt{d^2+Y^2}+\sqrt{\tau^2+(H-Y)^2}.
\]
If \(0<c<H\) and \(d(H-c)>|\tau|c\), then \(D\) decreases for \(Y\le c\), directly by the derivative or by comparing the squared derivative terms for positive \(Y\). Thus \(D(c)>M\) suffices for both incident paths of lengths at most \(M\). The original test \(H+d-c>M\) also suffices. Either test implies the additional boundary cover of the material triangle, since
\(\sqrt{d^2+c^2}+\sqrt{\tau^2+(H+c)^2}\ge D(c)\).
This last check is needed because the old upper-height hypothesis was used twice in the section argument.

Perturb the common plane slightly if necessary. In the two material triangles the slice arcs starting on the seam must reach height \(c\). The disk cover and reflection keep their returns to the apex in the open positive half-plane. Replacing those returns by the horizontal chord between the first stops leaves the angular increment unchanged. The stopped sections are disjoint off the seam point by embedding and injectivity of the projection on the common plane. Their closure is a Jordan curve regular at the origin. The resulting half-turn gives winding magnitude one on an unknotted core. Its two-strand boundary cable is unknotted, a contradiction.

## Arithmetic and conclusion

Assume IEEE 754 binary64 elementary operations rounded to nearest with gradual underflow and correctly rounded square root. The verifier requires IEC 559 with 53 significand bits, asserts the rounding mode, rejects fast math and disabled assertions, and is built with contraction off. For a finite computed endpoint \(x\) the one-operation error is at most \(2^{-52}(1+|x|)\). Before adding or subtracting the pad its rounded value is at least \(2^{-45}(1+|x|)\). Rounding the final sum or difference costs below \(2^{-51}(1+|x|)\). This leaves outward slack even near zero. The bound checks in [interval.h](interval.h) keep the padded results away from overflow. Reciprocal denominators are guarded positive. Root clipping implements the positive part and is applied as such or when the geometric value must be nonnegative. Minima, maxima and intersections preserve inclusion.

Binary witness choices represent the exact dyadics selected. Numerical optimization, estimates for ranking slopes, trigonometric searches, tentative corners and bisection proposals do not certify strict inequalities on their own. Accepted tests recheck the required bounds with enclosure arithmetic, exact small dyadic operations, or one-step outward guards. Each split uses a shared representable midpoint. Radial, support and prefix subdivisions require coverage of every remaining branch. Neither a failed trial nor the sample mode proves anything about an unsearched box.

The integer target is divided by 1000 in interval arithmetic. The partition denominators are powers of two at most 4096, giving exact initial binary endpoints. The denominator and index affect no geometric test after initialization. The 190 intervals cover all 128 original closed roots with only common endpoints shared. Every remaining contracted box is excluded or split into two children. Cutoffs and unresolved leaves produce OPEN. The [receipt checker](verify.py) requires every tree to complete successfully and checks all 23 counts per piece, including the identity \(2\#\text{leaves}=\#\text{nodes}+1\).

Subject to these geometric implications and arithmetic assumptions, complete CLEAR coverage excludes the normalized positive trim. The first paragraph then gives \(C_{22f}\ge1031/500\). The argument leaves equality of the infimum, attainment and optimal knot type undecided.

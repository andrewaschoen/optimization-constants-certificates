# A finite obstruction for direct convex worm covers

Let \(A^+\) be the infimum of the areas of convex planar sets in which every rectifiable arc of length one has an orientation-preserving isometric copy. The two hands of an asymmetric path are separate demands and receive independent placements.

See [the improved version](wide.md) for a stronger threshold using the same base trees.

**Theorem L (computer-assisted, first assembled version).** A finite, reflection-closed family of polygonal paths of length at most one has minimum joint hull area under independent direct placements strictly greater than
\[
                             \frac{9779}{40000}.
\]
In particular \(A^+>9779/40000\). This exceeds the bound in [Cutler, 22 December 2026](https://hexagonmath.org/2612.06216v1) by \(1/40000\).

We use Cutler's public [multiplier trees and sources](https://doi.org/10.5281/zenodo.25544530) throughout. The changes are a new partition into two verification regimes, simultaneous transfer of excess-area estimates across intervening sides, additional rational tests in the difficult region and an exhaustion at higher thresholds. We use the mathematical lemmas of [the original text](../refs/cut.tex), particularly the cyclic-list lemma, the area identity and the representation of narrow angular intervals. The earlier claimed global numerical bound is unnecessary for the inference.

## Tests and compactness

Take the segment, the two sides of an equilateral triangle of side \(1/2\), the broad chains in the [width](caps/mini-input/broad.py) and [four-sided](caps/mini-input/Quadrilaterals.cpp) tests, the triangle and quadrilateral libraries ([32](caps/mini-input/paths) and [600](caps/mini-input/Chains.h) records), the original [models](band/mini-input/list.h) with their [patterns](band/mini-input/patterns.h), the [128 further paths](band/mini-input/xp.h), the [80 additions](band/mini-input/p5) and the four augmented lists in [the last input](a7/mini-input/). The last lists include the 80 additions. Their new coordinates are integral multiples of \(2^{-20}\). Include the mirror of **every** demand. Duplicates make no difference. Auxiliary chords are consequences of a width constraint. They are never used to require that a prescribed unit direction be covered without rotation.

Throughout, the original formulas for models have their exact mathematical meanings, with enclosures certified as in Cutler §§3–5 and the arithmetic appendix. For a rational test in the additional libraries the check sums integer upper bounds on its link lengths. The charges are certified by integer square roots or by comparison of their squares with the squared link lengths. In particular the procedure for finding rational test vertices can be discarded once the lists are fixed. A path of positive length at most one is covered if its length-one dilation is covered, by contraction about any placed point and convexity. If only simple arcs are to count, take the extreme vertices of the polygonal hull. Their order of first visit costs at most the original length. A shortest open tour has no crossing, by reversing the intervening portion of a crossing tour. No three distinct extreme vertices are collinear. This gives a simple demand with the same hull, also covering the degenerate cases of points and segments.

Place the equilateral triangle in a fixed position by a direct motion. In any sequence of these joint hulls with bounded areas their diameters are bounded. Indeed if a chord has length \(d\) and the transverse width is \(w\), the two triangles on the chord show \(dw\le 2|K|\), and the fixed triangle has positive minimum width. The rotations are compact, all translations are bounded and the family is finite. Hence a common subsequence converges. The finite hull operation is continuous in the Hausdorff metric, and convex area is continuous. The minimum exists. It suffices to exclude a hull \(K\) of area at most the stated rational value. This gives strictness for the infimum over all covers, including nonclosed ones.

## Normalization and caps

For the rest of the proof \(q\) denotes an area threshold at least \(9779/40000\) and at most \(244700/10^6\). Any hull feasible at the asserted threshold is feasible for every such \(q\). We may reflect the *whole* configuration because the family is mirror closed. For a reflection \(J\), a direct motion \(g\) taking \(JX\) into \(K\) gives the direct motion \(JgJ\) taking \(X\) into \(JK\). This symmetry and the rotations of the triangle, together with reversal of the unoriented segment, put the segment angle \(\theta\) in \([0,\pi/6]\) relative to the base of
\[
                  T=\operatorname{conv}\{(-1/4,0),(0,\sqrt3/4),(1/4,0)\}.
\]

We use the following finite computations with the demands above.

1. The two broad tests have minimum widths greater than \(w_1=4384384/10^7\) and \(w_2=459725/2^{20}\), respectively. Check oriented hull edges, then opposite projections at their normals. A positive width between adjacent changes of supporting vertices is a positive sinusoid, so its minimum is at an endpoint.
2. Any covering triangle has area greater than \(c_3=257858/10^6\). Normalize the longest side to the unit base and write the apex as \((x,h)\), \(0\le x\le1/2\), with actual scale \(d\ge1\). A smaller triangle would require \(dh>w_1,\ d^2h\le2c_3\), hence \(1/3<h<9/16\). At normals \((0,-1),(h,1-x),(-h,x)\) summing to zero the sum of supports of a rotated demand must be at most \(dh\le\sqrt{2c_3h}\). For each terminal shape box use an affine upper bound \((m^2+r)/(2m)\) on the square root of the scaled radicand \(r\), with fixed \(m>0\). For each rotation interval choose one vertex per normal. A strict violation for these vertices at both angle endpoints and every box corner extends first by affinity in the parameters and then by sinusoidal interpolation in the angle. For angles less than \(\pi\) apart the sine interpolation coefficients are nonnegative and sum to at least one. The [independent checker](triangle/check.py) reads [905 spatial records](a6/higher03/triangle.tree), derives all angular subdivisions anew and uses exact integers. It [accepted](a6/higher03/triangle.pass) 442 path leaves with 12,682 angular pieces. The other leaves are geometrically empty. The original triangle program's unused array tail is initialized in [the producer](a6/mini-input/triangle/produce.cpp). The independent check depends only on the paths and spatial records.
3. Any covering convex polygon with at most four sides has area above \(531629/2097152>c_4=253500/10^6\). We use Cutler's two normalized charts according as a diameter is a diagonal or a side, including triangles in the first chart. The [arithmetic search](caps/mini-input/Quadrilaterals.cpp) and [detailed geometric argument](../review/caps.md) use width, diameter and nonnegative balanced triples of normals. After omitting vertices dominated by the endpoints of the horizontal diameter, each projected support is separately convex in the chart coordinates. Thus a corner maximum suffices for its nonnegative weighted sums. Vertex choices for a lower bound on the rotated path are fixed on each angular interval as in step 2. The [receipts](../batches/multi2/multi208/caps/details) give respectively 7,706,415 and 861,723 nodes, with both searches exhausted.

If \(Q\subset K\) is a triangle or quadrilateral, circumscribe \(K\) at the normals of \(Q\) by a polygon \(H\) of that many or fewer sides. With \(V\) denoting mixed area,
\[
                q\ge |K|\ge V(K,Q)=V(H,Q)\ge\sqrt{|H||Q|}.
\]
Thus the respective inscribed areas are at most \(q^2/c_i\). In particular the absolute determinant of any two chords of \(K\) is bounded by \(\delta=478738/10^6\), by applying the cap to the hull of their four endpoints. This loose value even allows \(q=246333/10^6\). It is important to apply the cap *before* the smaller auxiliary constant \(24401/10^5\) in the [initial estimates](caps/mini-input/constants.py).

The projection width of \(T\) transverse to the segment is \((\sqrt3\cos\theta+\sin\theta)/4\), increasing up to \(\pi/6\). It exceeds \(\delta\) at \(15/64\). Hence \(0\le\theta<15/64\). The width \(w_1\) gives diameter below \(1114/1000\). Comparison of the segment against both base vertices gives \(|x|<27/64\) for the abscissa \(x\) of its midpoint. The other center, angle and auxiliary chord bounds follow from [the placement argument](strict/README.md) with the smaller determinant bound \(\delta\). The strict inequalities allow all terminal boxes to be taken closed.

## The remaining area as a constraint on each additional test

Write \(F\) for the hull already placed. For an angular halfwidth \(\eta\) and angular error \(s\), use the shared variable \(\sin(s)/\eta\) in \([-1,1]\), set to zero in the singleton case. Approximate \(\cos s\) by \(1-\eta^2/4\), at cost at most \(\eta^2/4\). Translation errors scale linearly. The resulting coordinates, with outward rounding, have form \(p_i+A_i z+e_i\), where \(\|z\|_\infty\le1\). Expanding a cyclic sum of determinants gives a row
\[
                         C+G\cdot z\le 2|F|.
\]
Use the cyclic-list lemma of Cutler §5 for lists of at most five, or certify at most two cyclic sign changes in a projection for longer lists. Bound quadratic monomials by interval ranges after collecting coefficients. If \(|e_i|\le\epsilon_i\) and \(|A_i z|+\epsilon_i\le R_i\), an error allowance
\[
            \sum_i\epsilon_i (|p_{i+1}-p_{i-1}|+R_{i+1}+R_{i-1})
\]
suffices by bilinearity, with the constant and error cross terms collected first. For a three- or four-point list one may also use \(C+G\cdot z\le 2q^2/c_i\) with the appropriate cap. Weighted sums with nonnegative multipliers give immediate contradictions by minimizing the affine part on the box. Alternatively minimize all but one variable to contract its range. On returning to \(s/\eta\), expand by \(\eta^2/6\) at both ends. Splits cover both closed children.

For weights summing to one on the **unadjusted** rows, the quantity
\[
                       R=2q-\sum t_i C_i+\left\|\sum t_iG_i\right\|_1
\]
bounds \(2(|K|-|F|)\) from above. The unadjusted condition is essential, since a cap bonus would not give a lower bound on \(|F|\).

Construct a polygon \(P\) common to all possible \(F\) in the current box. For each side of a representative hull take the smaller of lower projections of its two moving endpoints on the outward normal. Every point below all these offsets belongs to every \(F\). In fact any direction is a nonnegative combination of consecutive normals, whose shared endpoint reaches both offsets. Take the hull of verified grid points in this intersection. If it degenerates, omit this test.

Let \(n_i\) be the outward normals of \(P\) scaled to its side lengths. For \(s_i=(h_K-h_P)(n_i)\), \(u_i=(h_F-h_P)(n_i)\), let \(\tau_i=(s_i-u_i)^2/s_i\), zero when \(s_i=0\). Mixed area gives \(\sum s_i\le 2q-2|P|\). Cutler's cost identity and the [transfer theorem](cascade.md), with its proof of the quadratic strengthening, give simultaneous bounds \(\sum B_i\tau_i\le R\), priced for each particular set of active sides. The first pass uses Cutler's original half-unit rule. The exceptional blocks use the improved rule that relays charges towards each active end of every intervening chain. With \(\bar u_i\ge u_i\), \(0\le\omega_i\le f_i\le\lambda B_i\), this yields
\[
 \sum_i\omega_i s_i\le \lambda R+
          2\sum_i\bar u_i\big(f_i-\sqrt{f_i(f_i-\omega_i)}\big).
\]
Call any verified upper bound on the left \(M_\omega\).

For a new path \(Y\), nonnegative determinant weights on a balanced triple must obey
\[
                  \sum_i\omega_i h_{R_\alpha Y}(n_i)\le
                        \sum_i\omega_i h_P(n_i)+M_\omega .
\]
The translation disappears. For each closed subarc of rotation angles try a fixed vertex per normal and a common triple at the endpoints. As before, a strict violation at both endpoints excludes that subarc. Alternatively, using pairs of normals which cancel just one coordinate bounds the other translation coordinate of the endpoint midpoint of the path. In this step the support relative to that midpoint is nonnegative. A fixed positive projection at both angular endpoints gives a lower bound throughout by the same interpolation. The resulting three-variable pose box can be inserted in the affine rows. Only exhaustion of all four quadrants permits rejection by this path. No step identifies its rotation with the rotation of another test.

## Finite exhaustion and error control

In units of \(1/64\), the [root grid](band/mini-input/grid) tiles \([0,20]\times[-27,27]\) in the coordinates \((\theta,x)\). Each root introduces its own valid models. The 20 interior roots are exactly the closed rectangles tiling
\[
 [0,2]\times[-5,8]\ \cup\ [2,4]\times[-3,9]\ \cup\
 [4,6]\times([-9,-3]\cup[3,9]).
\]
The base clips used in the interior verifier contain the entirety of this set. The other 73 roots meeting \(\theta<15/64\) are checked with full horizontal range and only the closed angle clip. The remaining 18 roots are excluded by the angle estimate. The original multistage assignment of the outer roots is unnecessary.

| Verification | Base leaves | Deferred boxes | Blocks accepted | Threshold in billionths |
|---|---:|---:|---:|---:|
| [Outer, A](fullA/fullA01/outer/) and [B](fullB/fullB02/outer/) | 8,416,924 | 4,694,468 | 612 | 244600000 |
| [Interior A](a3/bandA05/), [B](b3/bandB01/) and [D-4](../batches/pilots/pilots01/lower/) | 8,556,817 | 5,513,992 | 673 of 682 | 244550000 |
| [First continuation](a4/continuA03/ledger.json) | | | 5 | 244480000 |
| [Fixed-path continuation](a7/raised01/ledger.json) | | | 4 | 244475000 |

Base exclusions and contractions used \(244700000\) in the interior and \(244600000\) in the exterior. All are valid at the minimum threshold. The programs partition deferred boxes in order in blocks of 8192, with the last block of each root shortened as necessary. A complete pass ending before exhaustion may return its pending boxes as a new obligation, with their exact count and digest. On an error or timeout we used the retained **input** to that block. An unsuccessful branch of the research supplied no new exclusions. See the [nine-block audit](../review/refine.md) for the five first continuations and an earlier weaker run on the four final inputs. The [interior join](a7/raised01/audited) includes the strengthened four blocks and the [outer join](fullB/fullB02/join-outer) covers every other required cell. The union excludes the entire domain. This proves Theorem L. \(\square\)

For computational error bounds see [base and adaptive arithmetic](../refs/cut.tex) Appendix B, [additional charge bounds](cascade.md), [executable review](../review/refine.md), [outer dimensions and arithmetic](../review/outer.md), [initial geometry](../review/caps.md), and the [port review](../review/lower.md). The placement grid is \(2^{-46}\), with degree-40 sine and cosine remainders below a grid unit for arguments of magnitude at most four. The fixed polygon grid and additional path grid are \(2^{-20}\). The rational half-angle grid runs from zero to one in steps of \(1/2048\) in each quadrant. Each component lost to rotation truncation costs at most one grid unit. The actual inequality checks use integer enclosures. Floating arithmetic proposes pivots, multipliers, paths and intervals. We require a clean exit under nonrecovering undefined-behavior sanitization for every accepted C++ arithmetic verifier. Python arithmetic checks use arbitrary-precision integers.

**Scope of verification.** This is a computer-assisted proof using adapted source code. The counted union is independently checked at the level of receipts. The triangle bound has a short separate implementation. The [bare-tree calculation](strict/README.md) has an independent [successful check](fullB/fullB02/join-bare) of all 17,428,635 leaves at \(9749/40000\). The larger lower bound uses the modified adaptive arithmetic and the four-sided search. The latter now also has a [separate integer verifier](quadcheck/README.md) with a [successful receipt](quadcheck/quad01/verified). Neither the coverage parser nor the bare-tree calculation independently verifies all of that arithmetic. No formal proof is claimed.

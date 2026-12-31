# A proposed lower bound of 3.35 for knotted folded ribbons

Andrew Adams Schoen · 31 December 2026 · unrefereed, AI-assisted

For [problem 22g](https://github.com/teorth/optimizationproblems/blob/7ae97081fe22dddf0032de7b07a399c08e6e44ae/constants/22g.md) the claim is
\[
 C_{22g}\ge 67/20=3.350.
\]
The same lower bound holds for annular and Möbius ribbons. It is uniform in knot type and number of folds. The infimum and possible extremizers remain open.

**Status.** This is a proposed computer-assisted proof. The programs below test the finite inequalities after the geometric reductions. The reductions from knotting and the analytic inequalities are mathematical arguments that require review. The programs do not verify those arguments. In particular, check the alternating-line selection, the rim-return argument and the perpendicular cutting argument, the shared shear estimates and the four-point geometry. The appendices are research notes, with earlier constants and some auxiliary results retained to make the derivations readable. The parameters in this file and the branch notes govern the computation. No claim about a different layer convention is required.

## Model and width restriction

Use the disjoint projected fold segments of [Yoo, pp. 1–2](https://arxiv.org/pdf/2601.10278v1) and the layer rules (L1)–(L3) of [Yaromych, §5](https://hexagonmath.org/pdf/2612.10171v1). The nontrivial knot is the core, and w is the full transverse width. The developed strip closes by translation or by translation with transverse reversal. Actual creases are transverse straight segments between the two rims. Each panel maps isometrically and the next panel reflects across the crease.

Suppose a ratio r strictly below 3.350 exists. Choose an intermediate ratio L below 3.350 and greater than both r and 3.34999. Keep the concentric fraction \(r/L\) of the original width and dilate to width one. This operation leaves the core, its crossings and its layer comparisons unchanged up to dilation. Each crease only shortens before scaling. In particular all gaps along the two sides of each developed panel become positive since their average is positive, even if one originally vanished. We can therefore use strict inequalities at the lower endpoint 3.34999 without a separate preliminary bound. No compactness of competitors is involved.

Each point of a closed trimmed face was interior to the original face or is on the relative interior of an original fold. At a fold all third sheets come from original interiors, by disjointness. Rule (L2) puts them on the same side of both incident sheets in the order. Merge the two incident sheets at their identified material point. Rule (L1) and the fixed comparisons on overlaps then give a strict order on distinct preimages. The comparisons are continuous on the distinct-pair space since the finitely many closed face-pair charts give compatible signs. Rule (L3) has no overlapping folds to resolve here.

Use the [exact PL lift](gate/fans.md) of this order. At the vertices of a barycentric subdivision of the planar arrangement put sheets at their ordered ranks and interpolate. The gap on a cell is strict at its barycenter and weak on its closure, giving a strict gap in the relative interior. The lift has the prescribed diagram. If using the collar definition of a lift, one can start with slightly less trimming, then on the desired substrip flatten the normal coordinate \(|p|\) at a crease to \(\max(|p|,\delta)\). Interpolate heights monotonically between the two sheets at \(p=\pm\delta\) for fixed tangential coordinate. For small positive \(\delta\) the collars are disjoint. Compactness and (L2) exclude any third sheet between these heights, using the slightly wider strip at the ends. This varies through embeddings down to the exact lift as \(\delta\) decreases to zero. With a common positive collar the two choices of heights interpolate through embeddings because the comparisons and direction of each wall agree. This justifies using the same knot when an admissible diagram is interpreted by collars.

## Common notation

Use the [strict strip conventions](gate/model.md). On the developed cover, s is core arclength, p is signed shear and the rulings have endpoints at longitudes \(s-p/2,s+p/2\). Interpolate p linearly between actual folds. The side lengths give \(|p'|<2\), so each panel is foliated. Write A and B for the planar endpoints, \(Q=B-A\), \(|Q|=\sqrt{1+p^2}\), and take a real lift of the angle of Q. On each panel Q is the image of the vector \((p,1)\) by a fixed orthogonal map. Its angle has derivative \(\sigma p'/(1+p^2)\) with a sign depending on the panel. In particular the speed is at most 2. The segment length and crossing tests on actual gates use disjointness of **projected** folds. Auxiliary rulings need not be mutually disjoint in projection.

The angular estimates are [the two-gate bound and closed winding theorem](gate/pair.md), with [record selection](gate/record-selection.md), [homogeneous blocks, §§4, 7–8](gate/winding-audit.md) and [the sharp open-span estimate](angle/sharp-span.md). The latter has the one-panel endpoint extension in [arbitrary endpoints](gate/time-pairs.md). They apply to turns with backtracking. The estimate \(F<.0215\) on the open-span loss is also checked in the program.

## Annuli

Apply [the annular reduction and tests](est/ANNULUS.md). Here is the dependency order.

1. Winding is even, and \(L\ge\sqrt3 |m|\) forces zero. Each direction of travel between the extremal angles obeys the open-span estimate. Extrema occur at actual gates by monotonicity within panels. The resulting oscillation is below 3.080.
2. [Alternating lines, §§1–5 and 7](gate/dual-lines.md) gives a winding path of strict separators with four alternating actual creases. For the essential loop the obstruction already follows from distinct cap data at the two constant-sign poles. The additional marking argument handles repeated summands too. [Pair balance](angle/balanced.md) uses a fixed opposite pair at each one-gate replacement to obtain an actual pose with the required signs. This is a selection from an arbitrary ribbon, with no assumption of symmetry, alternating knot type or primeness.
3. Apply the [depth and displacement bounds](angle/depth.md) at that pose. Among their inputs are [phase](angle/phase.md), [phase cancellation](angle/phase-radius.md), [the variable angular threshold](est/VARIABLE.md), [the transformed endpoint test](gate/boost.md), [rim diameter](angle/rim-diameter.md), [common weights](angle/support.md), [the phase line](gate/phase-line.md) and [the rim ellipse](gate/rim-ellipse.md). For the integer endpoint and trigonometric estimates see the [first rounding note](angle/balanced/README.md) and [depth rounding note](angle/depth/README.md).
4. Use [the two-rim length comparison, local phase cancellation and nonlinear matching inequality](est/IMBALANCE.md) on the boxes meeting their sign hypotheses. Apply [joint shear and common phase](est/JOINT.md) to improve the arc and cancellation costs. At target 3.350, radius 1.540, [the four-variable checker](check_annulus.py) eliminates all 456,982 terminal boxes. The strict assumption \(L<3.350\) is contradicted. The phase and edge tests are necessary inequalities, so using only a finite list of trial weights suffices.

## Möbius strips

### Diameter

Take \(3.34999<L<3.350\). The [intrinsic chord comparison](gate/mobius-diameter.md) gives \(D\le D_L=(L+1/L)/2\) for projected diameter D. Use the [interior order lemma](gate/mobius-order.md) with [the panel-level construction](gate/all-points.md) and the [gate shear bound, §3](gate/mobius-gate.md). The latter gives \(|p|\le L-2\). For a near-diameter pair the [complementary chord](gate/short-lap.md) consequently meets the interpolated gates in order.

The [new diameter argument](est/VECTOR.md) adds the two projected rim extensions as vectors. It bounds the inclination of a returning crease, then uses directed contact order to place the two marks of the return on the shorter rim arc. An inclusion-minimal cover lets us count signed displacement on overlapping returns. For the ten later steps, variation in orthogonal directions gives a stronger inclination bound.

Apply the [height dichotomy](est/HEIGHT.md) with the revised split at .50 in the clearance tests. A small ordinate range directly controls the two parts at a cut. A large range gives two efficient directed paths. Counting relative to their two directions decreases the remaining length available for returns.

Follow the [eleven steps](est/FEEDBACK.md) in order. The first excludes \(0\le D_L-D\le .056\) directly. After each step use the center and directional arguments below, with the width proved at that step. Integration bounds the maximum sum of orthogonal variations and supplies an input for the following step. Excluding the next ten intervals gives \(D<D_L-.073\). The integer checker covers the entire length interval on each box, including both endpoints, and subdivides only the diameter gap and relative diagonal deficit. The final argument also uses distances to the three contacts of a minimum enclosing disk and the cyclic order of a fourth rim point.

### Centers

For each successive gap \(z_0= .056,.060,.063,.065,.067,.068,.069,.070,.071,.072,.073\) set \(T=3.350,\ D_*=(T+1/T)/2-z_0,\ P_*=\sqrt{D_*^2-1},\ q=T-2P_*\). We may round \(D_*\) upward by directed interval arithmetic. We have \(0<q<P_*\). The disk enclosing the projected rim has least radius R with
\[
 R\le D_*^2/\sqrt{4D_*^2-1-q^2}<1.
\]
For two supporting points use \(D_*/2\). For three, [the three-gap argument](gate/radial-floor.md) gives \(q_i=\sqrt{(d_i^2-1)_+}\le P_*\), with sum at most T for the three chords. Concentrate the increasing convex half-angle function at \((P_*,P_*,q)\). The comparison triangle has sides \(D_*,D_*,\sqrt{1+q^2}\) and the displayed circumradius. It is acute since \(0<q<P_*\). A larger R would make the sum of the three half-angles less than \(\pi\).

Let U be the open intersection of unit disks about all rim vertices, equivalently all rim points by convexity. Its closure is the intersection of the closed disks since R is below one. Its minimum width exceeds \(v= .1562,.1598,.1625,.1643,.1660,.1669,.1678,.1687,.1696,.1704,.1713\), respectively. Otherwise put \(u=1-\operatorname{width}(U)\ge1-v\). The [minimum-width lemma](gate/center-minimum.md) applies since \(R-u<\sqrt{1-R^2}\). It gives
\[
 R\ge uD_*^2/(D_*^2+u^2-1),
\]
increasing in u on this range because \(D_*^2>2\). The value at \(1-v\) already exceeds the upper bound. We also use \(W_n+v_n\ge\sqrt{1+4(1-R^2)}\), by the [radial reach argument](gate/radial-width.md) with actual rim and center widths \(W_n,v_n\) and \(W_n\ge1\).

### Directional variation

Write \(t(\theta)\) for half the total variation of the rim in a unit direction. It is a support function, being half a sum of absolute scalar products. Integrating over a half-turn gives twice the core length. Each direction has rim width at least one by transverse reversal and continuity. A generic cut is good at depth h if it has only two rim crossings and each of its two side depths is below h.

The [three-ray theorem](gate/three-rays.md) applies to each center in U, since every gate has length at least one and both endpoints are strictly in its unit disk. Its order input is [signed Möbius order](gate/signed-mobius-order.md). The required strictly positive passage turn follows already at \(L\le3.38\) by [the passage inequality](passage/three-passages.md) and [its displacement refinement](passage/three-passages-audit.md). Hence generic levels projected from U have at least six hits. These levels lie in the band of depths below one.

For two directions with absolute sine of separation \(\sigma>0\), [oblique cuts](gate/oblique-cuts.md) rules out good cuts at depth \(\sigma\) in both directions simultaneously, up to null sets. Its cutting argument includes [the moving cuts](slab/moving-cuts.md), [one episode](slab/one-episode.md), [the square argument](slab/squares.md) and [the order test](gate/rectangle-order.md). In the direction free of good cuts pay two hits over the full width W, two extra on the depth band of length \((2\sigma-W)_+\), and at least two further hits on the projection of U, whether or not in that band. Thus
\[
 \max(t(\theta),t(\phi))\ge 2\sigma+v.
\]

For orthogonal x,y put \(S=t_x+t_y\). We claim \(S\ge F_0=3+\sqrt3/2+2v\). If neither has good cuts at depth one, \(S\ge4+2v\). Otherwise call x the good direction, so y has none. Use the [slab selection](gate/radial-floor.md) with [thin slabs](slab/thin-slab.md). Under the contrary assumption \(S<F_0\), \(t_x-1-v<\sqrt3/2\), so the selected limiting width w is below one.

* For a single wall or nested cuts apply [one-wall rays §5](gate/one-wall-rays.md) with both center gains truncated to v. The four-mark interpolation is essential here, since the earlier clipped inequality alone is insufficient.
* For two nonnested walls use [the two-wall estimate §§2–4](gate/radial-two-wall.md), with [overlap return](gate/overlap-return.md), [mixed return](gate/mixed-return.md), [the mixed-word exclusion](gate/four-mixed.md), [the disjoint-range estimate](gate/wall-extension.md) and [two planes](slab/two-planes.md). Here \(t_x\ge W_x+v_x+w\) since the gap w is at most \(2-W_x-G_x\), where \(G_x\) is the measure of good levels. With \(\epsilon=t_y-2\), the two-wall lower bound for \(w+\epsilon\) is the minimum of
\[
 v+\sqrt{1-((1+v)/2)^2},\quad
 (1+3v)/4+\sqrt{1-((3+v)/4)^2},\quad 1.
\]
Adding \(2+\sqrt{1+4(1-R^2)}\) gives more than \(F_0\).

The last comparison is checked separately at each pair of radius and width bounds. The range of v alone would not justify it. Extend from generic directions by continuity. In particular the same \(F_0\) holds for every orientation, regardless of the slab selected there.

### Coupling the two directions

Use the [four-point and joint width argument](est/SECTOR.md). With \(D<1.7513\) and \(R<.923\), it gives
\[
 \min(v_n,.2)+\min(v_{n^\perp},.2)\ge J=.3712 .
\]
For \(R\le.9146\) both terms are at least .1856. Otherwise two long contact chords and the placement of every remaining rim point certify two additional centers in each of fourteen radius intervals. This allows the stronger sum without a lower bound of .1856 on each width.

The one-wall argument keeps the two clipped widths. Check the other branches separately. Balancing the half-variation **after subtracting** its clipped width shows that the sum of the orthogonal half-variations reaches at least \(4+J\). Its floor is \(3+\sqrt3/2+J\). Integrating therefore gives
\[
 L\ge (4+J)\sin(1/4)+(3+\sqrt3/2+J)(\pi/4-1/4)>3.350 .
\]
This contradicts the chosen L. Combining the two parities proves the proposed infimum bound, even for sequences changing knot types.

## Additional checks of the geometric arguments

See the [internal review](REVIEW.md) of cutting, order and matching. The accompanying notes on [diameter levels](gate/diameter-audit.md), [oblique cuts](gate/oblique-audit.md) and [angular integration](gate/oblique-cost-audit.md) address intermediate steps in the arguments. They include checks at earlier parameter values. For the final numerical choices use the estimates above and the recorded run.

## Replay and scope

Use a Unix-like host with Python 3.10 or later, standard library only. From this directory run

    shasum -a 256 -c SHA256SUMS
    python3 -IB replay.py

Compare the terminal counts with [the recorded run](replay.txt). Timing may vary. A timeout, a nonempty unresolved stack, a failed assertion, or a residual box is not a successful run. Do not disable assertions. The large annular computation comes last.

* [Integer diameter cover](height_integer.py) and [Decimal cross-check](height_decimal.py) use different subdivisions and clearance estimates. The former uses a fixed grid of mesh \(10^{-18}\), integer roots, Machin's identity and alternating series. Both use the eleven steps of [FEEDBACK](est/FEEDBACK.md).
* [The sector checker](sector.py) covers 5,026 planar boxes, then [the alternate check](sector_alt.py) visits 1,234 nodes in a subdivision by vertical sections and uses direct angle comparisons. The angular lower endpoint in the integer calculation is 3.350054885780570205.
* [The annular checker](check_annulus.py) uses [fixed-point arithmetic](fixed.py) at scale \(10^{14}\) and [rational cutoff checks](check_constants.py). It visits 913,963 nodes. The [second annular cover](second_annulus.py) visits 286,971 nodes. It implements the new tests separately, with different subdivision and tangent tests. Both programs share the inherited edge routines, including the angular excursion charge, and basic trigonometric arithmetic.

### Reuse and changes since the 3.34 proposal

The new notes and code for this revision are supplied under the [Apache License 2.0](LICENSE), matching the optimization problems repository. Earlier material and linked papers retain their existing terms.

The [previous proof](https://github.com/andrewaschoen/optimization-constants-certificates/tree/76b99a047605e2c15693c65656d9b7ed93e1b384/22g/lower) remains available. The disjoint-fold model, the layer rules and the topological reductions have not changed. The added estimates concern perpendicular widths, phase and the geometry of separated gates. The older scripts and earlier parameter values in auxiliary notes remain for comparison. Run replay.py for the current claim.

Andrew Adams Schoen directed the work and authorized submission. OpenAI Codex developed the original geometric arguments and annular checker. Grok Bot supplied earlier Möbius estimates and interval routines, the variable-threshold annular calculation and the unscaled angular improvement, and reviewed selected geometric steps. Codex developed the vector displacement, signed overlap, height and iteration arguments, the new annular length, cancellation and matching inequalities, and the revised finite checks using the earlier arithmetic. For this revision Codex developed the four-point sector argument, the balance of width-adjusted variations, joint arc costs and the new finite checks. Both sets of checks depend on geometric reductions that still await human review. No formal verification is claimed.

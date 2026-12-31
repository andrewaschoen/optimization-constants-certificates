# A proposed lower bound of 3.34 for knotted folded ribbons

Andrew Adams Schoen · 31 December 2026 · unrefereed, AI-assisted

For [problem 22g](https://github.com/teorth/optimizationproblems/blob/fb28f7ffa7eb629918cc98826977ccc184fffd47/constants/22g.md) the claim is
\[
 C_{22g}\ge 167/50=3.340.
\]
The same lower bound holds for annular and Möbius ribbons. It is uniform in knot type and number of folds. The infimum and possible extremizers remain open.

**Status.** This is a proposed computer-assisted proof. The programs below test the finite inequalities after the geometric reductions. The reductions from knotting and the analytic inequalities are mathematical arguments that require review. The programs do not verify those arguments. In particular, check the alternating-line selection, the rim-return argument and the perpendicular and oblique cutting arguments. The appendices are research notes, with earlier constants and some auxiliary results retained to make the derivations readable. The parameters in this file and the branch notes govern the computation. No claim about a different layer convention is required.

## Model and width restriction

Use the disjoint projected fold segments of [Yoo, pp. 1–2](https://arxiv.org/pdf/2601.10278v1) and the layer rules (L1)–(L3) of [Yaromych, §5](https://hexagonmath.org/pdf/2612.10171v1). The nontrivial knot is the core, and w is the full transverse width. The developed strip closes by translation or by translation with transverse reversal. Actual creases are transverse straight segments between the two rims. Each panel maps isometrically and the next panel reflects across the crease.

Suppose a ratio r strictly below 3.340 exists. Choose an intermediate ratio L below 3.340 and greater than both r and 3.33999. Keep the concentric fraction \(r/L\) of the original width and dilate to width one. This operation leaves the core, its crossings and its layer comparisons unchanged up to dilation. Each crease only shortens before scaling. In particular all gaps along the two sides of each developed panel become positive since their average is positive, even if one originally vanished. We can therefore use strict inequalities at the lower endpoint 3.33999 without a separate preliminary bound. No compactness of competitors is involved.

Each point of a closed trimmed face was interior to the original face or is on the relative interior of an original fold. At a fold all third sheets come from original interiors, by disjointness. Rule (L2) puts them on the same side of both incident sheets in the order. Merge the two incident sheets at their identified material point. Rule (L1) and the fixed comparisons on overlaps then give a strict order on distinct preimages. The comparisons are continuous on the distinct-pair space since the finitely many closed face-pair charts give compatible signs. Rule (L3) has no overlapping folds to resolve here.

Use the [exact PL lift](gate/fans.md) of this order. At the vertices of a barycentric subdivision of the planar arrangement put sheets at their ordered ranks and interpolate. The gap on a cell is strict at its barycenter and weak on its closure, giving a strict gap in the relative interior. The lift has the prescribed diagram. If using the collar definition of a lift, one can start with slightly less trimming, then on the desired substrip flatten the normal coordinate \(|p|\) at a crease to \(\max(|p|,\delta)\). Interpolate heights monotonically between the two sheets at \(p=\pm\delta\) for fixed tangential coordinate. For small positive \(\delta\) the collars are disjoint. Compactness and (L2) exclude any third sheet between these heights, using the slightly wider strip at the ends. This varies through embeddings down to the exact lift as \(\delta\) decreases to zero. With a common positive collar the two choices of heights interpolate through embeddings because the comparisons and direction of each wall agree. This justifies using the same knot when an admissible diagram is interpreted by collars.

## Common notation

Use the [strict strip conventions](gate/model.md). On the developed cover, s is core arclength, p is signed shear and the rulings have endpoints at longitudes \(s-p/2,s+p/2\). Interpolate p linearly between actual folds. The side lengths give \(|p'|<2\), so each panel is foliated. Write A and B for the planar endpoints, \(Q=B-A\), \(|Q|=\sqrt{1+p^2}\), and take a real lift of the angle of Q. On each panel Q is the image of the vector \((p,1)\) by a fixed orthogonal map. Its angle has derivative \(\sigma p'/(1+p^2)\) with a sign depending on the panel. In particular the speed is at most 2. The segment length and crossing tests on actual gates use disjointness of **projected** folds. Auxiliary rulings need not be mutually disjoint in projection.

The angular estimates are [the two-gate bound and closed winding theorem](gate/pair.md), with [record selection](gate/record-selection.md), [homogeneous blocks, §§4, 7–8](gate/winding-audit.md) and [the sharp open-span estimate](angle/sharp-span.md). The latter has the one-panel endpoint extension in [arbitrary endpoints](gate/time-pairs.md). They apply to turns with backtracking. The estimate \(F<.0215\) on the open-span loss is also checked in the program.

## Annuli

Apply [the annular reduction and tests](est/ANNULUS.md). Here is the dependency order.

1. Winding is even, and \(L\ge\sqrt3 |m|\) forces zero. Each direction of travel between the extremal angles obeys the open-span estimate. Extrema occur at actual gates by monotonicity within panels. The resulting oscillation is below 3.070.
2. [Alternating lines, §§1–5 and 7](gate/dual-lines.md) gives a winding path of strict separators with four alternating actual creases. For the essential loop the obstruction already follows from distinct cap data at the two constant-sign poles. The additional marking argument handles repeated summands too. [Pair balance](angle/balanced.md) uses a fixed opposite pair at each one-gate replacement to obtain an actual pose with the required signs. This is a selection from an arbitrary ribbon, with no assumption of symmetry, alternating knot type or primeness.
3. Apply the [depth and displacement bounds](angle/depth.md) at that pose. Among their inputs are [phase](angle/phase.md), [phase cancellation](angle/phase-radius.md), [the variable angular threshold](est/VARIABLE.md), [the transformed endpoint test](gate/boost.md), [rim diameter](angle/rim-diameter.md), [common weights](angle/support.md), [the phase line](gate/phase-line.md) and [the rim ellipse](gate/rim-ellipse.md). For the integer endpoint and trigonometric estimates see the [first rounding note](angle/balanced/README.md) and [depth rounding note](angle/depth/README.md).
4. Use [the two-rim length comparison, local phase cancellation and nonlinear matching inequality](est/IMBALANCE.md) on the boxes meeting their sign hypotheses. At target 3.340, radius 1.535, [the four-variable checker](check_annulus.py) eliminates all 48,270 terminal boxes. The strict assumption \(L<3.340\) is contradicted. The phase and edge tests are necessary inequalities, so using only a finite list of trial weights suffices.

## Möbius strips

### Diameter

Take \(3.33999<L<3.340\). The [intrinsic chord comparison](gate/mobius-diameter.md) gives \(D\le D_L=(L+1/L)/2\) for projected diameter D. Use the [interior order lemma](gate/mobius-order.md) with [the panel-level construction](gate/all-points.md) and the [gate shear bound, §3](gate/mobius-gate.md). The latter gives \(|p|\le L-2\). For a near-diameter pair the [complementary chord](gate/short-lap.md) consequently meets the interpolated gates in order.

The [new diameter argument](est/VECTOR.md) adds the two projected rim extensions as vectors. It bounds the inclination of a returning crease, then uses directed contact order to place the two marks of the return on the shorter rim arc. An inclusion-minimal cover lets us count signed displacement on overlapping returns. For the four later steps, variation in orthogonal directions gives a stronger inclination bound.

Apply the [height dichotomy](est/HEIGHT.md) with the revised split at .50 in the clearance tests. A small ordinate range directly controls the two parts at a cut. A large range gives two efficient directed paths. Counting relative to their two directions decreases the remaining length available for returns.

Follow the [five steps](est/FEEDBACK.md) in order. The first excludes \(0\le D_L-D\le .060\) directly. After each step use the center and directional arguments below, with the width proved at that step. Integration bounds the maximum sum of orthogonal variations and supplies an input for the following step. Excluding the next four intervals gives \(D<D_L-.0752\). The integer checker covers the entire length interval on each box, including both endpoints, and subdivides only the diameter gap and relative diagonal deficit. The final angular argument uses the last center width.

### Centers

For each successive gap \(z_0= .060,.066,.070,.073,.0752\) set \(T=3.340,\ D_*=(T+1/T)/2-z_0,\ P_*=\sqrt{D_*^2-1},\ q=T-2P_*\). We may round \(D_*\) upward by directed interval arithmetic. We have \(0<q<P_*\). The disk enclosing the projected rim has least radius R with
\[
 R\le D_*^2/\sqrt{4D_*^2-1-q^2}<1.
\]
For two supporting points use \(D_*/2\). For three, [the three-gap argument](gate/radial-floor.md) gives \(q_i=\sqrt{(d_i^2-1)_+}\le P_*\), with sum at most T for the three chords. Concentrate the increasing convex half-angle function at \((P_*,P_*,q)\). The comparison triangle has sides \(D_*,D_*,\sqrt{1+q^2}\) and the displayed circumradius. It is acute since \(0<q<P_*\). A larger R would make the sum of the three half-angles less than \(\pi\).

Let U be the open intersection of unit disks about all rim vertices, equivalently all rim points by convexity. Its closure is the intersection of the closed disks since R is below one. Its minimum width exceeds \(v= .1645,.1699,.1734,.1760,.1780\), respectively. Otherwise put \(u=1-\operatorname{width}(U)\ge1-v\). The [minimum-width lemma](gate/center-minimum.md) applies since \(R-u<\sqrt{1-R^2}\). It gives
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

After the fifth step use [concentration and balance](est/FEEDBACK.md) with \(v=.1780\). The two concentration tests give lower bounds above 3.340 in the excluded cases. The remaining case admits a pair of balanced oblique directions. Retaining the full additive gain v in the oblique inequality yields
\[
 L\ge 2(2\cos(2u)+v)\sin Z+(4+2v)u+F_0(\pi/4-Z-u)>3.340,
 \qquad Z=.2437,\quad u=.0336.
\]
This contradicts the chosen L. Combining the two parities proves the proposed infimum bound, even for sequences changing knot types.

## Additional checks of the geometric arguments

The accompanying notes on [diameter levels](gate/diameter-audit.md), [oblique cuts](gate/oblique-audit.md) and [angular integration](gate/oblique-cost-audit.md) address intermediate steps in the arguments. They include checks at earlier parameter values. For the final numerical choices use the estimates above and the recorded run.

## Replay and scope

Use a Unix-like host with Python 3.10 or later, standard library only. From this directory run

    shasum -a 256 -c SHA256SUMS
    python3 -IB replay.py

Compare the terminal counts with [the recorded run](replay.txt). Elapsed times can differ. Assertions are required. A timeout, interruption, unknown residual box or failed assertion cannot count as a completed cover. The annular proof uses [fixed-point operations](fixed.py) at scale \(10^{14}\) and [cutoff arithmetic](check_constants.py). The [Möbius integer proof](height_integer.py) uses scale \(10^{18}\), directed endpoints, integer square roots, alternating series and Machin's identity. Printed decimal summaries play no role in the exclusions. The [Decimal cross-check](height_decimal.py) uses a second subdivision and different clearance tests. Both cover the full parameter box in five stages. The integer run used 7,417 nodes and 3,711 leaves. The Decimal run used 593 nodes and 299 leaves. The controls reject a truncated cover and an excessive center width. The annular calculation visited 96,539 nodes. The [annular cross-check](second_annulus.py) changes the splitting order and separately implements the three additional tests. It shares the earlier geometric reductions, interval primitives and earlier edge and box tests with the first implementation.

### Changes since the 3.335 proposal

The [previous proof](https://github.com/andrewaschoen/optimization-constants-certificates/tree/e8a3497edb51a342870c78cadc6097674b6eb392/22g/lower) remains available. The new estimates on both branches are quantitative. The fold convention, the topological selection arguments and the scope in knot type and number of folds are unchanged. The earlier scripts are retained for comparison. Run replay.py for the current result.

Andrew Adams Schoen directed the work and authorized submission. OpenAI Codex developed the original geometric arguments and annular checker. Grok Bot supplied earlier Möbius estimates and interval routines, the variable-threshold annular calculation and the unscaled angular improvement, and reviewed selected geometric steps. Codex developed the vector displacement, signed overlap, height and iteration arguments, the new annular length, cancellation and matching inequalities, and the revised finite checks using the earlier arithmetic. Both sets of checks depend on geometric reductions that still await human review. No formal verification is claimed.

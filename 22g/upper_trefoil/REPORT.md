# 22g · Exact verification of the eight-fold trefoil

**Result.** For every real \(0<t\le 10^{-6}\) the stage-2 construction gives a unit-width folded annulus with a regular trefoil centerline, pairwise disjoint closed projected fold segments and a consistent layer order. Both mirror images work. With \(H=2+2\sqrt2\),

\[
 H+(12+8\sqrt2)t<L(t)<H+(12+8\sqrt2)t+8t^4<H+24t<3\sqrt3.
\]

Thus \(C_{22g}\le\operatorname{Rib}(3_1)\le H\) in the [22g model](https://github.com/teorth/optimizationproblems/blob/main/constants/22g.md), also for the annular restriction. Taking \(t=\min(10^{-6},\epsilon/48)\) gives a witness within any \(\epsilon>0\). **This family approaches the bound from above.** At zero its creases overlap. The global optimum and its attainment remain unresolved.

At \(t=10^{-12}\) a concrete witness has length in \([4.828427124769503,4.828427124769504]\). The entire certified interval of parameters improves on the \(3\sqrt3\) proposed in [PR 1684](https://github.com/teorth/optimizationproblems/pull/1684).

## Replay and scope

Run this in the lane directory with Python 3.9 or newer. Only the standard library is needed.

    ./replay.sh

[Verifier](verify_stage2.py) · [Launcher](replay.sh) · [Expected output](replay.txt) · [Nested folds and lower bounds](NESTED.md)

The launcher runs two scripts sequentially at nice 19 with isolated Python and assertions disabled. Each proof check raises an explicit exception on failure. The positive run verifies a continuum of parameters. Twelve upper-bound controls deliberately corrupt inputs or conclusions and require rejection for the designated reason. The separate sweep check includes a thirteenth control. Any unexpected success or wrong exception fails the replay. The geometry, crossing data and inequalities are computer-assisted. The unfolding and knot identification below are mathematical arguments. No proof assistant or human referee has certified this report.

**Correction for submission.** The [staged body](../../round3/staged_prs/22g_ub_trefoil/PR_BODY.md) gives the exact *stage-1* perimeter. For stage 2 use the bounds above or the radical formula below. The staged verifier's unshifted core has two overlapping backtracks. Replace that verification claim with the uniform checks here. This verifier counts Fox 3-colorings and identifies the signed diagram. It makes no determinant computation. The staging directory was left untouched.

## Lower-bound scope

The [separate note](NESTED.md) proves that nested collinear folds do not change the disjoint-fold infimum when transverse interior crossings of projected creases are excluded. The argument rebuilds a genuine strip from offset fold lines and identifies the new core inside the old embedded strip. This transfers C6's 3.307 overall and 3.316 annular bounds subject to their existing dependencies. I did not duplicate the [C6 work](../22g-push/REPORT.md).

Even if projected fold interiors cross transversely, a direct argument gives \(7/3\) for knotted annuli and \(\pi/2\) for either parity, without the C6 estimates. [Sweep arithmetic](check_sweep.py) checks the three rational inequalities in that proof. These lower bounds are separate from the upper certificate.

## Coordinates and folds

Use the [staged derivation](../../round3/staged_prs/22g_ub_trefoil/cert/Upper_derivation.md). Write \(s=\sqrt2\) and put
\[
 b=\tfrac12+3t,\qquad d=\tfrac12+(3-s)t,\qquad
 f=(\tfrac12+4t)/s-t^2 .
\]
In order from 0 through 7 the vertices in auxiliary coordinates are
\[
 (b,0),\ (b,b),\ (0,b),\ (f,-t),\ (t,d),\ (d,d),\ (d,t),\ (-t,f).
\]
Convert each pair by \((x,y)=(u+s v,u)\) before any metric calculation. Indices are cyclic. Panel \(i\) has vector \(E_i=V_{i+1}-V_i\), length \(\ell_i=|E_i|\), unit direction \(d_i=E_i/\ell_i\) and rank
\[
 (h_0,\ldots,h_7)=(1,6,4,0,2,5,7,3)
\]
with larger ranks higher. Closure holds by construction. For \(p=d_{i-1},q=d_i,w=q-p\) and \(J(x,y)=(-y,x)\), set \(a_i=Jw/|w|^2\). Fold \(F_i\) has endpoints \(V_i\pm a_i\). Its line has normal \(w\). Reflection sends \(p\) to \(q\) since \(2p\cdot w=-|w|^2\). All divisors are certified positive.

The identities \(\det(p,a_i)=-1/2\) and \(\det(q,a_i)=1/2\) imply that joining opposite endpoint signs on consecutive folds gives parallel rims at signed distances \(\pm1/2\) from the directed centerline. Both forward lengths on each panel are strictly positive by the 16 dot-product checks. Each panel is therefore a convex trapezoid of full width one. In developed coordinates the longitudinal gap between its two cuts is affine across the width and positive at both ends. Successive reflections align the directed edges and rims, giving a straight strip with disjoint material cuts. Eight transverse sign reversals close it as an annulus of period \(\sum_i\ell_i\).

## Separation and order

For every ordered pair \(i\ne j\), both endpoints \(X\) of \(F_j\) have the same strict sign of \((d_i-d_{i-1})\cdot(X-V_i)\). The 56 tests separate all 28 pairs of closed segments. Both neighboring folds are on the positive side. For every panel \(j\) strictly between the ranks at \(F_i\), both its folds are on that positive side. By convexity the entire closed panel misses the fold. The 16 comparisons are grouped below.

| Fold | Intervening panels |
|---|---|
| 0 | 4 |
| 1 | 2, 4, 5, 7 |
| 2 | 5 |
| 3 | 0, 4, 7 |
| 4 | 0 |
| 5 | 2, 7 |
| 6 | 1 |
| 7 | 1, 2, 5 |

This verifies the projected restriction in [Yoo, pp. 1–2](https://arxiv.org/pdf/2601.10278v1#page=1) and the layer rules of [Yaromych, §5](https://hexagonmath.org/pdf/2612.10171v1). Ranks give a transitive constant order on every overlap (L1). No intermediate face can traverse a crease (L2). No overlapping collinear crease pair exists (L3). Even on closed boundaries the two incident ranks at a crease make the same comparison to every third sheet there. Equivalently place the faces at their ranks and connect them by vertical rectangles at the creases. The checks exclude wall-wall and unintended wall-face intersections. A sufficiently small inward collar shift preserves the strict clearances. This gives the same crossing information as the regular diagram.

## Regularity and knot type

All eight successive determinants are nonzero. In particular the two former reversals satisfy
\[
 \det(E_2,E_3)=\det(E_6,E_7)=-2t^3.
\]
The verifier tests the four endpoint orientations for each of the 20 nonadjacent pairs. No tested endpoint lies on the other supporting line. Strict straddling in both directions gives exactly four crossings, labeled \(0,1,2,3\) in the order \((2,6),(2,7),(3,6),(3,7)\). Both intersection parameters are strictly between zero and one. Exact comparisons of the parameters on each edge give strict order, excluding triple points. Using \(\operatorname{sgn}\det(E_{\rm over},E_{\rm under})\), the signs in label order are \((-,-,+,-)\). The traversal is

    U0 O1 U3 U2 O2 O0 U1 O3

The adjacent visits to 2 bound a simple loop with no other crossings. On the projection sphere the connected complementary arc lies on one side, leaving the other disk empty. A Reidemeister I move removes the loop. The remaining word is

    U0 O1 U3 O0 U1 O3

All three crossings have equal sign. This is the closure of a two-strand braid with three crossings of one sign. Indeed following its initially lower strand through the three crossings alternates under, over, under, then the other strand gives over, under, over in the same label order. The signed traversal specifies the cyclic order of half-edges at every vertex. For this connected sphere diagram that determines the embedding by thickening the graph and capping the complementary disks. Hence the core is a trefoil. Replacing every rank by \(7-h_i\) gives its mirror. The independent count of nine Fox 3-colorings, three constant, checks nontriviality.

## Exact perimeter correction

Put \(A=1/2+4t\) and \(B=1/2+(4-s)t\). The squared edge lengths checked symbolically give
\[
 L(t)=2s(b+d-t)+2\sqrt{A^2+2t^4}+2\sqrt{B^2+2t^4}.
\]
The displacement is normal to each affected stage-1 edge and has squared norm \(2t^4\). Dropping those four corrections gives \(H+(12+8s)t\). For \(X=A,B\) we have
\[
 0<\sqrt{X^2+2t^4}-X=\frac{2t^4}{\sqrt{X^2+2t^4}+X}<2t^4 .
\]
This proves the stated sharp error bound. Independently, the interval calculation proves \(23t<L-H<24t\) and checks \((H+24\cdot10^{-6})^2<27\).

## Arithmetic audit

The diagram tests use polynomials in \(t\) over \(\mathbb Q(\sqrt2)\). Opposite signs in a field element are resolved by comparing squared rational magnitudes. For first nonzero coefficient \(c_m\) the test requires
\[
 |c_m|>\sum_{j>m}|c_j|T^{j-m},\qquad T=10^{-6}.
\]
An identically zero polynomial has sign zero. Inconclusive bounds stop verification.

For the normalized directions and folds the program stores \(x=x_0+tD_x(t)\) with an exact field constant and an interval enclosing the divided difference on \(0<t\le T\). Write \([x]=[x_0]+[0,T][D_x]\). The following identities justify the propagation, using interval ranges on the right.
\[
 D_{xy}=D_x y+x_0D_y,\qquad
 D_{x/y}=(D_x-(x_0/y_0)D_y)/y,\qquad
 D_{\sqrt x}=D_x/(\sqrt x+\sqrt{x_0}).
\]
Each proposed constant radical is positive and checked by squaring. All interval endpoints are integers divided by \(10^{36}\), rounded outwards by floor, ceiling and integer square root. A positive lower endpoint for the divided difference suffices when the base is exactly zero. Otherwise positivity requires a positive lower endpoint for the full enclosure. There are no floating-point tolerances.

## Adversarial checks and credit

The controls reject stage 1 under the corrected squared-length identities, both original reversals and each single displacement, the zero limit, coincident folds, a collapsed side, duplicate ranks, a rank swap violating L2, two wrong knot assignments and an impossible length bound. At zero the code also verifies that \(F_3=[(0,0),(1/s,1/s)]\) is contained in \(F_0=[(0,0),(1,1)]\). For the swap, \(V_2\) lies strictly inside panel 7 between the incident ranks. The valid alternate order \((0,2,3,4,5,6,7,1)\) passes all layer checks but leaves a descending diagram after curl removal and cyclic rotation. It fails the coloring test.

The eight-crease value was already mentioned by Maksym Yaromych under “Knotted cores” in [Short paper bands with three to eleven half-twists](https://hexagonmath.org/2612.09149v1). Credit the earlier observation. The family and displacement come from the staged derivation, with earlier checks in [C6](../22g-push/TREFOIL_PUSH.md). The contribution here is a separate uniform arithmetic verification of the displaced family and its exact perimeter correction. No priority claim is made. Prepared with AI assistance for Andrew Adams Schoen. Nothing was submitted.

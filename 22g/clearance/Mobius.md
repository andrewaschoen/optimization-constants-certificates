# Möbius ribbons at 3.36

The proof uses the [earlier model, layer lift, cutting and radial estimates](../lower/README.md). Here \(T=3.36\). By restricting to a narrower concentric strip as in that proof, it suffices to exclude \(3.35999<L<T\) at unit width. This operation works separately on each individual ribbon. In particular the knot type and number of faces may vary arbitrarily in a proposed minimizing sequence.

## 1. Diameter

Use the equations and proofs of [VECTOR](../lower/est/VECTOR.md) and the signed reference-field estimate (H) of [HEIGHT](../lower/est/HEIGHT.md). Replace their numerical clearance splits by .37 and .53 everywhere. In (4) the range is now \([-.37,q]\), and \(b>.37\) is checked on each box. For positive horizontal components from .37 to .53 check the same concave quadratic at both ends. Above .53 start at \(m/(R-.53)\) in the test for (6). Keep the comparison with \(1-.53^2\) in the mixed return. Here R still denotes the length of the complementary diagonal, as in VECTOR.

Temporarily write T for the unit tangent and a,b for variation limits, distinct from the coefficients of (1) in VECTOR. In the coordinates of the projected diameter take \(y=\tfrac12\int_P |T_y|\), on the shorter rim arc P. The vertical range is at most y because the endpoints have equal height. The vector triangle inequality gives \(D^2+4y^2\le S^2\).

Work on a band \(a\le y\le b\). Instead of pointing a reference vector between the points realizing the vertical range, put
\[
  U=\sqrt{D^2+4a^2},\qquad F=(D,2a\,\operatorname{sgn} T_y)/U
\]
on each edge, taking either sign at zero. This field is measurable and of unit length. The signed covering calculation in HEIGHT uses one common multiplier for all edges. Its only reference-field requirements are \(F_x\ge\alpha>0, |F_y|\le\beta\). Here take \(\alpha=D/U,\beta=2a/U\). The integrated loss is
\[
  S-(D^2+4ay)/U\ \le\ S-U .
\]
Thus if the signed comparison passes with multiplier r, one may use any central window strictly wider than \(r(S-U)\). The original comparison with the horizontal reference remains separately available. Use the smaller valid window. On this same band one may take the smaller of the old W and \(b+\sqrt{(R+D)t}/2\) for the total height of the two paths. The piece test can use \((D-m)^2+b^2<1\) or the original comparison with the sum of the three lengths. The mixed clearance test (6) can use b instead of the global vertical bound on P.

There is no loss in taking bands adaptively within each box for z and the diagonal deficit fraction. A closed cover of \(0\le y\le\sqrt{(S^2-D^2)/4}\) with both children retaining the shared endpoint suffices. The split at .37 is legitimate because it is below the checked lower bound on b in VECTOR. For the separate upper split use the chosen B consistently in the endpoint, vertical-order and localization tests. Neither split requires changing the geometric reduction.

### A sharper station bound on the mixed branch

Keep the original \(\alpha=m/(g+s)\) through the proof of \(\beta<\tau_d\) in [VECTOR](../lower/est/VECTOR.md). After the first localization we have \(C_{d,x}\le A_{i,x}<m<A_{j,x}\) and \(Q_{d,x}<0\). But \(A_j=A_d+\beta' Q_d\), with \(0\le\beta'<\tau_d\), and \(Q_{d,x}\ge-q\). Therefore
\[
 m<A_{j,x}=C_{d,x}-(\tau_d-\beta')Q_{d,x}\le \tau_d(R+q).
\]
The remainder of the vertical-order argument may use \(\alpha'=m/(R+q)\) in \(t/\alpha'<B\), \(\alpha'R>t\), and \(J=t(R+q)/(\alpha'R-t)\). No change to the first localization is made.

The [integer proof](height_integer.py) covers the entire length interval in each box, splitting the diameter gap \(z=(L+1/L)/2-D\) and the normalized diagonal deficit \(\lambda\). In the variation test it subdivides the absolute interval from zero to the upper enclosure of \(\sqrt A\). The [other proof](height_decimal.py) splits the fraction of \(\sqrt A\), solves a quadratic for a trial multiplier and verifies the inequalities on that multiplier. These choices only affect efficiency. Both methods retain shared endpoints. For the rest of the rounding conventions, including the independent Bernstein test of (4), see [the earlier finite checks](../lower/est/FEEDBACK.md#finite-checks).

## 2. Successive angular caps

Use [the feedback argument](../lower/est/FEEDBACK.md), with its consecutive intervals replaced by the following ones. Each new row takes only the cap established at the end of its predecessor. All numbers are exact decimals.

| Upper endpoint of z | New minimum width v | New cap |
|---|---|---|
| 0.06 | 0.15512 | 4.07806 |
| 0.064 | 0.15868 | 4.05197 |
| 0.065 | 0.15957 | 4.04545 |
| 0.066 | 0.16045 | 4.039 |
| 0.067 | 0.16134 | 4.03248 |
| 0.068 | 0.16222 | 4.02603 |
| 0.069 | 0.16311 | 4.01951 |
| 0.07 | 0.16399 | 4.01306 |
| 0.071 | 0.16487 | 4.00661 |
| 0.072 | 0.16576 | 4.00009 |
| 0.073 | 0.16664 | 3.99364 |
| 0.074 | 0.16752 | 3.98719 |
| 0.075 | 0.1684 | 3.98074 |
| 0.076 | 0.16928 | 3.97429 |
| 0.077 | 0.17015 | 3.96792 |

The first interval starts at zero with no cap. After each exclusion put \(D_*=(T+1/T)/2-z,\ P_*=\sqrt{D_*^2-1},\ q=T-2P_*\), using the upper endpoint z. The [three-gap argument](../lower/gate/radial-floor.md) gives the enclosing radius bound \(R_*=D_*^2/\sqrt{4D_*^2-1-q^2}\). From here on R refers to the actual minimum enclosing radius. The [minimum width bound](../lower/gate/center-minimum.md), with \(u=1-v\), uses
\[
 R_*-u<\sqrt{1-R_*^2},\qquad R_*(D_*^2+u^2-1)<uD_*^2.
\]
For the angular deductions the [three-ray theorem](../lower/gate/three-rays.md) applies since \(T<3.377\) and \(R_*<1\). All the preliminary widths lie between .15 and .2. The [one-wall](../lower/gate/one-wall-rays.md) and [two-wall](../lower/gate/radial-two-wall.md) arguments of the earlier proof apply at these widths. The two-wall scalar test is checked in each row. Thus the sum \(\mathcal S\) of perpendicular half-variations is at least \(3+\sqrt3/2+2v\). Integrating the supporting cosine for the maximum, on the arc of radius \(1/4\), verifies the next cap on \(\max\mathcal S-3v\).

The last exclusion gives diameter at most \(D=1.7519\), radius at most .924 and minimum center width at least .17015. Below, all widths of the center set may be evaluated on the intersection of **closed** unit disks. It is the closure of the open intersection, by moving any point toward the enclosing center.

## 3. Three contacts and the fourth rim mark

Use [the sector proof](../lower/est/SECTOR.md) through the three-contact comparison. For \(R\le .9105\) the minimum-width lemma already gives .192. For larger R use the 18 consecutive intervals in [the data](sector.py). The input rows are in millionths. They contain lower and upper radii, the common width v, a cap computed using **that v** before any directional improvement, a comparison parameter p and subintervals with test points. The minimum-width lemma need only be applied again when v exceeds .17015.

Write \(A=(-R,0),B=(b_x,b_y),C=(c_x,-c_y)\) with A opposite a shortest side of the enclosing contact triangle. Use a radius interval \([R_0,R_1]\) with positive contact abscissae in \([l,h]\), and ordinate magnitudes at least j. The constants \(T,D,P,p\) are those of the sector test. The row uses the strict upper rounding P specified below. The radii in the contact calculation are local row endpoints. For rim positions X,Y write \(q_{XY}=\sqrt{(|X-Y|^2-1)_+}\).

**The sum of the long sides.** In fact \(q_{AB}+q_{AC}>P+p\). If not, the same three sorted partial-sum inequalities used in the majorization argument hold, giving the same contradiction. Thus
\[
 b_x+c_x\ge H=\frac{4+(P+p)^2}{4R_1}-2R_1,\qquad
 |AB|+|AC|\ge \sqrt{4+(P+p)^2}.
\]
The first bound uses \(q_1^2+q_2^2\ge(q_1+q_2)^2/2\), and the other the triangle inequality on \((1,q)\). When \(Q=(x,y)\) with \(y\ge0\) lies on the BC rim arc omitting A, the cap in SECTOR can therefore use \(R_0+H+j-x+y\).

**Physical rim order.** Let \(s_{AB},s_{AC},s_{BC}\) be the three true rim gaps omitting the third point. In our applications the two long sides together exceed T and each long side plus \(2j\) exceeds \(T-p\). As in SECTOR each of the three gaps is at most L, and each is at most \(L-q_{ij}\) by the opposite lift. Indeed the detour for either long edge is longer than its allowed shorter gap, and for BC the detour exceeds T. Subtracting the two complementary upper bounds from \(2L\) yields
\[
 s_{AB}\ge q_{AC}+q_{BC},\qquad s_{AC}\ge q_{AB}+q_{BC}.
\]
Take the common lower bound \(m=\sqrt{1+p^2}\) on the two long gaps. For Q on the BC arc with \(|AQ|>1\), its shorter physical distance to A via B or C gives
\[
            q_{AQ}+m+\min(|BQ|,|CQ|)\le T .
\]
The condition \(|AQ|>1\) permits the subtraction of \(q_{AQ}\). For smaller distances this gives only the trivial half-rim bound.

**Using the actual abscissa twice.** For fixed Q with nonnegative ordinate, the bound \(q_{AC}+q_{CQ}\) may be sharpened by taking the minimum, for \(l\le u\le h\), of
\[
 \sqrt{2R_0(R_0+u)-1}+
 \sqrt{R_0^2+|Q|^2-2xu+2y\sqrt{R_0^2-u^2}-1}.
\]
Require both radicands nonnegative at both endpoints. These are lower estimates at the actual \(u=c_x\). Their sum of square roots is concave, hence its minimum occurs at an endpoint. A lower enclosure for \(|Q|^2\), an upper bound for x and a nonnegative lower bound on y preserve this calculation, provided both endpoints still pass the radicand tests. Add \(q_{AQ}\) for the three-gap comparison. Similarly \(q_{AC}+q_{BC}\) admits a lower bound by replacing the second square root with \(\sqrt{(j+\sqrt{R_0^2-u^2})^2-1}\) when \(2j>1\). The square is concave after expansion, and the analogous argument applies to B. The constraints on which physical arc contains Q are checked before any use of that order.

In each row use \(P=(1+\lfloor10^6\sqrt{D^2-1}\rfloor)/10^6\). The larger two charges are \(q_1\ge q_2\). Cover \(q_2-p\) by the consecutive intervals \([\delta,h]\) in the row, stopping when \(p+h>\sqrt{D^2-1}\). On this cell
\[
 q_2\in[p+\delta,\min(P,p+h)],\qquad
 q_1\ge\max((P+p)/2,P-h).
\]
Choose the labels B,C once so that the upper contact B carries the larger charge. Either choice works in a tie. For a proposed center \((a,-b)\), \(b>0\), cover the upper half of the enclosing disk as in SECTOR. For \((a,b)\) reflect coordinates and interchange the two charges, then run the same argument. On the other half use \((R_1+|a|)^2+b^2\le1\), verified for every center. This explains why the signed points in a list work **simultaneously**, with no symmetry hypothesis.

The box comparison locating Q on BC now uses both tests
\[
 |AQ|+|BQ|>T-q_{AB}^{\rm low},\qquad
 |AQ|+|CQ|>T-q_{AC}^{\rm low}.
\]
The two charges on the right are their respective lower bounds. In the cap take the better lower bound on \(b_x+c_x+c_y\) from the sum \(H\) plus the lower ordinate of C, or the lower abscissa of B plus the minimum of \(c_x+c_y\). The perimeter test retains \(\sqrt{4+(P+p)^2}\) for the two long edges. The ordinary cap suffices.

## 4. Widths and integration

### A larger clipping interval

In [one-wall §5](../lower/gate/one-wall-rays.md), suppose both available widths are at least .15. We may use individual widths up to .22. Indeed \(u\ge.15\), so \(u+\tau<\sqrt3/2\) would imply \(\tau<.717\). For \(\tau\le(\sqrt3-1)/2\) use the same tilted test as before. For \(.366\le\tau\le.717\) the overlapping estimate gives
\[
 u+\tau\ge \sqrt{1-((2.22+\tau)/3)^2}+\tau>\sqrt3/2 .
\]
Concavity reduces the last comparison to the two endpoints. For example the square roots at those endpoints exceed .506 and .203 respectively by squaring. This contradicts the trial sum. The widths are clipped only on the final step, not increased to .15 in any earlier argument.

### Two walls

Use the three enclosing contacts and coordinates of the sector argument in a radius row \([R_0,R_1]\). The projected rim width in **every** direction is at least
\[
               H=\max\{1,j\sqrt{1+p^2}/R_1\}.
\]
In fact the minimum width of a triangle is its least altitude. Between directions normal to two of its edges, the width in a rotating direction is a positive linear projection of a fixed difference vector, hence concave. The altitude to the longest side is the product of the lengths of the other two sides divided by twice the circumradius. The shortest length is at least \(2j\), the next at least \(\sqrt{1+p^2}\). Apply the [radial width estimate](../lower/gate/radial-width.md) to the actual hull and the actual center set. In the [two-wall bound](../lower/gate/radial-two-wall.md) this allows the term \(\sqrt{H^2+4(1-R_1^2)}\). The actual center width used in this term is not clipped. The perpendicular two-wall cost can still use the minimum width for the row.

### Perpendicular widths

If the search bounds on the two contact abscissae include points on both sides of \(R_0/\sqrt2\), replace the lower bound on \(c_x+c_y\) by the minimum of \(x+\sqrt{R_0^2-x^2}\) at the two endpoints of the interval. This is valid by concavity.

For a list of signed points \((a_i,b_i)\) and a unit direction n use exactly
\[
 w(n)=\min\Big(.22,\max\big(v,\sum_{\sigma=\pm1}
       \max(1-R_1,\max_i \sigma\,n\cdot(a_i,b_i))\big)\Big)
\]
as a lower bound for the clipped width. The computed bounds imply \(w(n)+w(n^\perp)\ge J=.384\). The integer program takes \((x,\pm\sqrt{1-x^2})\), covering \(0\le x\le1/\sqrt2\) by 708 intervals of length .001. The other uses \((2t,\pm(1-t^2))/(1+t^2)\) through \(t=.415>\sqrt2-1\) on a mesh of .0005. Both use one sign of the second coordinate at a time and its actual perpendicular.

The two-wall estimate with the altitude correction is checked against \(F=3+\sqrt3/2+J\) in every row, including \(R\le.9105\). In the single-wall and nested cases the two clipped widths give this same floor. Under the contrary hypothesis \(\mathcal S<F\), the other direction costs at least \(2+.17015\), so the slab parameter \(t_x-1-v_x<1\) with the clipped width. With no good cuts the sum is at least \(4+J\).

As in [the balance step](../lower/est/SECTOR.md#the-width-and-angular-conclusions), use the actual continuous clipped widths, not a discontinuous selection of test points. For generic perpendicular pairs one half-variation minus its clipped width is at least two, and the maximum inequality extends by continuity. The difference of these two adjusted half-variations changes sign under a quarter-turn. At a zero, both adjusted half-variations are at least two. Hence \(\max\mathcal S\ge4+J\). Integrating gives
\[
 L\ge (4+J)\sin(1/4)+F(\pi/4-1/4)>3.36007475>T.
\]
This last numerical expression contradicts the assumed length interval. It does not by itself extend the theorem to that larger cutoff.

## 5. Independent checks

[The planar calculation](sector.py) uses integer square roots and closed rectangles. It bounds the comparison triangle by its squared area. [The section calculation](sector_alt.py) uses the sine addition formula instead. For comparison half-angles \(\alpha,\beta,\gamma\) in decreasing order, check \(\alpha+\beta>\pi/2\) and \(\sin(\alpha+\beta)>\sin\gamma\), which imply their sum is below \(\pi\). For each interval of abscissae a point outside the trial disk must have \(y>\sqrt{1-(x-a)^2}-b\). Use the larger of zero and the rounded-down lower bound on that quantity. Every distance lower bound used here is nondecreasing in this substituted y. A sum of square roots can be compared directly by isolating the cross term and squaring only after checking its sign. The two programs use the same geometric implications. Neither validates the topological reduction by computation.

# Four-angle depth checker

The geometric tests are in [depth](../depth.md), with phase and edge rounding in [the first checker notes](../balanced/README.md). All integer units here are multiples of 1/Q with Q = 10^14.

## Changes

The trig and phase helpers are as in the [previously verified version](../balanced/README.md). Each edge returns three entries. They are lower bounds on \(K_{ij}, C_{ij}, d_{ij}\) of [depth (1)](../depth.md). For the last entry use twice the lower cosine of the largest possible absolute h. All edge denominators used for the depth bounds are strictly positive by the clipped angle limit. An empty clipped edge returns first entry 2T, which forces immediate acceptance of that box.

* `stop` adds the positive and negative cosine parts on their respective outward rims before checking each against \(T/2\). Signed endpoint estimates from the phase helper use zero when the sign of cosine is uncertain. A lower bound on either normal sum can be used throughout.
* [Transformed charge (7)](../depth.md) from [boost](../../gate/boost.md) with a simplified endpoint check. Used only for opposite weak sign inclinations, both strictly acute. For each exact u in \(\{2,\ldots,14\}/16\), endpoint_turn takes the largest lower bound over finite exact \(\beta\) in the stated interval \([0,a]\) using its lower endpoint a. The kb and f are lower bounds on \(k\beta,k\cos\beta\), and z bounds \(\sin\beta\) above. For acute inclination v, \(H=(u-\sin\beta)\cos v+k\cos\beta\sin v\) is bounded below by checking both endpoints of the v interval, choosing cosine direction according to sign and retaining the rule only for nonnegative lower endpoint bounds. Indeed every unit vector on an acute arc is a nonnegative combination of its endpoint vectors with coefficients summing to at least one. Each root rounds down. The two costs are added for the **same** u, and this estimate enters K, never C.
* Slot 6 gives [midpoint (6)](../depth.md). For each of two partitions of the four edges into two consecutive paired paths, maximize K sums and the two corresponding midpoint costs separately. Use absolute lower cosine magnitude for the side endpoints and the positive part bound at the center. Integer square roots round down. Discard the test for that pair if either W might be below one.
* `paths` evaluates (4) at \(\lambda=j/10\) on same-sign opposite pairs, skipping inadmissible radicals. Each square root and division rounds down. Either paired path has this lower bound, so it can be added to the larger of the two K path sums, applying (4) on the other path. Acceptance by this rule is counted in slot 3.
* `dep` takes the minimum of the four upper bounds on B given by the rim normal sums and the three choices following (1). The upper bounds are rounded down **only for comparison to a lower integer bound**. Precisely, every lower bound tested against this value is of form \(k/Q\), k integer. If k exceeds the rounded-down upper bound, then \(k/Q\) exceeds the true upper bound. The rounded upper value is never substituted into a continuous estimate. Each numerator before integer rounding is nonnegative because the unweighted K test has already failed.
* `shape` uses a qualified opposite pair only if its cosine intervals are strictly positive and its two angle intervals have opposite weak signs. The first two numbers bound \(u+v,\ \min(u+t_k c_i,v+t_ic_k)\) below, and the third bounds t above, using lower and upper endpoints of the sine and cosine enclosures at the relevant absolute angles. Only positive lower cosines appear in denominators of the upper estimate. If t is actually zero, both numerators in (3) are nonpositive so the formula cannot claim a positive contribution. The forced depth contributions use lower integer rounding. Seven updates of the depth lower bound suffice as a finite list of tests. Stopping early at an unchanged or diminished lower bound only discards tests.
* `osc` uses the nearer endpoint to zero for the sine lower magnitude on acute intervals, and the smaller of that and the sine at the lower complementary-angle bound for mixed intervals. For u beyond the lower enclosure of \(\pi/2\) just use the lower complementary bound at the upper endpoint v, clipped at the lower enclosure of \(\pi/2\). Here u,v are absbounds endpoints. Unresolved signs use zero. Since x and w are weakly negative and positive respectively, the true sine range straddles zero, so the range of the four signed inward bounds lies inside it. The diameter tests use upward root bounds. Slot 4 counts failures of (2), (3) or the depth upper constraints.
* `mix` tries (5) for \(\rho=j/8\) and \(\lambda=p/8\), with \(j=\pm1,\ldots,\pm6,\ p\in\{2,4,6,8\}, p\ge|j|\). Difference \(m-\arctan((j/p)\tan h)\) increases with m, and decreases with h for j positive, increasing for j negative. Thus its absolute value is maximized at one of the two specified rectangle corners. The difference has magnitude below \(\pi\). The minimum of positive-part cosine occurs at a maximizing corner. At a corner use
\[
  \frac{(p\cos m\cos h+j\sin m\sin h)_+}
       {\sqrt{p^2\cos^2 h+j^2\sin^2 h}},
\]
taking a lower numerator with signed coefficient j and an upper denominator. Squaring, dividing and taking the integer square root rounds downward. For each j the sum uses the four separate best choices of p. Slot 5 counts acceptance by this rule.

The remaining subdivision, clipping, root coverage and final binary tree identity are the same as in the previous checker. All accepted leaves use integer inequalities. Timing and cache behavior never authorize an acceptance.

## Two further estimates

The transformed and ordinary proofs are unchanged. In edge, [the phase line](../depth.md) (8) uses acute upper magnitudes and checks the .75 and 1.78 conditions with lower magnitudes, subtracting an upper product. The extra rule enters K only.

Slot 7 counts boxes excluded by [the two extra charges](../depth.md) (9)–(10). The function alternatives tries both branches of each qualified pair. The computed s,m are lower bounds on S and the chosen alternative's positive term, t an upper bound on its slope. Ineligibility sets all three to zero, as permitted. In branch, u,v denote upper bounds for absolute tangential displacements in the order of the two rims A,B. The letters r,q are the corresponding lower bounds. Distinct pairs use indices i,j respectively for the two selected rims. The variables a,b are lower bounds on \(B_x,B_y\) in fixed-point units, rounded down. The test against dep uses the integer comparison explained above. In continuous estimates **dep+1** bounds the unrounded upper value above. Thus
\[
          m-\left\lceil t(\mathrm{dep}+1-b)/Q\right\rceil
\]
is a valid lower bound on the i-entry (in integer units). Likewise for the j-entry. If t is zero the corresponding a is set to zero.

The function transverse(z,b) uses lower bounds z on \(W_R+B\) and b on one tangential displacement. When \(z>0\) the possible upper bound on the other is
\[
                 \sqrt{\frac{l^2(l^2-b^2-z^2)}{l^2-b^2}} .
\]
A negative return signals impossibility. Zero z and \(b\le l\) uses l, even when the denominator vanishes. Otherwise the integer root of the quotient's floor plus one rounds up. Five repetitions or an earlier fixed upper pair are just a finite list of tests. Acceptance requires rejection of all branch choices.

## Matched charges

The checker adds [matched variations](../depth.md) (11) inside each ellipse branch. The code uses the lower normal bounds k and g and the exact available upper bound matched on J. la and lb use a lower root from dx,dy rounding down. The inequalities before forming ga,gb guarantee nonnegative radicands, and adding one unit to the integer roots produces upper bounds. All propagated lower and upper values have the indicated directions. Early exit on unchanged upper data accepts no box. It just leaves the branch possible. A finite iteration count is sufficient.

## Stronger phase cancellation

In each edge the angular debit is .043 by [phase-radius §3](../phase-radius.md), and [phase-radius (1)](../phase-radius.md) is added to K only, dropping the depth terms. With \(s=\sin t,c=\cos t\) at an acute absolute inclination,
\(M=2c/(1+s),\ Z\le\min\{\pi/2,c(1-s)/(s(1+s))\}\).
The helper cost uses upper absolute t and a lower ratio, zero in the uncertain or obtuse case. The helper excess uses lower absolute t, clipping it to the lower enclosure of \(\pi/2\) when uncertain, an upper ratio and upper \(\pi/2\), and returns zero when certainly obtuse. At a nonpositive lower sine use just upper \(\pi/2\). In (1) the first alternative uses the two lower angular magnitudes and the larger upper excess, the second the two lower costs. Slot 8 uses raised on the two same-side angular pairs, with lower signed arguments, the lower K and a lower product \(\kappa(s+t)\) even when negative. Its second option uses (5) only on two nonnegative arguments. Acceptance uses (4). All roots, trig and rounding remain as before.

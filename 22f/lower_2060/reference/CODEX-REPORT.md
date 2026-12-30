# Problem 22f — sloping exterior cuts and coupled base-height bounds

The updated verifier clears **all of root 31 at 2.060** and **all of roots 61–66 at 2.070**. Lane C1's complete 128-root certificate still gives the global lower bound \(C_{22f}\ge2.055\).

It also clears 17 targeted neighborhoods and six rectangles enclosing logged deep parents or unresolved leaves. For fourteen neighborhoods, a narrow box at the same center was open under Lane C1's double-horizontal predicate. They include its eight 2.065 sample misses, two subsequently logged root-31 boxes at 2.065, the logged root-31 and root-32 boxes at 2.070, and one 2.070 central-roof pocket in each of roots 62 and 63. The six logged rectangles include the 2.060 parents in roots 31 and 32, a 2.065 parent in root 32, and 2.070 rectangles in roots 33, 62 and 63.

The certificates use the inherited T-pattern reduction, positive trim and geometric predicates for smooth isometrically embedded flat Möbius bands with knotted boundary.

## Where the old tests stop

| Replay length | Observed bottleneck |
|---|---|
| 2.060 | With the inherited verifier and a 25 CPU-second allowance per root, roots 31 and 32 each processed 57,344 nodes without clearing the root or reaching its unresolved-leaf cutoff. Their narrowest unclosed parents reached depths 37 and 39. Both had a near-zero interval for \(v\), negative \(\beta\), and \(t\) near the right edge of the root. |
| 2.065 | The eight inherited sample misses have \(0.24759<t<0.26034\). On the side with the smaller exterior abscissa, the limiting vertical cut can be close to the upper arc. An early tightening left a roof-dominated gap near \(\beta=-.10639\), \(v=0\) and \(t=.25\). A later root-31 box near \(\beta=-.10214\) narrowed the problem to an infimum bracket \(h_i\in[.3695194,.3699023]\) for the printed point. The midpoint already passed, and a depth-13 subdivision covered all of its cut-level brackets. The final verifier also clears a box enclosing the two rounded unresolved boxes in this replay. A later replay of the last eighth of root 31 still encountered a region near \(f=-.01747515,\ j=-.20166968,\ \beta=-.10213588,\ v=0\). For cut-level probes \(h_i\simeq .3661\)–\(.3714\), the exterior ray ceiling is at most .052 while the central bound is about .074–.101. The largest tested height certified clear of the upper arcs is only .073–.081. This locates the remaining gap in the central roof bounds. |
| 2.070 | An intermediate replay reached unresolved leaves in roots 31 and 32 at \(t\simeq .25,.2578125\), \(|\beta|\simeq .1414,.1484\) and \(v\simeq0\). Root 33 reached depth 62 within the allotted CPU time. The final checker clears small boxes around those logged inputs. It also clears two pockets near \(t=.4863,.4974\) where the common central roof controls the cut. A separate pair of root-62 and root-63 pockets near \(t=.484375,.4921875\), with \(\beta\simeq-.0265,-.0262\), passed both side-cut checks and failed the inherited common-section height bound. The best evaluated margin at the two pocket centers was about \(-.0021,-.0027\). The focal section-height bound below clears both logged rectangles. The final deterministic diagnostic left 35 of 324,837 formal samples open. The inherited suite left 329 open on the same inputs. |

The detailed records are in [the inherited 2.060 attempt](diagnostics/base-2060-31-32.log), [the 2.065 deep-root diagnostic](diagnostics/v6-2065-roots-31-33.log), [the 2.070 deep-root diagnostic](diagnostics/v4-2070-roots-31-35.log), and [the cut-level subdivision probe](diagnostics/inspect-adaptive-root31.log). [The final 2.065 eighth-root replay](diagnostics/focal-2065-root31-last-eighth.log) and [the corresponding cut-level probe](diagnostics/inspect-final-2065-root31.log) locate the remaining roof gap. The pre-focal outer replays for [root 62](diagnostics/cover-final-2070-roofs/idx_062.log) and [root 63](diagnostics/cover-final-2070-roofs/idx_063.log) exposed a separate section bottleneck. [Root 62 section probe](diagnostics/inspect-final-root62.log) [Root 63 section probe](diagnostics/inspect-final-root63.log) The 2.070 sample records are [before](diagnostics/base-2070-sample.log) and [after](diagnostics/focal-2070-sample.log) the predicate changes.

Root 31 covers the closed range \(t\in[.2421875,.25]\) at 2.060. Its full replay used 679,107 tree nodes and 339,554 leaves, including 138,197 leaves that used a new check, in 334.142 CPU seconds. [Root 31 receipt](diagnostics/cover-v7-2060/idx_031.log)

The updated root-32 replay at 2.060 reached its 700 CPU-second budget after 1,187,840 nodes, with zero unresolved leaves encountered before the cutoff. Its narrowest logged open parent was again near \(t=.2576\)–\(.2578\), \(v\simeq0\), this time near \(\beta=-.109\). This is a replay budget cutoff. The subsequent exploratory root-33 run was stopped at the targeted handoff. [Root 32 receipt](diagnostics/cover-v7-2060/idx_032.log) A separate run of its last eighth, \(t\in[.2568359375,.2578125]\), also hit its budget after 266,240 nodes and zero unresolved leaves. [Root 32 last eighth](diagnostics/focal-2060-root32-last-eighth.log)

With the focal section bound enabled, roots 61–66 cleared in full at 2.070. They cover the closed interval \(t\in[.4765625,.5234375]\). The six replays used 1,000,398 tree nodes and 500,202 leaves, including 422,936 leaves that used a new check, in 113.800 summed CPU seconds. The first eighths of roots 62 and 63 also cleared in separate replays. [Roots 61 and 64](diagnostics/cover-focal-2070-adjacent.log) [Roots 62 and 63](diagnostics/cover-focal-2070-roofs.log) [Roots 65 and 66](diagnostics/cover-focal-2070-tail.log) [Root 62 first eighth](diagnostics/focal-2070-root62-first-eighth.log) [Root 63 first eighth](diagnostics/focal-2070-root63-first-eighth.log)

## Why the new predicate works

The inherited construction gives the unique cut levels, the variation bookkeeping, and the reduction from the cut geometry to the unknot. The changes below supply stricter sufficient conditions for that geometry. The inherited quadrant and transverse section checks still apply. [Construction](reference/DOUBLE-HORIZONTAL.md) [Review](reference/DOUBLEH-REVIEW.md)

### Upward exterior rays

On one side let \(X\) increase outward, \(X=u\) be the actual unique base-crossing level, and let the upper arc have endpoints \((y,0)\), \((0,H)\), length \(q\), and excess \(G=q^2-y^2-H^2\). Use the affine height \(\eta=Y-\lambda(X-u)\), \(\lambda\ge0\), for the exterior ray. The orthogonal projected coordinate before normalization is \(X+\lambda Y\). Integrating the two projected velocity components, with the affine-height component taken in absolute value, gives
\[
 \operatorname{Var}(\eta)^2+(y-\lambda H)^2\le(1+\lambda^2)q^2.
\]
The two endpoints have an affine-height difference \(H+\lambda y\). A band of regular levels of \(\eta\) between them, of width strictly greater than
\[
 b_\lambda=\frac{\sqrt{(H+\lambda y)^2+(1+\lambda^2)G}-(H+\lambda y)}2,
\]
contains a level crossed once. If almost every regular level in the band were crossed at least three times, coarea would give \(\operatorname{Var}(\eta)>H+\lambda y+2b_\lambda\).

On \(X\le u\), \(\eta\le z\) implies \(Y\le z\). The own upper-arc quadrant check therefore puts the unique ray hit strictly outside the vertical. The opposite upper arc has outward reach at most \((\sqrt{y_*^2+G_*}-y_*)/2\) in this chart. This follows by retaining its endpoint vertical displacement \(H\) and charging twice any horizontal excursion beyond its near-axis endpoint. The reflected quadrant check uses the maximum ray height through that reach. The checked ray-height bands are positive and end below \(H\), so they lie between the endpoint affine heights. For the exterior base, subtracting \(\lambda(X-u)\) from the existing two-branch bound preserves convexity of each branch. The code checks the left endpoint, the reciprocal switch and the outer endpoint, with interval rounding and the shared bracket for \(u\).

The central roof stays horizontal. Each ray rises outward, and each vertical still hits just one base point below both adjoining cuts. The four clipped planar cells are polygonal disks. The exterior cells miss the stem by abscissa and the upper cell misses the segment \(AB\) because the roof and both rays lie above it. The central rectangular cell supplies the inherited localization and transverse section argument. The inequalities are strict, so the closed-quadrant clearances persist when the limiting infima are replaced by nearby actual regular unique levels.

### Base-height bounds with coupled arclength and variation

For a base point \(P\) at projected position \((X,Y)\), write \(s\) for time from its exterior endpoint \(B=(y,0,0)\), \(l\) for the base-half length, and \(v\) for the junction's ordinate. Let \(\beta\) be the stem slope, \(K=\sqrt{1+\beta^2}\), and \(a=\sqrt{1+t^2}\). The endpoint slacks are \(d_B=s^2-|P-B|^2\), \(d_D=(l-s)^2-|P-D|^2\). The two half-deficits satisfy
\[
 U=a(y-X)+ts+d_B/2,\qquad
 V=K(Y-v)-\beta(l-s)+d_D/2,\qquad
 UV\le F/4,\quad V\le J/2.
\]
The product uses the matched ruling. The upper bound on \(V\) uses its monotonicity from the exterior endpoint. [Ruling-deficit lemma](reference/LORENTZ.md)

Suppose \(Y\ge Y_0\ge v\). Write \(d=y-X\) and \(x=|X|\), and take lower bounds \(d+\alpha,x+\nu\) on the prefix and suffix horizontal variations. On the exterior use \(\alpha=0\) and \(\sqrt{d^2+Y_0^2}\) for the prefix distance, also when \(d<0\). Then
\[
 s\ge S=\sqrt{(d+\alpha)^2+Y_0^2},\qquad
 l-s\ge T=\sqrt{(x+\nu)^2+(Y_0-v)^2}.
\]
Likewise \(d_B/2\ge d\alpha+\alpha^2/2\) and \(d_D/2\ge x\nu+\nu^2/2\), using the projected variation together with both transverse displacements. In particular
\[
 U\ge ad+tS+d\alpha+\alpha^2/2,\qquad
 V\ge K(Y_0-v)-\beta_+(l-S)+(-\beta)_+T+x\nu+\nu^2/2.
\]
Any of \(S+T>l\), \(V>J/2\), or positive lower factors with product greater than \(F/4\) excludes the point. For the outer half the entire variation charge is on the suffix, so \(\nu=e\). The affine variant sets \(Y_0\) to a lower bound for the candidate ray's ordinary height on the current \(X\) interval. The finite search covers \(X\in[\ell,(l+y-e)/2]\), where \(\ell\) is the lower bracket for \(u\). The upper limit follows from \(l\ge|y-X|+X+e\ge 2X-y+e\).

The exterior check also has a joint time test. Set \(k=Xe+e^2/2\) and
\[
 s_0(Y)=\frac{l^2+y(y-2X)+v(2Y-v)}{2l}.
\]
Then \(d_B-d_D=2l(s-s_0(Y))\). With \(b=l(s-s_0(Y_0))\) and \(Y\le Y_{\rm cap}\), the two slack halves are bounded below by
\[
 \max(0,k+b)-v(Y_{\rm cap}-Y_0)_+,\qquad \max(k,-b),
\]
respectively. The resulting lower factors are affine on either side of \(s=s_0(Y_0)-k/l\). On the left their slopes are \(t\ge0,\beta-l<0\). On the right the first slope is \(t+l>0\) and the second is \(\beta\). When both endpoint factors are positive, their product attains its minimum at an endpoint of each piece, by concavity for opposite signs and monotonicity for positive signs. The checker tests both pieces on \([S,l-T]\) with the break point clipped to that interval.

For an interior point with \(X\ge0\), the full-half charge gives \(\alpha+\nu\ge e\). If \(X<0\) and the charge comes from crossings in the side's positive window, the same inequality holds. The prefix ends across the axis, and the suffix already needs \(-X\) upward travel on negative levels to return to \(D\). Positive-window crossings are disjoint from that obligatory recovery. On the opposite half only the full-half variation \(y+e\) is used, giving \(\alpha+\nu\ge(e+2X)_+\) when \(X<0\). The verifier covers \(X\) and the prefix's share of the required backtracking in closed intervals after relaxing the sum to its lower bound. Shrinking the allotted variations only weakens the length and deficit tests. This couples height to the required horizontal travel on both pieces even when the old central-peak cap or reciprocal secant is too coarse.

### Focal cap for the common transverse section

The inherited localization uses one common vertical plane \(X=\tau\) and one positive test height \(c\). Each material triangle has two paths from its exterior endpoint to \(C\), the boundary segment and the diagonal. Let \(d\) be the horizontal separation between the exterior endpoint and the plane. The paths have lengths at most \(M=\max(p,g_b)\) or \(M=\max(q,g_c)\) on the two respective sides. The inherited upper bound \(c<H+d-M\) ensures that any intersection of either path with the plane is above \(c\). It counts horizontal displacement on the first leg and vertical displacement on the second.

For an intersection at ordinate \(Y\), retaining both coordinates on both legs instead gives the lower bound
\[
 D(Y)=\sqrt{d^2+Y^2}+\sqrt{\tau^2+(H-Y)^2}
\]
on the path length. If \(0<c<H\) and \(d(H-c)>|\tau|c\), this sum is strictly decreasing on \(Y\le c\). Its first summand is nonincreasing for \(Y\le0\), and for \(0\le Y\le c\) the displayed inequality makes the magnitude of the derivative of the second summand larger than that of the first. The sufficient condition \(D(c)>M\) therefore proves the same upper-height conclusion for both paths. The old lower threshold for \(c\) still certifies the material-disk cover. Either upper test can be used on either side at the same \(\tau,c\). At the reported root-62 and root-63 points this gain supplies a common height, and the inherited topological argument applies to the same section.

## Replay

Run the targeted interval boxes and the two false endpoint-exclusion controls with one CPU worker. The wrapper requires every box to clear, then requires exit status 1 for the control. Its two target sets contain the base exterior endpoint and the upper endpoint \(C\), respectively. Both exclusions must fail.

~~~sh
nice -n 19 sh verifier/replay-bottlenecks.sh --neighborhoods
nice -n 19 sh verifier/replay-bottlenecks.sh --parents
~~~

Sixteen neighborhoods have coordinate radius 0.0002. The late 2.065 cut bracket has radius 0.00002. The neighborhood and logged-rectangle runs both exited zero. The endpoint control returned status 1 in each run. A separate split replay accepted all eight pieces of an infeasible root. A one-node-budget replay of root 31 reported both pieces OPEN and returned status 1. [Neighborhood receipt](replay-focal-neighborhoods.log) [Logged-rectangle receipt](replay-focal-parents.log) [Split replay](diagnostics/split-runner-control.log) [Budget control](diagnostics/split-budget-control.log)

Run the root cover on an allocated six-core Mac mini. The programs use standalone C++17 and Python 3 with the inherited outward-enlarged binary64 arithmetic. A complete replay requires all 128 distinct dyadic roots, status zero from each root, and the binary-tree identity for each. The driver prints OPEN for a budget cutoff, unresolved leaf or malformed root receipt. The new-predicate leaf count reports leaves accepted with at least one use of a new check.

~~~sh
nice -n 19 python3 verifier/replay.py 2060 --jobs 6 --stagger 5 --split-hard 8
nice -n 19 python3 verifier/replay.py 2065 --jobs 6 --stagger 5 --split-hard 8 --roots 30 31 32 33 34 35
nice -n 19 python3 verifier/replay.py 2070 --jobs 6 --stagger 5 --split-hard 8 --roots 30 31 32 33 34 35 62 63
~~~

To attempt all roots at 2.065 or 2.070, omit the roots option. The split-hard option distributes each of roots 30–35 and 61–66 across eight dyadic pieces and requires all pieces for a root to count as clear. The verifier defaults to two workers and a 30-second launch stagger on the Studio. [Verifier source checksums](verifier-sha256.txt) The root and small-box certificates establish coverage in the inherited T-domain relaxation. [T-domain derivation](reference/STRETCH.md)

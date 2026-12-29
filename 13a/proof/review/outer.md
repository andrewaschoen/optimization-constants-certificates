# Desk review of the outer-region supplement

I compared [prepare.py](../lower/outer/prepare.py) and the generated [outer sources](../lower/outer/mini-input/) with the [stage 3b sources](../lower/band/mini-input/), inspected the grid, base recursion, linear rows, dynamic support tests, frames, and driver, and checked their link to [Cutler's paper](../refs/cut.tex). See also the [prior band review](lower.md). I ran no jobs or numerical verifier and evaluated no certificates. **I found no necessary repair to the outer executable as staged.** A successful supplement still needs an explicit cross-archive union check and all unresolved blocks cleared. Some analytic reductions below can reduce the number of roots required.

## Geometry, dimensions and the proof boundary

* The published polygon caps at \(q=244600000/10^9\) imply \(\theta<15/64\) and the original segment midpoint displacement \(x\in[-27/64,27/64]\). One may use the exact quadrilateral threshold from the same cap search to sharpen the first inequality further, as shown below. The original 20 interior roots occupy entire grid rectangles. All have \(0\le\theta\le 6/64\), \(|x|\le9/64\), so are covered without loss by their earlier, narrower base and final clips. The supplement selects all *other* roots present in its archive with left angular index \(<15\). No use of the original stage 1/2 plan or the 28 partial stage 3a assignments is required if the new complete regions pass.
* In the generated `base.cpp`, `defer` intersects only coordinate 0 with the closed angle interval. Its integer midpoint and maximum endpoint distance enclose that intersection, even for a singleton. No displacement is thrown away. In `lazy.cpp` both the initial loop and `defer` use the full horizontal displacement range. A rounded box may leak slightly across an endpoint, which is safe. The second `verify`/`replay` implementation embedded in `lazy.cpp` is unused by its `main`. The actual base and final comparisons are at the same threshold. The old 3b search already accepts higher-threshold base decisions for a lower-threshold final pass by monotonicity.
* Slots \(0,3,6\) index the segment and two initial models. The two possible additional groups start at 9 and 12. The fixed triangle marker 15 is a sentinel, checked before any access to a group. Thus the largest coordinate index is 14. The base allows at most two extra groups, copies the entire current vertex and slot prefix when deferring, and checks the 31-point limit on insertion. Descending into the first child may change the global arrays beyond the parent's active prefix. A sibling cannot read that suffix before overwriting it. An auxiliary chord occupies the first extra slot with a zero angle, and may be followed by a model in the second. The second slot retains its initialized full range unless the newly inserted model is a verified long symmetric zigzag.
* With 15 variables, the 15-column integer rows and \(15\times15\) quadratics have room. Floating pivot vectors use 16 entries for the extra objective column, and `kernel_solve<15>` is implemented. The search consumes all coordinates in the certificate, contraction and residual sums. The new guard in `lazycombo.h` is correctly placed **after** the standalone full-circle test and **before** any `hot.setup` or new three-variable pose. The standalone test still applies at dimension 15 because it uses supports alone and no additional columns. The explicit-pose test is used only with \(n\le12\) and \(n_p+\#\text{new vertices}\le31\). `fextra.h` also checks those bounds independently.
* The central hull of the 31 or fewer integer representatives is computed by exact monotone chains, with noncollinearity ensured by the fixed triangle. Thus at most \(\binom{31}2=465\) candidate intersections enter a 500-point buffer. During the second hull computation the `P` buffer is checked before each write. After the final decrement its length is at most 31. The number of possible triples is at most \(\binom{31}3=4495\), below 5,000. The 25-by-25 base list limit gives at most \(25(1+25)=650\) warm-start bytes. A repair pool of at most 95 records uses at most \(95(1+25)=2470\) bytes. Their buffers have sizes 1,024 and 4,096 respectively.
* The half-turn restriction still requires a horizontal endpoint separation of at least \(0.77\). A signed model label chooses a separate demand. The original angle correction uses \(\sin s/\eta\) and adds \(\eta^2/6\) on return to angle coordinates. For the chord node the checked radius condition is \(2|v|\le0.4384384\). The integer comparison \(y\ge\lfloor 21\cdot 2^{25}/100\rfloor\) implies \(y/2^{25}>0.20999\). Shrinking its vertical range also requires the full current angle box to lie within \(1/25\) of zero. The broad test and symmetry arguments of the original proof still apply.
* Changes in search order or path hints only select proposed rows and branches. I checked that the full-circle test uses fixed vertex choices and one row on each accepted interval, that its truncated rotations are paid for in the support offsets, that the cap bonus is removed in the residual bound, and that the active-dimensional sums run over every coordinate. The fixed-point area scale in the residual is \(2^{46}/(2^{20})^2=64\). With 16 multipliers bounded by \(2^{41}\), accumulated signed 64-bit row entries and 15 absolute sums stay below \(2^{113}\) in magnitude in the signed 128-bit comparison. The product \(2N M 2^{46}\) is below \(2^{121}\). This checks the enlarged multiplier count. It is not a formal verification of every possible arithmetic or memory state. Preserve the nonrecovering undefined-behavior sanitizer and diagnostics.
* The driver constructs fresh blocks in increments of 8192 from the actual base count. The check comparing that generated range with the same range is tautological. The independent safeguards are that each expected filename is actually opened, the generated file count agrees, the repair process reports the expected initial box count and accepts only on an empty pending vector. A zero-deferred root is valid on a checked successful base pass. The process pool completes before the root-specific Python variables change. Native frames are trusted private intermediates. Check digests, source origin, root and offset across moves. No partial, failed or skipped block proves exhaustion.

## A sharper angle cutoff, using the existing cap run

Let \(\Delta\) be the maximum absolute determinant of two chords in \(K\), and \(D\) the diameter. The [quadrilateral search](../lower/caps/mini-input/Quadrilaterals.cpp) uses the exact constant \(C=531629/2097152>25350045/10^8\). Its accompanying triangle bound is larger, so by mixed area the inscribed triangle and quadrilateral caps both give
\[
     \Delta\le \frac{2q^2}{C}<\frac{4720242}{10^7},
     \qquad q=\frac{1223}{5000}.
\]
This step needs the *actual* cap above \(25350045/10^8\), not the weaker rounding \(2535/10000\) used in the dynamic rows. The alternating series through degrees 6 and 7 respectively give \(\cos(3/16)>9824733/10^7\) and \(\sin(3/16)>1864032/10^7\). With \(\sqrt3>17320508/10^7\),
\[
 g(3/16)=\frac{\sqrt3\cos(3/16)+\sin(3/16)}4
 >\frac{188809686524364}{4\cdot10^{14}}
 >\frac{4720242}{10^7}.
\]
The forced triangle and segment need \(g(\theta)\le\Delta\), and \(g\) is increasing on the normalized interval. Hence **\(\theta<12/64\)**. All 18 roots of left index 12 or 14 can be dispensed with in addition to the 18 of left index 16 or 18. There are \(111-36-20=55\) remaining outer roots. The existing code can process these as explicit subsets with its more generous angle clip. The global coverage check must account separately for the discarded roots.

## Further displacement restrictions

The existing broad chain gives \(D\le\Delta/0.4384384<1.077\). Write the segment endpoints as \(e,f=e+(\cos t,\sin t)\), where \(t=\theta\in[0,3/16)\), and let \(x\) be the midpoint abscissa. Suppose \(x\ge21/64\). Put \(w=f_x+1/4\) and \(h=\sqrt3/4\). Then
\[
 w\ge69/64-t^2/4>1.069 .
\]
Take the determinant of \(f-(-1/4,0)\) and \((0,h)-e\). It gives
\[
 w(h+\sin t)-(\cos t+1/4)f_y\le\Delta.
\]
The bounds \(h>0.433,\ \sin t\ge0.994t,\ \Delta<0.472025\) show that \(|f_y|\ge(0.84t-0.01)_+\), since a positive lower numerator can be divided by \(5/4\). Therefore
\[
 D^2\ge w^2+f_y^2\ge(69/64)^2+(0.84^2-69/128)t^2-0.0168t>(1.077)^2,
\]
where the final comparison follows by completing the square. This contradiction discards all six positive displacement tail roots at indices \(0,2,\ldots,10\).

For \(x\le-21/64\), the left endpoint and right base vertex still have horizontal separation at least \(69/64-t^2/4\). For \(t\le4/64\) this exceeds \(1.077\), discarding the negative tail roots at left indices 0 and 2. The signed determinant estimate above should not be applied indiscriminately on this side. With the same existing broad witness, **47 outer roots suffice**. If the additional 13-point width witness in [2612.09032](../refs/tight.tex), lines 375–395, is checked separately, \(w_{\min}\ge0.4388845\) gives \(D<1.0758\). The same horizontal separation at \(t\le6/64\) is then at least \(4407/4096>1.0758\), removing the left-index 4 negative tail too. I did not numerically check this optional additional witness.

## Combined proof obligations

At the originally staged \(15/64\) angle clip, 73 outer roots plus the 20 interior roots are required. If using the reductions here, identify all discarded rectangles explicitly. In either case compare the actual successfully checked roots from both archives, all subsequent continuations and all geometry-only exclusions with the 111-root grid as a union of cells. The selection and optional subset feature in `band.py` do not themselves certify that union. Retain the cap, width and constant checks. Use the least fully proved threshold among the interior and outer exclusions, including every exception. This review makes no claim of a new universal numerical bound.

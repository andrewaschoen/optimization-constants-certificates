# Adversarial checks of the $Q=38$ argument

Self-review. This file records the checks and failures that changed the proof. It is not independent certification.

## Normalization and controls

* The ratio difference is $(56\cdot152-45\cdot189)/(45\cdot152)=7/6840$. Scaling a shortest failure *up* until the maximum width is 152 preserves failure. The new instance has the same minimum possible failing length among all lists with maximum at most 152.
* A naive rotation of the rows loses the discrepancy identity. Moving a prefix to the end **and swapping its entries** gives total $S_b-2S_j$ and preserves the two opposed exterior values. A naive equality claim for the merge fails on $(.1,.4),(.4,.1)$, with optima .2 and .5 before and after. The proof only lifts in the direction needed for minimality.
* At the two cuts the tested row's first body lists agree because $D,\bar L$ is unchanged by moving the full row from the beginning of $L$ to the end of $D$ with a swap. Their reverse lists therefore agree too. This is what permits the same bias on every retained row.
* The lower and upper deficit minima range over all admissible initial labels and all strip words, before constructing the common rule. A minimum only over that rule would not exclude a wrong outer terminal branch for a restarted prefix. At $t=0=u_*$ the offending deficit would be **strictly** less than $A=f$. Equality is safe.
* In the two-outer case $s=37+c>35$ even after reflection, and $s+\delta<37+f$ for the opposite small deficit. Thus $s+\delta-f\in(33,37)$. These levels control the stronger comparisons without the original cap.
* A clamped alternative with join cost $e$ loses $e$ in every later lower-gap test. Accordingly the available upper bound is $N-M+e$. The bound $N-M$ by itself does not propagate for a broken prefix. In MARKS the translation estimate uses $\lambda+\tau\ge4$, hence $N-d+e\le109<119$ and $s+A-\tau+e\le70+f<76-f$.

## Counts and directions

There are 331 points on each old-mesh side. The alternating path has 661 edges and each cycle has 663. When the higher of two endpoints actually moves up on a retained long increase, its height is positive. Even in the closure, the forced-up witness has level $\kappa>29$ and lies less than 4 above that height. The old forcing terminal error bound 12 only gives price $>17-14=3$. It fails to rule out a distance just below 4. Retaining $f+r=2$, the actual error is less than 10 since $2|t|+2D_0+r-H<5f$ and $|t|+D_0-M<4+3f$. Thus the price exceeds $17-12=5$.

For the two-outer complementary arc the only problematic long marks have $\tau>29$. The weak distance would be below $W-99\le7$, forcing pre-gap above 99. The opposite gap on the same side then lies below $152-99=53<d-k_p$. The required total arc exceeds $70+33+5=108>106$. For exclusion of a long descent the required inequality is $111+70<2d-33\le179$, impossible.

The sign proof uses real lifts at the three pivots with prices $24,22,24$. Their sum 70 exceeds $W/2$. The middle comparison works because $40.1<44$. The small seam does not rely on a uniform terminal error for arbitrary prefixes. It uses actual inward directions and the stronger cusp estimate for the two projected inputs when both are weak.

## The variable ends and tests

* Near offset zero the old auxiliary label $s=t-38$ would require $w+t-38\ge-76$. The coarse inequalities $w\ge-39+f,\ t\ge0$ do not imply this when $f+t<1$. Taking the larger ordinary offset's partner fits exactly, and the two separations stay in $[37,41]$. On the small seam the reflected choice $s=-37-f+B$ fits even at $B=0$.
* Every ordinary gap with a changed offset below 4 compares through the opposite extreme. The original bound $W-58-.1=47.9$ is too weak for the new pair price 46. When $W>102$, failure of both individual 33 tests forces both little inputs to use outward moves. The common rule puts them on the same side of the extreme, so their directed residues lie in the same interval of width 4. The old 47.9 bound fixes the correct real translate. This proves the new bound 44.
* At the small seam the reflected $K_2$ margins in FOLD are each $14-2f>10$ for the smaller target. Both $K_1,K_2$ constraints for ordinary neighbors are set by the **smaller** target. Joining its guide works also for the larger one because $t'+A\le37+f$. An excessive upper gap persists only after a down auxiliary move. Its clamp raises the landing, so $h+d>N-K_2$ has the correct direction.
* A formal point outside the strip can still be used for the local distance comparison by representing the post-vertex by the in-strip suffix. It cannot be used directly to start backward greedy. For ordinary edges FOLD instead starts with the actual input within $\tau$ of zero. For the seams the opposite-boundary price is at least $22-e$ for $e<20$. The small seam needs no lower guide there because $s<-f-e$. The resulting separation is $<d+41$, against $>d+46$.
* At a small-seam wrap the test from the other extreme can have own price only 25. Treat either projection as the offender and reflect accordingly. In the same-type comparison it is essential to keep $E=4-\alpha$. Using 4 in its place only gives $29-\alpha$, below 28 when $\alpha>1$. With the exact cancellation a failure requires $\tau>5$ and actual down despite projected up. The low representative has post-height below 38, insufficient to break the upper gap. The high one requires $W>23+\min(66,56+2\tau-2f)$, impossible.

## Final numerical checks

| Quantity | Bound used | Required comparison |
|---|---:|---:|
| Narrow width | $<43$ | $43<2(23)$ |
| Wide width | $>106$ | $106=152-2(23)$ |
| Terminal window span | $23.5$ | $2(37-11.75)>48$ |
| Partner distance interval at a small jump | $\le56$ | jump $>58$ |
| Paired decrease on $d\le76$ | $>153$ | strip width 152 |
| Paired decrease on $d>76$ | $>155$ | strip width 152 |
| Paired increase | $<32$ | separation $>33$ |

All of these are deductions under the supposed shortest failure. The finite arithmetic does not depend on the number of rows.

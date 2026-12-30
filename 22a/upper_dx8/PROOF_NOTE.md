# Replaying the fourteen-strip upper bound for 22a

The proposed bound is $C_{22a}<8.5688308144112$. This is an unrefereed computer-assisted calculation. It uses the degree-58 field, the analytic reduction and the V1 verifier of [the earlier bound](https://github.com/teorth/optimizationproblems/pull/1643). The lower bound in [#1678](https://github.com/teorth/optimizationproblems/pull/1678) is separate.

## Reproduction

Run `sh replay.sh` in this directory with Python 3.10 or later. It checks the manifest, requires a changed copy of `upper.json` to fail specifically on its digest, runs the V1 verifier, recomputes all 56 boxes and compares every cell count and exact gain with the two archived result files. A full single-core run can take several hours. Check the V1 output for the lower prefix `H_lo/pi = 0.150047513794468663` or better.

Two shorter commands check less. Both use the saved lower prefix, skip the V1 run and check the exact sum and final inequality using the saved fractions.

* `sh replay.sh --summary` checks the hashes, negative control, coverage and arithmetic without recomputing any boxes.
* `sh replay.sh --sample` additionally recomputes the boxes at $(j_y,j_x)=(997,-1)$ and $(1019,1)$, one at each subdivision depth.

## From rectangles to the upper bound

The [residual identity and interval argument](../upper/Residual.md) apply on each box. In the coordinates $x=2r-1$, $y=2w-1$, $w=s^2$, the boxes have endpoints $(j_x\pm1)/4$ and $(j_y\pm1)/1024$. We use $j_x=-3,-1,1,3$ and all odd $j_y$ from 997 through 1023. Their interiors are disjoint. Subdivide each coordinate into 256 intervals in the four strips with $j_y\ge1017$ and 128 in the other ten.

On each small rectangle the lower bound for $r(1-r)$ is the lesser of its two endpoint values by concavity. This works on either side of the midpoint. Use $1-w_+$ as the lower bound for $1-w$. The remaining factors follow the cited interval argument. The residual is nonnegative, so discarded rectangles contribute zero to the lower estimate. The worker counts a cell as soon as the distance from 1 is strictly positive. Some counted cells subsequently give zero, for example where the lower bound for $r(1-r)$ vanishes.

Of 1,703,936 subdivision cells, 1,525,092 pass the distance test. Rounding each contribution down to a multiple of $10^{-24}$ and summing the 56 exact box totals gives

$$
H/\pi \ge \frac{150047513794468663}{10^{18}} + \frac{231339650250152}{10^{24}}.
$$

With the exact V1 volume and its upper bound for $\pi$, the verifier checks the strict fourth-power inequality for the stated ceiling using integer arithmetic. Decimal timing and gain fields in the saved JSON play no part in this comparison.

## Packaging correction

The script in [the original archive](https://github.com/andrewaschoen/optimization-constants-certificates/tree/622d3e8d2031b989969df9ec3af0cd113bc340f2/22a/upper_dx8) contained a repeated list inside Python statements and failed to parse. Its negative control accepted any nonzero exit. The repaired script uses the numerical routines from the worker that produced the saved fractions, and the new control checks the specific failure. The V1 verifier, field data, two result files and two worker logs are unchanged. The original calculations and the repair used AI assistance. No independent peer review is claimed.

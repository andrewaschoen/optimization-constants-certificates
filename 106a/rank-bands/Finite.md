# Finite check of the simultaneous bound

This is a second derivation of the estimate needed for [Band.md](Band.md). It uses only finitely many loss levels, no logarithm and no integration of a limiting quantile function. It also gives an independent check of the error terms in [Quantiles.md](Quantiles.md).

Keep the notation of that note, with 6c<s≤.34m and y=.7s. If (14) fails, choose t as there. We have 0≤e≤2X/(1+c), and e<.15s since the opposite inequality is already sufficient. Put H=2X/(1+c)−e+c+c²/(1+c). For any fixed λ∈(0,m/4] the two-test method of [Fibres.md](Fibres.md) supplies at least
$$
               (s+2e-me/\lambda-o(1))n
$$
points outside S of normalized degree into S at most H+λ+o(1). To see the finite-error interpretation, first allow a fixed extra width ξ in the cutoff and a fixed loss ξ in the density. A sequence failing those inequalities would have a further weak limit violating the two-test conclusion with width ξ/2. Choose the auxiliary time slack small enough for that width and then let ξ decrease slowly. Negative lower bounds say nothing. Only finitely many fixed choices of λ have to be handled together below.

Set R=201/200 and
$$
 r_i=\min\{y,\ (s+2e)(1-R^{-i})\},\qquad 0\le i\le242.
$$
Then r₀=0 and r₂₄₂=y, since the binomial sum through the fifth power of 1/200 in R²⁴² is
$$
 1+1.21+.729025+.29161+.0871184875+.020734200025 > 10/3.
$$
When e>0 take λᵢ=me/(s+2e−rᵢ). These are positive and ≤m/4 by 2e<.3s. Sort the points outside S by increasing degree into S, breaking ties arbitrarily. At rank ⌊rᵢn⌋ the initial segment consists, except possibly for o(n) points, of vertices of normalized degree ≤H+λᵢ+o(1). The words certifying the different estimates need not coincide. Thus the segment between ranks ⌊rᵢ₋₁n⌋ and ⌊rᵢn⌋ contributes, after division by n² and in upper limit, at most
$$
 (r_i-r_{i-1}) H+me\frac{r_i-r_{i-1}}{s+2e-r_i}
             \le (r_i-r_{i-1})H+me/200.
$$
Clipping at y can only decrease the ratio. There are just 242 segments. When e=0 the same conclusion follows by using one arbitrarily small fixed λ and then letting it decrease to zero.

In total the normalized incidence into S of the first ⌊yn⌋ points has limsup ≤yH+1.21me. By WD (6) between S and its union with these points the liminf is at least (y−e)²/4. Inserting H, discarding e²/4 and using e≤2X/(1+c) yields
$$
 \frac{X}{1+c}(2.42m+y)
 \ \ge\ \frac{y^2}{4}-y\left(c+\frac{c^2}{1+c}\right)
 \ \ge\ \frac{49}{400}s(s-6c).
$$
Since y≤.238m and .046·2.658=.122268<49/400, we recover (14), which is all the final range of Band.md uses.

## Independent arithmetic for the band

The saving in (20) is 2254/5062500. In these same units the saving required for 23/750 is 2250/5062500. The spare 4 units give exactly 1/1265625. Directly the largest possible upper cost in the proof is therefore 155246/5062500. In the small-M range the worst constant-charge cost is 4/135, or 150000/5062500. The middle cases all save at least .000518, which is greater than 2254/5062500. Here the absolute stable rank M and the stable rank relative to the sink must be kept distinct.

The two routes use the same underlying WD inputs and the common block construction. They provide separate checks of the test weights and of the simultaneous summation, not an external referee report.

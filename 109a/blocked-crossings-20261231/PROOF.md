# Blocked crossings and protected targets for the planar Euclidean MST

**Andrew Adams Schoen · 31 December 2026 · Unrefereed.** With the same computer-assisted inputs as Yoo v3, the planar constant satisfies

    β > 0.644852508451227537.

Sections 1–9 alone give 0.644852508451227287. Section 10 adds a separate six-box event.

This is a conditional numerical conclusion because the upstream spatial, quadrature and component calculations are unrefereed and were not independently replayed here. The new comparison uses only analytic inequalities and the short rational calculations in [full_check.py](full_check.py). [BASE.md](BASE.md) gives the first-principles component argument, source links and a description of the specific inherited inputs.

## 1. Normalization and the single event being integrated

Use A=(−1/2,0), B=(1/2,0) and a Poisson process of intensity t in Ω=[−3/2,3/2]×[−5/2,5/2]. Let H(t) be the probability of **no** A–B path there of at most eight edges of length strictly less than one. Take R=1.14, ν[f]=∫₀ᴿ(R−x)x f(x²) dx. For unit-intensity full-plane component densities C_j(r), the component inequality is

    β ≥ R − πν[H] + Σ_{j=1}^{20}∫_R^{2.4} C_j(r) dr.                (1)

Indeed the integral up to R of the scaled sample's component count minus one is (n−1)R minus the sum of (R−length)_+ over its tree edges. A shorter-edge path excludes the proposed edge by the cut property. Bound each pair's deficit only once, rescale by its length x, take the local Poisson limit of intensity x² and integrate over unordered pairs, giving πx dx. On the remaining bounded interval all vertices in a component of order j receive weight 1/j. See [the detailed derivation](BASE.md#component-inequality-derived-independently).

Write P± for B's disk outside A's, Q± for the reverse, Z± for the exterior of both disks in Ω, with signs indicating the half-plane. The lens area λ=2π/3−√3/2 and each crescent area M=π/6+√3/4 satisfy λ+2M=π. Conditional on the empty lens the two halves are independent. The Hazenix estimates for the upper-half success lower bounds b_i, positive 16-node rule Q[f]=Σ w_i f(t_i), t_i<1.13², error ε and tail give

    ν[H] ≤ ε + Q[H],
    R−π(ε+Σ w_i exp(−λt_i)(1−b_i)²) ≥ 0.640565781570,
    Σ_{j=1}^{20}∫_R^{2.4} C_j(r) dr > 0.004250753568.

Each unconditional crossing probability below includes the empty lens, actual failure of both one-sided paths and an eight-edge-or-shorter bypass. Therefore their disjoint sum at each node is subtracted from exp(−λt_i)(1−b_i)² in bounding H(t_i). In §§1–9 only H is being integrated under the upstream event estimate. Section 10 uses one enlarged fixed event in its place. This avoids assumptions of regularity for a selected policy.

## 2. The search and the old credits

Use Yoo's [version 3.0](https://doi.org/10.5281/zenodo.25798925) and n=192, now the grid denominator. Whole cells are retained inside their respective regions. The path order starting at A is a target in Q−, one W in Z+, one to four J in Z+, a source in P+, then B. The 6984 W cells have x<−1 and height <1. J consists of all other retained upper exterior cells. Links certify distance <1 for all choices of interior points. A full target cell belongs to

    T = {q=(−a₀,−b₀)∈Q− : a₀≥1/2, b₀≤h=√3/2, |q−(0,−h)|≥1}.

The areas of the W, target and source cell unions are a=97/512, u=15699/n², b=34873/n². Boundaries are null. For any x,y≥0 with p=(x,−y) outside A's disk, the distance from p to T is ≥1. For y≥h compare both coordinates with (0,−h). Otherwise the squared distance minus that from (0,−h) equals

    (|p−A|²−1)+2(a₀−1/2)x+2b₀(h−y) ≥ 0.                             (2)

For t fixed, let y_w(t) be the probability that, given an occupied cell w in W, **some** such linked path via w exists using the target cells, J and source cells. Select the occupied w of largest y_w(t), with deterministic tie breaking. Write

    Y(t) = E[max_{occupied w} y_w(t)]    (empty maximum zero).

Yoo chooses one w using W alone, then inspects only some continuations. Therefore Y(t_i) dominates his eight-edge score X_i. The maximum requires no numerical computation. The only facts used are existence, independence of the unseen regions, and monotonicity of the continuation event with w fixed. Conditional on the selected cell, the search can expose the J and source cells before testing targets, since the target test only depends on w. A half-turn interchanges A,B and gives the same score.

Write D∗(t)=2 exp(−πt)(1+exp(−at))Y(t). In the two-empty case require Q+ and P− empty. Count the forward success and also the half-turn success when W is empty, which leaves the half-turn search fresh. The other two crescents are nonempty on success. Reflection gives two disjoint diagonals, for total D∗. In the one-empty case Q+ is empty and P− nonempty. Isolate P− from Q− as in §4. There are four disjoint choices of the single empty crescent. The old two- and one-empty lower credits at t_i are

    D_i=2 exp(−πt_i)(1+exp(−at_i))X_i,
    S_i=4 exp(−πt_i)(F_i−1)X_i,

where F_i is Yoo's downward isolation factor. His published assembly gives

    π Σ w_i D_i ≥ 0.000020625000633242 = D₀,
    π Σ w_i (D_i+S_i) ≥ 0.000035149004758830 = U₀.                   (3)

The second floor was taken after addition. We preserve it exactly. The old two-empty score is dominated by D∗ pointwise. Replacing an old search by a stronger search never means adding both successes.

## 3. A disjoint two-empty event

In the same two-empty case require **W nonempty but no linked occupied W–J pair**, an event E using only Z+. Count the successful half-turn search on E. This excludes all credited forward paths, and W nonempty excludes the old fallback. The half-turn uses only Z−, Q− and P+. Thus E is independent of it even conditional on the initial void. Independence of the two successful searches themselves would be false in general.

If L_w is the union of J cells linked to w, put ℓ_w=|L_w|. Expose J. Let U be the area of W cells with some occupied linked J. Then

    P(E) = E[exp(−tU)] − exp(−at)
         ≥ exp(−at(1−exp(−mt))) − exp(−at),                           (4)

where m is any upper bound on the mean ℓ_w over the W cells. Indeed E[U] is the sum of cell areas times 1−exp(−tℓ_w). Use Jensen first on the void probability and then on this mean. The neighborhoods may overlap.

**Geometry.** For (x,v) in w put l=x+3/2, so 0≤l≤1/2. Linked J cells lie in its unit disk and have negative abscissa. Below height 1 they have abscissa at least −1 because other retained cells to the left belong to W. The available area there is at most

    ∫_{−1}^0 (1−√(1−(s+1/2)²)) ds = 1−M.

Above height 1 the area is at most the upper unit half disk cut at relative abscissa −1/2. This gives ℓ_w≤1+π/6−√3/8 < k=1.308. For an average bound, horizontal integration gives instead

    ℓ_w ≤ 1−M + lv + ∫_{1−v}¹ √(1−s²) ds
         ≤ 1−M + lv + (π/4)v − (1−π/4)v(1−v).                       (5)

For the last inequality put H=1−v. The function (1−√(1−s²))/s is increasing. Substitution s=Hr shows ∫₀ᴴ(1−√(1−s²)) ds ≤ H²(1−π/4).

Integrate the nonnegative variable part of (5) over the larger continuous W region given by z=−x−1/2 in [1/2,1], √(1−z²)≤v≤1 and l=1−z. The integrals of v, lv and v(1−v) are respectively

    7/48,   11/384,   J₀=7/48−(1/2−(π/8−9√3/64))/3.

For the third identity ∫_{1/2}¹(1−z²)^{3/2} dz=π/8−9√3/64, by z=sin θ. Dividing by the actual W area gives

    mean ℓ_w ≤ 1−M + ((π/4)7/48 + 11/384 − (1−π/4)J₀)/a < m=0.767.

Both diagonals in (4) therefore add at least q₁(t)D∗(t), where for 0≤t≤T₀=1.28,

    P(E)/(1+exp(−at)) ≥ (exp(at exp(−mt))−1)/(1+exp(at))
       ≥ q₁(t) = (a/2)t exp(−dt) + (a²/4)t² exp(−(d+m)t),   d=0.868. (6)

Use exp(s)−1≥s+s²/2 for s≥0 and cosh(s)≤exp(s²/2), since m+a/2+a²T₀/8 < d.

## 4. A disjoint one-empty event

The following restates the isolation proof to identify exactly which configurations paid for S_i. Work in the lower half. Write P=P−, R₀=Q−∪Z−. Given the P points, let D⊂R₀ be their unit neighborhoods. Split D into its left and right parts L,H₊ at x=0. Require L empty and, for every v in the process on H₊, forbid points in E(v)=(B(v,1)∩R₀)∖D. All lower vertices reachable from B now stay in P∪H₊ and cannot reach A. Equation (2) makes this test independent of the entire continuous target T. The empty upper Q+ already rules out any upper path.

For p in P let L_p,H_p be the corresponding parts of its own neighborhood in R₀. Put

    φ(v,p)=|(B(v,1)∩R₀)∖B(p,1)|,
    C(p)=|L_p|+∫_{H_p}(1−exp(−tφ(v,p)))dv.

Conditional on the P points, isolation probability is at least exp(−tΣ_p C(p)). In detail, bound the union area of forbidden E(v) by the sum and use the Poisson product formula on H₊. This costs |L|+∫_{H₊}(1−exp(−t|E(v)|))dv in the exponent before multiplication by t. Each v belongs to at least one H_p and |E(v)|≤φ(v,p) there, so the cost is at most Σ_p C(p). No independence between overlapping disks is assumed.

Let P₀ be the 34873 retained cells reflected to P− and P₁=P∖P₀. Put

    F_j(t)=exp(t∫_{P_j} exp(−tC(p))dp),   j=0,1.

Here F₀(t_i) dominates Yoo's numerical factor F_i from §2, as his integer cost bounds integrate only over P₀. The product formula, splitting the two Poisson counts, gives separate lower bounds

    P₀ nonempty, P₁ empty, isolation        exp(−Mt)(F₀−1),
    P₁ nonempty, P₀ arbitrary, isolation    exp(−Mt)F₀(F₁−1).

Thus the first class alone pays for S_i. The second class is a disjoint extra credit. This distinction would fail if one merely added a positive event to the unrestricted exact isolation probability.

Since |p−B|≤1, the portion of its unit disk outside B's disk has area at most π−λ=2M, by decreasing disk overlap with separation. Hence C(p)≤2M<1.914. Also M−b>δ=0.01062. Multiplying the second class by the other voids, four orientations and the crossing Y, its ratio to D∗ is bounded below by

    2 F₀(F₁−1)/(1+exp(−at)) ≥ q₂(t) = δ t exp(−rt),     r=1.744.     (7)

Indeed F₀≥exp(b t exp(−1.914T₀)), F₁−1≥δ t exp(−1.914t), and 2/(1+exp(−at))≥exp((a/2−a²T₀/8)t). See the exact rate check in full_check.py.

## 5. Enlarging the protected targets in every preceding case

This step multiplies the lower bounds of §§2–4 by 1+η, with η=0.00179. After the W choice and before inspecting T, choose one of the Poisson points in the occupied W cell uniformly among its points. This auxiliary choice is uniform in the cell conditional on the cell occupancy pattern. Any successful randomized witness implies existence of a path. All positions in that cell preserve the other required links.

Put e=1/n. For q=(−1/2−s,−v) in T, its depth satisfies 0<v<f(s), where

    f(s)=h−√(1−(s+1/2)²)     for 0<s≤1/2,
    f(s)=√(1−s²)             for 1/2≤s<1.

Each grid column lies on one branch. The absolute slope is at least 1/√3>κ=0.577. In each column with a linked target cell let H be the largest upper depth of a linked cell (the farthest depth edge). Every s in the column allows depth H by both the target shape and the whole-cell distance link to W. If x is the horizontal distance within that column from the end with smaller f, then f(s)≥H+κx. Let V be the top height of W minus the sampled point's height, uniform on [0,e]. The decrease in vertical separation allows extra depth V without breaking the link. Thus in this column the entire strip from H to H+min(κx,V) is fresh and protected. Only the target cells linked to the selected W were originally tested. Tests may be performed last, as they are independent of the continuation and of the isolation regions. The strip is disjoint from those linked cells.

For N>0 active columns let Δ be the random area of these strips. Its expectation is at least

    E[Δ] = N ∫₀ᵉ (κx−κ²x²/(2e))dx = N e²(κ/2−κ²/6) > 0.233 N e²,

and Δ≤e. If A₀ is the old linked target area then A₀≤Ne/2. To see this, if W's top height is ≥1/2 the remaining vertical reach is at most 1/2. Otherwise all columns indexed 27 through 190 in s have the first depth row linked. Indeed the horizontal and vertical separation are at most 165/192 and 97/192 respectively, with sum of squares <1. For that row f≥e since the leftmost endpoint satisfies κ(27e)>e and the rightmost satisfies √(1−(191e)²)>e. All these whole cells pass the T tests. Hence N≥164 and A₀/(Ne)≤15699/(164·192)<1/2. When A₀=0 we need no improvement.

Given a continuation, the extra hit probability divided by the old hit probability is

    E[1−exp(−tΔ)]/(exp(tA₀)−1)
      ≥ exp(−T₀ e) · T₀u/(exp(T₀u)−1) · E[Δ]/A₀
      > 0.74 · 2 · 0.233/192 > η.                                    (8)

Here s/(exp(s)−1) decreases on s>0 and A₀≤u. The same proof applies to the half-turn, including on E and on W empty in the original orientation. In the one-empty cases (2) protects the new continuous strips just like the whole cells. Forward successes still need a linked W–J pair, and every success still forces the appropriate pair of occupied crescents. Thus the multiplicative gain preserves the disjointness arguments. One can equivalently count the new strip only when the old linked target cells were empty.

## 6. All four crescents occupied

A small additional event makes the distinction from the old cases explicit. Use just the forward orientation. Keep the empty lens and lower isolation with P− nonempty, and require exactly one point in Q+, in the quarter disk of radius ξ=0.001 above and to the left of A. This quarter disk lies in Q+. Require the upper process outside A's disk to avoid the annulus of radii 1 and 1+ξ around A. This last void costs at most area L=π(2ξ+ξ²). Then the sole Q+ point has no upper neighbor outside A's disk, so there is no one-sided upper connection. Use an original grid crossing with its upper points outside that annulus. All four crescents are occupied.

The void leaves a Poisson process on the remaining region. In every retained upper W, J and source cell, a fraction at least γ=1−(3/2)nξ survives. Indeed at a closest point to A of the closed cell, the outward radial direction supports the cell, and one coordinate of that unit vector has absolute value at least 1/√2. Moving into the cell in that coordinate increases the radial projection at least at rate 1/√2, with nonnegative contribution from the other coordinate. The removed width is therefore at most √2 ξ. The probability that the remaining part of a cell is occupied is at least γ times its old probability by concavity of the Poisson hit formula.

Couple independent cell occupancies by first sampling the old Bernoulli variables and then thinning each occupied upper cell independently with its appropriate retention probability ≥γ. Targets are unchanged. For any old success choose one witnessing path before thinning. At most six upper cells must survive (one W, at most four J, one source). With probability at least γ⁶ that same path still exists. This argument uses existence after thinning, with no assumption that a greedy search would select the same cells.

The lower isolation probability is at least exp(−Mt)(F₀−1). Multiplying the independent requirements, including the factor exp(−Mt)tπξ²/4 for Q+, gives an additional probability at least

    exp(−πt)(F₀−1)(tπξ²/4) exp(−Lt) γ⁶ Y(t)
       ≥ (2.05 × 10⁻⁹) t² D∗(t).                                     (9)

Use F₀−1≥b t exp(−1.914T₀) and 2(1+exp(−at))≤4. We do not multiply (9) by (8) or by any reflection count.

## 7. A monotone comparison across intensities

Let p_s(t)=1−exp(−st). The ratio

    Y(t)/(p_a(t)p_u(t)p_b(t)p_k(t))                                   (10)

is nondecreasing for t>0. For fixed w, a continuation needs a point in each of the target union, source union and L_w. These are disjoint. Conditional on each being nonempty the processes increase stochastically with intensity. For one region the conditional count likelihood ratio at t₂>t₁ is proportional to (t₂/t₁)^j on j≥1, so the counts can be coupled in order. Use initial segments of one sequence of independent uniform points. The remaining J region increases by independent superposition. Existence of a linked continuation is increasing. This proves monotonicity of y_w/(p_u p_b p_{ℓ_w}) for ℓ_w>0. For ℓ_w=0 the score is zero. Since ℓ_w≤k, the factor p_{ℓ_w}/p_k is also nondecreasing, by the same coupling for a region of area k and a subset of area ℓ_w. Now condition W on nonemptiness and couple it in order too. The maximum of the rescaled y_w over the expanding collection of occupied cells is nondecreasing. This proves (10).

Set c=4.68. The ratio

    D∗(t)/g(t) is nondecreasing,      g(t)=t⁴ exp(−ct),                (11)

since p_s(t)=st exp(−st/2) sinh(st/2)/(st/2), 1+exp(−at)=2 exp(−at/2)cosh(at/2), and π+(2a+u+b+k)/2<c. This is why it is helpful to choose the best occupied W before inspecting continuations. We have made no assertion of monotonicity of an individual greedy policy.

## 8. Outward bounds for the scalar comparison

The [Hazenix Poisson count residual](https://github.com/Hazenix/planar-emst-lower-bound/blob/95daae7b4116cea07e00788a0b02ec0b42602338/paper/adaptive.tex) and [1.14 weights and error](https://github.com/Hazenix/planar-emst-lower-bound/blob/95daae7b4116cea07e00788a0b02ec0b42602338/paper/resplit.tex) give

    ν[f]−ε ≤ Q[f] ≤ ν[f]+ε+Δ₀,
    ε=109285924 × 10⁻¹⁸,     Δ₀=Q[1]−ν[1]=0.0000000004018,

whenever f(t)=Σ_j a_j exp(−15t)(15t)^j/j! with 0≤a_j≤1. The lower inequality follows by summing the missing positive Poisson masses. Apply it to 1−f for the upper inequality. The excess Δ₀ must be included.

For f_{p,s}(t)=t^p exp(−st), 0<s<15, take a_j=0 if j<p, otherwise

    a_j = (p!/s^p) binom(j,p)(s/15)^p (1−s/15)^{j−p}.

This lies in [0,1] if p!≤s^p, true for all entries below. Use the alternating Taylor polynomials of exp(−st) through degree 39 below and 40 above, justified by the signed remainder. Integrate each term by ν[t^j]=R^{2j+3}/((2j+2)(2j+3)). After adding the stated errors, integer arithmetic gives the following outward bounds in units of 10⁻¹².

| function | lower | upper |
|---|---:|---:|
| Q[g] | | 927571810 |
| Q[f_{5,5.548}] | 328493017 | |
| Q[f_{6,6.315}] | 129288363 | |
| Q[f_{5,6.424}] | 180677494 | |
| Q[f_{6,4.68}] | 463140440 | |

Put q=q₁+q₂, ρ=0.03685. Multiply the second through fourth rows by a/2, a²/4 and δ, then subtract ρ times the first. This gives

    Q[(q−ρ)g] > 1.49 × 10⁻⁸.                                         (12)

The sign of q−ρ changes only once on (0,T₀], from negative to positive. Up to z=0.8 the second term of q₁ increases and the derivative of the first is at least (a/2)exp(−dz)(1−dz)>δ(rz−1), enough to offset any decrease of q₂. On [z,T₀] the first term of q₁ alone exceeds ρ at both ends and has only a maximum inside. Since the multiplier in (11) is nonnegative and nondecreasing, multiplying the integrand in (12) by it preserves nonnegativity. Indeed compare this multiplier to its value at the sign change on either side. Similarly the last table row exceeds 0.49 times the first, and t²−0.49 has one sign change. Consequently

    Q[qD∗] ≥ ρ Q[D∗],       Q[t²D∗] ≥ 0.49 Q[D∗].                     (13)

No quadrature error bound for qD∗, D∗, or any intensity-dependent policy was assumed.

## 9. Assembly

The original terms are at least U₀ by (3). Equations (6), (7), (13) and πQ[D∗]≥D₀ add at least ρD₀. Equation (8) applies to this entire subtotal. Equation (9) is separate, with weighted gain greater than 10⁻⁹ D₀ by (13). Thus

    β > 0.640565781570 + 0.004250753568
        + (1+0.00179)(0.000035149004758830 + 0.03685 · 0.000020625000633242)
        + 10⁻⁹ · 0.000020625000633242
      = 0.644852508451227287543625425
      > 0.644852508451227287.

The first strict sign already follows from the component estimate. Omitting §6 entirely gives the slightly weaker 0.644852508451206662. The proof at no point adds the original and superseded crossing estimates. The numerical claim inherits the precise starred inputs in (1)–(3) and §8, without any Steiner-ratio hypothesis.

## 10. A separate six-box event and final floor

The [six-box certificate](BOXES.md) forces an A–B path of five edges with squared lengths ≤0.997, with neither half able to connect by itself. It has all four crescents occupied and the unique Q+ point is at least 0.01 away from A, so it is disjoint even from §6. For this paragraph apply the same Poisson residual once to H+B₆, a fixed union of disjoint events whose node bounds are exactly those used for H in §§1–9. Subtract the direct lower integral bound (B) from the deficit. No additional quadrature error is incurred. With the geometry and mass checked in [boxes.py](boxes.py), this yields

    β > 0.644852508451227287543625425 + 0.000000000000000250
      = 0.644852508451227537543625425
      > 0.644852508451227537.

The independent positive-series evaluation of the scalar comparisons is in [audit.py](audit.py). The inherited inputs are listed in [BASE.md](BASE.md).

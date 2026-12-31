# The component bound and its inherited inputs

## Definition

For independent uniform points in the unit square, let L_n be their Euclidean MST length and β = lim E[L_n]/√n. This is 109a, with mean convergence as in Steele's theorem. Scaling lengths by √n makes the square have area n and gives the same β after division by n.

The comparison uses the same planar normalization as [problem 109a](https://teorth.github.io/optimizationproblems/constants/109a.html).

## Component inequality, derived independently

Take the rectangle Ω = [−3/2,3/2] × [−5/2,5/2], area 15, endpoints A = (−1/2,0), B = (1/2,0). For a Poisson process of intensity t in Ω, let H(t) be the probability of **no** A–B path in Ω with at most eight edges of length strictly less than one. Let C_k(r) be 1/k times the probability that the origin added to a unit intensity plane Poisson process has a component of k points when edges have lengths ≤ r. Use R = 1.14 and T = 2.4. Then

    β ≥ R − π ∫₀ᴿ (R−x)x H(x²) dx + Σ_{k=1}^{20} ∫ᴿᵀ C_k(r) dr.     (1)

In the scaled n-point square, the graph at threshold r has κ(r) components. Kruskal's forest has precisely n−κ(r) edges of length ≤ r. Thus total length is ∫₀^∞(κ(r)−1)dr, and the part up to R is

    (n−1)R − Σ_{e in MST} (R−length(e))_+.

For a pair at distance x, translate its midpoint, rotate and rescale by 1/x to A,B. A path as above rules out its MST membership since it crosses the cut from deleting the pair by a strictly shorter edge. The sum of deficits is bounded above by summing over all unordered pairs with no such path. Multiple witnesses for one pair are never counted separately. After division by n the point and displacement integral has coefficient binom(n,2)/n³. Away from a strip of area O(√n) the transformed rectangle stays inside the original square for all x ≤ R. Given the pair, the count of other points there is binomial with parameters n−2, 15x²/n, with uniform independent locations conditional on the count. The limiting conditional law therefore gives H(x²). Integrating over area n and angle 2π and taking bounded convergence yields precisely the coefficient π in (1).

On [R,T], κ(r) is at least the sum of counts of components of sizes 1 through 20. Each tagged point in a size k component gets weight 1/k, so each eligible component contributes exactly one. The decision for one point uses its radius kr ball by exploring through the first k vertices or until a (k+1)st appears. The same local binomial limit, vanishing boundary fraction, and bounded convergence give the last term. The subtracted one integrates to O(1/n) after normalization and the rest beyond T is nonnegative. This establishes (1) without any independence between pairs or components.

## Published inputs used without replay

1. [Hazenix v0.3.0](https://github.com/Hazenix/planar-emst-lower-bound/tree/95daae7b4116cea07e00788a0b02ec0b42602338/paper) and the [second-start addendum](https://github.com/Hazenix/planar-emst-lower-bound/tree/ac94f3106e81cd9c63ee21ea75f843439e5bc32e/addendum). The tail in (1) exceeds 0.004250753568. For sixteen positive weights w_i (units 10⁻¹⁴, paper/resplit.tex), nodes t_i in (0,1.13²) and the same residual ε, their cited estimates give

       ∫₀ᴿ (R−x)x H(x²) dx ≤ ε + Σ w_i H(t_i),
       R − π(ε + Σ w_i exp(−λ t_i)(1−b_i)²) ≥ 0.640565781570.

   Here λ = 2π/3−√3/2 is the area of the lens of the unit disks. Conditional on its being empty, b_i is a lower bound for an actual one-sided success at t_i, including all addendum gains. These premises are stronger than a numerical bound on β. The Poisson count residual applies to H itself because conditional on count j the probability is a fixed coefficient in [0,1]. Thus every lower correction below is evaluated at these nodes only. One must not apply this residual to an intensity-dependent policy or multiply the node weights by another radius factor. The old node scale 1.13² is retained at the new cut 1.14.

2. [Byungwoong Yoo v3.0, PROOF.md and code](https://doi.org/10.5281/zenodo.25798925). Yoo v3 archive SHA-256 3bd5c03bb3119f8cfd8d206f3e7f89a013e13a9557762f9c0d409cda962788c4 matches the cited archive. We read the proof, chain.cpp, rule.py and assemble.py. The spatial scores, isolation costs, residual verification and component computations are inherited unrefereed dependencies. No builds, table recomputations or external job submissions were made.

For each sign ± let P± be the B disk outside A in the indicated half, Q± its A-side reflection, Z± the rest outside both disks in that half. Each crescent has area M = π/6+√3/4, and λ+2M=π. A crossing credit requires an empty lens, failure of both actual one-sided events and an A–B path of at most eight short edges. Given the empty lens the halves are independent. Subtracting unconditional probabilities of disjoint such crossing events from exp(−λt_i)(1−b_i)² bounds H(t_i) from above. This is the only use of the one-sided result.

Yoo's forward policy uses a target in Q−, one W cell in Z+, one to four J cells in Z+, and a source in P+, in that path order. The mesh is 1/192. The W cells have x < −1, 0 < y < 1, with total area a = 6984/36864 = 97/512. The J cells are all other retained whole cells in Z+. A link certifies distance < 1 for all interior point choices. The policy chooses a single W cell by decreasing precomputed score using **only W** before proceeding. Skipped and zero-score cells can be appended after active cells and treated as failures. A success needs some occupied J cell linked to that selected cell. It never falls back to a second W. The score X_i for eight edges is a lower bound for the probability of this forward success with P+, Q−, Z+ fresh. Its half-turn about the origin has the same score and uses P+, Q−, Z−.

In the two-empty case Q+ and P− are empty. Either success guarantees that the other two crescents are occupied. In the one-empty case Q+ alone is empty and P− is nonempty. Yoo's isolation of P− does not inspect the protected Q− targets. It gives a factor at least exp(−Mt)(F_i−1) for isolation and nonempty P−. For our comparisons we need only 1 ≤ F_i ≤ exp(Mt_i), immediate both from the isolation probability being at most 1−exp(−Mt_i) and from the cost integral. Yoo's downward rounded factors obey the same inequalities. Reflections give two disjoint empty diagonals or four disjoint single empties. His lower contributions at each node are

    D_i = 2 exp(−πt_i) (1+exp(−a t_i)) X_i,
    S_i = 4 exp(−πt_i) (F_i−1) X_i.

His directed calculations give πΣw_i D_i ≥ 0.000020625000633242, πΣw_i S_i ≥ 0.000014524004125587 and πΣw_i(D_i+S_i) ≥ 0.000035149004758830, with rounding after summation in the last bound. Versions 1 and 2 are superseded, never added. The separate floors sum one unit in the 18th place lower. All comparisons here also hold with the true probabilities or unrounded factors at these same nodes.

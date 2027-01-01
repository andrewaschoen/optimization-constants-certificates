# Direct compression at ranks from 26% through 33%

**Theorem.** Take any sequence of strongly connected synchronizing complete automata on n→∞ states, over arbitrary finite alphabets. Make the subsequence extractions of [Wang–Dong v2](https://arxiv.org/html/2612.32328v2) §§2 and 5. Let m=1−c be the least limiting rank density attainable in o(n²) letters. If 0≤c≤.01, then for **every** sequence of subsets S of limiting density s∈[.26,.33],
$$
 \limsup \tau(S)/n^2\le 1/2-s-c(s-c/2)-3/2000 .
$$
Here τ(S) is the length of a shortest word reducing the size of S. The term before the subtraction is the WD linear bound. There is no condition on the limiting reset ratio or on the rank achievable at subcubic cost. This is a second proof, sharpening [Fibres.md](Fibres.md). It uses a single scalar test in WD Lemma 7.1.

## Proof

Use divisor n for all densities. Write A=Qv for the stable image of density m, |v|=o(n²), d(t) for maximum defect density at cost t in units n², and H(t) for the pairs on A mergeable at that cost, with uniform degree density f(t) at regular times. Suppose the assertion fails. Pass to a subsequence attaining a violating limiting compression time and choose a regular t strictly below it with
$$
 X=1/2-s-c(s-c/2)-t<.0015.
$$
Applying v preserves S's size and leaves the image in A, still slow with positive time slack. Denote the image by S. Every translate Sg by products of returns of total length o(n²) is independent in H(t), with unchanged size. Put k=c²/2. Since t>k, WD Lemma 5.2 and Theorem 4.1 give
$$
 0\le e=m-2s-f(t)\le 2X/(1+c),\qquad f(t)>.32.
$$

**A family of blocks.** Put λ=11/400=.0275. For arbitrarily small ε>0 one can choose a regular u<k+ε with d(u)≤2c+λ+ε and disjoint blocks in A of sizes j≥2 such that each is merged by some word of length at most ⌊un²⌋ and their total weight ∑(j−1) is at least (λ−o(1))n. Here are the two cases.

* Choose a regular u just above k. If d(u)≤c+λ, f(u)>0. Use a maximal matching in H(u). The uncovered vertices see only covered ones. Counting across the cut with uniform degrees gives at least (m/2−o(1))n covered vertices, and hence at least (m/4−o(1))n blocks.
* Otherwise take a regular u immediately above the first strict crossing of c+λ, and a regular u′ just below the crossing. The crossing is positive because d(0+)=c. One may make u−u′ a continuity point and d(u−u′)≤c+ε. Subadditivity of maximum defect gives d(u)≤d(u′)+d(u−u′)≤2c+λ+ε. It follows from |Q|−|Qw₁w₂|≤(|Q|−|Qw₁|)+(|Q|−|Qw₂|), with bounded rounding absorbed at continuity points. Use the nonsingleton fibres on A of a word attaining the maximum defect at the chosen budget. Their weight is the rank loss from A, at least (d(u)−c−o(1))n.

Choose a regular h with t−u−ε<h<t−u. Each block merger followed by v maps A into A and misses at most (d(u)−c+o(1))n points, by continuity at u and prepending v. Its common output has (f(h)+o(1))n neighbours at time h. Lift one preimage of each such neighbour present in the returned image. These lifts are common H(t)-neighbours of every point in the block because h+u<t. Uniform degrees imply that for any two points of a block, their normalized degrees into **any** fixed subset differ by at most γ+o(1), where
$$
 \gamma=f(t)-f(h)+d(u)-c.
$$
All estimates hold uniformly over the blocks. In particular a block meets Sg at most once and, if it does, every member has normalized degree at most γ+o(1) into Sg.

**A single weighted test.** Let z,x be the respective masses at zero and on [0,γ] in a weak limit of the H(t)-degree distribution into S, a measure of total mass m. Thus z≥s. Mixing with S and sets of degree tending to zero gives z≤s+e. Explicitly use continuity cutoffs ξ↓0, bound ordered incidence by ξn², apply WD (6) with any sufficiently small positive parameter, then pass that parameter to zero.

Give every point in a size-j block the weight w=(j−1)/j. Elsewhere set w=0. Pass to a limit β₀ of total weight divided by n, so β₀≥λ. Choose continuous cutoffs φ,ψ on [0,1], valued in [0,1], with φ equal to one at zero and zero beyond ξ, and ψ equal to one through γ+ξ and zero beyond γ+2ξ. Take ψ≥φ. For every permitted g and all sufficiently large n, writing D_g for the normalized degree into Sg, we have
$$
 \sum_{a\in A}w(a)(2\varphi-\psi)(D_g(a))
       \ \le\ \sum_{a\in A}\varphi(D_g(a))-|S| .
$$
On a block missing Sg the inequality follows pointwise from ψ≥φ. On a block meeting Sg, all ψ values are one. If the sum of the φ values there is R≤j, the needed inequality is (1−1/j)(2R−j)≤R−1, equivalent to (j−2)(j−R)≥0. On uncovered points it holds since members of Sg have degree zero.

Apply WD Lemma 7.1 to the **one** continuous real function 2φ−ψ and U=S. Averaging the left side gives β₀/m times its unweighted spatial sum up to o(n), by Cauchy–Schwarz. The sum on the right agrees with the corresponding sum for g empty up to o(n) by WD (1), since a return of total cost o(n²) misses o(n) points and the test is continuous. Divide by n, pass to the limit, then let ξ decrease to zero. We obtain
$$
 \beta_0(2z-x)\le m(z-s),\qquad
             x-s\ge s-(m/\lambda-2)e .
$$

**Conclusion.** Set y=min(s,x−s). Choose a subset outside S of density y whose normalized degrees into S are at most γ+o(1), using continuity cutoffs decreasing slowly to γ. Mixing S with the union of this subset and S, at parameter (y−e)₊/2≤min(s,f(t)), gives
$$
 (y-e)_+^2/4\le\gamma y,\qquad y\le4\gamma+2e .
$$
Hence s≤4γ+(m/λ)e. By WD Lemma 5.2 at h, where f(h)≤f(t)<m, we have γ≤2(X+k+2ε)/(1+c)−e+c+λ+ε. Use e≤2X/(1+c), noting m/λ>4. Let ε tend to zero. The coefficient of X simplifies to 2m/(λ(1+c)), giving
$$
 X\ge\frac{\lambda}{2m}\big[(1+c)(s-4\lambda-4c)-4c^2\big]
 \ge \frac{.0275}{2}(.26-.11-.04-.0004)
 =.001507>.0015 .
$$
This contradiction proves the theorem.

## Consequences and checks

* The block identity is exact for j=2 and for R=j. For j=3 its slack is (3−R)/3. This verifies that the sign is correct even when all extra mass is on nonmatching fibres.
* The proof gives the displayed parameter inequality for other λ as well when the same domain checks hold. It only uses the simultaneous rank deficiency of one word in the crossing case. In the matching case each edge can use a different word.
* If .01≤c≤.4, the weaker conclusion τ(S)/n²≤.5−s−.0015 in the limit follows from WD alone. When s≤m/2, the endpoint minimum of c(.26−c/2) on [.01,.4] exceeds .0015. Otherwise k≤.08 suffices. Thus the same **absolute** improvement over .5−s holds on the full stated rank interval whenever m≥.6. Only the small-c assertion subtracts .0015 from the stronger c-dependent bound.

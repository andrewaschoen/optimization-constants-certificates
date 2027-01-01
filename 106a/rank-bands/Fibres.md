# A local rank bound by transporting the neighbourhood of a slow set

This is a second route independent of the triple-gap rank iteration. It gives an improvement of the published one-rank envelope without any lower bound on α. Adopt the extracted strongly connected setup of WD §§2–5 and use WD Theorem 4.1 and Lemma 7.1. All vertex densities and degrees in this note use divisor n. Times use n².

**Claim.** Suppose 0≤c≤.01 and .26≤s≤.33. Then for every sequence of subsets S of limiting density s,
$$
 \limsup\frac{\tau(S)}{n^2}\ \le\ 1/2-s-c(s-c/2)-.0014.
$$
There is no assumption on the limiting reset ratio. The word may depend on the subset. The conclusion is for strongly connected synchronizing automata over arbitrary finite alphabets along a subsequence on which the WD limits exist. A bound in terms of c is appropriate because c is itself a subsequential parameter.

## A common law for two tests

In WD Lemma 7.1 one may simultaneously average any fixed finite list of continuous functions of the same local degree d_S(x)=|N_{H(t)}(x)∩S|/n for a regular t. Use exactly the WD proof in the orthogonal direct sum, minimizing the sum of squared norms of the functions averaged over a **common** law on bounded-length products of short returns. There are an increasing number of allowed factors while the total cost remains o(n²). At a step with o(1) decrease of the minimum, appending any one return to a minimizing law preserves each component norm up to o(1), uniformly. Comparing with the midpoint in the direct sum implies o(1) L² distance in every component. WD's polynomial and kernel argument now applies to each component separately.

For clarity, for each component subtract its mean to get W. Then W changes by o(1) in L² under each return. For every fixed j≥1 the operator K_j with kernel ∏ᵢH(t)(x,yᵢ), on uniform probability spaces, has K_j K_j* kernel equal to the jth power of the normalized common-neighbour count. The latter is uniformly invariant up to o(1) under simultaneous returns by WD (1). Therefore K_j K_j* W changes by o(1) pointwise under every return, using Cauchy–Schwarz for the change of W and o(n) missed vertices. By transitivity it has oscillation o(1), so pairing with W gives ||K_j* W||₂=o(1). The jth degree monomial is K_j applied to a bounded multiple of a product of subset indicators. Polynomial approximation of the fixed test function and averaging show ||W||₂=o(1). The component means are those of the unshifted tests up to o(1). In particular in either component, summing the averaged test against any fixed weights bounded by one gives its spatial mean times the sum of the weights, up to o(n). The weights need not be the same for both components.

## Short fibres with prescribed total loss

Write m=1−c, k=c²/2 and λ=.0275. For every sufficiently small ε>0 there exists a regular u with 0<u<k+ε such that one of the following alternatives holds.

* d(u)≤c+λ and f(u)>0.
* c+λ≤d(u)≤2c+λ+ε.

Indeed pick a regular time above k and below k+ε. If its defect is at most c+λ the first alternative follows from WD Lemma 5.2. Otherwise look at the first crossing of c+λ. The crossing time is positive because d(0+)=c. Choose a regular time above the crossing and a nearby regular time below it, both below k+ε, with positive difference a continuity point of d and d of that difference ≤c+ε. Then the second alternative follows from subadditivity, since the finite maximum defect obeys D(i+j)≤D(i)+D(j), and bounded rounding errors do not affect the limits at continuity points. At a plateau one may take the first crossing of the strict upper level and allow equality on the lower side.

Construct disjoint blocks of size ≥2 on a union U⊂A. In the first case use the edges of any maximal matching in H(u). Each edge is merged by some word of length at most un². The covered vertex count is at least (m/2−o(1))n since all uncovered points have their (f(u)+o(1))n neighbours among covered points, whose degrees are also (f(u)+o(1))n. In the second case choose a word attaining the maximum defect at length budget ⌊un²⌋, and use all its nonsingleton fibres on A.

After extraction write |U|/n→b, number of blocks divided by n→q. In both cases
$$
 b-q\ge\lambda,\qquad q\le b-q.
$$
For the matching b−q≥m/4; for the other case b−q equals the normalized rank loss on A in the limit, which is at least d(u)−c. For each block fix a merger word and append v to return to A. On A **every** one of these resulting maps misses at most (d(u)−c+o(1))n points of A by applying the word after v and using continuity of d at u. Different blocks need not share a word.

## Counting zero degrees and their forced neighbours

Suppose the claim fails. Take a regular t strictly below the limiting compression time but above D(s)−.0014, where D(s)=1/2−s−c(s−c/2). Pass to a subsequence on which there is fixed positive slack in this comparison with the compression time. Applying v to S preserves its size and makes it a subset of A. Continue to denote it by S. Every translate Sg by the products used in the common-law argument remains independent in H(t), with |Sg|=|S|. By WD mixing,
$$
 e=m-2s-f(t)\ge0,\qquad
 X=D(s)-t\ge0,\qquad e\le 2X/(1+c).
$$
Here f(t)>0 follows from t>k, and the last two inequalities follow from WD Lemma 5.2. Also f(t)≥m−2s−.0028>.32.

Choose u and the blocks above. Take a regular h just below t−u, with h>t−u−ε. Define
$$
 \gamma=f(t)-f(h)+d(u)-c\ge0 .
$$
Two points in a common block have at least (f(h)−d(u)+c−o(1))n common H(t)-neighbours. Indeed their merged image after return has (f(h)+o(1))n neighbours at time h. All but at most (d(u)−c+o(1))n occur in the returned image of A. Lift one preimage of each surviving neighbour. Both original points are adjacent to each lift by time t, as u+h<t with slack. Consequently their degrees into any given set differ by at most (γ+o(1))n, using uniform degrees at time t. In particular a block meeting Sg lies entirely among points of normalized degree at most γ+o(1) into Sg, and meets Sg at most once.

Extract a weak limit of the degree distribution into S, with mass 1/n at each point of A. Write z and x for its masses on {0} and [0,γ]. Then
$$
 s\le z\le s+e,\qquad x\ge z.
$$
Indeed the mass at zero includes S. The points of degree at most a small positive threshold into S have total incidence into S at most that threshold times n². WD mixing as the threshold decreases gives s+z+f(t)≤m. Equivalently one may take a descending sequence of continuity thresholds and then let the mixing parameter tend to zero.

For p∈U let k_p be its block size. The following weighted estimate uses the common law to keep the two marginals consistent:
$$
                    b z-q x\le m(z-s).                    \tag{10}
$$
To prove it, take continuous [0,1]-valued tests φ and ψ. Let φ equal one at zero and vanish above a small positive width ξ. Let ψ equal one up to γ+ξ and vanish above γ+2ξ, truncating at 1 where necessary. For every permitted g and large n,
$$
 \sum_{p\in U}\varphi(d_{Sg}(p))-
 \sum_{p\in U}\frac{\psi(d_{Sg}(p))}{k_p}
 \le\sum_{p\in A}\varphi(d_{Sg}(p))-|S|.
$$
Every point of Sg in U contributes one to the first sum and its whole block contributes one to the second. What remains in the first sum is bounded by the mass outside Sg on the right. Average with the common law on the two functions and use ∑_{p∈U}1/k_p equal to the number of blocks. Divide by n, pass to the limit and then take ξ down to zero with the usual linear cutoffs. This proves (10), including atoms at the endpoints.

Since q≤b−q and x≥z, we get (b−q)(2z−x)≤bz−qx. Hence x≥2s−me/λ. Put y=min(s,x−s), so y≥s−me/λ. Choose a set of density y from outside S with normalized degree into S at most γ+o(1), using thresholds decreasing to γ sufficiently slowly. For the union of that set with S the normalized incidence into S is at most γy. Apply WD mixing with parameter (y−e)₊/2, admissible since y≤s and f(t)>.32. We obtain
$$
 (y-e)_+^2/4\le\gamma y,\qquad
                     s\le 4\gamma+2e+me/\lambda .
$$
The second implication also holds when y≤e.

## Exact contradiction

At h we have f(h)≤f(t)<m. The degree lower bound, the choice of u and the two short-fibre alternatives imply
$$
 \gamma\le 2(X+k+2\varepsilon)/(1+c)-e+c+\lambda+\varepsilon .
$$
Insert this and e≤2X/(1+c) into the preceding estimate, noting m/λ>2. Let ε decrease to zero. Rearrangement gives
$$
 X\ge\frac{\lambda((1+c)(s-4c-4\lambda)-4c^2)}{2(m+2\lambda)}
 \ \ge\ \frac{.0275(.26-.04-.11-.0004)}{2(1+.055)}
 \ >\ .0014 .
$$
This contradicts the choice of t. Neither an extremal reset sequence nor a lower bound on the subcubic rank was used.

## Independent recovery of the sharper constant

Retain the exact z in (10). Since x≥z and q≤b−q, one obtains
$$
 (b-q)(2z-x)\le m(z-s),\qquad
 x-s\ge s-(m/\lambda-2)e .
$$
Hence the same argument gives s≤4γ+(m/λ)e and now
$$
 X\ge \frac{\lambda}{2m}((1+c)(s-4c-4\lambda)-4c^2)
 \ge .0275(.26-.04-.11-.0004)/2=.001507.
$$
For the sharper .0015 target take the initial t above D(s)−.0015. Then f(t)≥.99−.66−.003=.327>.32 as required. This recovers the [single-test calculation](Direct.md) by two different test functions and independent weights. The same argument with variable λ and the truncated mixing parameter proves [Profile.md](Profile.md).

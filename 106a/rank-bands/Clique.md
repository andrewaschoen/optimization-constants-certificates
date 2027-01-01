# A greedy replacement for the sampled Hajnal estimate

## Finite lemma

Let H be a simple graph with B vertices, minimum degree d>0 and independence number W. Suppose each vertex belongs to an independent s-set, with 2s>B. Then with J=⌊s/d⌋ ≥ 1,
$$
                     2s-B \le (J-1)(W-s).
$$
In particular J=1 is impossible.

Start with one such set and write I,U for the intersection and union so far. While |I|+|U|>B, all H-neighbours of I are outside U, so the latter complement is nonempty and some point there has at least d|I|/(B−|U|)>d neighbours in I. Adjoin an independent s-set K containing this point. The intersection falls by more than d. Thus after at most J additions the sum is ≤B, as otherwise the nonempty intersection would have size < s−Jd<d and still have to lose more than d on the next addition. For clarity, at every stage with sum > B one necessarily has |I|>d by the same degree average.

The first addition preserves the sum 2s by inclusion-exclusion. At each later addition the loss is
$$
 |I\setminus K|-|K\setminus U| = |I\setminus K|+|K\cap U|-s \le W-s.
$$
Indeed (I ∖ K) ∪ (K ∩ U) is independent. Summing proves the claim. The hypothesis implies d≤B−s<s by considering any point of an independent s-set.

## Application to word images

Along the extracted sequence of [Rank.md](Rank.md), let X=Qz have limiting density b and limsup |z|/n²≤ℓ. Put ω(t) equal to the limiting maximum size, divided by n, of an independent set of E(t) on Q at continuity points, as in WD §9. Suppose that for every t>u the limiting lower minimum degree on X at time t divided by n is ≥η>0. Then for almost every t>u, whenever s=ω(t+ℓ)>b/2,
$$
 2s-b\le (s/η-1)(ω(t)-s).
$$
Take maximum slow sets at integer time ⌊tn²⌋+|z|+n. At continuity points of ω at t+ℓ their liminf density is at least s. Reduce to sets of density tending to s if necessary. Each point of X is covered by an equally large slow set in X at time t by routing a fixed point of the original slow set to a preimage under z, then applying z. Images have full size because the original set is slow. Apply the finite lemma to E(t)[X] and bound W by the maximum on Q. The real factor s/η−1 avoids all floor discontinuities.

Writing r(t)=(ω(t)−b/2)₊, for u>k and t>u one may replace s/η−1 by any nonnegative upper bound K, e.g. (1/2−u)/η under WD (26). Thus 2r(t+ℓ) ≤ K(r(t)−r(t+ℓ)) a.e. Integration gives
$$
 \int_{u+ℓ}^\infty r(t)\,dt \le (K/2)\int_u^{u+ℓ}r(t)\,dt
                      \le (Kℓ/2) (1/2-u-b/2)_+.
$$
This loses no additive intersection tail. The same proof holds if b is only an upper bound on the limiting density of X, by using 2s−b on the left from the outset.

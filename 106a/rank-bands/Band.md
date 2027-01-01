# A uniform obstruction on ranks from one fifth to one third

**Theorem.** There exists N such that for **every** n≥N and **every** synchronizing complete deterministic n-state automaton over any finite alphabet, writing λᵢ for the least length of a word of defect at least i,
$$
 \boxed{\displaystyle
 \lambda_{n-\lfloor n/5\rfloor}-\lambda_{n-\lfloor n/3\rfloor}
       <\frac{23}{750}\,n^3 .}                                        \tag{17}
$$
In fact, from **any** subset of at most ⌊n/3⌋ states one can reach size at most ⌊n/5⌋ within this budget. The word may depend on the subset. The threshold N is uniform in the alphabet. No strong connectivity, reset-ratio or cheap-rank hypothesis is needed.

The integral of 1/2−s over this band is 7/225. The displayed endpoint improves that integral by 1/2250. The proof gives another 1/1265625 of margin in the limsup. This is an amortized assertion about a whole interval. No positive charge is made for skipped ranks, and no claim that *each* individual gap beats the same line is required.

## Reduction to one stable rank parameter

Argue along any putative violating sequence of automata and starting subsets, with n tending to infinity. Let the size of the unique sink divided by n tend to μ along a subsequence. Route the whole state space into the sink at cost at most n(n−1) as in [Wang and Dong, Lemma 2.1](https://arxiv.org/html/2612.32328v2). If μ<1/5 there is nothing more to prove. Otherwise the sink sizes grow. Work on the sink and extract its WD profiles. Write m=1−c for the least limiting rank density at subquadratic cost there, measured relative to the sink. Apply its subquadratic word v once. The absolute limiting rank ceiling is
$$
                    M=\mu m,\qquad 0\le M\le1 .
$$
Greedily compress any remaining subset one or more ranks at a time until its size is at most ⌊n/5⌋. At a visited rank r charge at most the maximum shortest compression time on r-subsets of the sink. The rank only decreases. Relative to n² every charge is bounded by 1/2 by the pair bound. Thus we can integrate the limiting upper bounds on 1/5<s<min(1/3,M) by bounded reverse Fatou, with endpoints immaterial. The initial route and v have zero limiting cost in units of n³. This includes M=1/5 and overshoots of either endpoint.

For s≤M/2, WD (9) gives a limiting upper bound on a visited charge of
$$
 \frac{\mu^2}{2}-s\mu-(\mu-M)(s-(\mu-M)/2)_+
 \le \frac12-s-(1-M)(s-(1-M)/2)_+.                              \tag{18}
$$
Indeed, with s and M fixed, the expression on the left is nondecreasing in μ∈[M,1]. Its derivative is either μ−s or μ−2s+(μ−M), both nonnegative, and the expression is continuous. For s>M/2, WD (9) gives instead
$$
                    (\mu-M)^2/2\le(1-M)^2/2 .                         \tag{19}
$$
The distinction matters. At small M the constant (19) can exceed 1/2−s at some ranks.

## Five ranges, no subdivision search

1. **M≤2/5.** For M≥1/5 the whole visited band costs at most
   $$
   (\min(M,1/3)-1/5)(1-M)^2/2\le 4/135 .
   $$
   The product increases up to 1/3 since its derivative there from the left is (1−M)(1+2/5−3M)/2>0 throughout the first piece. It decreases afterwards. This saves at least 1/675. If M<1/5 the cost is zero.

2. **2/5≤M≤3/5.** Keep 1/2−s up to M/2 and (19) above. Relative to 7/225 the saving is at least
   $$
    (1/3-M/2)(3M/4-M^2/2-1/6)\ge(1/30)(4/75).
   $$
   The quadratic is concave and its minimum at the endpoints is 4/75.

3. **3/5≤M≤2/3.** Above M/2, (19) is at most .08<1/6. Below it use (18), which saves at least .02 on [.25,.30] since 1/3≤1−M≤.4. Thus the saving is at least .001.

4. **2/3≤M≤.985.** On the entire band, the correction in (18) is at least .015(s−.0075) by concavity in 1−M and comparison of the endpoints .015 and 1/3 at s≥.2. The integral saves at least .015·(2/15)·(4/15−.0075)>.000518.

5. **.985≤M≤1.** In the sink, c=1−M/μ≤.015 and x=s/μ satisfies .2≤x≤.34m, because .34M≥.3349>1/3. Use [Quantiles.md](Quantiles.md), equation (14). The saving there relative to 1/2−x is at least
   $$
      c(x-c/2)+.046x(x-6c)
                =.046x^2+c(.724x-c/2)\ge.046x^2.
   $$
   Multiplying by μ² gives a bound of μ²/2−μs−.046s²≤1/2−s−.046s² in the original units. Thus the integrated saving is at least
   $$
        \frac{23}{1500}\left(\frac1{27}-\frac1{125}\right)
                  =\frac1{2250}+\frac1{1265625}.                       \tag{20}
   $$

All five savings are at least (20). Therefore the limiting upper cost is at most 7/225 minus (20), strictly below 23/750. This rules out a violating sequence. Appending the resulting word to a minimizing word for λ at the upper end of the band proves (17).

This proof uses the one-rank mixing, stability, time and averaging results of WD §§2–5 and 7. It is independent of the [global proof](Eleven.md), its numerical rank recurrences, the subcubic kernel, and the greedy clique method.

[BandCheck.md](BandCheck.md) proves (17) by a separate argument using subcubic rank and greedy coverings. [Finite.md](Finite.md) replaces the quantile integration in the first proof by finitely many thresholds. [Audit.md](Audit.md) includes an explicit six-state exception to any all-n version of the subset claim.

# Simultaneous rank losses give a stronger compression bound

**Theorem.** In any extracted sequence of strongly connected synchronizing complete automata over arbitrary finite alphabets, use n as divisor for counts and n² as divisor for lengths. Let m=1−c be the minimum limiting rank density at subquadratic cost, as in [Wang and Dong, §§2 and 5](https://arxiv.org/html/2612.32328v2). Suppose 0≤c≤.015 and 0<s≤.34m. For **every** sequence of subsets S with |S|/n→s,
$$
 \boxed{\displaystyle
 \limsup\frac{\tau(S)}{n^2}\ \le\
 D(s)-\frac{23(1+c)}{500m}s(s-6c)_+,\qquad
 D(s)=1/2-s-c(s-c/2)_+.}                                  \tag{14}
$$
Here τ is the shortest length of a compressing word. In particular for c≤.01 and .26≤s≤.33 the correction is at least .046·.26·.20=.002392. This improves the full WD (9) on that interval by [Audit.md](Audit.md). There is no assumption on the reset ratio, on α, or on how fast the subquadratic rank limit is attained.

## A continuum of short rank losses

Use the setup of [Profile.md](Profile.md), with the block construction proved in [Direct.md](Direct.md). The key point is that a **single** limiting degree distribution into a fixed slow set is constrained for *every* loss parameter λ. The witnessing words and the probability laws in WD Lemma 7.1 can all be different.

For s≤6c the result follows from WD (9). Otherwise suppose (14) fails, and take a regular t strictly between the asserted bound and a violating subsequential compression time. The bound is greater than .15, hence t>k=c²/2. Replace S by Sv⊂A with the same size and positive slack in the time budget. Pass to a limit of the empirical degree distribution into S on A at t with mass 1/n per point. Write
$$
 X=D(s)-t,\quad e=m-2s-f(t),\quad
 C=c+c^2/(1+c),\quad H=2X/(1+c)-e+C .
$$
As before 0≤e≤2X/(1+c). If e≥.15s then X≥.075(1+c)s, more than required since s≤.34m. Thus suppose e<.15s.

Remove the mass s at zero contributed by S, leaving a measure μ of mass m−s. For every 0<λ≤m/4,
$$
                \mu([0,H+\lambda])\ge s+2e-me/\lambda .                \tag{15}
$$
Indeed take the short merger blocks for this λ. In the matching case the weight is at least m/4 in the limit, sufficient even at the endpoint. The single weighted test in Direct.md, or the two tests in [Fibres.md](Fibres.md), give x−s≥s−(m/λ−2)e for the degree cutoff γ. Since γ≤H+λ+O(ε), letting ε decrease to zero gives (15) by continuity of finite measures from above. The original set and its limiting distribution are already fixed when taking the extractions for a given λ. This proves the inequality for each real λ separately. Equivalently it suffices to take rational λ and then right limits.

## Integrating quantiles

Define Q(r)=inf{a≥0: μ([0,a])≥r} for 0<r<m−s. Take y=7s/10. For 0<r≤y, (15) gives
$$
                     Q(r)\le H+\frac{me}{s+2e-r}.
$$
For e>0 the indicated λ is admissible since 2e<.3s≤s−r. At e=0 use arbitrarily small positive λ. Consequently
$$
 \int_0^y Q(r)\,dr
 \le yH+me\log\frac{s+2e}{s+2e-y}
 \le yH+me\log(10/3).                                            \tag{16}
$$

Take the ⌊yn⌋ points of A outside S of lowest degree into S. Their ordered incidence into S divided by n² tends to the left side of (16). For an elementary verification, write it as the integral from 0 to 1 of the positive part of ⌊yn⌋/n minus the empirical mass up to the integration variable. This is the layer formula for the smallest order statistics, valid with ties. Bounded convergence applies at all but countably many cutoffs and gives the same formula for μ.

Apply WD (6) to S and its union with these points. The parameter (y−e)/2 is positive and ≤min(s,f(t)), since f(t)>m−2.15s≥.269m. There are no edges within S. We conclude
$$
 y^2/4-ye/2\ \le\ (y-e)^2/4\ \le\ \int_0^y Q(r)\,dr .
$$
Combining with (16) yields
$$
 y^2/4-y C \le \frac{2yX}{1+c}+e(m\log(10/3)-y/2)
              \le \frac{X}{1+c}(2m\log(10/3)+y).
$$
The coefficient of e is positive. The logarithm is less than 1.21 since the degree-five Taylor sum for exp(1.21) exceeds 3.348>10/3. Also 40C/7≤6c and
$$
 \frac{49/400}{2(1.21)+.238}>.046 .
$$
With y=.7s the last two displays contradict the strict upper bound on X. This proves (14).

## Independent application to the cubic coefficient

This gives a second proof of the **strict .1106** endpoint, using no minimum-degree iteration, no Hajnal inequality and no estimate for the area under the slow-set profile. Use [Proof.md](Proof.md) through its preliminary reductions. For .007≤c≤.22 use [Middle.md](Middle.md) unchanged. On [0,.007] the first two parts of [Small.md](Small.md) give A(c)≥.109c and E≤6c², independently of the last part there. Integrate (14) to m/3, extending the integral by a nonnegative function if α<m/3. The extra saving beyond A(c) is at least
$$
 \frac{.046}{3}(m/3-6c)^3
   =\frac{.046}{81}(1-19c)^3
   \ge \frac{.046}{81}(1-57c).
$$
Here s(s−6c)≥(s−6c)² on the positive part. The net saving from 1/9 is therefore at least
$$
 .109c-6c^2+\frac{.046}{81}(1-57c)
 \ge \frac{.046}{81} > \frac{23}{45000}.
$$
Indeed .109−6(.007)−57(.046)/81>.034. This contradicts the hypothesized ratio ≥.1106. The exact excess at the constant term over the required saving is 23/405000. This second proof shares the medium-defect argument with the earlier checkpoint. The [strict .11 proof](Eleven.md) is stronger overall and does not use (14).

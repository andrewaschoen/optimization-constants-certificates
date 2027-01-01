# The Černý cubic constant is strictly below 439/4000

Proposed proof for review · 31 December 2026

**Theorem.** Let Rₙ be the maximum of the shortest reset length over all synchronizing complete deterministic automata with n states over arbitrary finite alphabets. Then
$$
             \boxed{\displaystyle C_{106}=\limsup_{n\to\infty} R_n/n^3
                                      <439/4000=.10975.}                 \tag{29}
$$
Equivalently, there are ε>0 and N such that for every n≥N and every such automaton some reset word has length at most (.10975−ε)n³. The alphabet can vary with n. The saving in the upper endpoint is 1/4000 from the earlier 11/100 result and 107/100000 from the previously checked 5541/50000 benchmark. This is a cubic estimate. It does not settle the quadratic conjecture.

The proof below gives the replacements for all target-dependent steps of [Eleven.md](Eleven.md). It uses the same structural results of [Wang and Dong v2](https://arxiv.org/html/2612.32328v2), called WD. The supporting proof files are [Quantiles.md](Quantiles.md) with [Direct.md](Direct.md), [Singleton.md](Singleton.md), [Half.md](Half.md), [Rank.md](Rank.md), [Clique.md](Clique.md), [Mixed.md](Mixed.md) and [Tail2.md](Tail2.md). The earlier finite transition witnesses [Tables11.md](Tables11.md) need no changes. [Low11.md](Low11.md) and [High11.md](High11.md) supply the named elementary comparisons below. The intermediate .1099 and .1098 endpoints are not assumed.

## 1. Setup

Assume β=C₁₀₆≥.10975. Put
$$
   \delta_0=1/900,\qquad \sigma=1/4000,\qquad
   \delta=1/9-.10975=\delta_0+\sigma=49/36000 .
$$
Use the strongly connected sequence attaining β, extracted simultaneously as in Eleven.md. Write m=1−c for the stable image density at subquadratic cost and α for minimum limiting rank density at subcubic cost. Put a=α/m, r=(3a−1)₊, k=c²/2, L=κ₃ and D(s)=1/2−s−c(s−c/2)₊ for 0<s≤m/2. Counts use n as divisor except for rank iterations in the stable image A, where they use |A|∼mn. Lengths of compression words use n² as divisor. Total reset length uses n³. Skipped ranks incur zero gap. All gap integration uses the bounded reverse Fatou argument of WD Lemma 2.3.

The no-intermediate-degree estimate 2/27 still suffices. In the α>m/2 reduction of Eleven.md use the cutoff .05 in place of .04. The three upper bounds 3/32+3(.05)²/2, 1/10 and 1/9−.1/63 all lie below .10975. Thus α≤m/2. The inequalities β≤α(1−α)/2 and β≤(1−c²−c(1−2c)₊²)/8 give α>.325 and c<.24, since the relevant values are .1096875 and .109688. Thus α>c/2 and L≤2k+D(α)<1/4. We may use the structural rank recurrences in Eleven.md as stated there.

Denote the basic saving to m/3 and upper cost above it by
$$
 A(c)=c(8-16c+25c^2)/72,\quad E=mrL/3 .
$$
The two main constraints are the single-interval cap in (5) of Eleven.md and the greedy area bound (6) of Low11.md. Each must initially use the new δ. We first strengthen both at small defect.

## 2. The variable cutoff

For c≤.020 and any finite union I of intervals below min(α,m/3), one can save
$$
       Q(I)=\frac{.046(1+c)}m\int_I s(s-6c)_+\,ds                     \tag{30}
$$
in addition to the reduction already included in D. The proof of [Quantiles.md](Quantiles.md), (14), works up to .020 on this rank range. Here is the domain check for that extension. We only need s>6c. Then D(s)≥1/6 and the subtracted term is at most .046(1+c)m/9<.006, so the time used there exceeds .15>k. The degree and mixing checks use s/m≤.34 as before. The final shift uses 40(c+c²/(1+c))/7≤6c, valid through .020. The short-word construction in [Direct.md](Direct.md) uses λ≤m/4, without a numerical c cutoff. [Finite.md](Finite.md) gives the same estimate with finitely many thresholds.

The precise rule is to replace δ by δ−Q(I) in (5) when I avoids the interval [m/4,m(1/4+x)]. In (6), with greedy ceiling T=t₀+Nℓ and short-image density bound B relative to A, the forbidden interval is only
$$
              [mB/2,m/3]\cap\{s:D(s)>T\}.                              \tag{31}
$$
Endpoints have zero measure. To prove the rule, split the rank integral before applying any upper bounds. In (5) the cap is used only on its chosen interval. When r=0 the missing-rank comparison does not remove any of I since I lies below α. For (6) truncate the gap heights at T on [mB/2,m/3]. Where D≤T the bound D minus the new correction still applies to the truncated heights. The triangle saved in Low11.md lies where D>T. Its estimate and the upper bound on the integrated excess stay valid. Thus (30) is available on either side of (31). In particular s≥.5−T is a safe upper-side cutoff.

For a lower interval [0,v] the simple bound Q≥.046v²(v/3−3c) follows by using the untruncated polynomial after discarding (1+c)/m≥1. On [u,v] with u≥6c use Q≥.046(v−u)u(u−6c).

### 2.1 Small-defect cap constraints

Suppose c≤.015. On [0,.32] alone the saving is at least .046(.32)²(.32/3−.045)>.000290>σ. Since .32<α, the old inequality α>.3267 follows from β≤α(1−α)/2−σ. For r=0 this same reserve gives A(c)≤δ₀, so c<.0103 as in Low11.md, and the omitted tail gives
$$
                      a\ge1/3-6(\delta_0-A(c))/m .
$$
In particular a>.329 when c≥.004 in the zero-excess case.

Write J₀=3(A(c)−δ₀)/m and J=3(A(c)−δ)/m. We need the following three cap comparisons.

1. For c≤.007 and x≤.0472 take I=[0,.248]∪[.298,.3267]. This avoids the cap because m/4≥.24825 and m(1/4+x)≤.2972. The lower bounds following (31) give
   $$
   Q(I)\ge .046(.248)^2(.248/3-.021)+.0287(.046)(.298)(.298-.042)>.000275.
   $$
   Thus (5) holds with J₀. For c≥.007 we have J≥J(.007)>−.00180. Consequently the preliminary contradiction in Low11.md at L≤.0175, w=L, x=.047 works for the entire range, since its right side is below −.00346. The first 18 steps have Fⱼ≥.030 and B₁₈<.618<2a, giving w=18k.

2. For r=0 and .007≤c<.0103 the last two rows of Low11.md use x≤√(2(δ₀−A(.006))/.994)<.031. Take I=[0,.247]∪[.281,.3267]. The cap ends no later than .281. This gives
   $$
   Q(I)\ge .046(.247)^2(.247/3-.0309)+.0457(.046)(.281)(.281-.0618)>.000273.
   $$
   Thus (5) holds with J₀ at precisely the needed widths. The smaller c rows used part 1, since √(2δ₀)<.0472. The four old zero-excess L bounds and all their iterates now apply.

3. For r>0 use the table below. Its first row uses part 1. For both other rows [0,.246] alone saves at least .046(.246)²(.246/3−.045)>.000102. Thus those rows use J′=J+.0003/m, corresponding to a reserve of .0001. If L≤l, the coefficient of r in (5) is nonpositive. The margins in the last columns bound J′−3x(l+9c²−1/12+5c²/6+x/2) from below at the endpoints, with J₀ in the first row. Concavity applies between them.

| c | l | x | i | lower Fⱼ through i | left margin | right margin |
|---|---:|---:|---:|---:|---:|---:|
| [0,.005] | .033 | .034 | 18 | .063 | .00006 | .00165 |
| [.005,.0115] | .044 | .045 | 13 | .082 | .000095 | .00205 |
| [.0115,.015] | .054 | .0545 | 10 | .104 | .000090 | .00106 |

It follows that L>l. The lower arguments use 2l−(i+2)c². In particular the widened middle row has .088−15(.0115)²>.082. These are exactly the three positive-excess recurrences of Tables11.md, yielding B=.5.

### 2.2 Small-defect area constraints

For r=0, use the four B, i, N, η and K rows of Low11.md. They have B≥.474 and T≥.205. Since mB/2≥.9897(.237)>.233, we may use I=[0,.233]∪[.295,.3267] by (31). Its saving is at least
$$
 .046(.233)^2(.233/3-.0309)+.0317(.046)(.295)(.295-.0618)>.000217 .
$$
The quartics in the last paragraph of Low11.md require δ−Q(I)≥.001210, their least endpoint lower bound. Yet δ−.000217<.001145, a contradiction. This use is at the area stage only. The preceding cap reserves are not added again.

For r>0 use the three intervals of part 3 above. The singleton tail gives
$$
 E\le c^2\,l/(72(l-(i+3)e^2/2)^3)
$$
on a row with upper endpoint e, by monotonicity in L. At c=0 use the earlier finite-step contradiction. Use t₀=.175, N=12, η=.013, K=26 as in Low11.md. Since B=.5 we may again take I=[0,.246]. Retaining the time shift in (6) gives
$$
 \delta-.0001\ \ge\ .107c-E+
     \frac{.985}{2}(.075-12\ell)^2-13\ell(.079-11\ell),\qquad \ell=ic^2/2 .
$$
The last two terms together decrease up to ℓ=.001125. For .107c−E use concavity of its quadratic lower bound.

| c | upper E/c² | upper ℓ | lower .107c−E | lower last two terms |
|---|---:|---:|---:|---:|
| [0,.005] | 13.1 | .000225 | 0 | .002350 |
| [.005,.0115] | 7.8 | .000859625 | .000198 | .001283 |
| [.0115,.015] | 5.2 | .001125 | .000435 | .000888 |

The least sum is at least .001323, greater than δ−.0001. This excludes c≤.015.

## 3. Exact slope and larger defects

For .015≤c≤.24 write
$$
  b=(1-c^2)/3,\qquad h=(1+11c^2)/6,\qquad p_*=(1-c^2)/12,\qquad
  J=\frac{c(8-16c+25c^2)-.098}{24(1-c)} .
$$
We have 24J=−25c²−9c−17+16.902/(1−c), increasing and concave up to .105. Beyond .105 use J>.3c−3δ/(1−c), since A(c)/(1−c)>.1c by the positive quadratic .8−8.8c+25c². Thus J>0 throughout, r>0, J≤rL and L≤h−br. On [.105,.24] this concave lower bound exceeds .02693 and .06662 at the endpoints, above the convex h²/(4b), which is below .02649 and .060 there. This contradicts J≤r(h−br).

For y=1/4+z use the exact ordinate difference
$$
             D(my)-D(\alpha)=(1-c^2)(1/12+r/3-z).
$$
Integrating the cap κ₄≤L+w+D(α) gives
$$
 J\le r\big(L-(1-c^2)x\big)+3x\big(L+w-p_*+(1-c^2)x/2\big),
              \qquad 0\le x\le1/12 .                                  \tag{32}
$$
The choices of w in High11.md remain valid. For .015≤c≤.020 we may increase the left side to J₊=J+.00015/m for every x, including zero. Indeed m/4≥.245 and [0,.243] saves at least .046(.243)²(.243/3−.06)>.000057>.00005 by (30). We use J₊ only where stated. Its concavity follows as for J.

### 3.1 Early images

Use w=L and the following rows. If L≤l, the r term is nonpositive and J(d)−3x(2l−p_*(e)+(1−d²)x/2) is bounded below by the last column. The displayed F is at most 2l−(i+2)e² and hence applies through i. The B bounds follow from the ordinary rows of Tables11.md.

| [d,e] | l | x | i | F | B | margin |
|---|---:|---:|---:|---:|---:|---:|
| [.015,.04] | .035 | .036 | 9 | .052 | .645 | .00026 |
| [.04,.055] | .050 | .051 | 5 | .078 | .681 | .00210 |
| [.055,.07] | .058 | .059 | 4 | .085 | .711 | .00206 |
| [.07,.084] | .065 | .066 | 4 | .085 | .711 | .00171 |
| [.084,.105] | .069 | .070 | 3 | .082 | .777 | .00272 |

The following margins bound J(d)−r₀(h(e)−b(e)r₀) from below. The quadratic is increasing up to r₀, so r>r₀. Thus B<2(1+r)/3 in all the early rows, permitting w=ik.

| d | e | r₀ | margin |
|---:|---:|---:|---:|
| .04 | .055 | .05 | .00081 |
| .055 | .063 | .09 | .00016 |
| .063 | .07 | .09 | .00238 |
| .07 | .077 | .13 | .00009 |
| .077 | .084 | .15 | .00012 |
| .084 | .09 | .166 | .00062 |
| .09 | .105 | .166 | .00144 |

For .084≤c≤.09 take w=2k. Here L>.069, so both of the first two degree arguments exceed .105. Two ordinary steps give y₂≤.895−.105(2−1/.895)<.803. For r≥.21 this is below 2a. Otherwise L≥J/r>.02152/.21>.10, so both arguments exceed .16 and y₂≤.84−.16(2−1/.84)<.711<2a.

For [.084,.09] use this w, and on [.09,.105] use 3k. Set x=.025 and substitute L≤h−br in (32). Maximizing in r gives
$$
         J\le (h-6bx)^2/(4b)+3x(h+w-p_*+(1-c^2)x/2).
$$
The right side is convex on each interval, since h−6bx is positive increasing convex and the last bracket has positive quadratic coefficient. Its shortfall from J exceeds .00016 and .00126 at the endpoints of the first interval and .00096 and .00335 at the endpoints of the second. This completes the upper range.

### 3.2 Affine bounds

Use P affine on each interval with the listed values. For the first three rows set x=P/(1−c²)≤1/12. If L≤P the right side of (32) is at most 3x(3P/2+w−p_*). Before the second-row affine subtraction its factors are positive increasing convex functions. For the other three rows use x=1/12. The inequalities P>b/4 and h−P≤.27b hold by the endpoint checks and convexity of h−P−.27b. For r≤.27 use r(L−b/4)≤.27(P−b/4). For r≥.27 use that r(h−br−b/4) decreases on this range. Thus the convex upper comparison is .27(P−b/4)+(P+4k−(1−c²)/24)/4. Subtract these comparisons from the appropriate left side. All entries are lower margins.

| interval | P(d), P(e) | w | left | right |
|---|---|---|---:|---:|
| [.015,.04] first pass | .058, .073 | 9k | .00011 | .00124 |
| [.015,.04] second pass | .071, .078 | 23k−.051(1−c²)/2 | .00087 | .00232 |
| [.04,.055] | .077, .083 | 5k | .00019 | .00089 |
| [.055,.07] | .084, .090 | 4k | .00075 | .00107 |
| [.07,.077] | .090, .093 | 4k | .00107 | .00101 |
| [.077,.084] | .093, .097 | 4k | .00101 | .00036 |

In the first two rows use J₊ up to .020 and J from .020 on. At .020 the two P values are .061 and .0724. Even with J the two margins there exceed .00054 and .00141. Apply concavity separately on both pieces. The first pass gives Fⱼ≥.113 through 11 and ≥.106 through 23. The ordinary iteration and reciprocal inequality of High11.md then give B₂₃<.449, proving the second-row w. This proves L>P.

### 3.3 Simultaneous loss over the tail

Set U=3B−1, V=3B/2−1/4, W=(U+V)/2, t=(i+3)/2, z=L−tc². Use the tail constraint (8) of High11.md with yᵢ≤B≤.5. It implies
$$
             \frac43 UV \ge 8P^2(1-tc^2/P)^3 \frac{J}{c^2}
$$
when P>tc². One may use J₊ wherever rL≥J₊.

* On [.015,.020] take i=28. The second affine bound gives Fⱼ≥.135 through 8 and ≥.130 through 28. By the ordinary table y₈≤.5. The reciprocal estimate gives y₂₈≤.5−.13+.13/(1+15·.13)<.415. With B=.415 the left side is below .122. The right side exceeds 8(.071)²(.91)³(4.15)>.126, using J₊/c²>4.15.
* On [.020,.025] take i=18 and B=.441 as in High11.md. The left side is below .1773, and the right side exceeds 8(.071)²(.907)³(5.93)>.1784 since J/c²>5.93. Both J/c² tests follow from endpoint substitution and concavity after subtracting the stated multiple of c².

For every remaining row [Tail2.md](Tail2.md) uses the increase of forced singleton mass during the tail to give the necessary condition
$$
 Z+10Z^2\le16W^3/81,\qquad
 Z=(J/c)^2(1-tc^2/P)^2(8P-(8t-6)c^2).                                \tag{33}
$$
Its hypotheses B≤.455 and z≥7.5k hold. For the latter check 2P−(i+10.5)c² at the endpoints. The B values use exactly the old table. In the extended last row the new right endpoint gives 2P−(j+2)c²=.194−(j+2)(.084)². For j from 1 through 8 these values, multiplied by 100000, are 17283.2, 16577.6, 15872, 15166.4, 14460.8, 13755.2, 13049.6 and 12344. All exceed the old lower arguments. Concavity handles the interior.

Write M₁,M₂,M₃ for lower bounds on J/c, 1−tc²/P and 8P−(8t−6)c². Use concavity of J−M₁c, monotonicity of c²/P and concavity of the final expression. At the first split P(.03)=.0752. The column Z₀ rounds (M₁M₂)²M₃ down.

| interval | i | B | M₁ | M₂ | M₃ | Z₀ | lower Z₀+10Z₀² | upper 16W³/81 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [.025,.03] | 18 | .441 | .157 | .870 | .499 | .00930 | .01016 | .00979 |
| [.03,.04] | 18 | .441 | .183 | .784 | .499 | .01027 | .01132 | .00979 |
| [.04,.055] | 12 | .443 | .214 | .726 | .500 | .01206 | .01351 | .01015 |
| [.055,.07] | 10 | .449 | .238 | .646 | .494 | .01167 | .01303 | .01130 |
| [.07,.077] | 10 | .445 | .251 | .585 | .471 | .01015 | .01118 | .01053 |
| [.077,.084] | 8 | .455 | .254 | .599 | .506 | .01171 | .01308 | .01253 |

All six rows contradict (33). This exhausts c and proves (29). Every comparison is an inequality of rationals at specified points, with no search or floating-point rounding assumption.

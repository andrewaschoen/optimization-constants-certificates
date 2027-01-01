# A strict 11/100 bound for the Černý reset threshold constant

Proposed proof for review · 31 December 2026

**Theorem.** For each positive n let Rₙ be the largest length of a shortest reset word among synchronizing complete deterministic automata on n states, over all finite alphabets. Then
$$
 \boxed{\displaystyle C_{106}=\limsup_{n\to\infty}R_n/n^3 < 11/100.}
$$
In particular there exist ε>0 and N such that every such automaton of every size n≥N has a reset word of length at most (.11−ε)n³. The new upper endpoint is below 5541/50000 by 41/50000. The margin below 1/9 is 1/900. This does not prove a subcubic bound or the quadratic conjecture.

## Sources and proof guide

Write WD for Wang and Dong, [arXiv:2612.32328v2](https://arxiv.org/html/2612.32328v2), using the HTML numbering. We rely on the structural theorems in §§2–7 and the indicated derivations from §§8–9. No numerical subdivision from WD or Coleman is needed. The trapezoid tail and the treatment of a missing interval of ranks are also in Coleman's [proof, §§4 and 6](https://raw.githubusercontent.com/c1theo/c106a-cerny-threshold-certificate/3cb6e8c4f4daa0dd1e67318350cf50c79f075d49/PROOF.md).

The earlier [Proof.md](Proof.md) is a weaker checkpoint with a detailed account of the common limiting setup. The present proof supersedes its numerical estimates. Its dependencies are as follows.

* [Singleton.md](Singleton.md) and [Half.md](Half.md) discount forced singleton cells in degree bounds. This also sharpens the cap on later merger gaps.
* [Rank.md](Rank.md) uses a fixed hypothetical low-degree source point repeatedly, increasing the word budget additively. [Clique.md](Clique.md) replaces independent sampling by a finite greedy choice. [Mixed.md](Mixed.md) sharpens the greedy step by counting edges out of the current intersection.
* [Low11.md](Low11.md) and [High11.md](High11.md) give the two contradictions. [Tables11.md](Tables11.md) lists all recurrence witnesses in integers. [Audit.md](Audit.md) discusses small exceptions and failure modes.

## Limiting sequence and costs

Transition maps act on the right. Word lengths count letters. Duplicated actions do not affect shortest words, so at fixed n the maximum over finite alphabets exists. Rank is |Qw| and defect is n−|Qw|. A reset word has rank one. Suppose β=C₁₀₆≥.11. Put δ=1/9−.11=1/900. WD Lemma 2.1 reduces to strongly connected synchronizing automata on increasing numbers of states with reset ratios tending to β. The unique sink component can be reached from all states at cost at most n(n−1). The alphabet is allowed to vary. Further subsequences preserve β.

Take the simultaneous extractions of WD §§2 and 5, and also the limiting slow-set sizes of §9. Write A=Qv, |v|=o(n²), |A|/n→m=1−c, where m is the least limiting rank density attainable at subquadratic cost. At subcubic cost the corresponding density is α, attained by words V of length o(n³). Every subcubic word sequence has limiting lower rank density ≥α. Finishing by arbitrary pair mergers gives β=0 if α=0, so 0<α≤m.

Let E(t) be the graph on Q joining distinct points mergeable in at most ⌊tn²⌋ letters, H(t)=E(t)[A], f(t) the limiting maximum degree in H(t) divided by n, and ω(t) the limiting independence number of E(t) divided by n. At regular times these limits exist. We exclude only countably many times. The normalized degree on A is F=f(t)/m. The threshold κⱼ is the infimum of regular times at which a positive limiting fraction of ordered j-tuples of distinct points of A can each be merged by a single word within the time budget. The word can vary with the tuple. Write κ=κ₂, L=κ₃, k=c²/2 and D_* = supⱼ(κⱼ₊₁−κⱼ).

For every i let λᵢ be the least length giving defect at least i. If λᵢ₊₁>λᵢ then every minimizer for λᵢ has image size exactly n−i and the gap is at most the length needed to compress that image. The corresponding heights (λᵢ₊₁−λᵢ)/n² on ((n−i−1)/n,(n−i)/n], beginning at rank |QV|, are bounded by 1/2 and integrate to β+o(1) by WD Lemma 2.3. Skipped ranks have zero gap. Bounded reverse Fatou allows integration of limiting upper bounds over rank densities 0<s<α.

WD Lemmas 5.1 and 5.2 give κ≤k. For every sequence of subsets of limiting density s>0, the limsup of the shortest compression length divided by n² is bounded by κⱼ whenever js>m. It is also bounded by
$$
 D(s)=1/2-s-c(s-c/2)_+\quad(0<s\le m/2),
$$
and by k for s≥m/2. At regular t with f(t)<m we have 2t≤2c²+(1+c)f(t), so F≥min(1,2(t−c²)/(1−c²)) whenever m>0. In particular ω(t)≤(1/2−t)₊ for almost every t>k, by applying these bounds to slow sets as in WD (26).

## Reductions

Some regular time has 0<f(t)<m. Otherwise f(t)=m at every regular time above k by WD Lemma 5.2. After applying v, every positive-density subset that was not compressed then contains a fast pair by WD Lemma 2.2. Integration gives β≤mk≤2/27. Therefore WD (13) applies.

We have α≤m/2. Indeed if α>m/2, WD Proposition 5.3 gives D_*=κ. For c<.04, integrate 1/2−s up to m/4 and 3k above, obtaining β≤3/32+3(.04)²/2<.11. For c≥.04 let b_* be the infimum over fixed linear budgets in WD (13), which gives 2α≤b_*. If b_*≥2m, integrate 1/2−s to m/2 and κ≤1/2−m above it, obtaining β≤m/2−5m²/8≤1/10. Otherwise κ≤(1−b_*)²/2. Above m/2 the contribution is at most (b_*−m)(1−b_*)²/4≤c³/27. Use 2κ≤c² between m/3 and m/2, and 1/2−s below. As in WD §8.1 this gives β≤1/9−c(3−6c+7c²)/54≤1/9−2c/63<.11.

Now α>.3267 follows from β≤α(1−α)/2 and α≤1/2. Integrating D up to m/2 gives β≤(1−c²−c(1−2c)₊²)/8. Up to c=1/2 the subtracted quantity is c−3c²+4c³, strictly increasing. At .24 the upper bound is .109688. For c≥1/2 the bound is at most 3/32. Thus c<.24 and α>c/2.

## Rank removal and the strengthened estimates

Put a=α/m, r=(3a−1)₊ and g=D(α). Then L≤2k+g<1/4 and κ₄≤2L+g by WD (21). Indeed if the jth merger gap exceeds g, choose a regular time between them. At that time f>m−2α by the preceding degree estimate. A prescribed-point deletion by WD Proposition 5.3 on A gives an image below density 2α at cost at most κⱼ plus arbitrarily small slack. WD (12) then gives D_*≤κⱼ+g. Apply this argument with j=2,3.

For each fixed number of steps construct nested word images Y_j⊂A starting at Y₀=A as in WD §8.2. At step j with F_j=2(L−(j+2)k)₊>0, take a regular time just below L−jk. Choose a point of maximum internal degree in the current image and use WD Proposition 5.3 for the gap L−κ to discard all but o(n) of its neighbours. The old word length in units of n² plus the chosen time is strictly less than L−κ, by choosing the per-step cost slack sufficiently small. The additional cost is at most κ plus slack. Zero steps may be omitted. Extract subsequential limits of the finitely many sizes and lengths, then let the slacks vanish on a diagonal. The limiting densities y_j in units of |A| satisfy y_j≥a. Their limiting costs in units of n² are at most jk. The normalized degree argument is at least F_j in the limit by the lower bound on f/m. All arguments used in the recurrences are ≤1/2.

For an upper bound B_i on y_i, the ordinary step is y↦y−P₁(y,F_j), with P₁ from WD (8). The new bounds in [Singleton.md](Singleton.md) and [Half.md](Half.md) may replace its loss by the maximum of all applicable lower bounds. The proofs there apply at each positive step before the slacks tend to zero. To see explicitly why a singleton is forced, the kernel cells of V on A number (a+o(1))|A|. Every subcubic word image in A hits all but o(n) cells, by appending V. At least (2a−y)₊|A|−o(n) points of an image of density y in A are the only representatives of their cells. Any subcubic subimage must retain all but o(n) of them. Consequently their total number of incidences with the current image is o(n²), since every prescribed point admits a deletion of almost all its neighbours. The three integer degree inequalities are recorded in [Tables11.md](Tables11.md).

If B_i<2a, WD (12) gives κ₄≤L+ik+g. If also a>1/3 and B_i<1/2, the sharper estimate from [Half.md](Half.md) gives κ₄≤L+ik+g−(1−c²)(1/2−B_i)/2. Both assertions are applied with strict size slack on actual images before taking limits. For r>0 and k>0 the corrected tail of [Singleton.md](Singleton.md) applies at any such i. The count of positive steps is finite for fixed k>0. At k=0 take any fixed number of steps first, giving rL²=0. No uniform estimate for a growing number of steps in n is needed.

## Integral constraint, including the missing interval

Define the scalar saving, distinct from the stable image A, by
$$
 A(c)=\frac{c(1+c)}{18}+\frac{c(2-5c)^2}{72}.
$$
Direct integration of D over [0,m/3] gives 1/9−A(c). Above m/3 the contribution is bounded by E=mrL/3. For y=s/m in [1/4,1/3], D(my)≥1/2−y. Write p=1/12−5c²/6 and J=3(A(c)−δ)/m. Whenever κ₄≤L+w+g with the values of w used here, we have
$$
 J\le r(L-(1-c^2)x)+3x(L+w-p+x/2)\qquad(0\le x\le1/12). \tag{5}
$$
Indeed for r>0, g=(1+5c²)/6−(1−c²)r/3. Integrate the additional saving from the cap on the single interval 1/4≤s/m≤1/4+x. Its lower bound is mx(1/4−L−w−g−x/2). This yields (5).

For r=0 let u=m/3−α. Then g=g₀+(1+c)u with g₀=(1+5c²)/6. Here w≥0. Extending a capped integral to m/3 with cap L+w+g₀ adds at least g₀u on the missing interval, since both D(s) and the smaller cap are at least g₀ there. The increase of cap by (1+c)u on the actual portion can cost at most m(1+c)u/12. The first quantity dominates the second. This comparison holds whether the cap is used over the whole band or just the indicated interval. Thus the same estimate follows with g₀ in place of g and no excess E. In particular rL≥J always by x=0.

[Low11.md](Low11.md) contradicts these constraints for 0≤c≤.015, and [High11.md](High11.md) for .015≤c≤.24. They exhaust the remaining cases. This proves the stated strict bound using the cited structural results.

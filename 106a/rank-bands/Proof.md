# The Černý reset threshold is strictly below 0.1106 in cubic normalization

Proposed proof for review · 31 December 2026

**Claim.** For every n let Rₙ be the maximum shortest reset length among complete synchronizing deterministic automata on n states over all finite alphabets. Then
$$
 \limsup_{n\to\infty}R_n/n^3 < 553/5000=0.1106 .
$$
Equivalently there are an absolute ε>0 and an N such that every such automaton with n≥N has a reset word of length at most (0.1106−ε)n³. The asserted limsup bound improves the upper endpoint 5541/50000 by 11/50000. It is a cubic estimate and does not settle the quadratic Černý conjecture.

## Inputs and organization

The mathematical inputs are from Q. Wang and D. Dong, [arXiv:2612.32328v2](https://arxiv.org/html/2612.32328v2), denoted WD. Section and formula numbers refer to the HTML version with nine sections. We use the structural results through §7 and the arguments in §§8–9 specified below, with their numerical cutoff replaced here. We do not use their box calculation or their five doubling rows. The convex trapezoid improvement used in [Singleton.md](Singleton.md) also appears in T. Coleman's [certificate, §4](https://raw.githubusercontent.com/c1theo/c106a-cerny-threshold-certificate/3cb6e8c4f4daa0dd1e67318350cf50c79f075d49/PROOF.md).

The new steps are a correction for forced singleton cells in the kernel bound, repeated prepending of one fixed image witnessing small minimum degree, and a greedy finite clique argument. These give two complementary exclusions. Every decimal in the inequalities is a terminating rational.

1. [Singleton.md](Singleton.md) proves the degree correction and rank tail used in both ranges.
2. [Rank.md](Rank.md) and [Clique.md](Clique.md) prove two independent estimates used at small defect.
3. [Small.md](Small.md) excludes 0≤c≤.007.
4. [Middle.md](Middle.md) excludes .007≤c≤.22.
5. [Arithmetic.md](Arithmetic.md) gives all finite recurrence witnesses, with integer inequalities sufficient to check them.

## Quantifiers and limiting setup

For a word w use the right action qw, its letter length |w|, and rank |Qw|. A word resets if it has rank one. Duplicate letter actions can be dropped, so a maximum exists at fixed n even with the alphabet unrestricted. A one-state automaton resets by the empty word.

Suppose β=limsup Rₙ/n³≥.1106 and put δ=1/9−.1106=23/45000. WD Lemma 2.1 supplies a sequence of strongly connected synchronizing automata of increasing sizes with reset ratios tending to β. Indeed the unique sink component can be reached from the whole state set at cost at most n(n−1), and its own reset threshold is bounded by the extremal threshold at its size. All extractions below preserve β. The alphabet may change with n.

Adopt WD §2 and §5 subsequences. There is an image A=Qv with |v|=o(n²), |A|/n→m=1−c, and m is the least limiting rank density at subquadratic cost. Similarly V has length o(n³), |QV|/n→α and every sequence of subcubic words has lower limiting rank density at least α. Thus 0<α≤m, since otherwise finishing by merging pairs gives β=0. Set k=c²/2. Let E(t) on Q consist of pairs of distinct points mergeable by some word of at most ⌊tn²⌋ letters. The word may depend on the pair. Set H(t)=E(t)[A] and f(t)=lim Δ(H(t))/n at regular times. Here Δ of a graph means maximum degree. Define κⱼ as the infimum of regular t for which a positive limiting fraction of ordered distinct j-tuples in A are each mergeable by a single word within that time. Different tuples may use different words. Write κ=κ₂, L=κ₃. Only countably many times are excluded by simultaneous regularity.

For 0≤i≤n−1 take λᵢ to be the minimum length attaining defect at least i. Positive gaps λᵢ₊₁−λᵢ occur at images of rank exactly n−i and are bounded by their one-step compression times. By WD Lemma 2.3 starting at QV the normalized gap function, constant with height (λᵢ₊₁−λᵢ)/n² on the rank interval ((n−i−1)/n,(n−i)/n] below this starting rank, integrates to β+o(1). It is bounded by 1/2. Rank jumps incur zero gaps for skipped ranks. We may integrate limiting upper bounds over 0<s<α by bounded reverse Fatou. Endpoint discrepancies at the starting rank cost o(1).

WD Lemmas 5.1 and 5.2 give κ≤k and the following upper bounds for compression time divided by n² for **every** sequence of subsets of limiting density s>0, with limsup understood.
* Use κⱼ whenever js>m.
* For 0<s≤m/2 use the linear bound D(s)=1/2−s−c(s−c/2)₊. For s≥m/2 use k.
* At regular t with f(t)<m, 2t≤2c²+(1+c)f(t).

## Preliminary reductions

Some regular time has 0<f(t)<m. Otherwise f(t)=m for all regular t>k by WD Lemma 5.2. Applying v and then using the uniform degrees of WD Lemma 2.2 gives compression time at most k in the limit at every fixed positive rank density up to m. This would give β≤mk≤2/27. We can thus use WD (13).

First α≤m/2. If α>m/2 then WD Proposition 5.3 gives κⱼ≤(j−1)κ. For c<.02 integrate 1/2−s up to m/4 and use 3k thereafter, for a bound at most 3/32+3(.02)²/2<.1106. For c≥.02 let b_* be WD's least limiting linear-time rank density, the infimum over fixed multiples of n. By (13), 2α≤b_*. If b_*≥2m, use 1/2−s up to m/2 and κ≤1/2−m above, obtaining at most m/2−5m²/8≤1/10. Otherwise κ≤(1−b_*)²/2. The contribution above m/2 is at most (b_*−m)(1−b_*)²/4≤c³/27. Use the cap 2κ≤c² from m/3 to m/2 and 1/2−s below. As in WD §8.1 this gives
$$
 \beta\le 1/9-c(3-6c+7c^2)/54\le 1/9-2c/63<.1106.
$$

Now β≤α(1−α)/2, whence α>.33 since .33(.67)/2=.11055. Integrating D to m/2 gives
$$
 \beta\le [1-c^2-c(1-2c)_+^2]/8 .
$$
For c≤1/2 the subtracted quantity c−3c²+4c³ is increasing, and at c=.22 the bound is .110326. For c≥1/2 already (1−c²)/8≤3/32. Thus c<.22. In particular α>c/2.

## The coupled rank and integral inequalities

Write a=α/m, r=(3a−1)₊, g=D(α). When r>0, g=(1+5c²)/6−(1−c²)r/3. WD (21) applies with this g. To recall its proof, if a merger gap κⱼ₊₁−κⱼ exceeds g, take a regular time between them. Its f exceeds m−2α by WD Lemma 5.2. Applying Proposition 5.3 on A leaves density strictly below 2α at limiting cost at most κⱼ plus arbitrarily small slack. WD (12) then bounds every merger gap by κⱼ+g in the slack limit. Thus
$$
 L\le 2k+g<1/4,\qquad \kappa_4\le 2L+g .
$$
Put B₀=1, Fⱼ=2(L−(j+2)k)₊ and Bⱼ=Bⱼ₋₁−P₁(Bⱼ₋₁,Fⱼ), with P₁ as in [Arithmetic.md](Arithmetic.md). For each fixed number of steps the construction of WD §8.2 gives nested images in A of limiting densities myⱼ with a≤yⱼ≤Bⱼ and limiting costs at most jk. In particular,
$$
 B_i<2a\ \Longrightarrow\ \kappa_4\le L+ik+g.
$$
For precision, at a positive step j take a regular time just below L−jk, choose a maximum internal degree point of the current image, and use Proposition 5.3 with the gap L−κ to remove all but o(n) of its neighbours at an extra cost at most κ plus slack. Take the slack so small that the old word cost plus the regular time is strictly less than L−κ. At zero steps leave the image unchanged. Extract limits for finitely many sizes and lengths, then let all time slacks tend to zero along a further diagonal. WD Lemma 5.2 gives limiting f/m≥Fⱼ at positive steps, using 2t≤2c²+(1+c)f(t) when f(t)<m and Fⱼ<1 otherwise. Corollary 4.2 and monotonicity of y−P₁(y,F) give the stated recurrence. Apply (12) before removing slacks whenever the terminal inequality is strict. The stronger tail constraint follows from [Singleton.md](Singleton.md) in exactly this order of limits.

Finally the integral up to m/3 of D(s) is 1/9−A(c), with
$$
 A(c)=c(1+c)/18+c(2-5c)^2/72 .
$$
The letter A alone denotes the stable image, while A(c) in scalar expressions denotes this saving. Above m/3 the contribution is at most E=mrL/3. If α<m/3 we may extend the upper-bound integral to m/3 using a nonnegative integrand. In the normalized coordinate y=s/m on [1/4,1/3] we have D(my)≥1/2−y. Whenever κ₄≤H, the extra saving by the cap over [1/4,1/4+x] for 0≤x≤1/12 is at least mx(1/4−H−x/2). This gives exactly the inequalities used in the two range notes.

The contradictions in [Small.md](Small.md) and [Middle.md](Middle.md) now cover every admissible c and contradict β≥.1106. This proves the claim subject to the cited WD structural results.

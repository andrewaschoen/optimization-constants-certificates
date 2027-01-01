# A second proof of the one-fifth to one-third theorem

This proof of (17) in [Band.md](Band.md) does not use the short merger blocks, the degree distribution into a slow set, or the simultaneous tests in the first proof. It uses subcubic rank, ordinary rank removals, the additive degree lemma and a finite greedy graph argument. It needs neither the singleton corrections nor the mixed greedy integral. Both proofs use structural theorems of [Wang and Dong, v2](https://arxiv.org/html/2612.32328v2).

## A putative expensive subset

Suppose some sequence of subsets of size at most ⌊n/3⌋ requires at least (23/750)n³ letters to reach size at most ⌊n/5⌋. The available loss from the integral of .5−s is
$$
          \Delta=7/225-23/750=1/2250 .
$$
Use the route into the unique sink and the notation μ,m,c,M=μm of Band.md. Counts and costs in the sink are initially relative to its own size. Ranges 1–3 of Band.md apply directly. Its range 4 extends to M=.987 for the present target, since .013·(2/15)·(4/15−.0065)>.000450>Δ. Thus M>.987 and c<.013.

Also apply a subcubic word V of minimum limiting rank density α in the sink before starting greedy compression. Such a word costs o(n³) and makes all charges above absolute density μα vanish in the limit. Charge each visited rank at most the maximum shortest compression time for subsets in the sink, as in Band.md. The line .5−s is an upper bound on this entire band, by (18). Consequently
$$
              \mu\alpha\ge 1/3-6\Delta=124/375 .
$$
Indeed the omitted interval at the top saves at least 1/6 per unit width. Omitting the whole interval is impossible. Put a=α/m and r=(3a−1)₊.

All κ values, L=κ₃, k=c²/2 and g=D(α) in the next paragraph use the sink's units. A cap valid in those units is also valid in absolute units after multiplication by μ²≤1. A bound κ₄≤.220 is impossible, since 4s>M above the absolute density .25 and the saving over [.25,.28] would be at least .03(.235−.220)=.00045>Δ. If α>m/2 then WD (11) gives κ₄≤3k, already impossible. We may therefore take α≤m/2, and g≤.5−124/375=127/750.

## A short image

By WD (21), κ₄≤2L+g. Hence L>.025. The first 11 arguments in the ordinary WD (22) iteration exceed .05−13(.013)²>.046. The first row of [Arithmetic.md](Arithmetic.md) gives B₁₁≤.62803<2a. Therefore κ₄≤L+11k+g, forcing L>.049 since .049+11(.013)²/2+127/750<.220. Now the first 16 arguments exceed .098−18(.013)²>.092. The second row there gives B₁₆≤.48925.

In particular there is a sequence of word images X in the sink of upper density at most .49m in the sink, with cost at most ℓ=16k=8c² in the limit in the sink's units. This assertion is obtained on a further subsequence by sending the finitely many time slacks in WD (22) to zero. In the original units X has upper density at most .49 and cost at most ℓ. The word is a witness for the degree argument. Greedy compression need not visit X.

## Absolute time units and area

Write Ω(t)=μω(t/μ²) where ω is the limiting maximum size of a slow subset in the sink divided by the sink size. Thus Ω uses divisor n, and t is in units n². At almost every time used below, Ω(t)≤(.5−t)₊ by WD (26) in the sink and μ≤1. Put R(t)=(Ω(t)−.245)₊. Let u=t₀+11ℓ and T=t₀+12ℓ.

Suppose X has lower limiting internal minimum degree at least ηn at every regular absolute time above u. If K≥(.5−t₀)/η, [Clique.md](Clique.md) in original units gives
$$
 2R(t+\ell)\le K(R(t)-R(t+\ell))\quad\text{a.e. }t>u,\qquad
 \int_T^\infty R(t)\,dt\le(K\ell/2)(.255-t_0).
$$
Indeed one routes in the sink in fewer than n letters, and the shift ℓ is an upper bound on the cost of the witness in the original units. The larger bound .49 on the size of X is valid even when X is smaller.

In the band of interest truncate all charges at T above rank density .245. Relative to .5−s the saving up to density .5−T is the triangle of area (.255−T)²/2. This lies inside the band in both uses. The sum of the excesses above T on the truncated ranks costs in upper limit at most the displayed integral. To see this, at almost every t>T a rank charged more than t has some slow set of its size in the sink. Thus the limiting upper measure of such rank densities above .245 is at most R(t). Integrate in t using bounded reverse Fatou. In particular, with w=.255−t₀, the net saving is at least
$$
          (w-12\ell)^2/2-K\ell w/2
          \ge w^2/2-(12+K/2)w\ell .                                \tag{21}
$$

## Positive excess

If r>0, take t₀=.175. At regular sink times just above t₀ the normalized degree f/m is at least .349 by WD Lemma 5.2. The additive lemma of [Rank.md](Rank.md) with N=12 and allowance .013 in units of |A| gives a terminal upper bound .33251<1/3≤a by the first additive row of [Tables11.md](Tables11.md). To obtain that row use ordinary internal mixing and the half-size estimate with C=0. Indeed WD (16) implies that up to a vanishing fraction at least half of A has degree into the intermediate image bounded by its maximum internal degree plus arbitrarily small slack. Apply WD (6) between this half and the image. This needs r>0 and subcubic cost only. There is no assumption about deleting neighbours in this additive iteration.

It follows that X has limiting lower minimum degree ≥.013M in the original units for t>u. In fact t/μ²>t₀+11ℓ permits the twelve additive steps in sink units. Take K=26 since .325/(.013·.987)<26. Equation (21) with w=.08 gives a saving at least .0032−2ℓ≥.0032−16(.013)²=.000496>Δ. This is impossible.

## Zero excess

If r=0 then μα≤M/3, so the missing top interval saves at least (1−M)/18≥c/18. Moreover c<.006. Otherwise (18) saves at least .12(.006)(.26−.003) on [.2,.32], since .006≤1−M<.013. This and .006/18 already exceed Δ, and the intervals are disjoint because M>.987.

Take t₀=.215. At regular sink times just above t₀ we have f≥.425 in units of the sink size. The additive lemma with N=12 and allowance .0045 in the same units gives a terminal upper bound .32958<124/375≤α by [Arithmetic.md](Arithmetic.md), third row. Here P_m(y,f)≥P₁(y,.425) directly from its variational definition. X thus has lower minimum degree ≥.0045μ in the original units. Take K=65 since .285/(.0045·.987)<65.

It suffices in the area argument to truncate on [.245,.31], since .5−T≤.285. This keeps the saving c/18 from the omitted top interval disjoint. Equation (21) with w=.04 yields a total saving at least
$$
             .0008-14.24c^2+c/18 .
$$
The endpoint values on [0,.006] are .0008 and more than .000620. Concavity gives a contradiction on the entire interval.

This proves the uniform subset assertion of (17), hence the stated gap assertion by appending the word. The proof checks the same endpoint by a different mechanism from [Quantiles.md](Quantiles.md). There has been no external refereeing.

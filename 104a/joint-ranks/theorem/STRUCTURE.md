# The structure near the first label and the late third successor

Delete unique minimal elements one at a time. Each is below all elements that remain, always occurs first and leaves a uniform remainder with unchanged pair probabilities. The process stops with a nonchain having at least two minima. On that poset apply [FOUNDATIONS.md](FOUNDATIONS.md), [GAPS.md](GAPS.md) and [GLOBAL.md](GLOBAL.md). Throughout this file use

    q=.3075,  c=.6925,  D=.83,  M=.716,  S=.1177,  B=c²/2−q²=.145221875,  J=B+S.

Here D is the minimum spacing used, M is a strict bound on absolute displacement, and B is a scalar reserved for this file. For a minimal element i, w_i=h_i. The conventions include a dummy top with height n+1. Throughout, writing that x occurs before y means f(x)<f(y). The fixed arithmetic is in `scalar_endpoints.py`.

## Nested predecessors

For x<y with D_y⊆D_x put H=h_x−E T_y, b=Pr(f(y)=f(x)+1), μ=μ_y. Use κ=1 only when D_y is empty and D_x is nonempty, otherwise κ=0. We need just

    H+κq/2≤qμ+q²/b≤qμ/c,
    h_y−h_x≥c/2+B/b+κq/2,               c/μ≤b≤min(1/μ,q/(1+κ)).     (1)

The pair is incomparable by the predecessor inclusion and order. The first eligible slot with x before y is immediately after x. BC123 for the upward-closed family of sets containing x gives b≥(1−p)p_y where p=Pr(y before x), while counting gives b≤p_y. Moving y left bounds each positive atom by b. The adjacent swap gives mass b at −1. Kahn–Saks gives a log-concave negative sequence without internal zeros. Its negative first moment is at most p²/b, by summing tails with successive ratio at most 1−b/p. BC122 at D_y gives E[min(f(x),f(y))−T_y]≤pμ. The positive first moment is at least c/2+c²/(2b).

If κ=1 then mass at −2 is at least b. In fact y immediately before x can move one further place left because y is minimal and x has a predecessor different from y. The move is injective, so b≤p/2. Apply the tail argument starting at −2. The negative moment is at most

    p+(p−b)²/b=p²/b−p+b ≤ p²/b−p/2 ≤ q²/b−q/2.

This proves (1) without adding BC Lemma 12.4 as another external input. With x=y−1 and μ≥6 we get

    h_{y+1} ≥ h_x + N + .653 H + 1.653 κq/2,       N=c/2+.454.          (2)

Indeed B>.653q² and J>.653(q²+q) with second slack .00037914375. Combine (1), 1/b≥μ and the μ line.

## Exactly two minima

The first label is minimal by the height order. Suppose 3 is minimal and 2 is not. Then h₂≥2+p for p=Pr(3 before 2). By (1) and b≤p/2,

    h₃≥2+p+2B/p+1/2≥2+q+2B/q+1/2>3.752,

since p²<2B. If 1,2,3 are minimal, put z=p₃. First-place monotonicity BC152 gives p₂(1+z)≤q by the starts 2 and 32. Thus h₂≥4−6p₂≥H₀(z)=4−6q/(1+z), using the waiting atom bound. By (1), B/q²>1.535,

    h₃≥ H₀+c/2+B/z,          h₃≥A(z)=H₀+c/2+1.535(H₀−q/z).

The second follows since q²/b≥H₀−q/z, using B/b>0 if the bracket is negative.

Set z₀=1/6.065 and z₁=.1715. For z≤z₀ the first bound decreases, since B/z₀²>6q. For z≥z₀ use that A increases and A+S/z increases. Four lower bounds on h₄, split at z₀,1/6,z₁ in that order, are

    H₀(z₀)+c/2+J/z₀+.454 >4.81101,       A(z₀)+.454+S/z₀>4.77627,
    A(1/6)+.44+S/z₁ >4.77154,             1.164A(z₁)+.428>4.78323.

The last uses w₃=h₃. All contradict displacement, including the dummy top.

If 3 is not minimal, let m≥4 be the least minimal label beyond 2. For x=m−1,y=m, use (1) with κ=1. We have h₂≥2, with h₂>2.11 if m=4. Indeed for minimal 2 use h₂≥4−6q. Otherwise use h₂≥2+p_m and p₄≥1/(2h₄−1)>1/(7+2M)>.11 in the m=4 case. Hence H=h_x≥2.94 at m=4 and H≥2+.83(m−3) for m≥5. By (1), μ_m>6. Formula (2) gives h_{m+1}>5.91421 and >7.10437 at m=4 and 5 respectively, with slope 1.653D>1 thereafter. This excludes every extra minimum and proves the assertion after stripping.

## Initial segments

Use T={i:D_i={1}}, s=Pr(1 first), t=Pr(2 first), r=Pr(prefix 12)=Pr(prefix 21) and ω=t−r. In particular t=Pr(2 before 1)≤q, s=1−t≥c. By BC152 and the decreasing waiting atoms of a minimal element,

    st≤r≤t,  0≤ω=t−r≤q²,  1+t≤h₁≤min(1+t+ω/s,1/s),
    h₂≥4−3t−3r≥4−6q+3(q−r),     t>t₀=1/(3+2M).

Indeed r=sπ₂({1})≥st. The chance that 1 misses the first two places is ω, after which its expected remaining wait is at most 1/s. Label 2 has decreasing rank atoms with first two t,r, giving the lower bound on h₂ from the first four survival terms. The last inequality uses h₂≥(1+1/t)/2. The initial probabilities of the prefixes 1i with i∈T sum to s−r≥1−2q>q, and each is ≤q. Thus |T|≥2. For i∈T the last predecessor is 1. On the random ideal through 1, the BC152 factor relative to {1} is f(1), so p_i≤h₁Pr(1i)/s, Pr(12i)≥rPr(1i)/s≥rs p_i. The case |T|=2 is excluded by [PREFIX.md](PREFIX.md), [RANKS.md](RANKS.md) and [LOCAL.md](LOCAL.md) under precisely these global hypotheses.

## Three or more labels in T

Take its first three labels j<k<l, and put a=p_k,b=p_l. Gu Lemma 6.4 gives

    q≥a[1+r+(1+2rs)b],       q≥1−(a/b)[1−(1+b)^(−1/a)].              (3)

For the first use BC122 on j,k after 1. The minimum wait is one with probability p_j+p_k≤1−r−b and is ≥3 on 12l and 1l2. For the second use BC122 on k,l and Pr(f(k)−f(1)>i)≥(1−ia)₊. Summing the geometric series gives the claimed bound by convexity of x↦(1+b)^(−x) between the two nearest integers to 1/a.

For b≥d=.143 we have b<ua with u=.679. Indeed [1−(1+b)^(−v/b)]/v decreases in b and v=b/a. At (d,u) it is <c by (u/d)log(1+d)<log(1/(1−cu)). Now r≥ct₀>d implies b<uq/(1+2d)<1/6 in this case and the same upper bound 1/6 holds trivially for b<d.

If l=5 use (1) for (3,4),(4,5) and the μ line after 5. Alternatively start at h₄≥1.5+r+.5/a. This gives both

    h₆≥4−6q+3(q−r)+D+c+.454+B/a+J/b,
    h₆≥1.5+r+N+.5/a+J/b.

For K=B or .5, let Λ(r)=[1+r+d(1+2cr)]/q. If b<d bound K/a+J/b from below by KΛ(r)+J/d using (3) and the negative derivative in b, bounded above by (1+2cq)/(2q)−J/d². If b≥d use (K+J/u)Λ(r). With the first height bound both estimates decrease in r since (B+J/u)Λ'<3. With the second both increase. Split at r=.263. The four values there exceed 6.79221,6.78970,6.77273,6.77022 respectively. Thus l≥6.

## Late third label

For i=6,7 put b_i=1/[2(i+M−1−t₀)−1] and W_i(r)=[1+r+b_i(1+2cr)]/q. For l=i insertion gives b>b_i, so 1/a≥W_i(r)≥W₇(ct₀)>4 by (3). If l=6,k=5, then

    h₅≥4−6q+2D+.4+3(q−r)+S W₆(r)>4.77014+(q−r)/c.

This uses the gap before 5 and the slope in q−r. Hence H=h₅−h₁>4.77014−1−q. Apply (1),(2) to 5,6 with κ=0 and μ₆≥cH/q>6 to get h₇>7.8314.

In all remaining cases put x=l−1,y=l,H=h_x−h₁ and use Gu Lemma 7.2 in this form, with h_x≥X_i+Y_iω for i=l=6,7,8 and an extra D(l−8) using i=8 for l>8.

| i | X_i | Y_i |
|---|---|---|
| 6 | 4−6q+D+c/2+.4+J W₆(q) | 3−J W₆' |
| 7 | 4−6q+3D+.4+S W₇(q) | 3−S W₇' |
| 8 | 4−6q+5D | 3 |

For i=6 one has j=3,k=4, so apply (1) to 3,4 and the μ line to 4,5. At i=7 use the μ line before k, and at i≥8 just use spacing. These expressions use q−r≥ω. The X values are at least 4.97135,5.59101,6.305 respectively, and the Y values exceed 2.02631,2.57298,2.999 respectively. In particular H≥P+Rω with P=3.663,R=.581.

For completeness we check the parameter-sensitive parts of Gu Lemma 7.3. Put γ=Pr(x before 1), σ=Pr(x before 1 in P without y), z=1/Pr(f(y)=f(x)+1), μ=μ_y, v=μ/(1−σ). Here the letter P in the numerical lower bound is a scalar. If x precedes 1 then 2 precedes x, so 0≤γ≤ω≤q². Counting slots in the poset with y removed, and using BC122 after 1 conditionally on 1 before x, gives

    z≥v,     H+γ≤q(1−γ)v+q²z,
    h_y−h_x≥(B−cγ+γ²/2)z+c/2+1.5γ.                                  (4)

Indeed a slot directly after x requires 1 before x. The conditional immediate probability after 1 is 1/[(1−γ)v] and the conditional chance of y before x is p/(1−γ), p≤q. The negative moment is ≤p²z. On 1 before x each positive gap atom restricted to this event is ≤1/z by moving y to just after x. Its total positive mass is at least c−γ, while on x before 1 the gap is at least 2. This proves (4).

Since .76q<.24, (4) implies z≥[P+(R+1+.76P)γ]/(q+q²). BC63 gives μ≥w_y. Using γ²/2≥.08γ−.0032, we obtain

    μ ≥ P+Rγ+c/2+1.5γ+[B−.0032−(c−.08)γ][P+(R+1+.76P)γ]/(q+q²).

The coefficient of the z lower bound is positive. The right side is concave and exceeds 5.30316,5.05862 at 0,q². Gu's Step 5 gives σ≤(q+1/μ)². In detail remove just the relation 1≺y. This leaves a partial order since D_y={1}. Each extension of the poset without y contributes f(1) extra insertion positions before 1, since every successor of y still lies above 1. If s' is the chance of 1 first without y then E f(1)≤1/s' there, and the enlarged count is ≤1+1/(μs') times the original count. BC152 in the enlarged poset gives s'≥s/(1+1/(μs')), so s'≥s−1/μ. Two failures to pick 1 therefore have probability ≤(q+1/μ)². It follows that (1−q²)v−μ≤(2q+.2)/[1−(q+.2)²]<1.1.

Put C(γ)=.626−1.38γ and K=c/2+.44−1.1S. On [0,q²] both

    B−cγ−C(γ)q²,     B+S(1−q²)−cγ−C(γ)[q²+q(1−γ)]

are positive. The first is affine, the second concave, and the smaller endpoint values exceed .03288 and .000105 respectively. Multiply by z−v and v and apply (4) with the μ line. This yields

    h_{l+1}≥h_x+K+1.5γ+C(γ)(H+γ).

Minimize first at γ=0 or ω by concavity. Replace h_x by its displayed affine bound and H by this bound minus 1+q+ω/c. The two expressions are again concave in ω, so only 0,q² need to be tested. At l=6,7,8 the smaller heights at each endpoint exceed, respectively,

    ω=0     7.92170,  8.92928,  10.09021,
    ω=q²    7.85119,  8.85521,   9.98336.

The increase per further label is at least D[1+C(q²)]>1. This contradicts displacement, also when y=n. The contradiction proves the stated implication for every order size, with no passage to a limit inside a finite rank calculation.

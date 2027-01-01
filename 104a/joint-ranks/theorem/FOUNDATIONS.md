# Heights, comparison gaps and integer ranks

Assume throughout that P is a finite nonchain with balance at most q=123/400=.3075. Put c=1−q=.6925. All finite decimals here and in the rest of the proof are exact rationals. We use the seven literature inputs specified in [the source audit](../SOURCES.md), in both orientations and in induced finite posets. Neither a previously proved finite-poset lower bound nor the result of an adaptive computation will be assumed.

Write f for a uniform random linear extension, taking values in {1,…,n}. Let D_i,U_i denote the sets of strict predecessors and successors of i. Let T_i be the last rank among D_i, or zero if empty, and S_i the first rank among U_i, or n+1 if empty. Define

    h_i=E f(i),   w_i=E(f(i)−T_i),   p_i=Pr(f(i)=T_i+1),   μ_i=1/p_i.

For an ideal J and an available element i outside J write π_i(J) for the chance that i is first in the uniform extension of the remainder. A prescribed ordered prefix with set J leaves just this uniform law. Thus a prefix may be replaced by any other legal ordering of its set at no change in mass. In particular the inequalities of BC152 apply even at a random ideal after conditioning on the prefix. If i is available at J, then while it is missing the next-place chance stays at least π_i(J). The expected number of steps including the eventual success is at most 1/π_i(J), by summing geometric survival bounds. No independence between these steps is required.

## Insertion and tails

Erase i. Given the erased order, the J legal insertion slots of i form a consecutive interval and are equiprobable. These lists are distributed with weights proportional to J. Every order with i erased has one first legal slot, so p_i is the number of extensions without i divided by the original number. Consequently

    w_i=E[(J+1)/2]=E(S_i−f(i)),     (1+μ_i)/2≤w_i≤μ_i.

Here E[1/J]=p_i gives the lower bound by Jensen and BC63 gives the upper bound. Every waiting atom is ≤p_i, as is each atom of a difference involving i. The waiting atoms decrease weakly. If i and j are comparable, the absolute height difference dominates both waiting times, also for dummy bottom and top elements with ranks 0 and n+1.

For incomparable x,y orient them so that p=Pr(D<0)≤q, D=f(y)−f(x). Let d=E D, b_i=Pr(D=i), b=b₁=b₋₁>0, ℓ=p/b≥1 and R=1+1/ℓ. The adjacent equality is interchange. The extensions are connected under swaps of adjacent incomparable elements, since one can produce any target order from the left by moving each required next element over incomparable entries. This proves positivity of both adjacent counts and absence of internal zeros separately on either half by adding the chosen order relation. By Kahn–Saks the negative half is log-concave. Summing products of successive ratios gives decreasing tail-to-atom ratios, hence

    Pr(D≤−i)≤p(1−1/ℓ)^(i−1)   (i≥1),       E(−D)₊≤pℓ.

BCBoundary starts the positive ratios with b₂/b≤R, and Kahn–Saks keeps them ≤R. Summing the geometric majorant gives, for integer j≥0,

    b_{j+1}≤pR^j/ℓ,      Pr(D≤j)≤pR^j,      E(j−D)₊≤pℓR^j,
    d≥L_j(ℓ)=j−qℓR^j.                                                    (F1)

The integrated bound starts at j=0 and uses the preceding cumulative bound at each step.

We need max_{j≥1}L_j≥.48+.17ℓ. Successive arcs meet at ℓ_j=(q^(−1/j)−1)^(−1), increasing from ℓ₁<1 to infinity with 1<ℓ₂<5/4. The envelope uses L₂ on [1,ℓ₂], then L_{j+1} on [ℓ_j,ℓ_{j+1}] for j≥2 since L_{j+1}−L_j=1−qR^j. Each arc is concave. At 1 the check is 2−4q>.65. At ℓ_j it reduces to j−1.17ℓ_j≥.48. For real j≥2 the derivative of ℓ_j is (v/(2sinh(v/2)))²/log(1/q)<1/1.17 with v=log(1/q)/j. The logarithm bound follows from 2(z+z³/3+z⁵/5)>1.17 with z=(1−q)/(1+q). At j=2 use 2−1.17·5/4>.48. This proves the claim at all finite ℓ without a cutoff.

## Spacing greater than .83

A comparable pair has gap at least 1. Otherwise orient the pair with p=Pr(y before x)≤q=.3075. Write D=f(y)−f(x), d=ED, bᵢ=Pr(D=i), b=b₁=b₋₁>0 by interchange, ℓ=p/b=1+t, and

    s=(1−p−2b₂)/b,     γ=b₂/b,     H=γ−q/b.

Here s denotes normalized slack, unrelated to the prefix probability in Gu §6. Take d≤.83 for a contradiction.

The elementary count below proves s≥0. Use (F1). On [3/2,5/2] use concavity of L₃ and the endpoint values 83/96 and 17811/20000. For ℓ≥5/2 the preceding crossing argument gives maxⱼ Lⱼ≥.48+.17ℓ>.83. Neither of these steps uses the weaker spacing conclusion.

From the first three positive tails we obtain

    d ≥ 3(1−p)−2b−b₂−pℓ
      = 5/2 − p(5/2+ℓ+2/ℓ) + b s/2
      ≥ .80875 + q t(1−t)/(1+t) + b s/2.                             (1)

On [1.082,3/2], the concave L₀(ℓ)=5/2−q(5/2+ℓ+2/ℓ) exceeds .83 at both endpoints. Thus 0≤t<.082. Also p≥(5/2−.83)/(11/2)=167/550 since ℓ+2/ℓ≤3. With G=.83−.80875=.02125, multiplying (1) by 2(1+t) gives p s + 2(q(1−t)−G)t ≤ 2G. Therefore

    s+1.719 t < .14,                                                  (2)
    γ ≤ 1.147(1+t)−s/2,      H > .126(1+t)−s/2.                         (3)

Indeed 2G/(167/550)<.14, 2(q·.918−G)/(167/550)>1.719, (1−p)/(2p)<1.147 and (1−p−2q)/(2p)≥(1−3q)/(2q)>.126.

## The adjacent block

Condition uniformly on D=1, so the block is xy. Given the initial ideal I before xy and final filter K after it, their internal orders are independent and uniform. A left move swaps x with its immediate left neighbor when legal. A right move swaps y with its immediate right neighbor when legal. Missing neighbors give no move. A good left move uses an element in D_y minus D_x (the strict predecessors of y which are not predecessors of x). A good right move uses U_x minus U_y (the strict successors of x which are not successors of y). All other moves are neutral, using an element incomparable with both endpoints.

Write a,b' for the good left and right probabilities. The two neutral probabilities are equal, say n. In fact each equals the number of lists with gap 2 and neutral middle element divided by the number of adjacent lists. Those lists have both inverse moves, all other gap-2 lists have exactly one. No middle element can be forced between incomparable x and y. Hence γ=a+b'+n. Let N be the probability of neither move and B that of both. Then 1−γ+B=N+n.

Let V be the probability that the last two entries of I both belong to D_y minus D_x. Two successive good left moves yield distinct gap-3 lists from those lists. Moving both endpoints outwards once also gives gap-3 lists injectively, in a disjoint family since the right neighbor of y originally was not in D_y. Thus b₃/b≥B+V and

    s≥1−γ+b₃/b≥N+n+V.                                                 (4)

This proves the earlier sign claim. Define α_z as the probability of z last in the ideal D_y alone, for each z in D_y minus D_x. Let α be their sum and β the analogous sum of first probabilities in U_x alone for U_x minus U_y. Set L=1−α, R=1−β. Conditional on I, the last-place probabilities l_z(I) obey l_z(I)≤α_z by removing maximal elements of I outside D_y and using BC81. The same argument works in the dual. Empty sums are zero. Put a_I=∑ l_z(I), with E a_I=a.

Write t_L for the probability the neighbor before xy exists and is not in D_y, and t_R for its counterpart after xy outside U_x. Summing the componentwise deficiencies over D_y gives 0≤α−a≤t_L. This remains true when D_y is empty. Similarly 0≤β−b'≤t_R. Interchange xy to yx and count the outward moves now giving gap −2. Each such list is counted once except for a neutral middle element, counted twice. The neutral middle lists at gaps 2 and −2 are equinumerous by interchanging the endpoints across the neutral element. Hence

    t_L,t_R≤b₋₂/b≤t,     t_L+t_R=b₋₂/b+n≤t+n,   n≤t,
    α+β≤γ+t,            L+R≥.853−2.147t+s/2.                         (5)

Conditionally on I,K the sides are independent, and their good probabilities are at most α and β. With conditional neutral probabilities n_L,n_R, the conditional probability of neither move is at least LR−R n_L−L n_R, by taking nonnegative parts of the two lower bounds before multiplication. Thus N+n≥LR+(α+β−1)n. Now α+β≥γ−n≥(1−q)(1+t)/(2q)−s/2−t>1 by (2). Consequently

    s≥LR+V.                                                          (6)

Use the dual poset with reversed pair when necessary so L≤R, always counting V on the chosen left side. This relabeling preserves p,d,t,γ,H.

## Concentration and a third element

We first show R>.73−.8t=:R₀. If R≤R₀, write T=.853−2.147t+s/2. Since R≥T/2 by (5) and L≤R, we have s≥LR≥R(T−R)≥R₀(T−R₀). But R₀(T−R₀)−s decreases with s, and at s=.14−1.719t it equals

    .00089 − .046145t + 1.7652t² > 0.

Here 4AC−B²=166190039/40000000000>0. This contradiction proves the assertion. In particular R>.6644>.66, so a≥1−L−t≥1−s/.66−t>.78.

When z is last in I, the remaining prefix is uniform on I minus z. By BC81 its chance of ending in another good element is at least a_I−l_z(I). It follows that V≥E[a_I²−∑ l_z(I)²]≥a²−ma, for m=max_z α_z. This maximum exists since a>0. Choose an attaining z. Then, since a>.66,

    m ≥ a−V/a ≥ 1−t−L−V/.66 ≥ 1−t−s/.66,
    m−t ≥ 1−2t−s/.66 > .787.                                        (7)

Write l=E l_z(I), r=a−l. Let V_z be the part of V in which one of the two entries is z. Counting both orders by the same BC81 argument gives

    V_z ≥ 2 E[l_z(I)(a_I−l_z(I))] ≥ 2[mr−(α−m)t].

For the second inequality use a_I−l_z(I)≤α−m and E(m−l_z(I))≤α−a≤t. Also α−m≤r+t. Hence

    2r−V_z ≤ (1/(m−t)−1)V_z + 2t²/(m−t) ≤ .271 V + 2.55 t².            (8)

The fixed z precedes y in the poset. Both D<0 and D=1 imply z before x, with probability at least p+b>q. Thus Pr(x before z)≤q. Three disjoint injections from adjacent lists give lower bounds for this probability divided by b.

* Cross z on the left when z is the immediate neighbor. This gives l and gap 2.
* Do both outward moves when z is the immediate left neighbor and a right move is possible. This gives the joint probability and gap 3.
* Do two good left moves when one of the two entries is z. This gives V_z and gap 3, with both intermediate elements in D_y, disjoint from the preceding image.

Let A be the good left event and J the right move event, including neutral. Since Pr(J)=γ−a and Pr(A but left neighbor different from z)=r, summing these injections yields

    q/b ≥ a−r + Pr(J)−Pr(J and not A)−r + V_z.
    H ≤ Pr(J and not A)+2r−V_z.

Conditional independence and the upper bound β on a good right move give Pr(J and not A)≤β(1−a)+n≤β(L+t)+t. From (8),

    H ≤ βL + .271V + (1+β)t + 2.55t²
      ≤ (.37+1.66t)s + 1.27t + 3.35t².                               (9)

Indeed β=1−R<.27+.8t, and β/R=1/R−1<.37+1.66t by 1/.73−1<.37 and .8/(.73·.6644)<1.66. Use (6) for the terms in L,V.

Combining (2),(3),(9) gives

    .126 < (.87+1.66t)s + 1.144t + 3.35t²
         < .1218 − .11913t + .49646t² ≤ .1218,

because 0≤t<.082. The exact final margin is .0042. This proves d>.83, including t=0. All denominators are positive, no choice of neighbor was made after looking at an individual extension, and no equality-at-an-infimum assertion was used.

Hence labelling in increasing order of height is unambiguous, and for i<j we always have Pr(f(j)<f(i))≤q. Duality reverses all labels and negates i−h_i. Every successive height gap, including the two dummy gaps, exceeds .83.

## A discrete insertion bound

If R* is any injection of the nonzero integers into the positive integers then

    max(w_x,w_y) ≤ E R*(D).                                                (F2)

Erase either endpoint. Its J legal slots realize distinct nonzero differences, so their mean rank is at least (J+1)/2. Average and take the larger mean. Choose

    R*(2)=1,    R*(1)=2,    R*(i)=4i−8 for i≥3,
    R*(−i)=i+3+floor((i−2)/3) for i≥1.

The negative ranks fill exactly the unused positive integers in order. The positive part of the expectation is 4E D₊−8(1−p)+6b+b₂. On the negative side the floor correction is at most −b+p r⁴/(1−r³), with r=1−1/ℓ, by summing the tails starting at 5,8,11,… . Thus

    max(w_x,w_y)−d ≤ 3d−8(1−p)+b₂+p[5(ℓ+1/ℓ)+3+r⁴/(1−r³)].                (F3)

This will be used on both sides of the original step transition analyzed in [RANK.md](../RANK.md). The .83 spacing theorem and (F2)–(F3) use no displacement estimate.

### The 166-row comparison

For Coleman's anchor .80952 the step near e=.055 jumps from U=1.5721 at .050 to 1.7084 at .055 and 1.7310 at .060. Here U is a bound on w−d. The new proof replaces the step using (F3). At the **larger** q=.3075 and d≤.86452, ℓ<1.5. Indeed L₃(1.5)−.86452=19/300000, and concavity up to 2.5 followed by (F1)'s linear envelope excludes all larger ℓ. With b₂≤(1−p)/2 and then p≤q in (F3), the right side increases in ℓ≥1. Substituting ℓ=1.5 gives

    w−d < 2154753/1300000 = 1.65750230769… .

This beats the original row by more than 66167/1300000. At the original q=.30736 it gives <537717/325000, a gain greater than 17513/325000. The gap order and elementary count are unchanged. The propagation below uses the whole injection inequality, including its second atom cap above ℓ=1.5. It does not assume that a particular original maximizing box touched this row.

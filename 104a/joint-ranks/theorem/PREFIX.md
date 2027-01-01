# Two successors of the first label

Work after the reduction to exactly two minima in [STRUCTURE.md](STRUCTURE.md). Suppose that exactly two elements j<k have predecessor set {1}. Write q=.3075, c=.6925, Q=q/c=123/277. Under the contrary hypothesis each comparison in decreasing label order has probability ≤q, and absolute displacement is <.716.

## Basic prefix counts

Let s,t be the probabilities of 1,2 first respectively, r the common probability of the prefixes 12 and 21, and ω=t−r. In particular s≥c, r≤t≤q, s+t=1. A string denotes an ordered prefix. Its **mass** in this proof is its probability divided by s. Set

    ρ=r/s,   α=mass(1j),   β=mass(1k),   F=mass(1jk)=mass(1kj),
    C=mass(12k)=mass(21k)=mass(1k2)=ρh,
    C'=mass(12j)=mass(21j)=mass(1j2)=ρδ.

Here h and δ are the conditional first-place probabilities of k and j after deleting {1,2}. This local δ differs from the poset balance δ(P). The three probabilities ρ,α,β sum to one, and each is at most Q. Indeed 1j and 1k imply the corresponding label precedes 2. By BC152, h≥β, δ≥α and F≥αβ. Also C'+F≤α, C+C'≤ρ, α+F≤Q, the last from 1j and 1kj.

Following Gu §6.1, the disjoint events 1k,12k,21k and 12ik,21ik for i outside {j,k} all imply k before j. After 12i or 21i, k has conditional probability at least h. Therefore

    Q ≥ β+2C+2h(ρ−C−C') = β+2C(2−h−δ),
    Q ≥ β(1+2ρ),
    Q ≥ β(1+2ρ)+2β(1−β)(ρ−α),
    δ ≥ d=2−h−(Q−β)/(2ρh).                                            (P1)

For the third line first lower h outside C to β, then C≥ρβ and C'≤α(1−β).

If α≤.339 then β≥1−Q−.339 and ρ≥.661−β. The second line implies β<.25 since .25(2.322−.5)>Q and β(2.322−2β) increases up to Q. The third then gives Q≥2.966β−4.644β²+2β³. This cubic increases up to .25 and exceeds Q by >.00128 at β=1−Q−.339. Conversely α+F≤Q and F≥αβ imply α(2−Q−α)≤Q. At .3765 the left side exceeds Q by >.000022 and increases up to Q. Thus

    .339<α<.3765,      1−Q−.3765≤β<.262,        ρ>.3615,      h<.366.

For the β upper bound use β(2.247−2β)≤Q and test .262. The h bound uses 2ρh≤Q−β. If k≥5 take a missed label x in {3,4} other than j. The seven prefixes 1k,12k,21k,1jk,12jk,21jk,1j2k are disjoint, each implies k before x, and the last three have total mass at least 3C'β by BC152. They give Q≥β+2C+F+3C'β≥β[1.339+3.017(.6235−β)]. The last polynomial increases on the indicated interval and exceeds Q at 1−Q−.3765 by >.0366. Hence j=3,k=4.

## Exchanging entries in the common remainder

Put

    L=1−Q−ρ,       m=Q−α,       β=L+m,
    A=α−C'−F,      B=β−C−F,
    W={i:D_i={2} or D_i={1,2}},       V={i:D_i={1,4}}.

The nonnegative quantities A,B are the masses of 13 and 14 respectively followed by a label outside {1,2,3,4}. After 12, the other options besides 3,4 are W with total chance w=1−h−δ. After 124, let a be the chance of 3, u the total chance of a strict successor of 4, and v the chance of W. These exhaust the possibilities, so v=1−a−u. After 123 write g for the chance of 4. Exchanging the same four entries gives C'g=Ca. By BC152,

    a≥δ,      v≥w,      u≤h,       δ≥a+u−h.

The last inequality is equivalent to v≥w. Conversely 124i and 214i with i in W can be exchanged to 12i4 and 21i4. Counting the latter disjointly with 1k,12k,21k gives Q≥β+2C(1+v) and hence u≥h+d−a.

For i≥0 let U_i,J_i be the masses after 14 of exactly i further letters outside {2,3} followed immediately by 2 or by 3 respectively. Thus U₀=C, J₀=F, J₁=mass(14V3), and Σ_i J_i≤m since these prefixes and 13 imply 3 before 2. Hence Σ_i U_i≥L. The recurrence

    J_i≥J_{i+1}+aU_i

follows by moving the final 3 of a J_{i+1} prefix one place left, or following a U_i prefix with a 3 of conditional chance ≥a and exchanging that 3 with 2. Both maps are injective and the letters after 3 in the images distinguish the two types. Iterate and use J₀+J₁≤m to get

    F≥aL,  J₁≥a(L−C),  m≥a(2L−C),  F≤m−a(L−C),  α≥ρδ+aL≥(1−Q)δ.       (P2)

Moving the final 2 to immediately after 14 shows that U_i/C is the chance after 142 of a sequence of i letters avoiding 3 and not requiring 2. No member of W can occur in it. The first probabilities of the available 3 and W together stay at least 1−h. Thus U_{i+1}≤hU_i and U₁≥(1−h)(L−C). The chance of V after 142 is U₁/C and after 134 is J₁/F by the same exchanges. In particular

    u≥U_*=(1−h)(L−C)/C,        h≥L/(1−Q).                              (P3)

At fixed α,h the value d decreases as ρ increases. Hence δ≥2−h−(2Q+.3765−1)/(2Qh). On .29≤h≤.366 this last bound increases and at .29 already exceeds .3765/(1−Q) by >.00544. This contradicts (P2), proving h<.29.

## Low h

We now improve the lower endpoint by using β≤h *before* relaxing the masses. Suppose h≤H=.211. Write L₀=1−2Q, P=(1−Q)(1−H), C₀=QH, D=L₀−C₀, u₀=(1−H)D/C₀. Then

    ρ≥P,   C≤C₀,    L−C≥D>0,    u≥u₀,    m=β−L≤H−L₀.

Put H₀=L₀/(1−Q)>.2012. By (P1),(P3),

    a ≥ 2−H₀−(3Q−1−m)/(2QH₀) =: a₀(m).

Indeed increase ρ to Q in d and decrease h to H₀, using the positive derivative in h. The slope of a₀ exceeds 5. On an interval M≤m≤N take b=a₀(M), f=N−D[b+5(N−M)]. Then F≤f by (P2) and 5D<1. Also J₁/F≥bD/f.

Let G_i(x)=Σ_{j=0}^{i−1}(i−j)(1−x)^j. In the remainder after 12, the atom of rank i for 4 is at most h(1−u)^(i−1). Move 4 forward to first place, a reversible operation for fixed i. The first i−1 letters after it must avoid successors of 4, which retain total chance at least u among those available just after 124. After 13 the first-rank mass for 4 is F. For rank i≥2 move 4 to immediately after 13. A following 2 has mass Ca, a letter in V is impossible, and the other possibilities have total mass ≤F−Ca−J₁≤F−aL. On the first path the corresponding hazard of a successor of 4 is at least u, and on the latter the V hazard alone is at least J₁/F, since none of these successors can be used in the next i−2 slots. Therefore, truncating both ranks at 7 as in Gu Step 9,

    (h₄−2)/s ≥ 2ρ[7−hG₆(u)]+7α−6F−(F−aL)G₅(J₁/F)−CaG₅(u).

Other prefixes make a nonnegative contribution. With B₀=G₅(bD/f) we obtain

    h₄−2 ≥ c[2P(7−H G₆(u₀))+7(Q−N)−(6+B₀)f+b(L₀B₀−C₀G₅(u₀))].

Both the coefficient of b and the bracket are positive. Here are the two substitutions. The first numerical column is rounded down, the next two up and the last down using the unrounded rational expressions.

| [M,N] | b | f | B₀ | h₄−2 lower bound |
|---|---|---|---|---|
| [Q−.3765,.095] | .31866 | .08670 | 13.727 | 2.74593 |
| [.095,.211−L₀] | .47225 | .09011 | 13.222 | 2.73362 |

This contradicts displacement. Thus .211<h<.29.

## Bounding ρ

If ρ≤R=.426, increase it to R at fixed α,h,a. Set C=Rh, L=1−Q−R, Z=2C(2−h)−Q+L and d=2−h−(Q−L−m)/(2C). Both L and d decrease, so m≥d(2L−C) and Q−m≥(1−Q)d remain true. Since m=2Cd−Z, we get Z≤(3C−2L)d and d≤(Q+Z)/(1−Q+2C). Using 3C−2L>.0097 yields

    (1−Q+2L−C)Z ≤ Q(3C−2L).

The left side minus the right is concave on [.211,.29]. Both factors on the left are positive there, the first decreasing affine and the second increasing concave. The two endpoint differences exceed .00113 and .02590 respectively. This proves ρ>.426.

In summary, every remaining two-member case has

    .339<α<.3765,   .426<ρ≤Q,   .211<h<.29,   a≥δ≥d>.36,    β>.179,

where the d bound follows by putting ρ=Q, β=.179 in (P1) and testing h=.211. We carry forward the exact symbolic constraints as well as these ranges.

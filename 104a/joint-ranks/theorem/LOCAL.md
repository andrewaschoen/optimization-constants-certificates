# Excluding the two-member case

Assume the setup proved in [PREFIX.md](PREFIX.md). Use [RANKS.md](RANKS.md) only under its stated hypotheses. We show no poset with this setup exists. Throughout, q=.3075, c=.6925, Q=123/277, absolute displacement is <.716, and the two gap lines are those of [GAPS.md](GAPS.md).

Let T₁₂=max(f(1),f(2)), T₁₂₃=max(T₁₂,f(3)), U=E T₁₂ and V₀=E T₁₂₃. These subscripts on T denote sets rather than a single label. For a label y the notation D_y continues to mean its entire strict predecessor set.

## 1. Elementary bounds and two counting tools

Since s≥c, ρ>.426 and s(1+ρ)≤1,

    s<.7013,  t≥r=sρ>.29,  ω=t−r≤q−c·.426<.0125,
    h₁≤1+t+ω/s≤1+q+Q−.426<1.326.

By (R1) and displacement, A<.078. By (P2), δ≤α/(1−Q)<.678, so w=1−h−δ>0. Thus W is nonempty and 5 exists. Apply the waiting line at 4 to the gap after 4, with w₄=h₄−h₁. We get

    h₅ > 5.362+4.35 A =: L.                                              (L1)

Indeed 4.43+.428+.164(4.43−1.326)=5.367056 and 1.164·5.4c>4.35. Hence 6 exists. Here L is a height bound, distinct from the prefix expression 1−Q−ρ.

When 2 starts and 1 is not second, the missing 1 has mean additional wait at most 1/s, giving an unconditional delay beyond rank 2 of at most ω/s. After 13 and 14, label 2 has chance at least C'/α and C/β respectively at each subsequent step until it occurs. Thus

    U ≤ 2+ω/s+s(α²/C'+β²/C) ≤ 2.75+2.25A =: U⁺ < 2.926.                (L2)

Here C'=α−F−A≥2α−Q−A since F≤Q−α. The fraction α²/(2α−Q−A) decreases in α on this range. Also β²/C≤β/ρ≤.235/.426 since h≥β. At A=0 use 2+Q−.426+.7013(.339²/(.678−Q)+.235/.426)<2.75. The increase per unit A is at most .7013·.339²/[.23395(.23395−.08)]<2.25.

For any i with D_i={1,3} put R=A/α. We have

    p_i≤R(h₃−1),      p_i≤R(1+A/C')(h₃−2+q),       C'/α>.69−R.          (L3)

Indeed π_i(13)≤R. In this notation π_i on a string means the first probability in the remainder. Also π_i(123)≤A(1−F/α)/C'=R(1+A/C'). To see this, exchange the last two entries of 132i, getting 13i2. The chance of 4 after 13i is at least F/α by BC152. At the actual ideal through 3, the factor inequality of BC152 relative to 13 has multiplier f(3)−1. Use this throughout for the first bound. For the second, use 123 when 2 is present, saving one unit in the multiplier. Thus the expected multiplier is h₃−2+Pr(3 before 2)≤h₃−2+q. The last comparison follows from 2−Q/.339>.69.

For any label i, summing the first k survival terms of the waiting time gives

    h_i ≥ E T_i+k−k(k−1)p_i/2.                                          (L4)

For any successor i of j, also h_i≥E S_j=2h_j−E T_j. A successor of 4 therefore has height >7.534. If D_i={2} then π_i({2})≤ω/t. By BC152 at the actual rank of 2, p_i≤h₂ω/t. Since 2.155≤h₂≤U⁺, (L4) gives h_i≥2.155+6−15·2.926·.0125/.29>6.26 and, with k=8,

    h_i≥h₂+8−28h₂·.0125/.29>7.39.

In particular neither 5 nor 6 has just 2 below it. The possibilities for D₅ are now {1,2}, {1,3}, {1,2,3}.

We will repeatedly use the nested inequalities (1) of STRUCTURE.md. If y=x+1 and D_y⊆D_x put H=h_x−E T_y>0. With κ=0, μ=μ_y and B=c²/2−q², they imply

    μ≥cH/q,        h_y≥h_x+.34625+.36H,                                  (L5)
    h_{y+1}≥h_x+.34625+.44+.653H      if μ≥5.

For the first height bound use H≤(q+q²)/b and B/(q+q²)>.36. For the second use the same calculation as (2) of STRUCTURE.md with .44 in place of .454.

## 2. Forcing W={5}

For any y∈W, w_y≥h_y−U⁺. If y≥8, the two gaps about y and the spacing before it imply

    .836h_{y+1}≥1.164[L+.83(y−6)]+.856−.328U⁺.

Indeed .836h_y≥h_{y−1}+.428−.164U⁺ and h_{y+1}≥1.164h_y+.428−.164U⁺. At y=8,A=0 the right side of the displayed bound exceeds .836·9.716 by .005032. The difference increases with A and y. The same argument permits y=n by using its dummy neighbor.

Suppose 7∈W. If {1,2}⊆D₆, (L5) gives

    h₇≥L+.83+.34625+.36(L+.83−U⁺)≥7.77737.

We have already excluded D₆={2}. If 6 has no predecessor 2, it cannot be a successor of 4. It cannot be above 5 either, since this would require D₅={1,3}, giving h₆≥2h₅−h₃≥L+1.66. Thus D₆={1,3}. By (L3),(L4) with k=6, A>α/15≥.0226, since otherwise h₆≥h₃+6−(h₃−1)=7. We also have

    h₆≥L+.428+.164(L−U⁺).

If D₅={1,2} use w₅ directly. Otherwise D₆⊆D₅ and (L5) gives h₆≥L+.34625+.36·1.66, stronger for A≤.078. The two gaps about 7 now give .836h₈≥1.164h₆+.856−.328U⁺>.836·8.716. The excess at A=.0226 is >.0124 and increases. This excludes 7.

Suppose 6∈W. If D₅ contains 2 then D₆⊆D₅. In (L5), H≥L−U⁺≥2.612 so μ₆>5. Thus h₇≥L+.34625+.44+.653(L−U⁺)≥7.853886, a contradiction even for a dummy top. We are left with D₅={1,3}, W={6}.

### A possible reversal of 5 and 6

For any singleton W={i} put z=π_i(123). Then w≤z≤1−g and

    Q≥2ρw+3C'z(2−g−z)≥C'z[2/(1−h)+3(2−g−z)].                           (L6)

Indeed i>4. The prefixes 12i and 21i already contribute mass 2ρw to i before 4. In each of 123,213,132 the two immediate probabilities are z,g. The chance of i beating 4 in this remainder is at least z+(1−g−z)z by BC152 after any other next letter. This proves the first inequality using q/s≤Q. For the second, exchange 123i to 12i3. The probability of 4 after 12i is at least h, giving δz≤w(1−h).

Apply (L6) with i=6. We have g<.30, δ=1−h−w>.71−w and w≤1−.211−.36=.429. The function z(2−g−z) increases up to 1−g. Hence

    Q≥.426 w[2+3(.71−w)(1.70−w)].

This cubic increases on [0,.429] by its quadratic derivative and exceeds .447 at .27. Thus w<.27, giving δ>.48 if h≤.25. For h≥.25 the d bound of PREFIX.md exceeds .55. Consequently

    U≤2+.0181+.7013[.3765²/.48+.574−.3765]/.426<2.84,

using ω/s≤Q−.426, α²/C'≤α²/(.48ρ), β²/C≤β/ρ and monotonicity in α. The two gaps about 6 give

    h₅ ≤ (.836·7.716−.856+.328·2.84)/1.164 <5.607.

Combining (L3) with insertion h₅−h₃≥(1+1/p₅)/2 yields

    R(1+A/C') ≥ 1/[(2h₅−1−2h₃)(h₃−2+q)] ≥ 2/(h₅−2.5+q)² >.1715.

The middle inequality is the arithmetic-geometric mean bound. But C'/α>.69−R, so R≤.137 would imply the upper bound .137·.69/.553<.171. Thus A>.137α. By (R1), h₄>4.64 and the next waiting gap gives h₅>4.64+.428+.164(4.64−1.326)>5.611, a contradiction.

Since W is nonempty and its only possible label is now 5, we have proved W={5}, D₅={1,2}. In particular ω=0, h₁=1+t≤1.3075 and s=1/(1+ρ).

## 3. The last available labels

The remaining two bounds of (R1) now give A<.085α and h₅>5.59. Let I={i≥4:D_i⊆{1,2,3}}. There is no i≤6 with D_i={1,3}. Indeed the second inequality in (L3) and (L4) give

    h_i ≥ h₃+6−15·(.085·.69/.605)(h₃−2+q)>6.773,

where the right side decreases in h₃ and h₃<3.716. This is the reason for the .085 split. The first successors of 4 and 5 have expected ranks above 7.534 and 2·5.59−2.926 respectively. Hence D₆={1,2,3}.

Now C'≥1.915α−Q. With ω=0, (L2) gives

    U≤2+.7013[.339²/(1.915·.339−Q)+.235/.426]<2.785.

Also V₀≤h₃+qα/C'<h₃+.509. Indeed if 3 precedes 2 then at every step after 3 up to and including 2 its hazard is at least C'/α. This event has probability at most q. A useful cancellation is

    h₅−h₃>1.942.

To see this, with b(x)=.428+.164(x−1.3075), the two gaps incident at 4 bound the left side below by b(h₄)+max(5.59−h₄,b(h₄)). The minimum occurs at the intersection and equals twice b((5.59−.428+.164·1.3075)/1.164)>1.942. Thus h₆−h₅>.428+.164(5.59−2.785)>.888, h₆>6.478 and H=h₆−V₀>2.321.

If 7∈I then D₇⊆D₆, so (L5) gives μ₇≥cH/q>5 and h₈≥h₆+.34625+.44+.653H>8.77. Therefore 7 is outside I and is a successor of 4, 5 or 6. In every case h₇>7.53, using 2h₆−V₀>h₆+2.321 for 6. For y≥8 in I we have E T_y≤V₀<4.225. Thus

    .836h_{y+1} ≥ 1.164[7.53+.83(y−8)]+.856−.328·4.225.

At 8 the right side exceeds .836·9.8, and its slope exceeds .836. Hence I={4,5,6}. In particular no label has predecessor set {1,3}, so A=0, since 13 followed by an outsider requires exactly that predecessor set.

Finally C'=α−F≥2α−Q>.23395 and (L2) at A=ω=0 gives U<2.733. Thus h₆−h₅>.896 and qα/C'<.446. Consequently H>1.942+.896−.446=2.392. The first probabilities after 123 sum to one. By BC152 at the random ideal through T₆ and BC63,

    π₆(123)≤p₆≤1/H.

Hence z=π₅(123)>1−.30−1/2.392>.281. Use (L6) again, now with i=5. The polynomial in z after substituting g=.30 and h=.209 increases on [0,1], so

    Q≥C'z[2/(1−h)+3(2−g−z)]
      >.23395·.281[2/.791+3(1.7−.281)]>.44607>Q.

This contradiction rules out the two-member case. Neither an asserted uniform slack at an unexamined optimizer nor any comparison of the balance of a conditional remainder with that of P is involved.

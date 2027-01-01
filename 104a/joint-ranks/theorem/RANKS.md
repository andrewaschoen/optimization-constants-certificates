# Rank inequalities in the two-member case

Assume precisely the setup and restrictions proved in [PREFIX.md](PREFIX.md), including q=.3075. We show

    h₄>4.43+5.4sA,          g<.30,        h₄>4.64 if A≥.137α,
    h₅>5.59,                h₅>5.72 if A≥.085α.                          (R1)

The two h₅ conclusions require W={5}, D₅={1,2}. There is no singleton assumption on W in the first line. We derive the inequalities, then reduce each to fixed rational endpoint substitutions reproduced in `rank_endpoints.py`.

## 1. Counting the fourth rank

Retain L=1−Q−ρ, m=Q−α, C=ρh, C'=ρδ, v=1−a−u, A=α−C'−F, B=β−C−F. Put T=2L−C, e=m−aT≥0 and j=J₁=mass(14V3). Here j denotes a mass, since the two labels in question are already fixed as 3 and 4. Then

    j≥a(L−C),     aL≤F≤m−a(L−C),    F−aL≤e.

First count at least one step after 12,21,13 towards the rank of 4. Then use the following three disjoint classes.

* On the three prefixes 123,213,132 of mass C' each, the i-th subsequent rank atom of 4, times each prefix mass, is at most Ca(1−u)^(i−1). Move 4 to the first place in that remainder. The resulting first mass is C'g=Ca, and every one of the next i−1 positions must avoid the successors of 4 already available after 124. Their total chance remains at least u by BC152.
* On 12W and 21W, each of mass ρw, the analogous bound per initial order is Cv(1−u)^(i−1). Move 4 immediately after 12 or 21. The following member of W has total mass Cv with that prefix, and the next i−1 positions again avoid those successors. The element in W remains identifiable in the image.
* On 13 followed by an outsider, of mass A, move 4 to immediately after 13. The following element is outside {2}∪V, since available before 4. The image mass is at most F−Ca−j≤e. For each fixed subsequent rank the map is injective, so each rank atom times this prefix mass is at most e.

Truncate the subsequent ranks at 4,6,b respectively, b=5 or 6. Explicitly N≥k−Σ_{i<k}(k−i)1{N=i} for any positive integer rank N. Using G_i from PREFIX.md we obtain

    (h₄−2)/s ≥ 2ρ+α+12C'−3CaG₃(u)+12ρw−2CvG₅(u)+bA−b(b−1)e/2.

Since w=1−h−δ the two 12 coefficients cancel C'. Also G₆=6+(1−u)G₅. Mix b=5 and 6 with weights .6,.4 to get

    (h₄−2)/s ≥ 2ρ[7−hG₆(u)]+α+CaK(u)+5.4A−12e,
    K=2G₅−3G₃.                                                          (R2)

## 2. A simultaneous truncation of the fourth and fifth ranks

For this section assume W={5}, D₅={1,2}. No label has predecessor set {2}, so 2 first forces 1 next. Thus ω=0 and s=1/(1+ρ). After 124, v is the first probability of 5. Write m₅=π₅({1,2,3,4})≥v by BC152. Put D'=f(5)−f(4), p=Pr(D'<0)≤q, b_i=Pr(D'=i). The pair is incomparable, p≥b₁>0.

Count E min(f(4),f(5)+3) using the three classes in §1. On the first, f(5)≥4 so the subsequent rank can still be truncated at 4. On the second, f(5)=3, so truncate at 3. On the third count just one further step. Hence

    E min(f(4),f(5)+3) ≥ H :=
    2+s[2ρ+α+3(4C'−CaG₃(u))+2(3ρw−CvG₂(u))+A].

The exact identity

    h₅ = E min(f(4),f(5)+3) + E(D')₊ − E min((−D')₊,3)

keeps the negative tail from being charged twice. The last expectation is at most p[1+(1−b₁/p)+(1−b₁/p)²] by the negative tails of FOUNDATIONS.md. Bound the positive moment below by 5(1−p)−4b₁−3b₂−2b₃−b₄. For any upper bounds L₁,L₂,L₃₄ on b₁,b₂,2b₃+b₄, respectively, this gives

    h₅ ≥ H+5−8q−L₁−L₁²/q−3L₂−L₃₄.                                      (R3)

Indeed the negative moment bound plus 4b₁ is 3p+b₁+b₁²/p, increasing in p for p≥b₁, and the final subtracted expression increases in b₁.

### Counting image deficits

Let P=β+C, K₅=Cv, J=Ca m₅ and U=Cu. We use

    L₁/s  = P−B−2U−j−3aU,
    L₂/s  = P−K₅−B−2aU−j,
    L₃₄/s = 3P−6K₅−5J−B−j−U.                                           (R4)

For each fixed positive gap i move 4 to its first legal position, immediately after 1. This map is injective because f(5) is unchanged and f(5)−i recovers the original position of 4. Every image begins with 14 or 214, of total mass P. Let d be the image gap and r the number of intervening entries before reaching 5 or the first successor of 4, whichever occurs earlier. Moving 4 back requires

    0≤d−i≤r.                                                             (R5)

For clarity, the following counts subtract only disjoint families within each line of (R4). Letters described as successors mean strict successors of 4.

* Gap 1. A prefix 14V has r=0 with 2 still required before 5. Also 143V has r=1 and still requires 2, and has mass j by exchanging 3 with the V letter. A successor immediately after 214 or 142 excludes gap 1, contributing 2U. A successor immediately after 2143,1423,1432 excludes it as well, of total mass at least 3aU by BC152. These give the first line.
* Gap 2. The prefix 2145 has d=1 and mass K₅. The families 14V and 143V are impossible by (R5), of masses B and j. After 214 or 142 a successor followed by 3 contributes ≥aU in each case. Indeed the available 3 retains chance ≥a. The image has r=0,d≥3 or r=1,d≥4 respectively. This gives the second line.
* Weighted gaps 3 and 4. Allow weight 3 for each image, comprising 2 for gap 3 and 1 for gap 4. Each of 2145,1425 has d≤2, giving combined deficit 6K₅. The prefixes 21435,14235,14325 have masses J each and gaps 2,3,3, hence total deficit 5J. On 14V only one gap is possible, so the deficit is at least one, and at least two on the part 14V3 where d≥4. These give B+j. Finally 214 followed by a successor has r=0 and gives deficit at least one, contributing U. This proves the last line.

In the last line weaken J to Cav. Define

    Φ(a,u)=−15−16a−5a²+(2+14a)u−(2+3a)u²,
    E=10ρ+4Q−4m−2+5ρδ−6F+CΦ(a,u)+5j,
    D=2C+F−j−(2+3a)Cu.

Then (R3) becomes

    h₅ ≥ 7−8q+s(E−sD²/q).                                               (R6)

To check, L₁=sD and the next two mass bounds become 2C+F−Cv−2Cau−j and 6C+3F+2B−6Cv−5Cav−j−Cu. Insert G₃=6−4u+u², G₂=3−u, v=1−a−u, A=α−ρδ−F and B=β−C−F. The coefficient of ρδ after collecting is +5, and D≥0 because it bounds b₁/s.

## 3. Upper endpoints for a

For a condition A≥(1−k)α, take k=1,.863 or .915 as appropriate. Then kα≥ρδ+F≥ρd+aL. Increase ρ to Q at fixed h,m,a. Here L and T decrease, and

    d=2−h−(Q−L−m)/(2C),     d_ρ=−(1+m−2Q)/(2hρ²),
    (ρd)_ρ=2−h−1/(2h)<0.

Therefore the last constraint and m≥aT are preserved. With L₀=1−2Q, C₀=Qh, T₀=2L₀−C₀, Z=2C₀(2−h)−Q+L₀, we have 2C₀d=m+Z after the change. Substituting m≥aT₀ gives

    a ≤ f_k(h)=[2khQ−Z]/[(1+2kh)T₀+2hL₀].                              (R7)

This decreases on [.211,.29] for each k. The numerator is in (0,.185), its derivative <−.37. The denominator exceeds .20, its derivative lies in (−.29,0). These facts follow by testing the affine derivatives at the endpoints and using monotonicity, and suffice by the quotient rule. Also Z>.0031 since Z increases.

From δ≥a+U_*−h in PREFIX.md and kα≥ρδ+aL obtain a(kT+1−Q)≤kQ+ρ(h−U_*). Since ρ(h−U_*)=ρ−(1−h)L/h increases with ρ and h and T decreases, we also have the increasing cap

    a ≤ g_k(h)=[kQ+Q(h−U₀)]/[kT₀+1−Q],     U₀=(1−h)(L₀−C₀)/C₀.         (R8)

On a row [l,r] take any a cap ≥min(f_k(l),g_k(r)). All the indicated caps are below .8. Relaxing to one of them need not leave a realizable poset.

## 4. Monotone relaxations for h₄

Hold the charge 5.4A at its original value in (R2). Write t=1−u. Then

    K=1+2t+3t²+4t³+2t⁴,
    Λ=−2G₆'(u)+aK'(u)
      =10+16t+18t²+16t³+10t⁴−a(2+6t+12t²+8t³).

For a≤.8, u≤.29, Λ>26.56 by the positive coefficients and t≥.71. For u≤.225 it exceeds 30.20. On a row [l,r] let λ=.9 if r≤.225, otherwise λ=1. Decrease u to

    u'=λ(h+d−a)+(1−λ)(1−r)(L₀−Qr)/(Qr).

This is a valid lower bound since the last term's factor before weighting is the minimum U_* on that row, attained at ρ=Q,h=r. Next decrease m to aT at fixed ρ,h,a. The derivative of the right side of (R2) after substituting u' is λΛ/2−13>0. Indeed u' only decreases. The .9 mixture retains part of the low-h hazard when the crude h+d−a bound is weak.

Next increase ρ to Q while keeping m=aT. This time

    C u'_ρ = −λ[(1−2Q+m)/(2ρ)+a(2+h)/2] < −.47

using a>.36. The derivative of the right side of (R2) other than the fixed A term is

    14+a(2+h)+h[−2G₆(u')+aK(u')]+CΛu'_ρ < 0.

The bracket is below −21 from t≥.71 and a≤.8. Finally increase a to its cap. Put R=T₀/(2C₀), with .36<R<.70. Now u'_a=λ(R−1), so the derivative is

    −T₀+C₀[K+λ(R−1)Λ]<0.

For this sign use Λ≥3.6K. Indeed the difference is at least 4.8+4t−2.4t²−4.8t³+2.8t⁴>0 for .71≤t≤1.03, even bounding the terms separately. At ρ=Q,m=aT₀ we have h+d−a=2−1.5a−(Q−L₀−2aL₀)/(2Qh)>−.02 by a=.8,h=.211. The constant used for mixing is positive when λ=.9. Hence t≤1.03 throughout the last change. Thus K<13 and [1−.9·.30·3.6]K<.364<2R. Along all relaxations, u' decreases from at most h.

At a fixed cap, t=1−u' is a constant plus a positive multiple of 1/h, positive on the full row. For instance h+d−a<1 for the displayed caps by a≥.55,h≤.29. Each h t^i is convex by the perspective of the power function on nonnegative arguments. The coefficients of 2G₆−aK are positive. The remaining terms are affine, so the lower bound is concave in h. This proves that the two rational endpoints suffice. Only the attainable starting point required u≤h. Finally use s≥c on the resulting positive bound, retaining 5.4sA in the ordinary case or using 5.4c·.137·.339 in the special case.

For g=ha/δ, lower δ to d, increase ρ to Q at fixed m, then lower m to aT₀. The final d stays positive by Z>0. This gives

    g≤ 2C₀h a/[Z+T₀a].

This ratio increases in a. For any positive upper target on g, clearing the denominator yields a concave quadratic to test for nonnegativity in h. Thus the same endpoint procedure applies.

## 5. Monotone relaxations for h₅

In (R6) substitute in order

    F=m−a(L−C),      j=a(L−C),      δ=d,      u=h+d−a.                  (R9)

Increasing F and lowering j raise nonnegative D and lower E. Lowering δ lowers E. Lowering u raises D and lowers E since Φ_u≥.84+12.26a for u≤.29. Negative intermediate u is allowed. No mixture is needed here.

Raise ρ to Q at fixed h,a,m. Along this path T decreases, d decreases and u≤h. The lower bound d≥2−h−(Q−.179)/(2Qh)>.36 is valid on this path, and exceeds .48 for h≥.233. Use a≥d. For either target H=5.59 or 5.72 the quantity to make positive is

    Y=E−sD²/q−(H−7+8q)/s,       s=1/(1+ρ).

After (R9),

    E_ρ=10+5(2−h−1/(2h))−11a(1+h)+hΦ+CΦ_u d_ρ < 0.

Indeed Φ≤−19 on a≥.36,u≤.29 since it increases in u and decreases in a. For h≤.233 use 10+5(2−.233−1/.466)−11·.36·1.211−19·.211<0. For h≥.233 use 10−11·.48·1.233−19·.233<0. Meanwhile D=[2−(2+3a)u]C+m−2a(L−C) increases, since u decreases and the bracket is positive. We have 0<D<.70. For the lower bound use m−2a(L−C)≥aC. For the upper use C<.129,m<.106,L>.1119,u≥.211+.36−1=−.429 and a≤1. Thus

    Y_ρ ≤ E_ρ+s²D²/q−(H−7+8q)<0

since s<.702 and H−7+8q≥1.05. This proves the relaxation.

Lower m to aT₀ at ρ=Q. Now E_m=−10+5/(2h)+Φ_u/2>0, D_m=−3a/2<0, and D>0 still follows from m≥aT₀. The new u decreases, preserving the derivative signs. Finally increase a to its cap. With m=aT₀, d_a=R and u_a=R−1,

    E_a = (5/(2h)−4)T₀−L₀−5C₀+C₀[Φ_a+(R−1)Φ_u] < 0,
    D_a = C₀[1−3u+(2+3a)(1−R)] > 0.

For the first sign T₀<.131,C₀>.093,L₀>.1119, Φ_a=−16−10a+14u−3u²<−15. Hence even (5/.422−4)·.131−.1119−20·.093 is negative. Both signs persist as a increases.

At a fixed cap a, with K₀=(Q−L₀−2aL₀)/(2Q)>0 we have

    d=2−h−a/2−K₀/h,        u=2−3a/2−K₀/h.

Thus Qd is concave, C₀u affine, C₀u² convex and D affine in h. All other terms in E are affine apart from the displayed concave terms. Hence the final lower bound is concave, and two endpoint evaluations suffice.

## 6. Fixed rational substitutions

In this table the ordinary cap uses k=1, the special cap k=.863. The first h₄ column excludes the extra 5.4sA. The special h₄ column includes 5.4c·.137·.339. The h₅ and g columns use the ordinary cap with no mixing in (R9) or g. Height bounds are rounded down and g up.

| h interval | cap | special cap | h₄ | h₅ | special h₄ | g |
|---|---|---|---|---|---|---|
| .211–.215 | .7007 | .6279 | 4.4515 | 5.7536 | 4.6417 | .2939 |
| .215–.220 | .7203 | .6476 | 4.4494 | 5.7175 | 4.6435 | .2924 |
| .220–.225 | .7393 | .6665 | 4.4458 | 5.6768 | 4.6446 | .2919 |
| .225–.230 | .7577 | .6740 | 4.4312 | 5.6319 | 4.6487 | .2927 |
| .230–.240 | .7631 | .6631 | 4.4364 | 5.5961 | 4.6694 | .2947 |
| .240–.250 | .7487 | .6420 | 4.4571 | 5.5998 | 4.7077 | .2950 |
| .250–.260 | .7355 | .6218 | 4.4741 | 5.6004 | 4.7423 | .2957 |
| .260–.270 | .7234 | .6024 | 4.4868 | 5.5977 | 4.7732 | .2967 |
| .270–.280 | .7125 | .5839 | 4.4940 | 5.5912 | 4.8007 | .2981 |
| .280–.285 | .7027 | .5662 | 4.5018 | 5.5993 | 4.8251 | .2977 |
| .285–.290 | .6982 | .5576 | 4.5035 | 5.5932 | 4.8361 | .2987 |

For A≥.085α take k=.915 and use only (R6).

| h interval | cap | h₅ lower |
|---|---|---|
| .211–.225 | .6946 | 5.7589 |
| .225–.230 | .7115 | 5.7222 |
| .230–.240 | .7019 | 5.7254 |
| .240–.260 | .6834 | 5.7233 |
| .260–.280 | .6494 | 5.7516 |
| .280–.290 | .6191 | 5.7981 |

All caps are strictly above the smaller endpoint formula (R7),(R8), by more than 5·10⁻⁷ even in the closest row. All checks use the same rational q=123/400. This proves (R1).

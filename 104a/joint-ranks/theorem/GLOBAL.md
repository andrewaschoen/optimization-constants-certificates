# An analytic displacement bound at q = 123/400

## Result

For every finite poset satisfying the contrary hypothesis δ(P)≤q=.3075, label elements by increasing expected rank h_i. Then

    max_i |i−h_i| < .716.                                               (1)

This is an implication, independent of any reported rational certificate. The literature inputs are listed in [the source audit](../SOURCES.md). Use the spacing >.83 and rank injection proved in [FOUNDATIONS.md](FOUNDATIONS.md) and the all-gap .428 line proved in [GAPS.md](GAPS.md) before any use of displacement. The elementary counting and stopping identities are Gu's, with details below. All decimals are rational. The only numerical checks are fixed endpoints or polynomial coefficients. They are reproduced by `python3 -B -I -S global_endpoints.py`, with lower bounds printed as floors in millionths.

Let D=.83, X=1−D=.17, c=1−q=.6925, τ=.322. For an incident pair in height order put d=h_b−h_a=D+e and w=max(w_a,w_b). For incomparable pairs use Δ=f(b)−f(a), p=Pr(Δ<0), ℓ=p/Pr(Δ=1), R=1+1/ℓ and

    L_k=k−qℓR^k,   C_k=qℓ−c+kq/ℓ−L_k,   H_k=C_k−qℓ+(k−1)q/ℓ².

We have d≥L_k for all positive integers k and d≥.48+.17ℓ by (F1) and the crossing argument in FOUNDATIONS.md. For d≤1 we have ℓ<2.3 since L₄>1 on [2.3,3.1] by concavity and endpoint evaluation, and the linear bound suffices thereafter.

## 1. Waiting time

We need the following two lines, including at comparable and dummy pairs where w≤d.

    w−d ≤ 1.56+4.92e          if e≤.51,
    w−d ≤ 1.622+5.10e         for all e≥0.                             (2)

The second follows from d≥.428+.164w. For the first, d≤1.34 implies ℓ<5.1. The new discrete injection of (F2) uses R(2)=1,R(1)=2,R(i)=4i−8 for i≥3 as ranks, extending injectively to negative integers in order of the free ranks. Here the rank map and the scalar ratio R above have separate meanings. The two atom bounds in (F3) give, for r=1−1/ℓ,

    w−d ≤ 3d−8c+b₂^+ + q[5(ℓ+1/ℓ)+3+r⁴/(1−r³)],                      (3)

where b₂^+=c/2 or q(ℓ+1)/ℓ². Indeed before increasing p to q insert (1−p)/2 or p(ℓ+1)/ℓ² as the bound on b₂. The resulting coefficients of p are positive.

On [1,1.5] take b₂^+=c/2. The right side minus the desired line increases with ℓ and decreases with d, so use ℓ=1.5,d=.83. Slack exceeds .00605. On [1.5,1.7] use the second b₂^+ and put d=L₃ in this difference. The difference is convex. In fact −L₃ is convex, and r⁴/(1−r³)=Σ_{i≥0}r^(4+3i) is convex because (1−1/ℓ)^k has second derivative of the sign of k+1−2ℓ for k≥4 here. The endpoint slacks exceed .07704 and .01789. The first cap alone would give negative slack below −.0375 at the second endpoint. This replacement is material to the present proof.

For ℓ≥1.7 put η=1/5.92, θ=1−η, r₀=log R, j=ceil(1/r₀), z=j−1/r₀ and v=(ℓ+1)(1−R^(−z)). Equations (G2),(G3) in GAPS.md apply. Here q exp(1)>θ, so we **retain** the extra error. In detail, G=R^j[ℓ+.5−v+v²/(2(ℓ+1))] satisfies G/exp(1)=ℓ+.5−v(1−v)/(2(ℓ+1−v))≤ℓ+.5. Thus

    d−ηw ≥ 1/r₀−ℓ −η(.5−q/θ) − (q·2.71829/θ−1)(ℓ+.5) − err.          (4)

The exact signed interpolation term before the error estimate is z−.5−sinh(r₀(z−.5))/(2sinh(r₀/2)). For 1.7≤ℓ≤2, j=3 and z≥.5 by 2<1/log(27/17) and 1/log(3/2)<2.5. Convexity of sinh on the positive axis gives err=0. For 2≤ℓ≤5.1 take err=.00134 by Gu's power series estimate, using log(3/2)<.40547 and (.385/2)(.40547/2)²/(6·.993)<.00134.

On each interval (4) is concave in ℓ. Indeed 1/log(1+1/ℓ)=∫₀¹ ℓ^{1−t}(ℓ+1)^t dt is an integral of concave functions, as is also seen by two differentiations. Using the rational log upper bounds of GAPS.md, the four endpoint values exceed .42693,.42992,.42858,.42949 respectively. These all exceed D−η(D+1.56)<.42629, as needed. This proves (2).

## 2. Counting and stopping

Take a maximal positive displacement M=m−h_m, passing to the dual if necessary, and suppose M≥.716. This maximum is taken over both signs. We have m≥6 by h_m≥1+D(m−1). Define

    t_i=h_m−h_{m−i},  d_i=t_i−t_{i−1}=D+e_i,  E_i=Σ_{r=1}^i e_r,  h₀=0.

Then 0≤E_i≤iX for 1≤i≤m because t_i=i+(m−i−h_{m−i})−M≤i, and every e_i≥0. Write x=e₁,y=e₂,z=e₃. In the ideal I of the first m labels, λ_i is the probability that m−i is last in a uniform extension of I. In an actual random extension let J_k be its first k labels as a set and ρ_J(a) the last probability of a in the uniform extension of J, zero for an absent or nonmaximal element. Put

    Γ_i=Σ_{k=1}^n E min(λ_i,ρ_{J_k}(m−i)),    F_i=Γ_i−λ_i(t_i+τ),   0≤i<m.

Define F_i=0 for i≥m. Gu's counting identity, or the following inequality, suffices:

    M≤B_*+Σ_{i≥2} F_i,     B_*=τ+F₀−1+F₁,     Γ_i≤min(1,λ_i w_{m−i}).   (5)

To see the slack sign, for each J take A to be those maximal elements in I that are in J with λ(a)>ρ_J(a). Their total last probability in I∩J is at least λ(A) by successive applications of BC81 in I. The same deletion from J bounds the last probability in I∩J of its complement there below by ρ_J((I∩J)∖A). Hence Σ_{a∈A}(λ(a)−ρ_J(a))≤ρ_J(J∖I); the empty intersection is immediate. Sum in expectation over k. The right side sums to n−m, and the left to Σ_i λ_i(n+1−h_{m−i})−Σ_i Γ_i. This proves (5). The two bounds for Γ use the uniform prefix conditional on the suffix, and E(S_a−f(a))=w_a for the first successor rank S_a (or n+1 if none), by uniform insertion.

For i≥1 with λ_i>0, let a=m−i,b=a+1. These are incomparable by maximality and height order. Let B=(f(b)−S_a)₊, d=d_i and set

    C=qℓ−E B,   U=w_a−d,   R_i=t_{i−1}+τ.

Splitting Γ_i at f(b) as in Gu's stopping lemma gives the three inequalities

    F_i ≤ λ_i(U−R_i),     F_i ≤ p+λ_i(C−R_i),
    F_i ≤ p+q/ℓ+λ_i(qℓ−c−R_i−Pr(B>1)).                               (6)

Indeed k≥f(b) contributes at most p by using ρ, and the earlier k contribute at most λ_i E(Δ₊−B). This gives the second inequality with E(−Δ)₊≤pℓ. For the third, single out k=f(b)−1 at cost b₁≤q/ℓ using ρ. The remaining count is (Δ−1)₊−(B−1)₊. The first inequality follows from (5).

Uniform insertion of a gives

    C≤d+C_k+ν(d+H_k),         −Pr(B>1)≤d+H_k                           (7)

for each k≥1 and 0≤ν≤1. In the erased list, the positive differences form an interval beginning at B+1 when nonempty. Thus Pr(0<Δ≤k,B=0)≤k b₁ and Pr(2≤Δ≤k,B≤1)≤(k−1)b₂. Subtract these from the bounds Pr(Δ≥1)≥c and Pr(Δ≥2)≥1−qR, respectively, and subtract Pr(Δ>k)≤d−L_k in both. This gives the two lower bounds for Pr(B≥1) and Pr(B≥2) of Gu's lemma and proves (7).

We will use

    C≤max(.318+e,.096+2e)   for e≤.51,
    C≤.35+1.5e             for e≤1.19.                                (8)

For ℓ∈[1,1.6],[1.6,2.1] respectively take k=2,3. Convexity and the endpoints give C_k<−.512. Otherwise use the following consecutive intervals. The entries on each interval are checked at both ends by convexity, since C_k,H_k have nonnegative nonconstant coefficients in their Laurent expansions.

    endpoints    2.1, 2.48, 3.35, 4.15, 4.9, 5.75, 6.6, 7.36, 8.1, 9, 9.6
    k                3     4     5    6     7    8    9    10   11   12
    C_k+H_k < −1.564 for k=3,…,7,       C_k+H_k/2 < −.895 for all ten.

The linear ℓ bound gives ℓ<5.1 for e≤.51 and ℓ<9.6 for e≤1.19. Apply (7) with ν=0 for the two short-ℓ intervals, ν=1 or 1/2 on the others. Since d≥.83, d−.512≤1.5d−.895. This proves (8).

## 3. A single line for the first two terms

We claim

    B_* ≤ .420+.620x.                                                  (9)

If λ₁=0 then B_*≤τ. Otherwise use (6) at i=1, λ=λ₁, d=.83+x≤1, ℓ<2.3. The opposite split, applied to Γ₀ at f(a), gives Γ₀≤1−p+λ₀pℓ. Indeed after a use ρ for a total at most 1−p; before a the count is bounded by (−Δ)₊. If pℓ≤τ then F₀≤1−p and B_*≤τ+λ(C−τ)≤τ+x by (8) since 0≤x≤.17. This suffices.

If pℓ>τ, intersect F₀≤1−λ₀τ and F₀≤1−p+λ₀(pℓ−τ) at λ₀=1/ℓ. Thus B_*≤τ(1−1/ℓ)+F₁. We need

    F₁−q ≤ M₁(d,ℓ):=.62d−.7241+.322/ℓ.

First M₁>0. In the following rows use the lower bound on d indicated. After multiplying by ℓ the right side is concave in ℓ, since ℓ L_k is concave. Endpoint lower bounds for M₁ itself are listed.

| ℓ interval | d lower | left | right |
|---|---|---|---|
| [1,1.5] | .83 | .11249 | .00516 |
| [1.5,2.09] | L₃ | .02660 | .00225 |
| [2.09,2.3] | L₄ | .00611 | .03762 |

Fix k and ν∈{0,1} from the next table, and put S=d+C_k−τ+ν(d+H_k). Equations (6),(7) give

    F₁−q ≤ min(λS, q/ℓ−λ[c+τ−qℓ−ν(d+H_k)]).

The bracket is positive for ν=0, and for ν=1 use qℓ+H₃<−.36 on [1.85,2.3] by convexity. If S≤0 we are done. Otherwise the intersection parameter is

    λ_* = (q/ℓ)/(d+C_k+c−qℓ) = (q/ℓ)/(d−L_k+kq/ℓ) ≤ 1/k.              (10)

The same ν term cancels from both lines. Hence it suffices to check M₁−S/k≥0. The coefficient of d is .62−(1+ν)/k, so use the indicated lower or upper bound according to its sign. Again the product with ℓ is concave on each row, giving the four checks below.

| ℓ interval | k | ν | substitute for d | left slack > | right slack > |
|---|---|---|---|---|---|
| [1,1.5] | 2 | 0 | .83 | .12849 | .02116 |
| [1.5,1.6] | 2 | 0 | L₃ | .02531 | .00327 |
| [1.6,1.85] | 3 | 0 | L₃ | .01019 | .00275 |
| [1.85,2.3] | 3 | 1 | 1 | .00375 | .00369 |

This proves (9), without a mesh in either d or ℓ.

## 4. Contributions from i≥4

For any valid upper bounds U≤u,C≤v<R_i, (6) gives

    (F_i)₊≤ q(u−R_i)₊/(u−v)      if u>R_i, and zero otherwise.         (11)

It follows by intersecting the two lines, and increases in u,v in the positive range. In particular there is no problematic division at u=v. Also λ_i=0 always means F_i=0.

Use the all-gap line of (2) on both incident gaps, subtracting d_i. Hence

    U≤1.622+5.10 min(e_i,e_{i+1}) ≤ 1.622+2.55[(i+1)X−E_{i−1}].

For i≥8 the difference of this upper bound and R_i is negative, by testing i=8 and 2.55X<D. For i≤7, e_i≤iX≤1.19, so C≤.35+1.5e_i<R_i when i≥4. The last comparison holds at 4 and increases in slack. With u=1.622+5.10 e_i, v=.35+1.5e_i, (11) gives (F_i)₊≤.32 e_i since

    .32·3.60 e² + (.32·1.272−5.10q)e + q(3D+τ−1.622)

is positive for all real e, with 4AC−B²>.3377 in descending coefficient order.

If j≥4 is the last positive index, apply (11) to the averaged u and v=.35+1.5(jX−E) where E=E_{j−1}. At j=4 the resulting positive fraction is

    q(.9775−3.55E)/(2.4195−1.05E).

For larger j its numerator decreases and its denominator increases at fixed E, by the preceding slopes. Positivity thus gives E<.276. The fraction is at most .513(.276−E) since q·3.55/(2.4195−1.05·.276)<.513. Summing .32e_i up to j−1 gives

    Σ_{i≥4}(F_i)₊ ≤ .513(.276−E₃)₊.                                   (12)

This includes a missing positive index.

## 5. Absorbing the tail and the common tangent

Put E=x+y, z₀=(.68−E)/2. We have 0≤E≤.34, z≤.51, z+e₄≤.68−E. For v∈[0,.51] write

    u(v)=1.56+4.92v,         C⁺(v)=max(.318+v,.096+2v),
    u(v)−C⁺(v)=min(A+Gv),    (A,G)∈{(1.242,3.92),(1.464,2.92)}.

Both C⁺(y)<R₂=1.152+x and C⁺(z)<R₃=1.982+E. We claim

    Σ_{i≥3}(F_i)₊ ≤ (.170−.451E)₊.                                     (13)

For z≤z₀ and a positive possible contribution from 3, the bound in (11) is

    f(z)=q(4.92z−.422−E)/(u(z)−C⁺(z)).

Where positive on [0,z₀], its derivative exceeds .42. On either arm this follows from q[4.92A+G(.422+E)]/(A+Gz)², evaluated below at E=0 and with z=.222 or .34 respectively. These give >.53517 and >.42973. The arms agree at .222. For z≥z₀ use the adjacent allowance U≤u(z₀)−6.92(z−z₀), since e₄≤z₀ and e₄≤2z₀−z. Then (11) is nonincreasing on the positive range. Indeed 6.92(R₃−C⁺(z))≥6.92(1.982−1.116)>2(1.56+4.92·.34−1.982), which dominates the effect of the C⁺ slope. Hence the upper bound at z₀ suffices in this range.

Whenever (12) is positive, z<.276−E<z₀. In that case

    .513(.276−E−z) ≤ .513(.276/.34)(z₀−z) < .42(z₀−z).

Thus if F₃>0, the sum in (13) is at most f(z₀) by the derivative bound, with the same conclusion for z≥z₀ by the preceding paragraph. If F₃≤0, (12) is itself at most (.170−.451E)₊. These comparisons include x,y,z at the ends of their allowed ranges.

It remains to majorize f(z₀) in its positive range. On each arm it suffices that

    (.170−.451E)(A+.34G−GE/2) − q(1.2508−3.46E) > 0.

Both quadratics have positive leading coefficient, and their 4AC−B² values exceed .00241,.00158 respectively. This proves (13).

## 6. The last two variables

In (13) the tangent is positive throughout E≤.34 (its value at .34 is .01666). Thus (9), (11), (13) give the simple sufficient check for each arm,

    [.716−.420−.620x−.170+.451(x+y)](A+Gy) − q(.408−x+4.92y)>0.          (14)

Here U₂≤u(y) and u(y)>R₂. This is affine in x for fixed y, so take x=0,.17. The resulting quadratics in y have positive leading coefficients and 4AC−B² greater than .00891,.01021 for the first arm and .07586,.04130 for the second. If discarding the tangent term altogether, there is also a direct check at y=.34−x since the F₂ bound increases in y. In that check the polynomials (.0852+.62y)(A+Gy)−q(.068+5.92y) have 4AC−B²>.3110. This last check is redundant.

Thus (5) gives M<.716, a contradiction. No old step bound, accepted box, interpolated numerical supremum, implicit uniform slack or unbounded extension of a finite-range estimate is required.

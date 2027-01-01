# Discrete waiting-time bounds for 104a

## Result 1. Integer ranking of legal slots

Use Gu's height order under the contrary hypothesis that every pair has minority probability at most q < 1/e. For an incomparable ordered pair x,y write D=f(y)−f(x), p=Pr(D<0), b_i=Pr(D=i), d=ED, ℓ=p/b₁ and r=1−1/ℓ. The orientation has p≤q. Write w=max(w_x,w_y) with w_x the expected rank minus last-predecessor rank. Here and below all terminating decimals are rationals.

For **any injection** R from the nonzero integers into the positive integers,

    w ≤ E R(D).                                                        (1)

Erase either endpoint in a uniformly random extension. Conditional on the erased list, its J legal slots are equiprobable and realize J distinct nonzero differences. The mean of J distinct positive integers is at least (J+1)/2, the conditional mean waiting time of the erased endpoint. Average, and then use both endpoints. Equality requires exactly the first J ranks in every erased list of the maximizing endpoint. There is no smoothing loss. For comparable pairs and dummy endpoints use w≤d instead.

We will also use Pr(D≤−i) ≤ p r^(i−1) for i≥1. Interchange gives b₋₁=b₁>0. The sequence b₋ᵢ is log-concave by Kahn–Saks on the reversed pair and has no internal zeros by connectivity of extensions imposing y before x. Thus the tail divided by the first atom of that tail is weakly decreasing, by summing products of successive ratios. The successive tail ratios are at most r. This includes r=0, where no more terms occur. In particular E(−D)₊ ≤ pℓ.

## Result 2. An explicit replacement for row 11

Choose R(2)=1, R(1)=2, R(i)=4i−8 for i≥3. Assign the unused ranks in order to −1,−2,…, so R(−i)=i+3+floor((i−2)/3), with values 3,5,6,7,9,… . For positive differences

    E[R(D) 1_{D>0}] = 4 E D₊ − 8(1−p) + 6 b₁ + b₂.

On the negative side the floor correction has expectation at most −b₁+p r⁴/(1−r³), from the thresholds 5,8,11,… . Since b₂≤(1−p)/2 by the adjacent-interchange argument of Bai–Chan Lemma 6.6, (1) gives

    w−d ≤ 3d − (15/2)(1−p) + p [5(ℓ+1/ℓ)+3+r⁴/(1−r³)].               (2)

This increases in d,p and is nondecreasing for ℓ≥1. In Coleman's row 11, q=1921/6250, d≤.80952+.055=.86452. At ℓ=3/2 the lower bound L₃=3−qℓ(1+1/ℓ)³ exceeds .86452 by 233/225000. It increases up to ℓ=2. For ℓ≥2 the increasing envelope max_j L_j has value at least L₃(2) at its left end **only if monotonicity is shown**. Instead use concavity of L₃ on [2,5/2], testing its endpoints, and Gu's linear envelope .48+.179ℓ for ℓ≥5/2 (Coleman section 3), whose margin there is at least 3149/50000. Thus ℓ<3/2 and

    w−d < 537717/325000 = 1.654513846… .

The old row was 1.7084. The gain is strictly greater than 17513/325000. One can round up to 1.6546, keep C=.3239 and leave all neighboring upper bounds valid. This improves the actual universal implication for that row under H, independently of the adaptive box certificates. The neighboring U bounds at e=.050 and .060 are 1.5721 and 1.7310. It does not alone change q.

## Slot-weight generalization

For integers K≥3 use R(i)=4+K(i−3) for i≥3, with the same first two assignments and fill unused ranks negatively. The negative ranks are i+3+floor((i−2)/(K−1)), yielding

    w−d ≤ (K−1)d + (4−3K)(1−p) + (2K−3)p/ℓ + (K−3)b₂
            + (K+1)pℓ + 3p + p r^K/(1−r^(K−1)).                     (3)

Here b₂≤min((1−p)/2,p(ℓ+1)/ℓ²). Each of the two substitutions allows p to be replaced by q. Replacing K by a noninteger in the rank formula without restoring integrality and injectivity is unjustified.

## Separate repair to the continuous proof

Gu's (3.5) has d−ηw ≥ χ−η/2−p(G−η)/(1−η), χ=j+1/2−v, 0<η<1. This is what Coleman's V1 implements, in contrast to the very loose display in PROOF.md §3.1. The identity already appearing in Gu's derivation,

    G=(1+1/ℓ)^(j−1) [ℓ+3/2−v+(1−v)²/(2ℓ)],

gives convexity on ℓ>0 for all 0≤v≤1 and j≥2 by nonnegative expansion in powers 1,0,−1,… . In fact the coefficient of ℓ^(−1) is positive. The maximum on a compact interval is at an endpoint even for v>1/2. This removes the separated-factor overestimate in V1 lines 390–391 and 476–480. The discrete argument above is independent of this repair.

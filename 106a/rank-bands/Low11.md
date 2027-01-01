# Excluding 0≤c≤.015 at the 11/100 endpoint

Use [Eleven.md](Eleven.md) with β≥.11, δ=1/900, a=α/m>.3267, r=(3a−1)₊ and k=c²/2. Put p=1/12−5c²/6, J=3(A(c)−δ)/m. Keep the one-interval cap inequality
$$
 J\le r(L-(1-c^2)x)+3x(L+w-p+x/2),\qquad 0\le x\le1/12. \tag{5}
$$
Here w=L is always allowed, and w=ik whenever the ith image bound is strictly below 2a. See [Eleven.md](Eleven.md) for the justification at r=0.

If L≤.0175, use w=L and x=.047. The right side is at most 3(.047)(.035−1/12+5(.015)²/6+.047/2)<−.00346, whereas J≥−1/300. Thus L>.0175. The first 18 rank steps have F_j≥.030. Ordinary iteration gives B₁₈<.618<2a, so w=18k is available. The integer arithmetic for this and all subsequent steps is in [Tables11.md](Tables11.md).

## Common area estimate

Take X=Qz⊂A of limiting upper density B in A and limiting upper cost ℓ. If at every regular t>u=t₀+(N−1)ℓ the minimum internal degree on X has limiting lower bound η in units of |A|, use either [Clique.md](Clique.md) or [Mixed.md](Mixed.md) to obtain (4) with a constant K. Put T=t₀+Nℓ, R₀=(1−B)/2−t₀. In the rows below 1/6<T<(1−B)/2. With E=mrL/3 we must have
$$
 \delta\ \ge\ A(c)-E+\frac m2(R_0-N\ell)^2
 -\frac K2\ell\left(R_0+cB/2-(N-1)\ell\right).       \tag{6}
$$
Indeed integrate (4) in t from u to infinity, using ω(t)≤(1/2−t)₊ from WD (26) above k. This bounds the integral of (ω(t)−mB/2)₊ above T by the final term in absolute value. Truncate the rank gap function at T on [mB/2,m/3]. Its upper envelope there falls by at least (1/2−s/m−T)₊ relative to the WD linear bound. The area of this decrease is the displayed square term. For almost every t>T the set of ranks in the interval with gap exceeding t has limiting upper measure at most (ω(t)−mB/2)₊, by the slow image at the upper side of each positive gap. Layer integration restores at most the stated excess. The upper bounds extend harmlessly to m/3 even when α<m/3.

For the degree assertion, use the additive lemma [Rank.md](Rank.md) dividing its sizes and degrees by |A|. At any t>u take a regular time just above t₀ with time plus (N−1)ℓ strictly below t. The lower bound on f/m is at least min(1,2(t₀−c²)/(1−c²)). If a point of X had degree at most (η+o(1))|A|, the N-step upper recurrence from 1 would subtract the internal degree bound on the current image and add η. A result below a is impossible. In this use no forced singleton correction is taken. When r>0 we can also use the half-size estimate with denominator 1, since WD (16) applies to each intermediate image at any subcubic cost. The proof of that estimate with denominator 1 uses only the low-degree half in [Singleton.md](Singleton.md), then WD (6), without using C or any tuple gap.

## Case r>0

Applying (5) with w=18k proves the lower bounds L>l in the table. If L≤l, the r coefficient is nonpositive and it suffices to test J−3x(l+18k−p+x/2) at both endpoints by concavity. In these rows A(c)≥.107c.

| interval | l | x | i | lower F_j for j≤i | B | upper E/c² |
|---|---:|---:|---:|---:|---:|---:|
| [0,.005] | .033 | .034 | 18 | .063 | .5 | 13.1 |
| [.005,.010] | .044 | .045 | 13 | .082 | .5 | 7.6 |
| [.010,.015] | .054 | .0545 | 10 | .104 | .5 | 5.2 |

Use the corrected and half-size degree estimates [Half.md](Half.md) with a lowered to .33333 in the singleton count. The half-size input itself is justified by the actual a>1/3. This yields the indicated B, with ℓ=ik. For the last column, the tail of [Singleton.md](Singleton.md) with B=.5 gives
$$
 E\le \frac{L c^2}{72(L-(i+3)k)^3}.
$$
Evaluate the multiplier at L=l and the upper endpoint for c. If c=0, the finite-step tail already contradicts r>0 and L>0.

Use t₀=.175, F=.349, N=12 and η=.013. The uncorrected ordinary and half-size estimates together give an upper additive iterate .33251<1/3. The minimum degree is therefore at least .013 in units of |A|. Since .013m≥.012805, take K=26 by [Clique.md](Clique.md). Equation (6), using m≥.985 and R₀+cB/2<.079, forces
$$
 \delta\ge .107c-E+\frac{.985}{2}(.075-12\ell)^2-13\ell(.079).
$$
On the three rows the last two terms together are at least .00234, .00155 and .000707 respectively by substituting the largest ℓ in each row. Adding the lower bound .107c−(last column)c², a concave quadratic minimized at an endpoint, gives more than δ in every row. In particular the final row gives at least .000707+.107(.015)−5.2(.015)²=.001142.

## Case r=0

Now E=0 and A(c)≤δ, so c<.0103. Indeed A(c)≥.107c on [0,.015] first gives c<.0104, whence A(c)≥.108c. The linear integral up to m/3 has unused tail of length m/3−α with integrand ≥1/6. Thus a≥1/3−6(δ−A(c))/m, and in particular a>.329 for c≥.004 in this case.

For a row [d,e] below, (5) with w=18k gives
$$
 L\ge 1/12-(5/6+9)e^2-\sqrt{2(\delta-A(d))/(1-d)}.
$$
To see this use x equal to the square root on the right in (5), which is allowed since it is at most √(2δ)<1/12, and use J(c)≥J(d). Substitution gives the strict lower bounds l below. The rank arguments satisfy F_j≥2l−(i+2)e² for j≤i. The corrected internal estimate in [Half.md](Half.md), without the half-sized input, gives a word of cost at most ℓ=ik in the limit and density at most B in A.

| [d,e] | l | i | lower F_j | lower a | B | t₀ | N | η | K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [0,.004] | .036 | 22 | .071 | .3267 | .486 | .205 | 17 | .00235 | 90 |
| [.004,.006] | .0462 | 18 | .091 | .329 | .478 | .210 | 15 | .004 | 55 |
| [.006,.008] | .05252 | 14 | .104 | .329 | .478 | .210 | 15 | .004 | 55 |
| [.008,.0103] | .0604 | 12 | .118 | .329 | .474 | .210 | 15 | .004 | 55 |

Use normalized degree lower bounds .409 in the first row and .419 in the others for the additive iteration. The terminal upper bounds are .32575 and .32875, strictly below the relevant a. Now [Mixed.md](Mixed.md) gives K as displayed, since the normalized slow-set size is at most (.5−t₀)/m, which is below .300 and .295 respectively. The use of mixing is on the nested image X⊂A itself.

Finally set
$$
 P(c)=.108c+\frac{.989}{2}(R_0-N\ell)^2-\frac K2\ell(R_0+.0025-(N-1)\ell).
$$
By (6), δ≥P(c), since cB/2≤.0025 and m≥.989. This quartic is concave on each row. For a direct check write P(c)=.108c+constant−Dℓ+Gℓ², where D=.989NR₀+(K/2)(R₀+.0025), G=.989N²/2+K(N−1)/2. The condition D>6Gℓ holds even at the right endpoint in each row. Lower bounds for 10⁶P at the two endpoints, in order, are (1337,1210), (1407,1264), (1404,1251) and (1438,1230). All exceed 10⁶/900. This proves the small-defect contradiction.

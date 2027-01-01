# Incident gap estimates

Use [FOUNDATIONS.md](FOUNDATIONS.md) and q=.3075. For either incident label i on a height gap d, the following estimates hold, independently of displacement.

    d ≥ .428+.164w_i,       d ≥ Sμ_i+γ_k  for μ_i≥k,
    S=.1177,               (γ₄,γ₅,γ₆)=(.40,.44,.454).                    (G1)

These inequalities, and the interpolation argument used in [GLOBAL.md](GLOBAL.md), follow Gu §§2–3 with the stated parameter changes. Comparable pairs including dummy endpoints follow from d≥w_i≥(1+μ_i)/2. Use the incomparable notation of (F1) otherwise.

## Smoothed insertion

Write η∈(0,1), θ=1−η, Φ(t)=θt+(−t)₊. On erasure of either endpoint the possible values of V=D−1{D>0} are consecutive integers. With independent noise N uniform on [−.5,.5], conditionally V+N is uniform on an interval of length J. For any shift s,

    E Φ(V+N−s) ≥ θη E[J]/2 = θη(w_i−.5)

by integrating the two affine parts, minimized at the θ quantile. For j≥2 integral, 0≤v≤1, χ=j+.5−v, we have Φ(D−χ)=Φ(V−(χ−1))+η1{D<0}. Integrating over N shows the mean smoothing correction is b_j min(v,1−v)²/2, supported only at D=j. Rearrangement gives

    θ(d−χ) ≥ θη(w_i−.5)+ηp−[E(χ−D)₊ + b_j min(v,1−v)²/2].

The bracket is at most pG, where

    G=R^j[ℓ+.5−v+v²/(2(ℓ+1))].

For v≤.5 use linear interpolation of E(χ−D)₊ between j,j+1, applying (F1) at both, then add the b_j term. For v≥.5 use j−1,j instead, giving the same expression in the form R^(j−1)[ℓ+1.5−v+(1−v)²/(2ℓ)]. Consequently

    d−ηw_i ≥ χ−η/2−p(G−η)/θ.                                           (G2)

We may replace p by q since G>η. This is Gu's stronger form, the one implemented in Coleman's V1.

For ℓ≥1.48 choose r=log R, j=ceil(1/r), z=j−1/r, v=(ℓ+1)(1−R^(−z)). Here j≥2, 0≤v<1. Directly,

    G/exp(1)=ℓ+.5−v(1−v)/(2(ℓ+1−v)),
    χ−G/exp(1)=1/r−ℓ+z−.5−sinh(r(z−.5))/(2sinh(r/2)).                   (G3)

The last three terms of the second expression have absolute sum after cancellation bounded by

    (.385/2)·(r/2)²/(6·.993).

Indeed for t=|2z−1|≤1 and a=r/2 the error is [t−sinh(at)/sinh(a)]/2. Expand in powers, bound 1−t^(2j)≤j(1−t²), t(1−t²)≤2/(3√3)<.385, and use a²/10<.007 as a geometric ratio bound on the remaining series. For z≥.5 the signed term is nonnegative by convexity.

## The all-gap waiting line

Take η=.164. On [1,1.48] take j=2,v=.05, using the separate b₂ bound from the adjacent-block count. In the smoothed bracket, the first term is E(2−D)₊+.45Pr(D≤2), and Pr(D≤2)≤pR+b₂. The total coefficient of b₂ is .95²/2. Thus

    d−ηw_i ≥ 2.45−η/2 − [q(ℓ+2+1/ℓ+.45R−η)+c·.95²/4]/.836.

The numerator increases in the original p. The right side is concave in ℓ and exceeds .43909 and .43551 at the endpoints respectively. For larger ℓ, r<.51623 and q exp(1)<q·2.71829<.836. By (G2),(G3),

    d−ηw_i ≥ 1/.51623−1.48−η(.5−q/.836)−(.385/2)·(.51623/2)²/(6·.993) > .43329.

Here 1/r−ℓ increases, since r<2sinh(r/2)=1/√(ℓ(ℓ+1)). The bound for exp(1) follows by summing through 1/9! and bounding the tail by (1/10!)/(1−1/11). For every logarithm of x>1 in these notes take z=(x−1)/(x+1), the lower sum 2Σ_{j=0}^{12} z^(2j+1)/(2j+1) and upper error 2z^27/[27(1−z²)].

## The three μ lines

For μ=μ_i set U_j=qR^j. Each difference atom is at most 1/μ. Summing Pr(D>j+r)≥(1−U_j−r/μ)₊ over integers r≥0 and using the integral plus half the first term for this convex summand gives

    d≥j−ℓU_j+μ(1−U_j)₊²/2+(1−U_j)₊/2.

At j=0 the excess over Sμ at (μ,ℓ)=(4,1.4),(5,1.65),(6,2) exceeds .40406,.44926,.46371, respectively. This covers smaller ℓ and larger μ in each case.

For the rest put θ=.5144, so log(θ/q)>θ+.00012 and (1−θ)²/2>S. Take v=U_j≤θ<U_{j+1}=vR. Average over these adjacent indices with upper weight σ chosen so E U=θ. Both values of U are <1 since θR≤θ(1+1/1.4)<1. Let V=σ(1−σ)v²/ℓ² be the variance. The log deficit is

    log θ−E log U = σ(1−σ)∫₀^{1/ℓ} y/[(1+y)(1+σy)] dy
                   ≤ V[1−2/(3(ℓ+1))]/(2v²).

The identity follows by integrating, the inequality from 1/(1+y)≤1−y/R on this interval. With z=1/(2ℓ+1), bounding log R between 2z and 2z[1+z²/(3(1−z²))] gives ℓ+.5−1/(12ℓ)≤1/log R≤ℓ+.5. Substitute the mean index (E log U−log q)/log R and the quadratic variance gain μV/2. The result with L=θ/12+1/8 is

    d≥Sμ+.5−[L/ℓ−ζ/ℓ²]    if    8ζ≤min(ℓ, μv²+2(ℓ+.5)/(3(ℓ+1))−.5).

Indeed the variance loss bracket multiplying V/(2v²) is at most ℓ−8ζ≥0, and V≤v²/(4ℓ²). Use these seven rows.

| k | ℓ interval | v lower | ζ | bracket upper |
|---|---|---|---|---|
| 4 | [1.4,∞) | q | .05 | .10 |
| 5 | [1.65,2.5] | .428 | .1175 | .06 |
| 5 | [2.5,∞) | .364 | .08 | .06 |
| 6 | [2,2.25] | .442 | .152 | .046 |
| 6 | [2.25,2.5] | .429 | .1455 | .046 |
| 6 | [2.5,3] | .408 | .133 | .046 |
| 6 | [3,∞) | .383 | .11 | .046 |

The fixed arithmetic is checked in `scalar_endpoints.py`. For finite intervals [a,b], qR≤θ at a and qR at b bounds v from below. For infinite intervals use v≥q and v>θ/R. At ℓ=a the ζ condition holds and La>2ζ, so the bracket decreases and has the indicated strict bound. This proves all three lines. In particular the .428 line needed for the global tail has no displacement prerequisite.

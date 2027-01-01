# A second-order correction in the rank-loss tail

Use the normalized images and costs of [Singleton.md](Singleton.md), with r=3a−1>0, k=c²/2>0. Let yᵢ≤B≤1/2 and z=L−(i+3)k>0. Set
$$
 q=1-4a+2B,\qquad
 u_j=4r(L-(j+2)k)_+^2 \quad(j>i),\qquad S=\sum_{j>i}u_j .
$$
All subsequent positive steps use the singleton estimate since the image is nested and lies below 2a. The denominator q is positive by the first such step. With dⱼ=yⱼ₋₁−yⱼ we have
$$
         (q-2(B-y_{j-1}))d_j\ge u_j .
$$
The old tail bound froze the first factor at q. Keeping its change gives the following stronger inequality.
$$
 \boxed{\quad q(B-a)\ \ge\ S+\frac{S^2-\sum_{j>i}u_j^2}{q^2} .\quad}     \tag{24}
$$
Indeed dⱼ≥uⱼ/q, and B−yⱼ₋₁≥∑_{i<h<j}dₕ. Sum the displayed step inequality and lower bound every cross product dₕdⱼ by uₕuⱼ/q². Only finitely many steps occur for fixed c. Use the same order of limits as [Eleven.md](Eleven.md).

For an independent verification, propagate the residual capacity qⱼ=1−4a+2yⱼ. Since qⱼ₋₁−qⱼ=2dⱼ, we have 2q dⱼ≥2uⱼ+2(q−qⱼ₋₁)dⱼ. Also q−qⱼ₋₁≥(2/q)∑_{i<h<j}uₕ. Inserting this before summing gives (24) even if the initial bound B exceeds the actual image size. The correction vanishes when only a single uⱼ is nonzero. Replacing the discrete loss by its continuous integral without subtracting ∑uⱼ² would fail this test.

## Simplified product test

If z≥(15/2)k, the trapezoid bound gives
$$
 S\ge4r(z^3/(3k)+z^2/2)\ge3\max_j u_j .
$$
Thus the correction in (24) is at least 2S²/(3q²). Put U=3B−1, V=3B/2−1/4, W=(U+V)/2 and Y=3rS. Then q=4(V−r)/3 and
$$
 \frac{16W^3}{81}
 \ \ge\ \frac43r(U-r)(V-r)
 \ =\ 3rq(B-a)
 \ \ge\ Y+\frac{2Y^2}{9r q^2}.
$$
The first inequality is the AM–GM and cubic maximum from [High11.md](High11.md). If B≤.455 then V≤.4325. It follows that
$$
 3r q^2=\frac{16}3r(V-r)^2\le64V^3/81<.065,
 \qquad \frac{2}{9r q^2}>10 .
$$
Use rL≥J>0 and L>P>tc², t=(i+3)/2. The trapezoid lower bound yields
$$
 Y\ge (J/c)^2(1-tc^2/P)^2(8P-(8t-6)c^2)=Z .
$$
This is the same increasing expression in L as in High11.md, equation (9). We have proved the new necessary condition
$$
                         Z+10Z^2\le16W^3/81.                         \tag{25}
$$
No sampled parameters or differential approximation of the recurrence enter this test. The second term measures losses at distinct removal steps, so it can be used together with the trapezoid lower bound.

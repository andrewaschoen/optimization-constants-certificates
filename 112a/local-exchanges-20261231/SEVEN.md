# Whole-edge exchanges with up to seven witnesses

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

The additional saving over Gupta’s realized dominant-corner rule exceeds **0.000139172** per unit area at intensity one. This improves the earlier estimate 0.00013839 in [the comparison proof](PROOF.md). The two conditional upper bounds for the random Euclidean Steiner tree constant are now

| Input for Gupta’s saving | Computation |
|---|---|
| Supported by both programs | 0.656894 − 0.0072697 − 0.000139172 = **0.649485128** |
| Supported by program 2 at mesh 1/64 | 0.656894 − 0.0073627 − 0.000139172 = **0.649392128** |

Use the [transfer argument](TRANSFER.md) with the new increment. All earlier [source assumptions](SOURCES.md) apply. In particular the checks below do not establish the underlying numerical enclosures by Coleman and Gupta.

## The event

Keep the shapes and ownership of [TRIPLES §§1–3,6](TRIPLES.md). Count exactly $n$ points in the open disc of radius $r$ about the exit endpoint $C$, for $1\le n\le7$. Require that every one is in the permitted sector, including the extra sector of §6 only when $n\ge2$. Distinct counts are disjoint at this owner. The labels of the owner and its exit are fixed. The $n$ witnesses can be permuted arbitrarily, giving a divisor of $n!$ even when a witness participates elsewhere.

For $n=5,6,7$ every witness remains outside the three owner discs and closer to $C$ than to the prospective endpoints on the owner side. None can be an incoming threat. The same four-disc void and the same bound on additional arrivals apply. No edge at a witness has to be changed. Two closer points prevent $C$ from proposing across the exit, and three prevent a reciprocal triple at $C$. At the threshold the component containing the owner jumps from three points to at least five, as in §2. This preserves compatibility with the four-point changes. The finite-boundary argument for a fixed tuple applies to each of the three new finite counts. The previous rules for one and two points remain in force.

## Scale before angular averaging

With $q=5/4$, $b=7/2+n$, use the radial integral of TRIPLES §4. The power of the scale is $6+2n=2b-1$. After removing the factor $\Gamma(b)/2$, the lower expression is $F_b=Y^{-b}-c_b T^{-b}$, where

$$
 Y=U+K,\quad K=\pi k(q^2-1)/12+\pi w(q-1)/6,\quad
 T=\pi q^2+U/2,\quad c_b=k/12+bw/[6q(2b+1)].
$$

The old coefficient cap of $1/2$ need not hold beyond four witnesses. For $0\le k\le3$, $0\le w\le4$ and $b\le21/2$, we have $K\le59\pi/192$ and $c_b\le111/220$. The area majorant $V$ in §4 is at most $\pi+6-1/4$, since $2x-x^3/12$ increases on $[0,1]$. The ratio $Y/T$ increases in both $U$ and $K$ on this range, so $Y/T<1.054$. For $j=0,1,2$ the signed derivative $(-1)^j\partial_U^jF_b$ has a positive factor times

$$
 1-c_b(Y/T)^{b+j}/2^j>0,\qquad
 (111/220)^2(1.054)^{25}<1.
$$

Thus positivity, decrease and convexity hold throughout. At fixed $U$ the first term is convex in the affine quantity $K$ and the subtracted term is affine in $(k,w)$. Both contributions to the mixed derivative in $U,w$ are nonnegative. These are the hypotheses used for the angular and crossed-copy Jensen steps in §4.

## Charge the combined sectors once

Write $x=D_0/(\pi/4)\ge1$ for the old sector area in units of the minimum. The extra sector has area $\pi/12$. After scale integration and before Jensen, divide the combined weight by $D_0(\pi/4)^{n-1}/n!$. For $n\ge3$ both classes receive full credit. Their ratio $(x+1/3)^n/x$ increases for $x\ge1$ and is at least $(4/3)^n$. For $n=2$ the additional class receives half credit in the general calculation, so the ratio is

$$
 \frac{x^2+(x+1/3)^2}{2x}=x+1/3+1/(18x)\ge25/18.
$$

For $s>0$ the [acute argument](ACUTE.md) pays the other half. There $x=1$ in both shapes by region I of [BRIDGE](BRIDGE.md) and the second row of [CENTER](CENTER.md). Hence the acute supplement alone uses $7/18$ in place of $3/8$. The total on those shapes is $16/9$. The single-witness terms, including the acute trade, stay unchanged. Keep the two endpoint regions separate when integrating the residual $D_0$ weight. Their moment formulas and the middle moments are unchanged.

## Arithmetic

Run the following with assertions enabled and Python 3.11 or newer.

    python3 -IB check_seven.py
    python3 -IB audit_seven.py

The first program uses antiderivatives and rational bounds for the roots. The second uses polynomial interpolation and tighter enclosures for the roots and $\pi$. Each sums the new triple terms once, including the acute supplement, and adds just 0.00000601 from [mutual pairs](RESULT.md) and 0.00000010 from [paths](PATH.md). Their respective lower expressions, rounded down in units of $10^{-12}$, are 139195150 and 139201752. Both exceed 139172000. Neither sum adds the earlier triple estimates. Decimal diagnostic output is excluded from every inequality.

The earlier check_triples.py passed an integer 2 to a division by 12 in the endpoint case, introducing floating-point arithmetic. This revision passes a rational 2 and checks the type of each increment. The corrected program passed. The original independent audit_triples.py already used rational arithmetic. No earlier numerical conclusion changes.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the extension, reviewed the multiplicities and scale inequalities in separate passes and implemented and checked the two calculations. No human or formal verification is claimed.

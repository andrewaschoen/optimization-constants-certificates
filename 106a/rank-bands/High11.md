# Excluding .015≤c≤.24 at the 11/100 endpoint

With the conventions of [Eleven.md](Eleven.md), put
$$
 b=(1-c^2)/3,\qquad h=1/6+11c^2/6,\qquad p=1/12-5c^2/6,\qquad
 J=\frac{3(A(c)-1/900)}{1-c}
 =\frac{c(8-16c+25c^2)-.08}{24(1-c)}.
$$
Here b is local to this note. Since 24J=−25c²−9c−17+16.92/(1−c), J is increasing and concave on [0,.105] by two derivatives. On [.105,.24], J>.3c−.0044, since A(c)/(1−c)>.1c by .8−8.8c+25c²>0. Thus throughout the range in this note J>0, r=3a−1>0 and
$$
 J\le rL,\quad L\le h-br,\quad
 J\le r(L-(1-c^2)x)+3x(L+w-p+x/2),\qquad 0\le x\le1/12. \tag{7}
$$
We have w=L always, w=ik when the ith image has upper density B_i<2a in A, and w=ik−(1−c²)(1/2−B_i)/2 if B_i<1/2 by [Half.md](Half.md).

For .105≤c≤.24 use J≤r(h−br)≤h²/(4b). The last expression is convex as a product of positive increasing convex functions, and at the endpoints is below .02649 and .060 respectively. Both contradict the linear lower bound above by convexity.

## Gaining an early image below twice the limiting rank

For each interval [d,e] take w=L and the given x. If L≤l, the r coefficient is nonpositive. The right side of (7) is then at most 3x(2l−p(e)+x/2), strictly below J(d). Thus L>l. The lower bound F in the first i steps is at most 2l−(i+2)e². The final column comes from ordinary WD iteration in [Tables11.md](Tables11.md).

| [d,e] | l | x | i | F | upper B_i |
|---|---:|---:|---:|---:|---:|
| [.015,.04] | .035 | .036 | 9 | .052 | .645 |
| [.04,.055] | .050 | .051 | 5 | .078 | .681 |
| [.055,.07] | .058 | .059 | 4 | .085 | .711 |
| [.07,.083] | .065 | .066 | 4 | .085 | .711 |
| [.083,.105] | .069 | .070 | 3 | .082 | .777 |

We record lower bounds for r used here and below. Each follows from J(d)>r₀(h(e)−b(e)r₀), since the quadratic increases from 0 to r₀.

| [d,e] | r₀ |
|---|---:|
| [.04,.055] | .05 |
| [.055,.07] | .09 |
| [.07,.077] | .13 |
| [.077,.083] | .15 |
| [.083,.105] | .166 |

Thus every B_i in the first table is strictly below 2(1+r)/3, including the final row since 2(1+.166)/3>.777. Now w=ik is available.

For .083≤c≤.105 take x=.021 and i=3. Substituting L≤h−br into (7) and maximizing over r gives
$$
 J\le (h-6bx)^2/(4b)+3x(h+3k-p+x/2).
$$
The right side is convex in c because h−6bx and 1/b are positive, increasing and convex. At .083 and .105 it is below .02202 and .02483 respectively, whereas J exceeds .02217 and .02851. Concavity of J eliminates this range.

## Piecewise affine lower bounds for L

On each row let P be affine with the indicated endpoint values. A repeated endpoint can use either adjacent argument. We prove L>P by (7). The final column identifies w, with the third row and all subsequent rows using the ordinary early image bound.

| [d,e] | P(d) | P(e) | w |
|---|---:|---:|---|
| [.015,.04] first pass | .058 | .073 | 9k |
| [.015,.04] second pass | .071 | .078 | 23k−.051(1−c²)/2 |
| [.04,.055] | .077 | .083 | 5k |
| [.055,.07] | .084 | .090 | 4k |
| [.07,.077] | .090 | .093 | 4k |
| [.077,.083] | .093 | .096 | 4k |

For the first three rows set x=P/(1−c²)≤1/12. If L≤P, (7) gives J≤3x(P+w−p+x/2). Before any subtraction in w this right side is a product of positive increasing convex factors. In the second row the subtraction contributes the affine term −3(.051)P/2. Thus it suffices to check the two endpoints against J. Lower bounds on J minus that expression at the two endpoints, respectively, are (.00069,.00175), (.0014,.0027) and (.00068,.00109).

To justify the second row, use the first. It gives F_j≥.113 for j≤11 and ≥.106 for j≤23, by endpoint checks on 2P−(j+2)c². Ordinary iteration gives y₁₁≤.5. Once y≤.5, the prefactor q in [Half.md](Half.md) is at most 2/3. For any fixed lower argument F on subsequent steps the excess X=(y+F−1/2)₊ therefore evolves by
$$
 X_{\rm next}\le X-3X^2/4,\qquad X_N\le F/(1+3NF/4).
$$
Indeed the positive part is zero once the threshold has been reached, and otherwise the reciprocal increases by at least 3/4. Use F=.106, N=12, giving y₂₃≤.5−.106+.106/(1+9(.106))<.449. This proves the claimed w using [Half.md](Half.md).

For the last three rows use x=1/12. We have P>b/4 and h−P≤.27b by convexity and the endpoints. If L≤P and r≤.27 then r(L−b/4)≤.27(P−b/4). For r≥.27 the same bound follows from L≤h−br since r(h−br−b/4) is decreasing on this range. Hence
$$
 J\le .27(P-b/4)+(P+4k-p+1/24)/4.
$$
This is convex. The margins J minus the right side at .055, .07, .077, .083 exceed .00094, .00091, .00065 and .000138. These contradictions establish all the claimed lower bounds.

## Simultaneous rank-loss constraints

Given an upper bound B≤.5 for the density at step i set
$$
 z=L-(i+3)k,\quad U=3B-1,\quad V=3B/2-1/4,\quad W=(U+V)/2 .
$$
In every use z>0. The corrected tail in [Singleton.md](Singleton.md) gives
$$
 \frac43(U-r)(V-r)\ge r(8z^3/c^2+6z^2). \tag{8}
$$
Both factors on the left are positive since B≥a and the right side is positive. The argument permits any proved upper bound B on the actual density, including the improved ones here.

On [.015,.04] use the second affine bound, which ensures F_j≥.135 for j≤8 and ≥.124 for j≤18. Thus y₈≤.5 by ordinary iteration, then y₁₈≤.5−.124+.124/(1+7.5(.124))<.441 by the reciprocal inequality. On [.015,.025] take i=18 and B=.441. Dropping the 6z² term and using r≥J/L in (8) gives
$$
 .178>\frac43 UV\ge 8P^2(1-10.5c^2/P)^3 J/c^2 .
$$
But J/c²>6.8 by concavity of J−6.8c² at the endpoints, P≥.071 and 1−10.5c²/P>.907 by c≤.025. The right side exceeds .204, impossible.

For every remaining row below use (8) multiplied by r, AM–GM on U−r,V−r, and rL≥J. Put t=(i+3)/2. Then
$$
 \frac{16W^3}{81}\ \ge\ \frac43 r(W-r)^2\ \ge\
 (J/c)^2(1-tc^2/P)^2(8P-(8t-6)c^2).                  \tag{9}
$$
Indeed 0≤r≤W, and the maximum of r(W−r)² there occurs at W/3. After inserting J/L the factors in L are positive and increasing down to L=P.

The bounds B in the last four rows use the explicitly listed corrected recurrences in [Tables11.md](Tables11.md). Write M₁=J/c, M₂=1−tc²/P and M₃=8P−(8t−6)c². Lower bounds for each are obtained at the endpoints. For M₁ use concavity of J minus the indicated multiple of c. For M₂ use the positive slope and intercept of P, and for M₃ use concavity.

| [d,e] | i | B | M₁ | M₂ | M₃ | lower RHS | upper LHS |
|---|---:|---:|---:|---:|---:|---:|---:|
| [.025,.04] | 18 | .441 | .188 | .784 | .499 | .01084 | .00979 |
| [.04,.055] | 12 | .443 | .234 | .726 | .500 | .01443 | .01015 |
| [.055,.07] | 10 | .449 | .253 | .646 | .494 | .01319 | .01130 |
| [.07,.077] | 10 | .445 | .262 | .585 | .471 | .01106 | .01053 |
| [.077,.083] | 8 | .455 | .265 | .605 | .506 | .01300 | .01253 |

In every row the rational lower bound for the right side exceeds the upper bound for the left. This contradicts (9) and completes the range.

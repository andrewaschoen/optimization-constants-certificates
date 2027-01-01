# Eliminating all defects from .007 to .22

Use the notation and preliminary reduction of [Proof.md](Proof.md) and the correction of [Singleton.md](Singleton.md). Only short hand-checkable rational inequalities occur below. Write
$$
 b=(1-c^2)/3,\quad h=1/6+11c^2/6,\quad p=1/12-5c^2/6,\quad
 J=\frac{3(A-\delta)}{1-c}
 =\frac{c(8-16c+25c^2)-.0368}{24(1-c)}.
$$
The symbol b denotes a scalar coefficient local to this note. On [.007,.09], J is positive, increasing and concave. Indeed 24J=−25c²−9c−17+16.9632/(1−c), so the second derivative is negative and the derivative at .09 positive. On [.09,.22] we have J>.3c−.002. This follows from A/(1−c)>.1c by the positive quadratic .8−8.8c+25c², and 3δ/(1−c)<.002.

Necessarily r=3a−1>0, since rL≥J. We have
$$
 L\le h-br,\qquad
 J\le r(L-(1-c^2)x)+3x(L+w-p+x/2),\quad 0\le x\le1/12.       \tag{2}
$$
The second inequality uses κ₄≤L+w+g, with w=L always, and w=ik as soon as B_i<2a. It is the integral over a single interval of normalized ranks of width x starting at 1/4, as in [Small.md](Small.md).

For .09≤c≤.22 use J≤r(h−br)≤h²/(4b). The last expression is convex in c as the product of positive nondecreasing convex functions. At .09 and .22 it is below .02492 and .052 respectively, both below .3c−.002. This is impossible.

## First application of (2)

All decimals in the tables are rational. In each row use w=L and the given x. If L≤l, the r term is nonpositive, and the rest is bounded above by 3x(2l−p(e)+x/2) at the upper endpoint e. It is strictly below J at the lower endpoint d. Thus L>l. Consequently F_j≥2(L−(j+2)k)₊≥F in the first i steps. The last column is an upper bound obtained by i iterations of y↦y−P₁(y,F) from 1. See [Arithmetic.md](Arithmetic.md).

| [d,e] | l | x | upper RHS | lower J | i | F | upper B_i |
|---|---:|---:|---:|---:|---:|---:|---:|
| [.007,.025] | .031 | .032 | 0 | .00077 | 11 | .046 | .630 |
| [.025,.05] | .047 | .050 | .00567 | .00656 | 7 | .070 | .631 |
| [.05,.072] | .059 | .060 | .01243 | .01431 | 4 | .085 | .711 |
| [.072,.09] | .0695 | .0701 | .02051 | .02090 | 3 | .098 | .740 |

In each row B_i<2a=2(1+r)/3. For the first two rows use r>0. In the next two use r≥J/h>.01431/.177 and r>.02090/.182 respectively. We may therefore set w=ik in (2).

For .072≤c≤.09 use x=.021 and i=3. Substitute L≤h−br and maximize the resulting quadratic over all real r to get
$$
 J\le \frac{(h-6bx)^2}{4b}+3x(h+3k-p+x/2).
$$
The right side is convex in c since h−6bx is positive, convex and increasing and 1/b is positive, convex and increasing. At .072 the right side is below .020889 and J>.020904. At .09 it is below .02283 and J>.02618. Concavity of J yields a contradiction on the full interval.

## Lower bounds for L

In each of the first three rows let P be affine with the displayed endpoint values. We prove L>P throughout, using the value of i just established.

| [d,e] | P(d) | P(e) | i | lower margins at d,e |
|---|---:|---:|---:|---:|
| [.007,.025] | .057 | .071 | 11 | .000349, .000777 |
| [.025,.05] | .071 | .083 | 7 | .001044, .001306 |
| [.05,.072] | .085 | .096 | 4 | .001211, .000178 |

In the first two rows take x=P/(1−c²)≤1/12. If L≤P, (2) forces
$$
 J\le 3x(P+ik-p+x/2).
$$
The factors are positive, convex and increasing on each row, as seen at the lower endpoint for positivity. The margins in the table bound J minus this right side from below at the endpoints. This is impossible by concavity.

In the third row P=.060+c/2, take x=1/12. Throughout this row h−P≤.265b, by convexity and the endpoints, and P>b/4. For r≤.265 and L≤P we have r(L−b/4)≤.265(P−b/4). For r≥.265 the same bound holds because r(h−br−b/4) is decreasing on that range and h−.265b≤P. Hence
$$
 J\le .265(P-b/4)+(P+4k-p+1/24)/4.
$$
This is again a convex upper bound with the stated positive margins at the endpoints, a contradiction.

## Tail contradiction

Suppose B_i≤B≤.5, z=L−(i+3)k>0. Put U=3B−1 and Q=2B−1/3. Then [Singleton.md](Singleton.md) yields
$$
              (U-r)(Q-4r/3)\ge r(8z^3/c^2+6z^2).             \tag{3}
$$
In particular each factor on the left is positive. All recurrence lower arguments below are checked at the two endpoints by concavity of 2P−(i+2)c².

For .007≤c≤.025 take i=13. We have F_j≥.113 for j≤13, so B=.485 suffices. From (3) and r≥J/L we have
$$
 .290>UQ\ge\frac{8(P-8c^2)^3}{P}\frac J{c^2}.
$$
Here (L−8c²)³/L is increasing in L>8c². The first factor on the right increases with c, since 2P′−48c>0 on this interval. On [.007,.015] it exceeds .025, and J/c²>14.9 by concavity of J minus 14.9c² and the endpoints. On [.015,.025] it exceeds .029 and J/c²>10.5 by the same test. Both products exceed .290.

For .025≤c≤.072 take i=8. Use B=.5 on [.025,.05], since F_j≥.135 for j≤8, and B=.494 on [.05,.072], since F_j≥.140 there. Set V=3B/2−1/4. As U≤V and Q=4V/3, multiplying (3) by r gives
$$
 \frac{16V^3}{81}
 \ \ge\ \frac43 r(V-r)^2
 \ \ge\ r(U-r)(Q-4r/3)
 \ \ge\ (J/c)^2(1-5.5c^2/P)^2(8P-38c^2).
$$
The first inequality maximizes at r=V/3 on [0,V]. For the last inequality use r≥J/L and monotonicity in L of both positive factors after expanding z=L−5.5c². The following bounds give strict product comparisons.

| range | J/c | 1−5.5c²/P | 8P−38c² | product with first two squared | upper 16V³/81 |
|---|---:|---:|---:|---:|---:|
| [.025,.05] | .262 | .834 | .544 | .02597 | .02470 |
| [.05,.06] | .286 | .780 | .583 | .02901 | .02339 |
| [.06,.072] | .288 | .703 | .571 | .02340 | .02339 |

For J/c use concavity of J minus the proposed multiple of c and both endpoints. For the second column of factors c²/P increases as P is affine of positive slope and intercept. For the last factor use concavity and both endpoints. The factor 1−5.5c²/P equals .780 at .06 and .703 at .072, so these two factor bounds allow equality. The products still give strict inequalities. This completes the range.

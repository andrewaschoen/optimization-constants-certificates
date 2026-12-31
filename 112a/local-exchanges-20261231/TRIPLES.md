# Counting exits from triples, without isolating the far side

**Main whole-edge result.** The mean additional saving over Gupta's actual selected family exceeds **0.00011870** per point using only whole MST edges. The conditional ceiling from this result alone is **0.64950560**. Combining with the disjoint four-point proof in [RESULT.md](RESULT.md) gives **0.64949949**. Section 6 adds the cases requiring a reciprocal conflict check. This note replaces the two numerical estimates in [BRIDGE](BRIDGE.md) and [CENTER](CENTER.md). It uses their shape and interference calculations. Do not add their earlier numbers.

## 1. Owner and witness

Use a connected component T of size three immediately below its unique shortest exit length r. That is, the graph with all edges of length strictly less than r has T as a component, and the shortest edge leaving it is BC, with B in T. There are two cases.

* **Endpoint.** The tree of T is P–A–B. Use precisely the positions and angular ranges of [BRIDGE §1](BRIDGE.md), with its protected directions in §2.
* **Middle.** The tree of T is A–B–P. Use the positions and ranges of [CENTER §1](CENTER.md), with its protected directions in §§2–3.

Require that the open r-disc at C contains exactly $n=1,2,3,4$ points, each in the allowed sector of D in the corresponding shape. All of these points lie outside all three open r-discs at T by the respective chord checks. There is **no emptiness requirement at any D**. Each may have arbitrary further neighbors.

To see why this suffices, take any eligible ordered tuple in the Mecke integral. Use units of r. Require no further point in the union of the unit discs centered at P,A,B,C, apart from the specified tuple. The three discs at T and the chord inequalities imply the component and shortest-exit property. The cut around T alone forces BC in the MST. Since each D has distance below 1 from C, neither endpoint points along BC as a nearest-neighbor edge. On the T side B cannot propose across BC. In the endpoint case its partner A sees P within 1. In the middle case B already has two points closer than 1. On the C side any proposal using BC would have to use one of the named D as nearest neighbor. All make an angle of at least 120 degrees with CB, so no positive eligible corner uses BC. In particular it is immaterial whether C and D are mutual.

The earlier comparison on AB is unchanged. No D can point to A or B as its nearest neighbor. Each has a closer C. The only possible internal charge on AB is the middle case's positive AB,BP corner, whose gain is explicitly subtracted whenever it was accepted. If it was accepted, undo that one substitution and replace AB,BC instead. Otherwise simply add AB,BC. The covered sectors exclude outside competitors that could have used AB. Thus the improvement is pointwise nonnegative, and it obeys the same lower bounds as in the two shape notes.

## 2. No multiplicity or edge conflict

Two different owner triples cannot share a point, by nesting of components at their two strict thresholds. An identical triple has only one shortest exit, hence only one threshold. Endpoint and middle cases cannot coincide. The internal labeling of the middle triple is fixed by the smaller angular separation from BC. The label of C is fixed by the cut.

Two owners could in principle share their exit edge in opposite directions. This is excluded here. Every point closer to C than r is on a ray at angle at least 120 degrees to CB. If C were a second owner of that very edge, its chosen short leg would have to form a strictly positive corner at C. This is impossible. Distinct owners' internal edges are disjoint. An exit of one cannot be internal to another, because it already has an endpoint in the first triple. Arbitrary shared vertices off the owner triples are harmless.

A four-point component at **any** scale cannot meet T. At smaller scales it would be contained in a component of size three. At scale r or larger, using the closed threshold as in RESULT, it would include T, C and at least one D. This also proves compatibility with every four-point correction. A four-point correction may touch an exterior edge only through an accepted pair using an internal edge of its quartet. BC is never in such a pair, while any accepted pair changed at a triple is entirely internal to that triple. Thus simultaneous changes are legitimate even if C or a D belongs to a separate smaller configuration.

## 3. Counting several witnesses

Write $L=\pi/6$. For fixed T, C and angles other than the D directions, the allowed D-angle interval is fixed and has width at least $3L=\pi/2$. For example in the endpoint case, every allowed $s,\eta$ permits $(-2L,L)$, and some permit the longer interval $(-2L,2L)$. Denote the normalized sector area by $D_0$, including the integration over lengths in $(0,1)$. Thus $D_0\ge\pi/4$.

For n points the sector factor is $D_0^n/n!$. Use the first copy of $D_0$ exactly as in the single-D angular calculations, then lower-bound the other copies by $(\pi/4)^{n-1}$. The factorial is for the entire unordered n-tuple. In particular one cannot mark a special D and divide by just $(n-1)!$. The four values of n are disjoint. The Poisson emptiness probability is always computed from the same **four** unit discs and the sector tests on the owner's side. The omitted extra angular factors have positive integrands after the scale estimate below.

## 4. Scale and averages

Let $a,p$ be the two internal lengths with the meanings in the appropriate shape proof. The area U of the four unit discs at T and C has upper bound
$$
 V=\pi+2(1+a+p)-(1+a^3+p^3)/12.
$$
The unwanted arrival widths at distance t are bounded by $kL+Lw/t$. Before averaging, the parameters obey $0\le k\le3,\ 0\le w\le4$ in both cases. As in the shape notes, angular averaging is by Jensen after deriving the scale formula, with the new $q=5/4$.

The three initial vectors contribute $r^5 dr$, each D contributes $r^2$, and the gain is linear in r. Put $b=7/2+n$. The integrated lower expression divided by $\Gamma(b)/2$ is
$$
 F_b(U,k,w)=(U+K)^{-b}-
 \left(\frac{k}{12}+\frac{bw}{6q(2b+1)}\right)(\pi q^2+U/2)^{-b},
 \qquad K=\pi k(q^2-1)/12+\pi w(q-1)/6 .
$$
As in [RESULT §5](RESULT.md), require the near sectors empty, then subtract a Mecke first-moment bound for further incoming points using [HALF](HALF.md). Every one of the four disc centers must be outside the incoming disc. An arrival Z among the named D is impossible. In the far integral the area element is $r^2t\,dt$ times the angular width, giving the cost before simplification
$$
 b\int_q^\infty \frac\pi6(kt+w)(\pi t^2+U/2)^{-b-1}dt .
$$
The substitution in RESULT gives the stated expression.

Throughout the pre-averaging range,
$$
 \frac{U+K}{\pi q^2+U/2}\le
 \frac{\pi+6+\pi\,3(q^2-1)/12+\pi\,4(q-1)/6}{\pi q^2+(\pi+6)/2}<1.067.
$$
The coefficient of the second term is at most $1/2$, and $1.067^{10}/2<1$, while $b+2\le9.5$. This proves positivity, decrease and convexity in U by differentiation. The function is convex jointly in $(k,w)$ for fixed U, decreasing in each, and has nonnegative mixed partial in U and w. Replace U by V and perform the angular Jensen step from the two shape proofs. The parameters now depend only on the internal lengths.

| Attachment | k | w |
|---|---:|---:|
| Endpoint | 2 | $2a+.586(a+p)$ |
| Middle | $13/6$ | $2a+2(a+p)/3$ |

Use the angular moment $J_i$ defined in [BRIDGE §4](BRIDGE.md) or [CENTER §4](CENTER.md), respectively. Each includes the allowed first D direction but no radial D factor. Set $\mu=J_1/J_0$. The remaining internal length p has density $2p$ after normalization, independent of a. The crossed-copy Jensen proof in [RESULT §6](RESULT.md) applies successively in a and p, because V and w increase with both coordinates. Use
$$
 V_*=\pi+2(1+\mu+2/3)-(1+J_3/J_0+2/5)/12,\qquad
 w_*=w(\mu,2/3).
$$
The free rotation and the side of A give $4\pi$. Integrating p and the radius of the first D gives $1/4$. There is no path-reversal factor. A lower bound for each attachment type is therefore
$$
 4\pi\frac{J_0}{4}\sum_{n=1}^4
 \frac{(\pi/4)^{n-1}}{n!}
 \frac{\Gamma(7/2+n)}{2}
 F_{7/2+n}(V_*,k,w_*).
$$

## 5. Exact comparisons before the extra sector

[check_triples.py](check_triples.py) uses rational bounds on pi and square roots and expands the center moments in the variable $x=L+s$, independently of the s-expansion in [check_center.py](check_center.py). The entries below round the lower expressions down, in units of $10^{-8}$ per point.

| Attachment | 1 witness | 2 | 3 | 4 | Total bound from unrounded terms |
|---|---:|---:|---:|---:|---:|
| Endpoint | 4050 | 851 | 145 | 22 | 5069 |
| Middle | 4494 | 937 | 159 | 24 | 5615 |

These total bounds give $(5069+5615)10^{-8}=0.00010684$ from whole edges alone. In a finite square perform an improvement only when the owner triple, C and its named witnesses all lie inside. The cut certificate survives deletion of other points. The old accepted family is restricted from the whole plane, so new competitors at the boundary cannot invalidate the comparison. The translation and mean limit of [RESULT §7](RESULT.md) applies separately for each fixed n. With the disjoint four-point increments the gain over the actual accepted rule is greater than $0.00010684+0.00000601+0.00000010=0.00011295$.

Using only the weaker reported saving $0.0072697$, the total exceeds **0.00738265**. This exceeds the alternative published estimate 0.0073627 by 0.00001995 without relying on its numerical validity. With the fixed 0.656894 MST input the conditional ceiling is **0.64951135**.

## 6. More directions and the reciprocal case

**Strengthened whole-edge bound.** For n from 2 through 4 allow the additional D directions $(-3L,-2L)$ and require at least one D there for this new class. Continue to require that all the n points closer to C than r lie in the allowed union of sectors. In the endpoint shape, A and P have nonnegative heights and horizontal coordinates below 1. Going from C a positive distance in an extra direction increases their distances. In the middle shape A has the same property and P is left of B. Thus every named D is still farther than r from the owner triple. No new competitor uses BC. The C end already has **two** nearer points and hence cannot propose across BC regardless of its angles.

The additional sector is the one on the side opposite A, after orienting the picture as in the two shape notes. Its area is $E=\pi/12$. The old and new classes are disjoint since at least one near point at C now forms an angle strictly below 120 degrees to CB.

If $n\ge3$, C has at least three neighbors below r, so it cannot be a member of a second three-point owner component with this exit. If $n=2$, two owners may want the same edge. Perform **only one**, choosing the larger realized incremental gain with a deterministic tie-break. The two gains involve different internal edges and the one common exit. The maximum pays at least half of each. We charge half even if an additional-sector claim with n = 2 is alone. An old-sector owner cannot be the other claimant, since the old-sector condition forbids any positive short corner at the other endpoint. There are only two endpoints. This modification does not change the disjointness of different exits or the four-point compatibility proof. At a finite boundary, choose the larger among the claims whose named points are all retained. The half-sum bound remains true.

The additional n-tuple measure in place of $D_0^n/n!$ is $((D_0+E)^n-D_0^n)/n!$. For $\pi/4\le D_0\le\pi/3$, it is at least the old lower weight $D_0(\pi/4)^{n-1}/n!$ times
$$
 R_n=(4/3)^n-1-\tfrac14(1/3)^n.
$$
Indeed after dividing by the old lower weight, terms with j extra witnesses, $1\le j<n$, contribute at least $\binom nj(1/3)^j$. The all-extra term contributes at least $(3/4)(1/3)^n$. This is a pointwise ratio before integrating the angular mark and so retains all prior Jensen and tail bounds. Multiply the old certified n = 2 expressions by $R_2/2$, and n = 3,4 by $R_n$, as **additional** gains.

[The same rational check](check_triples.py) gives additional lower expressions exceeding $5.6549\cdot10^{-6}$ and $6.2055\cdot10^{-6}$. The total improvement from whole edges is now greater than $0.00011870$, and with the compatible four-point additions it exceeds $0.00012481$. Thus the full saving exceeds **0.00739451** and the conditional upper bound is **0.64949949**. Using only the new whole-edge substitutions gives **0.64950560**.

# A strict disjoint exchange inside Gupta's original candidate family

**Claim.** For the same unit-intensity Poisson process, write $s_G$ for the actual mean total gain per unit area under Gupta's dominant-corner rule. A modification using only its original eligible corners has mean gain at least $s_G+6\cdot10^{-15}$. The small number is an exact analytic certificate. It makes no assumption about the slack in the upstream integral.

## Geometry and comparison with all competitors

Use the definitions linked in [SOURCES](SOURCES.md). Work almost surely with distinct distances. For a corner with legs $a,b$ and apex angle $\theta$ the opposite side is at least both legs by the tree exchange property. Hence $60^\circ\le\theta$, and positive gain is possible exactly for $\theta<120^\circ$. In that range the three-terminal Fermat formula gives
$$
 g(a,b,\theta)=a+b-\sqrt{a^2+b^2+2ab\cos(120^\circ-\theta)}.
$$
This expression increases in the legs and decreases in the angle, by differentiation. For a fixed short leg $a$ and long leg $b\ge a$ the opposite-side constraint gives $\cos\theta\le a/(2b)$. Substituting equality into the formula yields the useful upper envelope
$$
 H(a,b)=(1-\sqrt3/2)a+b-\sqrt{b^2-a^2/4}.
$$
It increases in $a$ and decreases in $b$. The identity follows by squaring $\sqrt3 a/2+\sqrt{b^2-a^2/4}$.

Under Palm at $o$, let the nearest-point distance be $r$. Require exactly four other points within $3.54r$, all radii in $[r,1.04r]$. List them counterclockwise as $A,B,C,D$ following the largest gap. Require successive gaps
$$
 (66^\circ,69^\circ),\qquad(62^\circ,64^\circ),\qquad(66^\circ,69^\circ).
$$
The remaining gap lies between 158 and 166 degrees and is unique. Every leaf has $o$ as its unique nearest point. Indeed $\cos62^\circ<1/(2\cdot1.04)$, and other points outside the ball are at least $2.50r$ from the leaves. Hence all four spokes are forced MST edges, and exactly the three consecutive pairs at $o$ have positive gain among pairs of spokes. In units of $r$, each outer pair has gain greater than 0.1945 and less than 0.227, whereas the middle pair has gain greater than 0.234 and less than 0.279. For the latter upper estimate one may use $1.04(2-\sqrt3)$. The exchange gains more than $2(0.1945)-0.279=0.110$.

Any other eligible corner sharing a spoke must use another MST edge incident to the center or to a leaf. A leaf-to-leaf edge cannot belong to the tree, since the four spokes already do. Its other edge therefore reaches outside the ball. The gain of this competitor is at most
$$
 rH(1.04,2.50)<0.1941r.
$$
This argument also covers every possible mutual-pair proposal. Thus the middle corner wins, and neither it nor either outer corner can be touched by a different accepted corner. In particular, each outer corner loses **only** to the middle. Replace the latter by the two outer corners. The three tested corners have conflict graph a path of length two even though the original unrestricted conflict graph need not be a forest.

For an elementary check of the decimals put $f(t)=2-2\cos((120-t)\pi/360)$. The comparisons used are $f(69)>0.1945$, $1.04f(66)<0.227$, $f(64)>0.234$. They follow from $3.14159<\pi<3.14160$ and the cosine Taylor enclosures through degrees six and eight, with $\cos62^\circ$ bounded above the same way. For the envelope use $\sqrt3>1.73205$ and $\sqrt{6.25-0.2704}>2.4453$ by squaring.

## Simultaneous exchanges and normalization

Two such events cannot share a spoke. If they did, the two centers would be mutual nearest neighbors at the same scale $r$. All of the second center's other three leaves would lie within $2.04r$ of the first, hence would have to be leaves of the first as well. This contradicts uniqueness of their nearest neighbor. Thus make every indicated exchange simultaneously. Keep every other accepted corner. Each MST edge is used at most once. Replacing a disjoint pair of edges by its Fermat tripod keeps their three vertices connected. Shared vertices are harmless and any crossings or coincident pieces only permit further shortening.

In a square use the whole-plane modified family restricted to triples lying inside. Nearest-neighbor and mutual-pair cut certificates survive deletion of other points. Consequently these are corners of the finite MST. Equivalently one may keep the original accepted family inside and perform only exchanges whose five points lie inside. Nonnegative expected gains per area converge to the respective Palm means by Mecke and monotone convergence applied to relative translations of the square. For a fixed finite tuple the proportion of permitted translations tends to one. No assertion that the whole-plane acceptance decision survives truncation is needed.

For each of the four choices of shortest spoke, the radial factors for the other three are $h r^2$, where $h=(1.04^2-1)/2=0.0408$. The shortest contributes $r\,dr$, and the angle of A is free. The largest gap fixes the enumeration, so there is no factorial and no reflection multiplier. The Poisson void probability for the remaining process is $\exp[-\pi(3.54r)^2]$. The added saving per area is strictly greater than
$$
 \frac1{10}\,4h^3(2\pi)(\pi/60)^2(\pi/90)
 \int_0^\infty r^8e^{-\pi(3.54r)^2}\,dr
 =\frac{4 h^3\cdot 2\cdot105}{10\cdot60^2\cdot90\cdot32\cdot3.54^9}
 >6\cdot10^{-15}.
$$
Here $\Gamma(9/2)=105\sqrt\pi/16$. The point and area intensities agree. Thus even using just $s_G\ge0.0072697$ and the fixed $0.656894$, this proves the conditional bound $C_{112a}\le0.649624299999994$.

For a deterministic bounded observation radius one can, for example, restrict $1/4<r<1/3$, inspect the radius 1.18 ball, and still obtain a positive event. The displayed integral uses all scales, each observable from a finite ball. See the audit for the bounded-radius variant.

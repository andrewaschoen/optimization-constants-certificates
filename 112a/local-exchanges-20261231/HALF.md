# Half of a disc union remains outside a new empty disc

**Lemma.** Let U be a finite union of unit discs in the plane whose centers are outside the open disc $B(Z,t)$, with $t>1$. Then
$$
 |U\setminus B(Z,t)|\ge |U|/2.
$$
No independence of the discs or restrictions on center separations are needed.

**Proof.** For $0<s<t$, compare the circumferences of radii $r=t-s$ and $R=t+s$ about Z. We prove that the covered arc length on the outer circumference is at least that on the inner one.

Fix a disc whose center is at distance $d\ge t$ from Z and whose inner arc is nonempty. Since $|R-d|\le|r-d|$, its outer arc is nonempty too. At radius b either arc has half-length
$$
 2b\arcsin\!\left(\frac{\sqrt{1-(b-d)^2}}{2\sqrt{bd}}\right)
$$
by the cosine law. The numerator inside the arcsine increases weakly when passing from r to R. With the numerator held fixed at the inner value, $b\mapsto b\arcsin(c/\sqrt b)$ is increasing on this interval. In fact the argument z is at most $1/\sqrt2$ initially, since $d>1$ makes the angular half-width less than 90 degrees. It decreases thereafter. The derivative is $\arcsin z-z/(2\sqrt{1-z^2})\ge0$. Hence each individual covered arc has weakly larger length on the outer circle.

To check the union, unwrap the inner circle to a line using arc length coordinates. The intervals and their centers are periodic, of period $2\pi r$. Remove duplicates and intervals contained in others, periodically. There are finitely many types, and the remaining left and right endpoints are increasing in center order. Assign each covered coordinate to the rightmost center of a remaining interval that covers it. The assigned centers are nondecreasing in coordinate order. Indeed if a center assigned earlier were to the right of a later center, its interval would end later too and would have been available at the later coordinate.

Translate each assigned piece by $(R/r-1)$ times its center coordinate. Each piece lies in the corresponding outer interval by the individual half-length inequality. The translations are nondecreasing, so the images are disjoint up to endpoints. They respect periods, sending a translate by $2\pi r$ to a translate by $2\pi R$. Consequently their total length per outer period is the inner covered length per period, even for arcs crossing the angular origin. Extra outer intervals can only increase the covered length.

Integrate in s. The covered area between radii t and 2t is at least the covered area within t, using polar coordinates in arc length form. This proves the lemma.

**Application.** If Z is a possible exterior nearest-neighbor threat at distance t in the normalized four-point problem, every named point must be at distance at least t from Z. Its own empty disc and the original four unit discs therefore have combined area at least $\pi t^2+|U|/2$. This improves the pure largest-disc bound for all far threats.

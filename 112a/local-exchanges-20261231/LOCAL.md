# A bounded observation rule for the extra claims

The [star](STAR.md) is already a bounded event regardless of any other choices. Here is an optional uniform localization of the much larger gains in [TRIPLES](TRIPLES.md) and [RESULT](RESULT.md). The original family is still Gupta's whole-plane accepted family. Only the **additional claims** need the following new local test.

Keep just components of threshold $r\le6$. At every owner vertex (the three points for a triple, the four for a quartet), require a point other than itself within distance 10 in each of the six standard angular sectors of 60 degrees. A point farther than 10 cannot have the vertex as nearest neighbor. The blocker in the same sector makes an angle at most 60 degrees with it and is strictly closer to the vertex than that point is. By the cosine law the blocker beats the vertex as a neighbor of the distant point. For points within 10 the incoming-neighbor test can be performed within 20. The owner vertices are at most two steps from B, so these tests and the near-point counts use only a radius 32 around B. Checking a reciprocal triple at C adds at most another 6. A radius of 40 suffices.

For reciprocal claims compare the two **certified lower scores** instead of the two realized gains. A triple's score is the new corner gain less the possible positive internal gain. This depends only on the displayed configuration. Pick the larger, which pays half the sum. For the quartet changes only the old substitutions touching its designated legs are needed once the allowed claims have been identified. The rule reads the previously accepted family as input. It does not assert that the entire old family is decidable from a uniformly bounded neighborhood.

## Cost of localization

The owner sets of size three and four are pairwise disjoint even before breaking reciprocal ties. For any owner vertex P the fourth-nearest distance $D_4(P)$ bounds the threshold r from above because fewer than four other points are strictly closer than r. Each certified extra score is at most $2r$ by the explicit lower-score formulas. In particular, for the split case only the guaranteed improvement (1) in PATH is credited. Assign a discarded score to any one of its owner vertices failing the required test. For r above 6 every owner vertex fails the $D_4\le6$ proxy. Counting even all possible failures gives, per unit area, loss at most
$$
 2\mathbb E_0[D_4\mathbf1_{D_4>6}]
 +12\cdot6\exp(-100\pi/6)<10^{-12}.
$$
Here the Palm law gives $\mathbb E_0D_4^2=4/\pi$ and
$$
 \Pr_0(D_4>6)=e^{-36\pi}\sum_{j=0}^3(36\pi)^j/j!.
$$
Apply Cauchy–Schwarz in the first term. For example use $3<\pi<4$, $e>5/2$, $\sum_{j=0}^3 144^j/j!<10^6$, and $(5/2)^{50}>10^{19}$. The per-area charging argument also follows directly by applying Mecke to the discarded owner marks and translating the anchor to the designated vertex.

The exact scalar checks give the untruncated lower expressions greater than 0.000118709 for the triples and 0.000006017 for the two-pair correction, plus 0.00000010 from the two outer-longest zigzags. The same rounded total **0.00012481** therefore holds under this bounded local screen. The only loss being bounded is the lower-score contribution, so the result remains valid when the retained reciprocal choice changes.

For the [ACUTE](ACUTE.md) addition the same screen and loss bound apply. Its trade score is the new gain less the possible C gain. Its extra half on a two-witness claim simply brings that credit to one full score. Thus the same $2r$ allowance per owner suffices. The untruncated rational lower expressions exceed 0.000118709 + 0.00001358 + 0.000006017 + 0.00000010, safely above the rounded 0.00013839 after the screen.

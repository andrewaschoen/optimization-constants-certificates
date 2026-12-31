# A linear phase estimate for short connecting arcs

Use the width-one strict model and the [one-dimensional phase bound](../angle/phase.md) for an interval whose two gates are separated by a line of normal n. Let \(x,y\in[0,\pi/2]\) be the absolute inclinations of their directed Q vectors relative to n, with lifts taken in the same acute chart. For this argument the interior of the arc need not stay in this chart. Use \(c=1.1026\). Suppose
\[
                         x,y\ge .75,\qquad h=(x+y)/2\ge.89 .
\]
Then the duration \(\ell\) of the arc satisfies
\[
                         \ell+c h>1.673 .                         \tag{1}
\]

Suppose otherwise. The angular speed bound gives \(\min|\theta|\ge h-\ell\ge(1+c)h-1.673>.19\), since from an interior value we pay the sum of the two absolute angular distances to the endpoints. Similarly \(\max|\theta|\le h+\ell\le1.673-(c-1)h<\pi\). Thus use [phase (1)](../angle/phase.md) with \(z_0=.19\) and the same proof as [balanced §3](../angle/balanced.md) through any obtuse excursions. In each endpoint bracket, let w denote its absolute inclination, u the signed shear angle in the favorable travel direction, and W the upper phase level, \(0<W\le\pi/2\). We may replace a negative endpoint u by zero to lower the bracket.

For integration positions \(v\in[w+u,W]\),
\[
   \tfrac12 h_W(v)\ge
       \frac{\sin(.19)}{\cos(v-.19)}
       \ge\frac{\sin(.19)}{\cos(.56)}>.22 .
\]
The first comparison uses \(\sin W\ge\sin v\) in the numerator. Therefore it suffices to prove for \(w\in[.75,\pi/2],\ u\ge0,\ u<\pi/2\),
\[
 \cos w\sec u+.22(W-w-u)_+ >
                           (1.673-cw)\sin W .                     \tag{2}
\]

For fixed u and W, the difference in (2) is concave in w on both sides of \(W-u\). Test the endpoints and that break if it occurs. At \(\pi/2\) the right side is negative. At \(w=W-u\), divide by \(\sin W\). It suffices that
\[
        \cot W+cW+\tan u-cu>1.673 .
\]
By the [sharp span constants](../angle/sharp-span.md), \(cq-\tan q<.022\) on \([0,\pi/2)\). Apply twice with \(q=\pi/2-W,\ u\) to get a lower bound \(c\pi/2-.044>1.687\).

At \(w=.75\) use \(\sec u\ge1+u^2/2\), obtained from \(\sec''\ge1\). Completing the square and allowing the positive part to be dropped gives a lower bound
\[
           .7316-\frac{.22^2}{2(.7316)}-.22(.75)+.22W
           >.5335+.22W .
\]
The right side in (2) is \(.84605\sin W\), bounded by its tangent at 1.31. Its intercept is less than
\(.84605(.9662-1.31(.2578))<.532\), and its slope is less than \(.84605(.258)<.22\). All rounded trigonometric comparisons follow by the alternating Taylor bounds through degrees 13 and 12 and the preceding partial sums. This proves (2). Applying it at both endpoints proves (1).

## Application to a common polar separator

Use [polar geometry](polar-geometry.md) with one common separating normal z in both intervals. Assume all four positive deviations \(x_i,x_j,x_k,x_l\) there are at most \(\pi/2\). All four actual gates are on alternating sides of the line through O with normal z. Indeed the two upper and two lower inward tips have the required weak signs, and the Q projections are nonnegative. The two mixed gaps \(jk,li\) can thus use (1) if all four deviations are at least .75 and their averages on those two pairs are at least .89. The two primary arcs \(ij,kl\) use sharp angular span. Adding gives
\[
             L> 2(1.673)-2(.022)=3.302 .
\]
Hence at \(L\le3.30\) such a polar configuration is excluded. The same proof applies to any four separated gates with this sign and angle pattern. It does not yet rule out small angular endpoints or two different separating normals.

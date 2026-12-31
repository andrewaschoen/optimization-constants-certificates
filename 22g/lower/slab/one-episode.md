# Eliminating one episode when there are four grid crossings

**Claim under review.** In [the enlarged square argument](enlarged-squares.md), one may use
\[
                         n+2M\ \ge\ 8.
\]
Consequently \(L>2.6059\) for folded Möbius strips with nontrivial core and no transverse intersections of relative interiors of projected creases.

Only \(n=4,M=1\) still needs exclusion. As before the trimmed width is normalized to one, \(1/\sqrt2<a<1\) is the side of each square, n counts boundary interface crossings, and M counts intervals of ruling labels with both endpoints in one closed square. Start within the sole such interval, which will be called the episode, in cell H. Use the embedded lift. If it requires walls, take the offsets sufficiently small to preserve n, the cyclic order of the crossing events in the oriented boundary and the order of their unoriented ruling labels. This is possible since the planar trimmed strip had transverse crossings away from creases, and no simultaneous events in the two ends of any ruling. Interpolating the ends of the remaining flat panels converges to the original interpolation there. All wall endpoints stay in their respective open cells. In particular there is still exactly one episode and no new crossing.

## One of the endpoints never leaves H

A tracked endpoint either stays in H or leaves and returns at a cost of at least two crossings. If only one endpoint leaves in a period, it uses all four crossings. There is a single outside excursion, since every return would initiate an episode. At each label outside the episode follow the last point of the ruling in the closed prism H in the direction toward the outside endpoint. This gives a simple arc on its boundary sphere, with ends at the two H interface events.

During the episode, after rigid motions put \(H=[0,a]^2\), with the two ruling endpoints continually ordered from smaller to larger in both planar coordinates. Indeed neither coordinate difference can vanish, since the other has magnitude at most \(a<1\). Their difference in \(x+y\) is at least one, so every ruling of the episode crosses the diagonal plane \(x+y=a\) in a single interior point. These points form a simple arc in the plane. Connect its ends to the two interface events along the end rulings. Those events occur at opposite ends of their respective rulings in the continuous ordering across the episode by Möbius exchange. Thus one connector has \(x+y<a\) in its interior and the other \(x+y>a\).

This proper arc in H is boundary parallel. The middle arc is in the diagonal plane with ends in the interior of the planar rectangle cut out by the prism. It can be straightened there with its ends fixed, or perturbed in a narrow neighborhood to be strictly increasing in \(x+y\) between short initial portions of the connectors. The two connectors are themselves strictly monotone in that coordinate. A proper arc monotone in that coordinate and joining two side faces is boundary parallel. For instance sweep it vertically upward to the top of the prism, keeping its two ends on their vertical side lines. The swept curtain is embedded by strict monotonicity and has its other boundary on the sphere. The sphere arc outside the episode now closes an unknot. This is a representative of the core because it traverses the base circle of rulings once with pauses at the two terminal subrulings. This rules out the first case.

## Both endpoints leave H

Each makes a two-crossing visit to a neighboring cell. The oriented boundary itinerary is therefore
\[
                     H,\ R,\ H,\ Q .
\]
Write \(I_1,I_2\) for the closed H intervals in the oriented label circle of period two. The two exterior intervals have lengths less than one since there is no other full-ruling episode. Both H intervals also have lengths less than one. Indeed if one had length greater than one, its self-overlap after translation by one would give one episode, and the second interval would lie in the translate of the first, giving another. Equality of length to one is excluded by genericity.

Lift the two H intervals as \([u,v]\) and \([s+1,t+1]\) in cyclic order. The inequalities on the four lengths imply
\[
 \max(u,s)<\min(v,t),\qquad \max(v,t)-\min(u,s)<1 .
\]
Use the oriented endpoint A for the interval \([u,v]\), with B its opposite, so B lies in H on \([s,t]\) in this base period. The intersection of these two intervals is the episode. The complementary gap
\[
                    G=(\max(v,t),\ \min(u,s)+1)
\]
has one endpoint in each of Q and R. They are distinct cells since there is just one episode.

If neither interval contains the other, the two events bounding the episode occur at opposite tracked endpoints on the same face of H. For instance if \(u>s\) and \(v>t\), A enters H from Q at u and B leaves into Q at t. The normal coordinate difference would have to change sign during the episode, which is impossible. The other order interchanges Q and R.

Thus one interval is strictly nested in the other. After relabeling and if needed reversing the order, assume \(s<u<v<t\). The episode begins and ends at A. It meets two distinct faces of H at the same coordinate corner, since A is strictly on one fixed side of B in each coordinate. Put that corner at the origin, with \(H=[0,a]^2\), Q its left neighbor, R its bottom neighbor. Let
\[
            X=(0,\xi),\qquad Y=(\eta,0)
\]
be the locations of A at u and v. Throughout this episode B is strictly larger in both coordinates and the diagonal plane \(x+y=a\) cuts all the rulings in their interiors.

At the ends of G, B leaves H through the left side and A enters H through the bottom side. By the adjacent-side argument of [enlarged-squares.md](enlarged-squares.md), there is an actual crease in this gap. Choose such a crease c, using a middle wall ruling if needed. The segment c joins the open cells Q and R. In projection it lies strictly in \(x+y<a\), and it has negative slope. Its part in H is either empty, a point at the origin, or the full segment of its line through H connecting the two incident sides. The isolated corner case is excluded by genericity.

## A core represented using three straight segments

Join X to Y inside H along the two end rulings of the episode, stopping at their intersections with \(x+y=a\), and follow the simple arc of intermediate intersections in that plane. Join the ends of c to X and Y using the corresponding boundary subarcs in Q and R. This is a core. Traversing from X to Y uses all labels from u to v, continuing on A in R to c in G, switching to B at c and continuing in Q to the next X at \(u+1\). End rulings and c give pauses in the base parameter, removable by a small intrinsic perturbation.

In Q and R the portions of this core are boundary parallel. For example in Q sweep the boundary subarc to first exits from Q along the rulings. The opposite endpoints lie outside the closed cell, since no ruling is contained in Q. At X the sweeping interval degenerates to a point, because the ruling goes immediately into H. At c it includes precisely the incident portion of c. Hence the sweep gives a disk with the rest of its rim on the prism sphere. Flatten both caps with simple planar projection in their assigned cells as in [squares.md](squares.md).

The middle arc in \(x+y=a\) can be straightened in its plane and moved a little toward \(x+y>a\) with a simple projection. Call the two remaining terminal segments \(T_X,T_Y\), directed from X and Y toward this middle arc. Their interiors lie in H below the diagonal plane. We may assume general position of their projected lines relative to one another and c. To see this, at each of X and Y vary its mate B slightly along the opposite side edge of its own flat panel. The old mate lies strictly inside H and in the interior of that edge. The matching of the two panel edges may be changed by an arbitrarily small increasing piecewise linear adjustment near the respective label, preserving their order and all cell memberships there. The two changes can be made independently, and the new terminal slopes each range over a nonempty open interval. This also avoids coincident ends on the diagonal. There are no other strands at that plane in the chosen representative.

All possible crossings are now between the three segments \(T_X,T_Y,c\). Nontriviality requires every pair to cross, since at most two crossings give an unknot. It also requires that
\[
  W=T_X\cap T_Y
    \quad\hbox{is encountered strictly before c along both terminal segments.}
\]
If W were encountered after c along both terminal segments, the two W letters would be consecutive in the cyclic Gauss word across the middle arc. This would give a removable loop. If W were encountered after c on just one segment, there would be exactly one intervening letter between the two W letters. This violates the parity rule, obtained by smoothing the crossing and counting intersections of two plane loops modulo two.

## Incompatible panel widths

If there were no crease in the episode then \(T_X,T_Y\) would belong to a single panel and could not cross. Use the first and last creases of the episode, with the incident edges of the flat panels at the walls in the lifted model. Each lies strictly above the line of c. Indeed the B endpoint of each has \(x+y>a\), which is above that line inside H. The whole crease is inside H and disjoint from c in projection, so its A endpoint is above the line as well.

Write \(W=(x,y)\), with \(x,y>0\), and let \(n>0\) be the slope of \(T_X\). At X the panel side direction enters from the left. It must point downward, since otherwise the determinant of this unit direction with the northeast ruling vector, whose two components are at most a, would have magnitude at most \(a<1\). Write the direction as a positive multiple of \((1,-h)\), \(h>0\). The A edge runs straight from X toward the first crease. X is below c's line by the crossing order, and this edge ends above it. It therefore crosses that line in H. At this crossing the ordinate is at most \(\xi<y\). Since the line of c has negative slope and W is below it, the abscissa of this crossing exceeds x. The edge stays in H, giving
\[
                \xi>hx.
\]
The full terminal ruling from X has vector \((d,nd)\), \(0<d<a\). The spacing of the two parallel panel side lines is one, so
\[
       d(n+h)=\sqrt{1+h^2},\qquad n+h>1.
\]
It follows that \(y=\xi+nx>(h+n)x>x\). Apply the same argument in reverse from Y with the coordinates interchanged, now using the last crease of the episode. It yields \(x>y\). This contradiction eliminates the last case.

## Averaged bound

The count with no episode in [enlarged-squares.md](enlarged-squares.md) gave \(n\ge8\), while for any positive number of episodes it gave \(n\ge4\). Exclusion of \(n=4,M=1\) above and evenness of n gives \(n+2M\ge8\). The unchanged averaged estimates therefore imply
\[
 L\ge \frac{8}{8/(\pi a)+2V_1/a^2},\qquad
 V_1=\frac4\pi(\sqrt2a\sin\beta-\beta),\quad \beta=\arcsin a-\pi/4.
\]
For \(\beta=119/250\) the right side exceeds 2.6059. For a rational check bound \(\sin\beta,\cos\beta\) from their alternating series through degree ten with the first omitted term, use \(a=(\cos\beta+\sin\beta)/\sqrt2\), \(3.1415926<\pi<3.1415927\) and \(1.4142135<\sqrt2<1.4142136\). The optimizing parameter has \(\beta=a/2\) and gives approximately 2.605950.

The argument is an independent research draft, awaiting review. The disjointness condition is used on actual projected creases in the last width argument and the no-episode count.

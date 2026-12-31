# Strict local minimality for every layer order near the eight-fold limit

Proof note, 31 December 2026. This extends [the six-comparison theorem](Local.md). Let $P_*$ be the limiting eight-vertex polygon in that note and use the same normalization and distance $\rho$.

**Theorem.** There are $\epsilon,k>0$ such that every admissible unit-width knotted eight-fold ribbon with $\rho<\epsilon$ has
$$
                       L\ge 2+2\sqrt2+k\rho .
$$
No layer order or knot type is prescribed. The statement is about a neighborhood of one degenerate polygon in the space of eight-fold inputs, with the indicated cyclic labeling. It does not establish a reduction to eight folds. The limit itself has coincident folds and is inadmissible. The known family approaches this local infimum.

## 1. Three pages

Use the doubled coordinates of Local. At the limit panels 0,1,4,5 are the triangle OPV, panels 2,3 the triangle OTV, and panels 6,7 the triangle OUP. The folds in three groups lie along three different sides of OPV.
$$
 \mathcal A=\{0,3,6\}\ \text{on OP},\qquad
 \mathcal B=\{1,5\}\ \text{on PV},\qquad
 \mathcal C=\{2,4,7\}\ \text{on OV}.
$$
In each group there is a common open subsegment. Take the respective points
$(.9,.9),(1+\sqrt2,1),(1.2,0)$.
Their barycenter Q is strictly inside all eight triangles and the three points are noncollinear. The three rays from Q to these points meet every fold of the corresponding group transversely in its relative interior. All these properties persist for sufficiently small perturbations. For example the three inequalities $0<y<x,\ x<2,\ x+y<2\sqrt2$ at Q suffice for the three triangles.

By (L1) all eight panels have a single stack order at Q and their comparisons hold throughout each overlap. Let $r_j$ be the distinct ranks. Lift the panels to those heights and connect incident panels vertically at their common crease. The following use of this picture only needs the interiors of the panels and folds. If necessary shrink the material width slightly first, keeping the chosen ray intersections and Q interior to the corresponding pieces. The new side points then lie inside the old strip. Distinct crease segments remain disjoint. (L2) prevents a nonincident panel at a strictly intermediate rank from meeting a connecting wall. Thus the horizontal panels and the vertical rectangles form an embedded strip, with the original centerline crossing order. At a possible centerline event on a wall, (L2) gives the same comparison on its incident panels. Equivalently smooth the vertical connections in small collars. The original type can also be read after an arbitrarily small regular perturbation in the strip.

Use a section crossing each vertical wall at the chosen ray point. On panel j join the incoming ray point to Q and then to the outgoing ray point. The two rays are distinct, so this is a simple interior arc except at its wall ends, by convexity. It gives the core knot. For instance move the wall crossings from midpoints along the creases, using straight joins on the horizontal panels, and replace the straight joins by the indicated broken lines across the triangles they bound. These are section isotopies in the embedded strip. A collinear intermediate join can simply be left straight.

In space the line through Q perpendicular to the plane is the spine. Each ray gives a half-plane bounded by that spine, called a page. In each page the section consists of disjoint rectangular arcs joining the pairs of heights $(r_{i-1},r_i)$ indexed by its folds. In particular two such pairs in the same page do not interleave. This conclusion uses actual layer order, not a drawing of the limiting coincident creases.

For any two pages project to the same side of the spine and the third to the other side, preserving height. Such a linear projection exists because Q is strictly inside the triangle of the ray points. Within each page deform the arcs to project as semicircles with their rank intervals as diameters. This is possible because disjoint systems of nested or separate arcs in a half-plane with the same paired boundary endpoints are isotopic relative to that boundary. For a direct construction, inside a large half-disk match the arcs and boundary, extend over each complementary disk by coning in disk coordinates, and isotope the boundary-fixing homeomorphism to the identity. These motions on the pages give a motion through embedded knots, since their interiors are disjoint. One can use polygonal approximations and a piecewise linear disk isotopy throughout.

Thus crossings in this diagram are counted by interleaved pairs between the two chosen pages. A shared endpoint is excluded from this count. The join at a shared endpoint is an isolated local arc and can be rounded in projection without a crossing. Distinct semicircles from the same page are disjoint, so triple points are absent. A nontrivial knot needs at least three crossings in each of the three choices. This elementary fact also follows by removing a simple curl from a diagram with one or two crossings. The double point order 1212 cannot occur in a plane immersion, since splitting at one crossing would leave two closed curves crossing transversely just once.

## 2. The cyclic order is forced

Treat the ranks on a circle for the purpose of counting interleavings. The two noninterleaving pairs on page $\mathcal B$ have disjoint open arcs I from 0 to 1 avoiding 4,5 and J between 4 and 5 avoiding 0,1. The numbers here are panel indices, located at their ranks. For labels x,y other than these four put
$$
 d(x,y)=|1_I(x)-1_I(y)|+|1_J(x)-1_J(y)| .
$$
The crossing counts between $\mathcal A,\mathcal B$ and $\mathcal C,\mathcal B$ respectively are
$$
 N=1_J(7)+1_I(6)+d(3,2),\qquad
 M=1_J(2)+1_I(3)+d(6,7).
$$
These formulas omit the four shared-endpoint pairs. For an ordered pair $(x,y)$, the value $1_I(x)+1_J(y)+d(x,y)$ is at most two unless $x\in I,\ y\in J$, when it is four. Since $M+N\ge6$, at least one of $(6,7),(3,2)$ is of the latter kind. The reflection symmetry $j\mapsto1-j$ on panels swaps these two tests while preserving I and J. We can take $6\in I,7\in J$.

Orient the circle to see 0,6,1 in order along I. The pairs $0,7$ and $6,5$ on page $\mathcal A$ must not interleave. Hence the six labels occur in order
$$
                        0,6,1,5,7,4 .
$$
Both 3 and 2 must lie between 6 and 5, both between 7 and 0, or both in the union of the intervals from 0 to 6 and 5 to 7. Otherwise their pair interleaves one of the two page-$\mathcal A$ pairs. In the first case $M\ge3$ forces $3\in I$, and then the pair $3,4$ interleaves $6,7$ on page $\mathcal C$. In the second case $M\ge3$ forces $2\in J$, and the pair $1,2$ interleaves $6,7$ on that page. In the last case $N\ge3$ requires 3 and 2 in different intervals, and $M\ge3$ decides which. This leaves
$$
                         \boxed{0,3,6,1,5,2,7,4}.             \tag{7}
$$
The index symmetry used above preserves this circular list up to a shift. No claim about cyclically shifting a physical stack has been used.

## 3. The three actual stack cases

Write j for the position in (7), starting at zero, at which the increasing rank list starts, allowing global rank reversal. The two symmetries of the limiting polygon are reversal of traversal keeping the two terminal vertices 7 and 3 fixed, and reflection exchanging its arms. On panels these act as $i\mapsto5-i$ and $i\mapsto1-i$ modulo eight. On the displayed list they send positions t to $t+4$ and $3-t$ modulo eight. On the cuts j they therefore act by $j\mapsto j+4$ and $j\mapsto4-j$ with reversal as necessary. There are three representatives $j=0,1,2$. Rigid normalization after these symmetries changes the distance to the limiting polygon by bounded factors, since the maps and inverses are smooth locally. It is enough to exclude a sequence with nonpositive limiting length quotient in each case.

For j=2 the six comparisons in Local hold, by direct inspection. For the other two cases the increasing lists are
$$
 \begin{array}{c|c}
 j&\text{panel indices in order}\\\hline
 0&0,3,6,1,5,2,7,4\\
 1&3,6,1,5,2,7,4,0.
 \end{array}
$$
In both, each of $F_3,F_7$ avoids panels 1 and 5. For j=0 we also have $F_0$ vs 1 and $F_4$ vs 5. For j=1 we have $F_0$ vs 4 and $F_2$ vs 5. In every comparison the panel lies strictly between the two incident ranks.

## 4. A second positive certificate

Use the definitions and equations (1)–(3) of [Local](Local.md). All signs below are obtained by the same interior-of-side test there. A diagonal exclusion puts a fold above the relevant side in n coordinate, and a horizontal exclusion below the corresponding side in y coordinate.

At O the extra two comparisons give respectively
$$
 \begin{array}{c|cc}
 0 & h\le m_2+m_7/s & y\le m_6+m_3/s\\
 1 & h\le m_3+m_7/s & y\le m_6+m_2/s.
 \end{array}
$$
In particular $H\le A+B$ in both cases. At T and U, comparisons with panel 1 give
$$
 h+2\alpha\ge h-m_2+2\theta_1,\qquad
 2\beta\le y-m_2/s+\theta_1+\theta_2.
$$
The pair with panel 5 gives
$$
 h+2\alpha\ge m_6/s+\theta_5+\theta_6,\qquad
 2\beta\le m_6+2\theta_5 .
$$
Subtract within the first pair and use the second component equation before (2) of Local. In the second pair use the other traversal's first component equation. This yields
$$
 \begin{aligned}
 W&\ge-2p-(1-1/s)y-(3/2-1/s)m_2-m_7/s+m_1/2,\\
 W&\ge-2q-(1-1/s)h-(3/2-1/s)m_6-m_3/s+m_5/2.
 \end{aligned}
$$
Since $3/2-1/s\ge1/s$, average these in (1) of Local to get
$$
 \dot L\ge -(2-s)Z-\tfrac12(1-1/s)H+
               \tfrac{s-1}{4}(A+B)+\tfrac12(I+K).
$$
Combine with (3) there in proportions $(2+s)/4,(2-s)/4$ as before. Substituting $H\le A+B$ gives
$$
       \dot L\ge \frac{10-7s}{16}(A+B)+\frac{2+s}{8}(I+K) .
$$
Both prices are strictly positive, since $100>98$. Thus every short advance derivative vanishes and $H=0$ is necessary for $\dot L\le0$. The two component upper bounds at O give $h=y=0$. Equations (2),(3) again imply $Z=W=0$. The two last bounds on W force $p=q=0$. Their four underlying comparisons are equalities, so $\beta=0$ forces $\theta_5=0$. The component equations give only the zero variation as in Local. This proves the theorem.

The classification applies to any sequence of nontrivial knot types with this eight-vertex limit. It uses no identification of those types. The [packet argument](Packets.md) addresses a sequence with additional panels of small total length.

## 5. The knot type also follows

All the surviving orders give the same knot up to mirror image, including for the arcs of [Packets](Packets.md). To see this, compactify three-space at infinity and add that point to the spine. In stereographic coordinates the compactified spine is a great circle on the unit three-sphere, and each page is a hemisphere bounded by that circle. Explicitly a point at height z and radius t in horizontal direction u goes to
$$
  \frac{(2z,z^2+t^2-1,2t u)}{1+z^2+t^2}.
$$
An orientation-preserving homeomorphism of the spine circle can match two sets of endpoints in the same circular order. Extend by acting on the angle of the first two coordinates while preserving their norm and the last two coordinates, fixing the circle where the norm is zero. This is isotopic to the identity by interpolating increasing lifts of the circle map. Reversal is handled by reflection. After matching the endpoints, the disk isotopies of §1 match the arcs on the three pages. For the eight-fold family the common rank order and ray groups are among those considered here. Its knot is a trefoil by the [explicit construction](../upper_trefoil/REPORT.md). Thus every nontrivial knot in the stated neighborhood is a trefoil or its mirror. This identification is not required for the lower bound.

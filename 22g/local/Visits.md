# Sharpness from eight ordered visits, allowing arbitrary subdivision

Extension, 31 December. Use [Local](Local.md), [AllOrders](AllOrders.md) and the lift in [the published packet proof](Packets.md). Besides the lift, this proof does not use the packet estimates.

**Theorem.** In doubled coordinates let
$$
 V=((1,1),(1+s,1),(s,0),(s/2,s/2),(s,0),(1+s,1),(1,1),(1,0)),\quad
 s=\sqrt2,\qquad H=2+2s .
$$
There exists $\eta>0$ such that a knotted ribbon under the problem's hypotheses whose centerline visits the eight open disks $B(V_i,\eta)$ in cyclic order after a plane isometry has length strictly greater than H in original units. Visits can be at interior points of edges. There are no other restrictions on the knot type, fold count, ranks or parity. The infimum under this restriction is H by the eight-fold examples.

Suppose otherwise. Take a sequence with errors tending to zero and length at most H. The sum of the eight chord lengths tends to $2H$, so the excess of arclength over the chord on each of the eight subarcs tends to zero. Use doubled arclength throughout, except in the objective L. The parametrizations converge uniformly to the polygon in arclength, and on each subarc the tangent converges in squared integral to the corresponding direction $d_i$, since $|p-d_i|^2=2(1-p\cdot d_i)$ for a unit tangent p. Identify the changing intervals by affine rescaling as necessary.

## 1. Rims, turns and alternating panels

Transport the rim labels on a cut-open copy, continuing over its ends if needed. Within each panel interpolate its two rim endpoints by the same affine fraction as on its core segment. The resulting rim paths have speed at most two and their midpoint is the core. Their difference C is also 2-Lipschitz. It is uniformly bounded. Otherwise its directions are uniformly near one line since the total variation is bounded, while $|\det(p,C)|=2$ on each panel would put all the tangents near that line, contradicting the two nonparallel limiting sides. Take a uniformly convergent subsequence. Each change of sign of the determinant is at a crease, across which reflection reverses the sign.

At each of the eight corners the limiting chord is the usual reflected one. To check this, take a panel on each side of the corner with tangents tending to the two nominal tangents and points tending to the corner. These exist by the integral convergence. On the intervening piece the sum of absolute changes of crease angle is bounded by a constant times its length, using $|C|\ge2$. Two reflections change direction by twice the consecutive line angle difference. An even number of reflections is impossible as the two limiting directions differ, even at a reversal. An odd number gives in the limit reflection in the line of the limiting C. Its width and the signs on the two sides fix the labeled chord up to the initial choice of labels.

In the interior of side i continuity and tangent convergence give $\det(d_i,C)=\pm2$ in the limit, with constant sign. Segments on which the actual determinant has the opposite sign have vanishing total length, since they require a fixed positive tangent deviation. The signs flip at all eight corners, so the ribbon is eventually annular. Indeed transport the labels once around from the interior of any one side. The signs at the same basepoint before and after agree in the limit, which precludes label interchange.

The two limiting rims on a side move parallel to $d_i$ with nonnegative advances by the speed bound and tangent convergence. One has equal endpoints by the list in Local, hence is constant. Call it S, the short rim, and call the other R. In the orthonormal frame with first direction $d_i$ and second $N_i=\tau_i Jd_i$ pointing toward S, put S at the origin. Here J is positive right-angle rotation and $\tau_i=\pm1$. Then the limiting long rim is $(t,-2)$, where t increases at twice core speed from $l_i$ to $h_i$. The limiting blades are the segments joining the origin to those points. In panel index order,
$$
 [l_i,h_i]=[-2,2s-2],\ [2-2s,2],\ [-2,0],\ [0,2],\
              [-2,2s-2],\ [2-2s,2],\ [-2,0],\ [0,2].
$$
These coordinates always refer to the nominal frame of the particular side.

## 2. Selecting the eight actual corner creases

Near each corner take a short fixed arclength window. Every crease there is a graph over a common interior piece of the limiting corner crease, and incident directions alternate uniformly near the two nominal directions as the window shrinks. This follows from the variation bound and a nearby panel with tangent close to the incoming direction. Select the outermost crease on the normal through the limiting midpoint, outward meaning away from the two adjacent limiting triangles. All such creases have the same order wherever they are simultaneously graphs on the common interval, by disjointness. There are creases tending to the nominal corner by the two-reflection argument. The selected crease must itself converge in parameter to the corner. Indeed every other fixed parameter in the window has a strictly more inward intersection with the normal, by the limiting pencil just found. This proves the assertion also for any subsequential limiting parameter of the selection. The selected crease has the incoming nominal tangent followed by the outgoing nominal tangent in the limit. For the opposite phase, one of its immediate neighbors within the window would be farther out, since both rim advances are positive and the corresponding panel direction points strictly outward on departure or inward on arrival. To justify the neighbor assertion, if the departing panel goes the wrong way its length must tend to zero by integral convergence, so it ends inside the window. Positive advances move both endpoints strictly to the outward side of the selected line, and its neighbor also spans the normal test. This is impossible.

Divide at these eight actual creases. A **run** goes from selected crease i to selected crease $i+1$. Its first and last panels are forward, with the determinant sign of the nominal side. Forward and backward panels alternate, and the sum of the backward lengths tends to zero. The latter follows on the interior from §1 and on the two end pieces by shrinking their lengths. Forward directions are uniformly close to $d_i$, by pairing reflections across the intervening backward panels, whose total angular cost is bounded by a constant times their total length. The total forward short advance tends to zero, by convergence of the rim endpoints and vanishing backward length.

In the limit both adjacent runs at a corner lie in the inward half-plane of that crease. On any ray from an interior common point Q to a fixed point strictly inside the nominal corner crease, the farthest crease intersection among the portions of the runs leading from Q to that corner is at the selected crease, provided those portions reach that far and stay on the corresponding side of Q in the pencil. Indeed any maximizing sequence must tend to the corner parameter. Every other blade on that side, including any approaching the blade through Q, has a strictly smaller radial intersection in the limit. The only point shared with the extreme blade in a run's pencil is the pivot S, which is excluded from this test. For the creases tending to the corner the order at the normal test persists at the ray by disjointness on compact interior subsegments. We next justify the required portions and intersections.

## 3. The page construction for split panels

Take Q tending to the strict interior point of AllOrders, avoiding the images of all backward panels and all crease lines. Such choices exist since the sum of areas of the backward panels tends to zero (twice their doubled core length). Each run has exactly one panel over Q. To see this, use the sign of Q against each crease line, with the oriented chord from S to R in the run's labels. At the extremes the signs are opposite. A line near Q here has its segment spanning a neighborhood of the intersection, since a limiting blade through Q has Q strictly between its endpoints. A sign change occurs exactly when a panel contains Q. Indeed Q lies strictly between the two side rim lines for every forward panel by convergence to the nominal strip, and a forward panel lies between its two consecutive crease lines with a fixed order of signs. For a backward panel, a putative sign change would also put Q inside it. Its two creases must converge to the same blade through Q and Q is away from the endpoint lines, since the reflected direction makes an angle bounded away from zero with that blade. A backward panel has the reverse order of signs. Thus all changes are forward and there is exactly one. These arguments use compactness to exclude failures on any subsequence.

Use the three rays of AllOrders §1, with the new Q. On either side of the Q panel in each run, every preceding or following crease meets the ray to the appropriate end in its relative interior. In the limiting pencil the blades from the one through Q to the extreme one meet that straight ray transversely from Q to the designated point. The ray line avoids the pivot and all intersection fractions are bounded away from the two blade ends by compactness. The actual intersections persist. The established side of Q puts each at a positive radius, even for blades converging to the one through Q. This argument also works for every other fixed interior test point of the end segment. A join between successive crease intersections is inside the intervening convex panel, even if it runs backwards in radius. On the Q panel join through Q itself. After lifting, the prescribed section is a core knot by the same triangular disk isotopies as for Packets. These are simple arcs on the three pages. Thus the rank classification in AllOrders applies and so do its three classes, after passing to a subsequence and using symmetries. Nested arcs give the required radial comparisons **at the selected creases** by §2.

To use a long rim as an intervening boundary one needs a further argument given in §6.


## 4. The scale and the return cost

Normalize the selected creases by fixing $Y_7=O$ and the direction of $Y_7X_7$, as in Local. Take as scale $\sigma$ the sum of the largest displacement of their labeled endpoints, all forward short advances and all backward advances on both rims. This is positive and tends to zero. All forward directions deviate by $O(\sigma)$ from nominal. In fact they differ from one another on a run by at most a constant times the total backward advances, and the displacement of the selected long endpoints then fixes their common direction to that accuracy. The long forward advances on a run sum to $h-l+O(\sigma)$. In the rest of the proof omit i when considering one run.

Index each backward panel by $t=l+$ the preceding total **forward long** advance, clamped to $[l,h]$. Every actual crease at such a station has S endpoint within $O(\sigma)$ of the pivot and R endpoint within $O(\sigma)$ of $(t,-2)$. These statements hold at both ends of a backward panel since its length is $O(\sigma)$. Use m for the limit of the total forward short advance divided by $\sigma$, and b,c for the weak limits of the nonnegative measures of backward long and backward short advances divided by $\sigma$, indexed by t. Pass to subsequences for these and all finitely many normalized endpoint variations. Reflection across the blade gives the backward direction in the run frame, uniformly to $O(\sigma)$,
$$
       u(t)=\frac{(t^2-4,-4t)}{D(t)},\qquad D(t)=4+t^2 .
$$

**Disjointness gives**
$$
                       m\ \ge\ \int dc .                         \tag{12}
$$
Here is the endpoint issue in this inequality. Between two ordered creases at distinct limiting parameters $a<b'$, put $\Delta=(\Delta_x,\Delta_y)$ for the displacement of the S endpoint divided by $\sigma$. At least one of
$$
           \Delta_x+(a/2)\Delta_y,\qquad
           \Delta_x+(b'/2)\Delta_y
$$
is nonnegative in the limit. If both were strictly negative the two segments would cross, since solving with directions $(a,-2),(b',-2)$ gives two strictly positive intersection parameters of order $\sigma$ near the S endpoints. If the first crease is the selected initial crease and both tend to l, the same conclusion holds with l. Indeed the second lies inward on the common subsegment, and both S endpoints are within $O(\sigma)$ of the pivot. Compare at a common tangential coordinate a sufficiently large constant times $\sigma$ from the pivot, just as in Packets §3. The error from the two slopes relative to the nominal crease is $o(\sigma)$. At h the same argument works when the last crease is selected, with the direction of comparison reversed to give the same sign for the forward difference.

For precision split the backward steps in order into negative ($t\le0$) and positive ($t>0$). Partition each half interval into fixed bins of mesh at most $\nu$, using non-atomic interior cuts for c. For the negative steps, put a divider immediately **after** the last backward panel in each occupied bin, starting with the initial selected crease. For the positive steps go in reverse, putting dividers immediately **before** the first backward panel in each occupied bin, starting with the final selected crease. These blocks are disjoint in panel interiors. In each block all its backward steps lie in the bin. One can pass to further subsequences for the occupied bins and limiting stations and advances of their dividers. If both limiting stations agree at an interior bin boundary, the backward short mass of this block is zero by the non-atomic choice. Coincidence at the selected extreme was addressed above. When l is zero, every backward step has a positive station because it is preceded by a strictly positive forward long advance. When h is zero, all steps including any clamped to zero belong to the negative block construction.

On a negative block $\Delta_y$ is nonnegative in the limit, so the comparison with the right station $b'$ holds. For every backward step of the block its t differs from this station by at most $\nu+o(1)$. Projecting its direction by the functional $(1,b'/2)$ gives
$$
 \frac{t^2-4-2tb'}{4+t^2}=-1+\frac{2t(t-b')}{4+t^2}.
$$
On a positive block $\Delta_y\le0$ in the limit and the left station gives the analogous bound. The projection of a forward short advance is $1+O(\sigma)$ per unit. Summing the block inequalities gives $m\ge(1-O(\nu))\int dc$. Letting the mesh go to zero proves (12).

## 5. Linear response to a backward step

Use global counterclockwise angles, so the run frame has orientation $\tau$. A backward advance b on the long rim and c on the short rim changes the forward angle across that panel, to first order, by
$$
             \omega=\frac{4\tau(c-b)}{D(t)} .
$$
Indeed two reflections cost twice the angle change of the chord. Its displacement is $(b-c)u(t)$ and $\det((t,-2),u(t))=-2$ in the run frame. All omitted errors are bounded by a constant times $\sigma$ times the actual backward advances, before division by $\sigma$. Thus they are summably negligible.

By linearity separate the first variation into ordinary eight-vertex motion (move the eight selected midpoints) and the response at **fixed midpoints** to the backward measures. In the latter calculation use two generators of mass D at t, indexed by $g=0$ for b and $g=1$ for c. Integrate their responses against $db/D,dc/D$. For each generator
$$
 \omega=4\tau(2g-1),\qquad
 \theta^-=\frac{4\tau t-\omega(h-t)}{h-l},\qquad
 \theta^+=\theta^-+\omega,\qquad
 \dot L=2 .                                                     \tag{13}
$$
The angles are the initial and final forward angles on the run. The transverse core displacement multiplied by two is
$(h-l)\theta^-+(h-t)\omega-4\tau t=0$, using global left normals. The longitudinal cost in original units is $D(1-u_x)/4=2$. These formulas also follow by summing the actual panel vectors. A unit of angle change affects all later forward panels whose total doubled core length is $(h-t)/2+O(\sigma)$, uniformly. Endpoint displacements contributed by this generator are found by differentiating the reflection formula of Local at fixed selected midpoints with the incoming and outgoing angle changes just computed. All other runs have zero direction changes for that generator. For ordinary motion the direction changes are the usual derivatives of the midpoint edges. This proves the decomposition without any need to realize the individual generators as closed ribbons.

The forward short variation m on any run is its S endpoint difference dotted with the nominal direction, less the integral of $u_x\,dc$ on that run. For a generator this last subtraction is $g(t^2-4)$. In the positive certificate we will use $m-\int dc$, so the combined subtraction is $2gt^2$. **Equivalently**, in computing the residual cost relative to the ordinary endpoint prices, add the weight of m times $gD$ to the residual computed using m itself.


## 6. Reaching an intervening long rim

At a fixed interior long-rim station $\xi$ which is not an atom of b or c, the normal displacement of the rim to first order is well-defined. In a global left normal $Jd_i$ coordinate, take the starting long endpoint variation, add $(\xi-l)\theta^-$, and add the following contribution per generator on that run (integrated as in §5)
$$
 \mathbf 1_{t<\xi}\big((\xi-t)\omega-4(1-g)\tau t\big).           \tag{14}
$$
For ordinary motion there is just the starting endpoint and the direction term. This formula follows by summing the turns and long-rim displacements up to the given station. Every actual forward rim line at stations tending to $\xi$ has this normal variation evaluated at $\xi$, provided the line is used on or near its longitudinal interval. Indeed changes of the upper integration limit in a shrinking neighborhood of a non-atom have vanishing normalized mass. For a forward panel extending across $\xi$, use just its initial part, with constant direction. All remainder estimates in §5 are uniform.

Move the nominal rim point by its predicted normal displacement times $\sigma$, and then a further $\epsilon\sigma$ strictly inward, for fixed $\epsilon>0$. Call this point W. Choose $\xi$ so that the ray from Q to W limits to a line avoiding the pivot of this run. The excluded value, if any, need not be used. We only require the open part of the long side also in the relative interior of the tested extreme crease. On that ray there is a path in this run from the sheet at Q to a point projecting to W. Here are details to handle many narrow panels.

The blade through the nominal rim point separates the pencil at station $\xi$. Suppose it comes after the blade through Q, the other case being obtained by walking the run in reverse. Traverse consecutive crease lines from the Q panel toward the end until the first line beyond W, judged by which side contains W. A line precisely through W can be avoided by an $o(\sigma)$ perturbation of W. For every intervening line that separates Q from W, its intersection with their segment lies on the actual crease. For limiting stations strictly before $\xi$ this holds by transversality and interiority, including the blade through Q. For stations tending to $\xi$, compare with the long rim line of the adjacent forward panel. At W that line has strict inward slack by (14), and Q lies strictly inside the rim half-plane. At the intersection the other, short rim constraint has fixed slack. Thus this intersection too is interior to the crease. Every blade has an adjacent forward panel, by alternation. The first change of sides around W is across a forward panel. For detail, take each blade functional positive toward later stations, so W initially has positive sign and is now to have negative sign. If the panel were backward, every point of its initial crease has positive sign for its final crease, by strict advances and disjointness. The initial crease intersection already reached on the ray is such a point. The final functional increases along the ray since its limiting blade is the one through the rim point and the ray comes from an earlier station. Thus W cannot have negative sign. If the transition occurs in the Q panel itself it is already forward. In reverse traversal reverse both the sign convention and the order of stations. The limiting station of this forward panel brackets $\xi$, so W is strictly between its rim lines as well. This proves the path assertion, by joining the intersections in the panels and ending in that forward panel. In case W and Q are in the same forward panel the single segment suffices.

Now suppose the rank of this run is strictly between those of the two incident runs of the tested corner. The path to W is disjoint from the tested page arc because the runs are different material pieces. It starts on the spine inside that arc's interval, so separation by the arc and spine forces W to be no farther out than the maximum of the arc. As in §2 that maximum is on the selected crease. One may shrink the working strip separately for each finite test, after choosing all the interior intersections. The ordering at Q is unchanged. Divide by $\sigma$, let $\epsilon\downarrow0$ and take one-sided limits along interior non-atoms to the endpoint of the desired comparison. This gives the same outward normal comparison as in Local with (14) for the long rim. The radial projection factor is positive and common to the two compared lines.

At T and U the long-rim station is 0, so any atom at the test station has zero jump in (14). At O the tests involve only the initial or final station of a long rim of panels 0,1,4,5. Compared with the actual selected long endpoint, the interior limit of the rim can move inward by at most the mass of b at that endpoint. Only the backward long advances contribute to this jump, by their unit normal component bound. This possible loss must be deducted from the corresponding generator price.


## 7. The compensated linear certificates

Use the tested rank representatives j in AllOrders. Put $r=1/s,\ k=(2+s)/8,\ z=3k/2,\ C_0=(4s-3)/8,\ u=(4+s)/16,\ v=3/8$. Denote the outward gap of corner i against a long rim of run a by $R(i,a)$, and against a contained crease by $F(i,a)$. The latter uses the selected crease lines. For the former use (14) at T or U. At O provisionally use the selected long endpoint itself and charge the possible loss separately. The following table gives the sums of gaps at the two sets of tests.

| j | at O, denoted by G | at T on the diagonal and U on the horizontal, denoted by K |
|---|---|---|
| 2 | $R(6,1)+R(4,0)$ | $R(3,4)+R(7,5)+F(3,0)+F(7,2)$ |
| 0 | $F(0,3)+F(4,7)$ | $R(3,1)+R(7,5)+F(3,6)+F(7,2)$ |
| 1 | $(R(0,4)+R(6,1)+R(2,5)+F(4,7))/2$ | same as j=0 |

All comparisons use the rank intervals from Packets §4. The averages for j=1 are now equal. By §§2,3,6 we have $K\ge0$ and $C_0G\ge-\sum_i\lambda_i\int db_i$, with $\lambda_i=C_0$ on 0,1 in case 2, $C_0/2$ on 1,4,5 in case 1, and zero everywhere else.

On ordinary midpoint variations the following is an identity:
$$
                 \dot L=\sum_i w_i m_i+C_0G+kK .
$$
For case 2 the weights in panel order are
$$
 (z,z,(12-7s)/16,(3s-4)/16,k,k,(3s-4)/16,(12-7s)/16).
$$
For cases 0 and 1 start with $(k,z,u,v,k,z,u,v)$, then respectively subtract
$$
 C_0(0,0,0,r,0,0,0,r),\qquad
 C_0(0,0,(1+r)/2,(1+r)/2,0,0,(1+r)/2,r/2).
$$
These follow from the exact pre-H combinations of Local and Packets, using the actual gap sums above at O. For example $G=-H+r(m_3+m_7)$ in case 0, in the notation for H of Local (the sum of two normal displacements). All weights are positive.

For a generator (13) of mass D on run i the residual to test is
$$
  2-\sum_a w_a m_a-C_0G-kK+gDw_i-8(1-g)\lambda_i.             \tag{15}
$$
The last term covers the possible endpoint loss since $D\le8$. For a long generator the residual is constant. Indeed the two angles in (13) are then constant and the jump term at $\xi=0$ in (14) cancels identically. For a short generator (15) is quadratic on each side of zero, since all angles are affine, (14) uses at most one kink at zero, and the two short-advance subtractions together contribute $2w_i t^2$. At t=0 the two expressions agree.

The exact finite check in [visits.py](visits.py) gives (15) above $1/10$ everywhere, using the three samples per interval to reconstruct each quadratic, then checking its vertex if internal. The field is $\mathbb Q(\sqrt2)$. There are 12 nonempty subintervals per stack and 8 long generators. The smallest computed margins in order 2,0,1 are approximately .18788, .43141 and .51465. See [expected output](visits.txt) and the second calculation in §8.

Adding the generators and the ordinary variation and using the gap inequalities gives
$$
          \dot L\ge\sum_i w_i\left(m_i-\int dc_i\right)
               +\frac1{10}\sum_i\int\frac{db_i+dc_i}{4+t^2}.
$$
Thus (12) and $\dot L\le0$ force every backward mass and forward short variation to vanish. The remaining variation is ordinary. All the displayed gaps are nonnegative and vanish, and so do the m terms. The rigidity argument of Local and AllOrders applies. In cases 0 and 1 the two component estimates at O again force $h=y=0$ since their sum is zero, and the T,U comparisons are unchanged. The normalization therefore makes every selected endpoint displacement vanish to first order. This contradicts the definition of $\sigma$.


## 8. Independent evaluation by signed widths

A second calculation is available in [dual.py](dual.py). It uses the listed endpoint coordinates, the same arithmetic type and a different differentiation. In a variation put $q=X_i-Y_i$, let a be the outgoing angular variation at that corner, and let f be the mean of the incoming and outgoing variations. Then
$$
 \dot q=fJq+(a-f)\frac{q\cdot d_i}{q\cdot Jd_i}q.
$$
This enforces the angular change f and the outgoing signed width. The incoming signed width is checked separately. The endpoint variations are the midpoint variation plus or minus $\dot q/2$.

Compute the ordinary residual, using m given just by forward endpoint projection and using the uncorrected initial direction of each long contact, treating start and end angles on each run as independent. Let A and B denote the coefficients of its start and end angles on a given run. The residual vanishes when both are replaced by the ordinary direction variation of that edge, as checked on the 16 midpoint basis vectors. Define
$$
 a_*=\frac{4\tau(hA+lB)}{h-l},\qquad b_*=\frac{8\tau(A+B)}{h-l}.
$$
Then the long and short prices in (15) are respectively
$$
 2+a_*-8\lambda_i,\qquad
 2-a_*+b_*t+2w_it^2+4k\min(t,0)\mathbf 1_{\{i\text{ has a T or U long contact}\}}.
$$
Indeed the angle terms follow by (13), and the last term is the only nonzero correction from (14) at zero, projected on the outward normal $-N_i$. Here is a small table for hand checking. Lists run from 0 through 7. Put $p=1+s/4,\ q_0=1-s/4,\ f_0=-3/2-s/4$.

* At cut 2 the a list is $(1,1,s,s,0,0,s,s)$, and the b list is $(p,-p,q_0,q_0,-s/2,-1,-q_0,-q_0)$.
* At cuts 0 and 1 the a list is $(1,0,s,s,1,0,s,s)$, and the b list is $(1/2,f_0,d,d,1/2,f_0,d,d)$ with d equal to $q_0$ at cut 0 and $s/8$ at cut 1.

The second checker bisects each sign interval twice. If a quadratic takes values u,v,w at the left end, midpoint and right end of a subinterval, its Bernstein coefficients are $u,2v-(u+w)/2,w$. Each exceeds $1/10$ in these tests. Nonnegativity of the Bernstein basis and its sum one give the uniform price estimate. This is independent of computing the vertex of a quadratic.

## 9. A linear stability consequence

Let d be the infimum of the maximum visit error in doubled coordinates over the choices of cyclic visits and single plane isometry. For some $\eta,\kappa>0$, whenever $d<\eta$ and the knot is nontrivial,
$$
                          L\ge 2+2\sqrt2+\kappa d .
$$
Indeed a counterexample sequence would have $d\to0$ and $L-H<o(1)d$, with visits approximating the infimum to an error tending to zero. By the strict result only positive d needs consideration. The chord lower bound gives convergence of length, which is all that §§1–3 used of the original sublevel assumption. Once the eight actual corner creases have been selected and normalized, their midpoints are possible visits. Hence $d\le\sigma$ in §4 and the limiting normalized length variation is still nonpositive. The rest of the contradiction is unchanged. The strict theorem also covers $d=0$, using visits arbitrarily close to the infimum.

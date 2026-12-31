# A sharp neighborhood allowing an unbounded number of creases

Proof note, 31 December 2026. Read [Local](Local.md) and [AllOrders](AllOrders.md) first. Indices, rim labels, directed angles, doubled coordinates, and the length L in original units are as there.

## Statement and topology of convergence

Choose eight principal panels in order, labeled 0 through 7. Let the endpoints of their directed core segments approach the corresponding eight ordered pairs of vertices of the limiting polygon of Local, up to a single plane isometry for each configuration. Assume that the sum of lengths of **all** remaining core segments tends to zero. Equivalently take a neighborhood by bounding both the largest of these endpoint errors and the extra length by a common small number. Write packet i for the consecutive creases connecting principal panels $i-1,i$, including both ends of the intervening short part. The number of creases of each ribbon is finite but need not be bounded along a sequence.

**Claim.** In a sufficiently small such neighborhood every admissible knotted ribbon has
$$
                                  L>2+2\sqrt2 .
$$
The infimum in each such neighborhood is exactly this value by the known eight-fold family. The knot types may vary. A Möbius strip cannot occur sufficiently near the limit in this topology, as is proved below. This is not yet a statement about arbitrary uniform convergence of core curves, which could split a long panel into several long pieces.

We argue on a hypothetical sequence with $L\le 2+2\sqrt2$. All estimates below are along this sequence. The sum of extra core lengths in doubled coordinates is denoted by e.

## 1. Order and radial extent

Track both material rims through a packet. On a panel the two rim displacements are positive multiples of its directed unit vector, and the multipliers sum to twice the doubled core length. Thus the variation of the oriented crease chord in one packet is at most $2e$, and its length is at least two. Its angle has total variation $O(e)$. Two consecutive reflections change direction by twice their line angle difference. An even packet would therefore leave the principal direction unchanged in the limit, which never happens here. All eight packets are eventually odd, so there are two globally labeled rims. Every crease in packet i tends uniformly to the corresponding segment in Local. Indeed reflection in the first line takes the incoming direction to within $O(e)$ of the outgoing one. For distinct limiting unit directions this fixes the limiting unoriented line uniquely, and the width and midpoint fix the segment. Choose the labels X,Y as in Local.

Use Q and the three pages of AllOrders. Every principal panel contains Q in its interior. Each ray crosses every crease in its group transversely in its interior. One can also aim at any fixed point strictly within the common limiting subsegment of the creases being tested, for all sufficiently late sequence members. The tiny intermediate panels stay near the limiting crease and miss Q.

Here is a way to use the pages without any global stack assumption on the small panels. First decrease the working width slightly on each finite input, preserving the strict interior ray and Q tests used at that stage. Use the [projection-preserving lift](../lower/gate/fans.md) of this narrower strip. Here are the details relevant to its boundary. Every new boundary point off a crease was an interior point of a face before shrinking. A planar fiber contains at most one crease point, which is interior to the original crease. The original (L1) orders its other sheets. A sheet there overlaps both incident faces on their common side nearby and has the same comparison to both by (L2). Hence the fiber has an order with the crease as a single point. To see that the comparisons are consistent at the crease, move a little to its common side where all these original faces have interior, and apply (L1). Subdivide by the planar edge arrangement, then barycentrically, pulling back the subdivision to the strip. Give every material point above a subdivision vertex its fiber rank there and interpolate on simplices. On each open cell distinct sheets have constant comparison, which can only weaken to equality by coalescence on its boundary. The strictly positive barycenter weight on the cell interior gives strict comparison there, also for cells of dimension one or zero. This is a PL embedding realizing the prescribed core crossings. Connect the consecutive crossings along the ray through the little panels, and through Q on each principal panel. Convexity keeps the straight joins inside their panels. Consecutive ray points are distinct by disjointness. The section is isotopic to the core by sliding the crease points, then replacing the straight principal joins across the triangles through Q. A packet gives a simple arc in its page with endpoints on the spine indexed by the two incident principal ranks at Q. Its interior misses the spine and its largest radius is attained at an actual crease, even if it doubles back many times. The order proof of AllOrders §§1–3 applies verbatim to these disjoint arcs. Thus one of the three stack classes there is necessary for every knotted member.

Two consequences will be used on a ray through any fixed interior test point as above.

* If the rank interval of one packet strictly contains that of a second in the same page, its maximum radius is at least that of the second. The second arc lies in the disk bounded by the first and its spine interval. This follows from separation in the half-plane, since the second arc starts at an interior point of that interval.
* If a principal rank strictly between the two ends has a panel whose radial exit is on a long rim, the packet reaches at least that exit radius. Otherwise the entire packet arc projects inside that principal panel. The difference of heights to its sheet is continuous and never zero along the arc but has opposite endpoint signs.

For the second test the limiting point is strictly inside the indicated long rim, with all other boundaries strict. For a new ray the arcs of the tested packets can be taken without constructing the rest of the knot, so only those packets need to meet this ray.

## 2. The scale for small pleats

In packet i number its creases $0,\ldots,2r$ temporarily. The intervening panels going from even to odd indices are called outgoing, and those from odd to even incoming. Their directions approach the respective outgoing and incoming principal directions uniformly by the two-reflection estimate. In particular, the advances of the outgoing panels point strictly toward the inside of the nominal crease line and the incoming ones point strictly outward. The positive normal component in absolute value on either side tends to a common constant $b_i>0$. This is $1/s$ at packets 0,2,4,6 and 1 at 3,7.

Select the outermost crease by intersecting a normal through the limiting midpoint and taking the farthest in the outward direction. On any compact subsegment of the open limiting crease this same crease stays outermost in normal coordinates for all late sequence members. Otherwise two actual creases would intersect. The same holds on any fixed transverse ray from Q meeting that subsegment from inside, by the graph description of these almost parallel lines. The selected index l is even. Each odd crease lies strictly inward of both neighbors at the normal test, since for each intervening panel the two endpoints advance positively in its direction, whose normal component has the indicated strict sign relative also to the actual bounding lines.

For each rim separately set
$$
       E_i^*=\sum_{j=0}^{2r}(-1)^j E_{ij},
       \qquad E=X\text{ or }Y.
$$
These virtual endpoints equal the first endpoints plus all incoming displacements, or the last endpoints minus all outgoing displacements. Relative to the selected crease they include precisely all incoming displacements after l and the negatives of all outgoing displacements before l. Call these two groups the omitted motions and let D be the sum of their **positive advances on both rims**, over all packets. Thus the selected endpoints differ from the virtual ones by at most D. In particular $D\le2e$.

The effective panel i comprises the principal panel, all outgoing panels in packet i and all incoming panels in packet $i+1$. Denote the sum of its advances on the nominally short rim by $M_i$. All $M_i>0$ and tend to zero. Gauge by putting $Y_7^*=O$ and making $Y_7^*X_7^*$ horizontal to the right. Define
$$
 \sigma=\max_{i,E}|E_i^*-E_i^{\rm lim}|+\sum_i M_i + D.
$$
This is positive and tends to zero. We need errors small compared to this scale even when $e/\sigma$ diverges.

For a tiny incoming panel its angular difference from the incoming principal panel is at most a constant times the sum of outgoing advances on both rims **before** it. This follows by pairing the preceding reflections, each pair costing twice the change in crease angle across the outgoing panel between them. For an outgoing panel the analogous bound looks backwards from the outgoing principal panel and counts the incoming advances **after** it. Multiplying by each tiny advance and summing gives $O(eD)$. Indeed every ordered pair of an outgoing followed by an incoming panel uses either an outgoing before l or an incoming after l. Consequently
$$
 E_{i+1}^*-E_i^*=a_i^E d_i+O(eD),                           \tag{8}
$$
where $d_i$ is the actual principal unit direction and $a_i^E$ the effective positive rim sum. This uses the exact two formulas for the alternating sums. In particular $L=\sum_{i,E}a_i^E/4$.

The virtual chord also has the correct reflection law to $O(eD)$. Write $C_j=X_{ij}-Y_{ij}$ and take a smooth local branch f of the chord angle. The alternating sum of $f(C_j)$ is the mean of the two principal angles modulo $\pi$, by successive reflection. Leave index l unpaired, and group all terms before and after into adjacent pairs. Their total chord differences have sum of norms at most the omitted advances in this packet. Linearizing each difference at $C_l$ costs $O(eD)$ in total, by the bounded second derivative of f. Hence
$$
             \sum_j(-1)^j f(C_j)= f(X_i^*-Y_i^*)+O(eD).
$$
For width, the virtual chord differs from the first chord by a signed sum of incoming displacements. Its determinant with the incoming principal direction is unchanged to $O(eD)$, by the same pair estimate as (8). The analogous outgoing test follows from the last chord. The signed widths are therefore the prescribed ones to $O(eD)$. These arguments apply also at a reversal.

Taking midpoints in (8), the virtual polygon has nonvanishing edges and unit directions within $O(eD)$ of the principal ones. Its ordinary reflected crease formula agrees with the virtual endpoints to $O(eD)$, by the angle and signed width tests, since the limiting incident directions are distinct. Its perimeter in original units agrees with L to $O(eD)$. As $eD=o(\sigma)$, all first variations and identities (1)–(3) in Local hold for the virtual endpoints, dividing by $\sigma$ and passing to a subsequence. Here $m_i=\lim M_i/\sigma$. All normalized quantities in the definition of $\sigma$, including the two groups of omitted advances per rim per packet, may be assumed convergent. The length variation is nonpositive.


## 3. Loss at a contact

At a limiting crease point t let $\delta_i(t)$ be the first-order inward normal displacement of the selected crease relative to the virtual one. This is affine along the segment. At each endpoint its value is $b_i$ times the sum of the two corresponding normalized omitted advances on that rim, since each of their limiting directions has this same positive component in the formula for virtual minus selected. In particular $\delta_i\ge0$.

**Endpoint control.** If the incoming rim at an endpoint is the short one of effective panel $i-1$, then $\delta_i\le b_i m_{i-1}$ there. If the outgoing rim is short, then $\delta_i\le b_i m_i$ there. Here is a detail needed when e is much larger than $\sigma$. In the first case the virtual endpoint is within $O(\sigma)$ of the first actual endpoint, by the total short advance. The selected endpoint is within $O(\sigma)$ of both. Use the common normal coordinates of §2. Both segments extend, in the same tangential direction, a distance bounded below from their respective nearby endpoints. At a tangential coordinate $O(\sigma)$ from the nominal endpoint in that direction they are therefore simultaneously present. Their order at the midpoint persists to that coordinate by disjointness. Since both slopes tend to zero, moving to the two respective endpoints costs only $o(\sigma)$ in normal displacement. Thus the selected crease is at least as far out as the first at that endpoint to first order. The comparison with the last crease proves the second case.

Write $r=1/s$. At O the two reversals give
$$
 \delta_3(O)\le\min(m_2,m_3),\qquad \delta_7(O)\le\min(m_6,m_7).
$$
By affine interpolation at fraction r from O to P or V, respectively,
$$
\begin{array}{ll}
 \delta_0(T)\le m_0/2+(r-1/2)m_7,&
 \delta_6(T)\le m_5/2+(r-1/2)m_6,\\
 \delta_2(U)\le m_1/2+(r-1/2)m_2,&
 \delta_4(U)\le m_4/2+(r-1/2)m_3.
\end{array}                                                       \tag{9}
$$
At packets 1,5 each endpoint is on some short side too.

In a long-rim comparison of §1 the actual rim line agrees to $o(\sigma)$ with the virtual line, by the direction estimate for each family in §2. More explicitly, the principal rim endpoint differs from the virtual one by a sum of its own family of displacements whose total component perpendicular to the principal direction is $O(eD)$. In a comparison of two packets their selected lines give the true radial extrema. Thus for any test between an outer packet and an inner boundary, the *virtual* outward gap is at least
$$
                 \delta_{\rm outer}-\delta_{\rm inner},            \tag{10}
$$
where a long rim has zero loss. Indeed on each fixed transverse ray the first radial variation is the outward normal variation divided by the same positive normal component of the ray for both lines. The inequality holds at all interior test points, then at the designated endpoint by continuity of the affine first variations. It does not require a ray through the actual endpoint.

## 4. The three certificates with losses

Set $c=(4s-3)/8,\ k=(2+s)/8,\ i_0=3(2+s)/16$ and $G=\delta_3(T)+\delta_7(U)$. In the following lists a comparison with a principal long rim uses its panel number. For crease against crease the containing interval is always specified first.

For cut $j=2$, the comparisons at O of Local are long-rim comparisons, so $H\le A+B/s$ still holds, even after discarding the favorable outer losses. At T and U use packet 3 against rim 4 and packet 7 against rim 5, then the containments $3\supset0,\ 7\supset2$. These are the four inequalities of (5),(6). Each component gap in those inequalities has multiplier k in the final estimate. By (10),
$$
 \dot L\ge (12-7s)A/16+(3s-4)B/16+i_0 I+kK
                  +k(2G-\delta_0(T)-\delta_2(U)).
$$
After (9) all eight m coefficients are strictly positive. In particular $(12-7s)/16-k(r-1/2)>0$.

For $j=0,1$, the four T,U comparisons are packet 3 against rim 1, $7\supset2,\ 3\supset6$, and packet 7 against rim 5. Keep the distinct coefficients in the two bounds on W of AllOrders §4 when combining with (3) of Local. Before estimating H the result is
$$
\begin{split}
 \dot L\ge {}& k(m_0+m_4)+i_0(m_1+m_5)
      +(4+s)(m_2+m_6)/16+3(m_3+m_7)/8-cH\\
      &+k(2G-\delta_6(T)-\delta_2(U)).
\end{split}                                                       \tag{11}
$$
After (9) the available coefficients on $m_2,m_6$ equal $1/4$, and on $m_3,m_7$ they equal $3/8$.

* For $j=0$, use the containments $0\supset3,\ 4\supset7$ at O. Discarding favorable outer losses gives
$$
 h\le r m_7+\min(m_2,m_3),\qquad y\le r m_3+\min(m_6,m_7).
$$
Estimate each minimum by the convex combination with weights $7/10,3/10$ in the order shown. The H coefficients on $m_2,m_6$ are $7/10$, and on $m_3,m_7$ they are $r+3/10$.
* For $j=1$, the comparisons of packet 0 with rim 4, packet 6 with rim 1, packet 2 with rim 5 and $4\supset7$ at O yield
$$
 h\le m_3+r m_7,\qquad h\le m_2+r m_6,\qquad
 y\le m_6+r m_2,\qquad y\le r m_3+m_7.
$$
Use weight $p_0=7/50$ on the second h estimate and $q_0=9/25$ on the second y estimate. The respective coefficients of $m_2,m_6,m_3,m_7$ in the H estimate are
$$
 p_0+(1-q_0)r,\quad p_0r+1-q_0,\quad
 1-p_0+q_0r,\quad (1-p_0)r+q_0 .
$$

In each case the first two coefficients are below .75 and the last two below 1.12, so multiplication by $c<1/3$ leaves strictly positive prices. These decimal comparisons follow already from $1.4142<s<1.4143$ and $.7071<r<.7072$.

## 5. Equality is impossible

The certificates force $m_i=0$ for every i and $G=0$. At every crease endpoint except T on 3 and U on 7 the endpoint control now gives zero loss. G does the same at the last two. The positive $b_i$ imply $D/\sigma\to0$. Thus the original virtual variations satisfy all the inequalities of Local or AllOrders without losses. Their zero-variation conclusions show that the normalized virtual endpoint displacements vanish as well. This contradicts the definition of $\sigma$.

All constants and subsequence arguments here are independent of the number of small panels. The initial symmetries can be applied before choosing the gauge and scale by taking a subsequence of one stack type. We used only the necessary crossing counts of a nontrivial knot, so a change of knot type at every stage cannot evade the argument.

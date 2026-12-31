# An additional saving for random planar Steiner trees

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

**Main claim.** For the actual unit-intensity Palm mean $s_G$ of Gupta's accepted corner gains,
$$
 C_{112a}\le C_{109a}-s_G-0.00000611.
$$
Using the same upstream estimates $C_{109a}\le0.656894$ and $s_G\ge0.0072697$, this gives a saving greater than **0.00727581 per point** and a conditional ceiling of **0.64961819**. Neither computer-assisted input has been independently replayed here. The extra amount is proved analytically below. The [source record](SOURCES.md) identifies the pinned versions and competing claims.

The main construction spends only length remaining after the original accepted replacements. It allows new corners on that residual network. The separate [five-point proof](FIVE.md) gives more than $5.1\cdot10^{-10}$ even if we insist on original Gupta candidates and whole MST edges exclusively. The [bounded-ball example](STAR.md) explicitly trades one dominant pair for two compatible ones. These separate improvements are not added to the main claim.

## 1. Rule, normalizations and convention for charging edges

Work on a Poisson process of intensity 1. Length per unit area and per point agree. The expected lengths of the MST and the Steiner minimal tree in a square of side R, divided by $R^2$, converge to the respective constants defined using mean length divided by $\sqrt n$ for n independent uniform points in the unit square. This Poissonization also follows by conditioning on the number of points and using convergence of the mean coefficients and $\mathbb E|\sqrt{N}/R-1|\to0$.

Each nearest-neighbor edge is forced by a singleton cut. In a mutual pair the shortest edge leaving that pair is also forced by the cut property. Gupta's positive corners consist of two incident nearest-neighbor edges, or a mutual-pair edge and the shortest edge leaving that pair at their common endpoint, the proposer. An eligible corner is accepted exactly when its gain strictly exceeds that of every other eligible corner sharing an edge. Comparing with *all* eligible neighbors is essential. The accepted pairs are edge-disjoint. We always compare to this actual family, without assuming the numerical rejection estimate was sharp.

For legs u and v of an MST corner the opposite chord has length at least $\max(u,v)$. Thus the angle $\theta$ between the legs is at least 60 degrees. If it is below 120 degrees the gain from the three-point Fermat tripod is
$$
 g(u,v,\theta)=u+v-
 \sqrt{u^2+v^2+2uv\cos(2\pi/3-\theta)}.
$$
Otherwise the gain is zero. This is the classical three-terminal formula. A collection of edge-disjoint substitutions preserves connectivity because each deleted edge still has its endpoints connected. Any extra intersections can only help. If a later step changes a newly inserted segment, we subtract only the decrease from the **new** network length.

## 2. The two-pair configuration

Use four ordered points $A,B,C,D$, and normalize lengths by $r=|BC|$. Put
$$
 a=|AB|/r,\quad d=|CD|/r,\quad
 0<m=\min(a,d)\le M=\max(a,d)<1.
$$
There are no other points within r of any of the four. We choose angles $\theta=\angle ABC,\ \phi=\angle BCD$ strictly between 60 and 120 degrees, subject to all of AC, AD and BD being longer than r. The angular regions below ensure this. AB and CD are then mutual pairs, B and C both propose across BC, and their positive corners are the only eligible ones using BC, which is not a nearest-neighbor edge.

Reverse the order if necessary so the B corner has the smaller gain. For a tie use a deterministic order. Gupta rejects B in either case. The four points form an entire connected component at their own threshold r. Components of the graph of edges at distance at most r are nested or disjoint across thresholds. Consequently distinct eligible quartets are vertex-disjoint. No quartet has two different path orders except reversal because all three path edges are forced in its four-point MST.

Exclude only incoming nearest-neighbor edges from exterior points Z to $P=A,B$ on the side of line AB opposite C, with angle below 120 degrees relative to P's partner in AB. We call the remaining quartet usable. This is sufficient for the following facts.

* A competitor using AB with an outside leg cannot be a proposal. B already proposes across BC and A cannot propose outwards because B has C within the putative outer radius. Thus an outside competing edge must point inward.
* At B, any inward nearest-neighbor competitor toward the side of C would have direction between 60 and 120 degrees from BA. Its angular difference from BC is less than 60 degrees and $|BZ|>|BC|$. This would put C closer to Z. Thus B cannot be the apex of any accepted pair involving AB.
* The leg AB may still be used at A by an accepted exterior corner on the side of C. Its remaining segment at B will turn toward BC. The leg BC is either unused or replaced as part of C's accepted tripod.

## 3. A geometric inequality for the residual network

If a unit leg PB is replaced by a tripod at P with Fermat point F, write $\beta$ for the angle at B from BP toward BF. If the second leg has length v and the original apex angle is $\psi$, then
$$
 \beta=\arg(1+v e^{i(2\pi/3-\psi)})\in[0,\pi/6],
 \qquad |BF|=f(\beta)=\frac{\sin(\pi/3-\beta)}{\sin(\pi/3)}.
 \tag{1}
$$
Indeed the derivative of the minimized tripod length with respect to the first leg, fixing the rays and the other leg, equals $\cos\beta$ by equilibrium of the three unit tensions at F. Equivalently, upper-bound this derivative by evaluating at the old F and lower-bound it by evaluating the old problem at the new F, using continuity and uniqueness of F. Differentiating the displayed three-point formula gives the stated argument. The inequality $\tan\beta\le1/\sqrt3$ reduces to $2v\cos\psi\le1$, the MST opposite-side condition. The expression for $|BF|$ follows by the sine rule. An untouched leg corresponds to $\beta=0$.

Write $L=\pi/6$, and let $\beta_1,\beta_2$ be the turns at B on AB and BC. The two remaining segments have normalized lengths $a f(\beta_1), f(\beta_2)$. We use the following comparison.

**Comparison.** If the two remaining segments have lengths at least $h f(\beta), j f(\beta)$ and an angle at most $2\pi/3-x-\beta$, where $0<x\le L,\ 0\le\beta\le L$, the extra gain is at least
$$
 .488\,\frac{hj}{h+j} x^2 .
 \tag{2}
$$
Truncate to the indicated lengths, keeping the tails. At the comparison angle, between 60 and 120 degrees, the three-point formula and rationalization give saving at least
$$
 \frac{hj}{h+j} f(\beta) (1-\cos(x+\beta)).
$$
The comparison tripod fits at any smaller angle with no increase in length. Compress polar angles relative to B in that sector by the required factor, leaving all radii unchanged, then join the resulting vertices by straight segments. The Fermat point lies in the sector and the cosine law gives a contraction on all pairs. This avoids any assumption about the other angles of the actual small triangle. The logarithmic derivative of the trigonometric product with respect to $\beta$ is
$$
 -\cot(\pi/3-\beta)+\cot((x+\beta)/2)\ge0.
$$
The product is therefore at least $1-\cos x\ge.488 x^2$, proving (2).

Put $u=2\pi/3-\theta,\ v=2\pi/3-\phi$.

* For A and D on the **same side** of BC, both turns are inward and the angle at B is $\theta-\beta_1-\beta_2$. Use $x=\min(u,v)\le L$ in our angular regions, $\beta=\max(\beta_1,\beta_2)$, $h=a,j=1$. The harmonic factor in (2) is at least $m/(1+m)$.
* On **opposite sides** the angle is $\theta-\beta_1+\beta_2$. If C was accepted, then by (1)
$$
 \beta_2= v/2-\arctan\!\left(\frac{1-d}{1+d}\tan(v/2)\right)
 \le\frac{d}{1+d}v\le k v,\qquad k=\frac{M}{1+M},
$$
  by concavity of arctangent on the positive ray. This bound holds also if BC was untouched. Use $x=(\min(u,v)-k\max(u,v))_+$, dropping a zero term. In our regions $x\le L$. Take $\beta=\beta_1,\ h=a,\ j=1/\sqrt3$, since $f(\beta_2)\ge1/\sqrt3$. The new angle is at most the comparison angle. The harmonic factor is at least
$$
 \frac{m}{1+\sqrt3 m}\ge\frac{m}{1+m}(.82-.09m).
$$

All actual angles used here are nonnegative since $\theta>60^\circ$ and both turns are at most 30 degrees. Restore the factor r in (2).

## 4. Angular integration

For each orientation of BC choose A on either side. For each such choice consider separately D on that same side and on the opposite side. We integrate $x^2$, including the additional harmonic multiplier in the opposite-side case.

**Same side.** For $90^\circ<\theta,\phi<120^\circ$ all three longer chords exceed r by projection. The integral is $L^4/6$. Also allow one angle to be $\pi/2+y$, $0<y<L$, and the other $\pi/2-z$. If the acute-side leg has length s and the obtuse-side leg length t, we need only $\sin z<s/2$ and $s\sin z<t\sin y$. Then the acute-side chord exceeds 1 and the projected distance between A and D is $1+t\sin y-s\sin z>1$.

* If $s=M$, allow $0<z<m\sin y$. Since $x=L-y$, this contributes
$$
 m\int_0^L\sin y\,(L-y)^2\,dy
 \ge m(L^4/12)(1-L^2/30)>.99mL^4/12
$$
  by $\sin y\ge y-y^3/6$.
* If $s=m$, allow $0<z<.95\min(mL,y)$. This satisfies the tests because $.95L<1/2$ and $\sin y\ge(3/\pi)y>.95y$. Its integral is $.95(L^4/12)(1-(1-m)^4)$.

**Opposite sides.** Use $0<u<L(1+.95a),\ 0<v<L(1+.95d)$. The width is no larger than $L+\arcsin(a/2)$ or $L+\arcsin(d/2)$, respectively. Thus both two-step chords exceed 1, and the last chord obeys
$$
 |AD|^2/r^2=1+(a^2-2a\cos\theta)+(d^2-2d\cos\phi)+2ad\cos(\theta-\phi)>1.
$$
Also $x\le(1-k)L(1+.95m)\le L$. Divide the angular coordinates by L and set $T=1+.95m,\ H=.95(M-m),\ J=.525+1.425m$. The rectangle has side lengths T and $T+H$. In the square of side T, integrating the positive-part square gives $(1-k)^3T^4/6$. In the remaining strip the contribution equals
$$
 \frac{(1-k)^3}{3}\int_0^H (T-Mt)^3\,dt
 \ge \frac{(1-k)^3}{3} H J^3 ,
$$
by convexity and $T-MH/2\ge J$. To see the integral, fix the longer coordinate at $T+t$ and integrate the shorter one between $k(T+t)$ and T. The interval is nonempty since $MH<T$. Now
$$
 (1-k)^3=(1+M)^{-3}\ge\frac{1+1.5(1-M)}8.
$$
Using $1.5T^4\ge1.9J^3$ and $2H=1.9(M-m)$, we obtain the following combined lower angular factor, including both orientations of D but for a fixed side of A:
$$
 (L^4/6) W(m),\quad
 W(m)=1+.495m+.475[1-(1-m)^4]+\frac{.82-.09m}{8}\left[T^4+1.9(1-m)J^3\right].
 \tag{3}
$$

To check $1.5T^4\ge1.9J^3$, use $J\le T$ and $1.5T>1.9$ for $m\ge.3$. Below .3 the increasing ratio $J/T$ is less than .75 and $T\ge1$.

## 5. Exterior interference and scale

For each harmful direction from one of A,B at normalized distance $t\ge1$, the other endpoint of AB must be at least t from the incoming point. Thus on the two specified half-planes the total permitted angle is at most
$$
 2(\pi/6+\arcsin(a/(2t)))\le\pi(1+M/t)/3.
$$
Use the chord upper bound on arcsine between 0 and 1/2. Write U for the actual normalized area of the four unit discs. Each successive disc adds at most its crescent relative to the preceding one. At separation l the crescent area is $\int_{-l/2}^{l/2}2\sqrt{1-t^2}\,dt\le2l-l^3/12$, giving
$$
 U\le V=\pi+2(1+m+M)-(1+m^3+M^3)/12.
$$

Set $q=6/5$. Require the indicated sectors empty up to q, besides the four discs, always excluding the four named points. This uses area at most
$$
 U+K(M),\qquad K(M)=\pi(q^2-1)/6+\pi M(q-1)/3
$$
by integration against $t\,dt$. For larger t the arriving point Z must itself have an empty disc, of radius t, and its center must be at least t from **every** named point. By the [half-area lemma](HALF.md), at least half of the original four-disc union lies outside this new disc. Thus the combined required empty area is at least $\pi t^2+U/2$. The lemma compares parallel circular slices at radii $t-s,t+s$, including overlaps.

The Jacobian of the three edge vectors gives $a d\,da\,dd\,r^5 dr$ times the angular elements. The extra length supplies one power of r. Put $p=7/2$. The scale integral of the initial void probability lower bound times $r^6$ is $15\sqrt\pi\,(U+K(M))^{-p}/16$. Subtract the expected number of farther threats by Mecke. The additional point contributes $r^2t\,dt$ times its permitted angular measure. With the same prefactor removed the cost is at most
$$
 p\int_q^\infty \frac{\pi}{3}(t+M)(\pi t^2+U/2)^{-p-1}\,dt
 \le c(M)(\pi q^2+U/2)^{-p},\quad c(M)=\frac16+\frac{7M}{48q}.
$$
Substitute $z=\pi t^2+U/2$, $z_0=\pi q^2+U/2$, and use $1/t\le q^{-1}\sqrt{z_0/z}$. This bounds the loss before averaging over shapes. No conditional independence or exclusion of distant arrivals by a finite void is required.

Define
$$
 F(b,M)=(b+K(M))^{-p}-c(M)(\pi q^2+b/2)^{-p}.
 \tag{4}
$$
The usable scale integral is at least $(15\sqrt\pi/16)F(U,M)$. On $\pi\le b\le\pi+6$, $0\le M\le1$, F is positive, decreasing and convex in each argument separately, with $F_{bM}\ge0$. Indeed the ratio $(b+K(M))/(\pi q^2+b/2)$ increases in both arguments and is below 1.06. Since $c(1)1.06^6<1$, differentiating zero, one or two times in b gives the asserted signs. Each term contributes a nonnegative mixed partial, and the dependence of K and c on M is affine increasing. Thus we may replace U by V. The resulting expression is independent of angles and positive, so the angular lower bound (3) applies even if the losing end depends on the angles.

## 6. Averaging and arithmetic

Use the radial measure $a d\,da\,dd$ weighted by $mW(m)/(1+m)$. Its marginal in m is $m^2(1-m)W(m)\,dm$. Set
$$
 R_i=\int_0^1 m^{i+2}(1-m)W(m)\,dm,\qquad b_i=R_i/R_0.
$$
These are polynomial moments. Normalize the measure to mass one for the next expectations. Conditionally on m the density of M is proportional to M on $[m,1]$.

For clarity, separate convexity here suffices. For any two quantities X and Y nondecreasing in a common scalar, and an independent copy $X',Y'$, the mixed partial implies
$$
 F(X,Y)+F(X',Y')\ge F(X,Y')+F(X',Y).
$$
Taking expectations and applying Jensen separately to the crossed, independent pair gives $\mathbb E F(X,Y)\ge F(\mathbb E X,\mathbb E Y)$. Apply this first conditionally on m, since V increases with M. Then apply it to $\mathbb E[V\mid m],\mathbb E[M\mid m]$, both increasing in m. Indeed M can be sampled as $\sqrt{m^2+(1-m^2)Z}$ with Z uniform on $[0,1]$, and V increases with both lengths. Thus
$$
 \mathbb E F(V,M)\ge F(\mathbb E V,\mathbb E M).
$$

The conditional moments are $\mathbb E[M\mid m]=\tfrac23(m+1/(1+m))$ and $\mathbb E[M^2\mid m]=(1+m^2)/2$. The identity
$$
 \frac1{1+m}=1-\frac m2-\frac{m(1-m)}{2(1+m)}
$$
and the tangent bound $1/(1+m)\ge1/2+(1-m)/4$ in the last subtraction give
$$
 \mathbb E M\le\nu=\frac23\left(1+\frac{b_1}2-\frac{b_1-b_2}4\right)
       -\frac{b_1-2b_2+b_3}{12}.
$$
By Cauchy–Schwarz, $\mathbb E M^3\ge(\mathbb E M^2)^2/\mathbb E M$. Hence
$$
 \mathbb E V\le V_*=\pi+2(1+b_1+\nu)
 -\frac{1+b_3+((1+b_2)/2)^2/\nu}{12}.
$$
The use of an upper area bound in both terms of (4) is justified by the monotonicity of the difference, not by separate rounding of negative contributions.

For each orientation of BC, the two choices of side for A cancel division by two for reversal. Rotation contributes $2\pi$. The additional saving per point is therefore at least
$$
 2\pi\frac{15\sqrt\pi}{16}\frac{.488L^4}{6}R_0 F(V_*,\nu)
 > 0.00000601 .
$$
[Tiny exact arithmetic](check_final.py) checks all moments and scalar bounds. It uses only rational arithmetic for certification, with floats for display. The rounded-down expression exceeds $6.0179\cdot10^{-6}$.

## 7. Compatibility, boundary and final addition

Keep the whole-plane accepted family restricted to triples contained in a growing square. These remain certified because deleting other points cannot spoil their named nearest neighbors or mutual-pair cut. For each usable quartet wholly inside, any discarded external corner merely sets $\beta_1=0$. The full comparison is unchanged. Perform the residual improvement at B. This replaces its two remaining segments by a connected network through B and their old endpoints. The actual decrease from the post-Gupta network is at least (2) with scale restored. Group AB and BC together with any other incident legs in the affected accepted pairs. No two groups touch an original edge. Such a collision would require a single accepted pair to contain an internal edge from each of two vertex-disjoint quartets, impossible for incident edges.

Add only the cases of [PATH.md](PATH.md) where one of the **outer** edges is longest. Their lower estimate is exactly two thirds of the common three-case lower expression there, hence exceeds $10^{-7}$. Its bound was symmetric in the two remaining lengths and the common minimum regardless of which step was longest. These are distinct from the present quartets, where BC is longest, by uniqueness of the four-point MST. Distinct four-point components at their own thresholds are disjoint. The accepted-pair argument just given applies across both families, including a crossing accepted pair with an external leg. The PATH construction partitions one original edge once, never credits its full length twice, and retains any unused edges.

For each fixed configuration of named terminals the proportion of allowed translations into the square tends to one. By Mecke and Fatou the combined mean gains per unit area have limit inferior at least the sum of the lower bounds and $s_G$. Taking the limit in the finite network inequality proves the main claim.

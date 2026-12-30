# Lower bounds with nested folds

There are two different extensions to keep track of. The [22g entry](https://github.com/teorth/optimizationproblems/blob/main/constants/22g.md) asks for disjoint projected folds. Its lower-bound reference [Yaromych, §§3 and 5](https://hexagonmath.org/pdf/2612.10171v1) uses material cuts and permits nesting. Throughout, the material strip is finite, has width one, and uses L1–L3 and the §5 lift to determine its knot.

1. **Collinear nesting.** If projected crease interiors never cross transversely, allowing nested stacks, collinear overlap and endpoint contacts does not lower the infimum for any fixed nontrivial knot and seam parity. Thus the [C6 disjoint-fold estimates](../22g-push/REPORT.md) carry over, with the same geometric and computational dependencies. These are 3.307 overall and 3.316 for annuli. This lane did not rerun or independently audit those lower-bound covers.
2. **Even with transverse crossings.** The elementary argument below gives \(L\ge 7/3\) for every knotted annulus and \(L\ge\pi/2\) for every Möbius folding. Hence \(L\ge\pi/2\) for every nontrivial knot of either parity in this larger model. These statements use no C6 inequalities or box covers.

Neither argument gives the sharp lower bound \(2+2\sqrt2\). No priority claim is intended.

## 1. Removing finite nested stacks

This is a version of the earlier private [finite strictification argument](/Users/andrew/AI-Workspaces/Shared/knot-problems-20h-20261228-0D8z9R/03-ribbon-all/lead/models.md). We give a direct proof of knot preservation using a single section of the original collar lift. There is no compactness assumption on the number of creases in a sequence.

### Inset and rank

Trim the material strip to width \(1-\eta\), with \(0<\eta<1/4\). This removes possible shared rim endpoints. Drop redundant uncreased subdivisions. Pick distinct nonnegative integer ranks \(\rho_i\) increasing towards the inside of every nested pair of same-side folds on one line. Such ranks exist by Yaromych's Lemma 10. In a shortest cycle of nesting, choose the segment whose right endpoint is leftmost. Its two neighbors both cover a small interval immediately to the left of that endpoint. L1 orders the six incident faces just inside, giving a shortcut by transitivity of nesting, a contradiction.

Move each projected line \(\ell_i\) towards its two faces by \(\delta_i=\delta(1+\rho_i)\), obtaining \(\ell'_i\). Use the §5 collar embedding for fixed \(\eta\) and sufficiently small \(\delta>0\). Its remaining closed face pieces \(P_i\) lie inside the old open faces. Over each shifted cut a vertical wall connects the two incident heights monotonically. The height over each remaining face is piecewise linear, by the distance-to-complement formula for a convex polygon. The two facts we need are strict height order on all overlaps of these pieces and exclusion of third faces from the intervening wall heights.

For the second fact, a violating sequence as \(\delta\downarrow0\) must limit to an interior point of the old crease. The third face cannot contain this point in its interior by L2. The trim excludes an old rim, so its boundary here must be another fold. The lines coincide by the no-transverse-crossing hypothesis. Same-side offsets are necessary for an incidence. By L3 the third face's fold pair must be nested inside the first, and its larger offset keeps its remaining face away from the first wall. This is the relevant part of the proof of Yaromych's Lemma 11.

### Reconstruct a genuine strip

The wall projection itself collapses collars. Instead unfold the shifted lines. On the developed cover let the original deck map be \(G(x,y)=(x+L,\epsilon y)\), \(\epsilon=\pm1\). With \(N\) folds, extend the successive panel maps to plane isometries \(T_i\). Number the cuts from 1 through \(N\) between panels \(i-1,i\), and write \(R\) for line reflection. Set
\[
 T'_0=T_0,\qquad T'_i=R_{\ell'_i}T'_{i-1},\qquad G'=(T'_N)^{-1}T'_0.
\]
At zero shift \(T_N=T_0G^{-1}\). The new linear parts are unchanged and translations change by \(O(\delta)\) for this fixed strip. In the annular case take the axis through the origin parallel to the new translation, whose length tends to \(L\). In the Möbius case \(G'(x,y)=(x+L',-y+c)\) with \(L'\to L,c\to0\), so take axis \(y=c/2\).

Use width \(1-2\eta\) around that axis. Each new material cut is the inverse image of \(\ell'_i\) under either incident isometry. Both agree there, and continuing by \(T'_{i+N}=T'_i(G')^{-1}\) handles the seam. At zero shift the narrower cuts are transverse to the rims and consecutive gaps are positive at both ends. All these finite strict conditions persist. Each new closed face lies in \(P_i\) because it satisfies the two shifted half-plane constraints and the old trimmed rim constraints have strict slack. Each new closed crease lies over a portion of the wall where the entire transverse collar fiber is present. Indeed at zero shift there is positive along-cut slack at each end by the second narrowing, and both collar edges converge to the old cut.

Noncollinear segments are now disjoint by compactness after trimming away any old endpoint contacts. Coincident lines have separated by distinct ranks on the same side or opposite shifts on opposite sides. Distinct parallel lines stay distinct for sufficiently small shifts. Thus every pair of closed projected creases is disjoint. On a new overlap use the old open-face order. At each fold merge its adjacent faces, which are consecutive there by the wall property. This defines a consistent order even on closed faces. The signs on distinct material pairs are continuous by gluing the finitely many closed panel-pair charts.

### The knot is preserved

Inside the **original embedded trimmed strip**, take the graph over each new center chord using the height on \(P_i\). Join successive ends by the original vertical wall fiber at the common projected vertex. This is a simple closed section isotopic to the original core. In material coordinates it crosses each remaining face disk and each collar disk once by a proper arc between its two cut sides. The endpoints are interior to these sides. Slide them to the original core intersections and straighten each arc in its disk relative to the endpoints. Equivalently, subdivide the disks along the two sections separately and match the resulting disks by boundary-preserving homeomorphisms isotopic to the identity. This works at a reversing seam as well.

If necessary, perturb the new planar polygon vertices arbitrarily little into general position and refold at the bisectors. Their normals are differences of successive unit tangents, nonzero even at a reversal. Positive sides, the containment in old open faces and disjointness of folds persist. A third-face incidence previously absent stays absent by compactness. At an existing incidence the old comparisons continue to hold, since every new face remains inside its corresponding old open face. Thus the layer requirements persist. For a nontrivial core there are at least three cuts. With just two the two projected section chords coincide as segments and their ordered graphs with end walls bound a disk in the vertical plane. A single straight nonzero edge cannot close.

For precision, keep the height coordinates of the preceding polygonal section fixed at all its subdivision vertices and move each vertex horizontally by linear interpolation of the two endpoint displacements on its chord. Move each vertical connector as one segment. This is a small perturbation of a fixed finite embedded polygon and preserves its knot. Nonincident compact edges stay apart and the finitely many incident rays stay distinct. The heights at any new projected double point have the prescribed order. Otherwise take perturbations tending to zero and a convergent subsequence of the two chord parameters. At the limiting projected coincidence the two original face graphs are strictly ordered, a contradiction. At a regular vertex a vertical connector can be replaced in a small cylinder by an arc projecting along the two incident rays, since the cylinder contains no other strand and the elbow and connector lie on a folded disk. The regular diagram therefore reads precisely this knot.

Finally let \(\eta\downarrow0\), choosing shifts and perturbations sufficiently small at each step. The normalized lengths tend to \(L\), and the knot and parity are unchanged. The reverse inclusion is immediate, proving equality of the infima. Applying this separately to each finite member of an arbitrary sequence needs no uniform lower bound on panel sizes. The no-transverse-crossing hypothesis is essential to the segment-separation step. The [annular cover](../22g-push/ANNULUS.md) and [Möbius cover](../22g-push/MOBIUS_PUSH.md) retain their original proof dependencies.


## 2. A direct estimate without any projected fold restriction

The only topological input beyond elementary disk isotopy is the embedded collar interpretation of the knot in §5. This argument uses the interpolated rulings of §3 and a single projection direction. It needs no essential-loop theorem in the space of lines.

### Four alternating folds in a prescribed direction

Fix a unit vector \(n\) for which every fold has positive projection width on \(n\). Project the whole folds by \(X\mapsto n\cdot X\) to intervals \([a_i,b_i]\). For a nontrivial knot there are four distinct indices in cyclic order and a level \(c\) with
\[
 b_i\le c,\qquad a_j\ge c,\qquad b_k\le c,\qquad a_l\ge c .
\]

To prove this, first shorten all the intervals slightly into their interiors, with all endpoints distinct. Any choice of values in them can be realized by selecting points in the relative interiors of the original folds. If those values rise strictly from one unique minimum to one unique maximum along both routes around the circle, the knot is trivial. Indeed choose the trim sufficiently small to retain those points, then take sufficiently small collars. Use the corresponding along-fold coordinates on the walls and join them across each remaining face by the lifted straight chord. Strict inequalities persist under the shifts. As above this is a section isotopic to the core, regardless of intersections of projected walls. Its \(n\)-height is strictly monotone on every chord and constant on each connector. A sufficiently small perturbation of the two ends of each connector in direction \(n\) assigns it the incoming slope sign, retaining the outgoing chord sign and creating no extra extremum. This preserves the embedded polygon. A knot with one maximum and one minimum bounds the disk of straight segments joining the two points at each intermediate level, with the ends collapsed at the extrema.

For the shortened intervals choose \(A\) with smallest upper endpoint and \(B\) with largest lower endpoint. If the intervals have common interior, a strictly rising and falling choice there is immediate. Otherwise \(b_A<a_B\), using shortened endpoints temporarily. Along each of the two routes from \(A\) to \(B\) seek values increasing strictly from \(b_A\) to \(a_B\). This is possible unless some earlier interior lower endpoint exceeds a later interior upper endpoint. Indeed take successive running maxima of \(b_A\) and the lower endpoints, then add successively increasing tiny positive increments at the interior indices. The finite strict upper slacks and the slack below \(a_B\) allow this. A failed route supplies the four indices \(A,j,k,B\), since \(b_A\le b_k<a_j\le a_B\). Let the shortening tend to zero and pass to a fixed ordered quadruple and a converging subsequence of levels. This proves the weak version stated above.

### Turning and longitudinal variation

Use arclength \(s\) on the developed centerline. Write the full ruling through \((s,0)\) as \((s+yp(s),y)\), \(-1/2\le y\le1/2\), interpolating \(p\) linearly between consecutive folds. The two nonnegative rim gaps on each panel imply \(|p'|\le2\). Let \(x(s)\) be the projected center, \(v=x'\) its unit tangent, and \(Q(s)\) the projected vector of the full ruling in increasing \(y\). On each panel
\[
 Q=pv+u,\qquad u\perp v,\quad |u|=1,\qquad Q'=p'v.
\]
The vector is continuous across cuts. Write \(r=|Q|=\sqrt{1+p^2}\) and \(\theta\) for a continuous lifted angle of \(Q\). Then
\[
 |\theta'|=|p'|/r^2\le 2/r^2 .
\]
In the Möbius case \(Q(L)=-Q(0)\), hence \(2L\ge\pi\). On an annulus nonzero winding gives \(L\ge\pi\).

Suppose now a knotted annulus has \(L\le T=7/3\). The lifted angle is periodic. Take \(n\) along the middle of its range and measure \(\theta\) from \(n\). Its range is \([-a,a]\), with \(4a\le\int|\theta'|\le2L\). In particular \(a\le7/6<\pi/2\). Each fold has projection width \(r\cos\theta\ge\cos a>0\). By the four-fold result the four successive selected centers alternate at distances at least \(\cos a/2\) on either side of one level. Thus
\[
 4\cos a\le \int_0^L |n\cdot v|\,ds\le L .
\]
Consequently \(a>9/10\), since \(4\cos(9/10)>7/3\).

Resolve \(v\) along \(Q/r\) and its perpendicular. Then \(|n\cdot v|\le |\sin\theta|+|p|/r\). We have
\[
 \int_0^L (p/r)^2\,ds=L-\int_0^L r^{-2}\,ds\le L-2a.
\]
For any continuous \(g\ge0\), the two passages between the minimum and maximum give
\(\int g(\theta)\,ds\ge\tfrac12\int g(\theta)|\theta'|\,ds\ge\int_{-a}^a g(q)\,dq\)
by integrating an antiderivative along each passage. Taking \(g(q)=1-|\sin q|\) and applying Cauchy–Schwarz to the shear term gives
\[
 4\cos a\le L-2a+2(1-\cos a)+\sqrt{L(L-2a)} .
\]
The right side increases with \(L\). Hence
\[
 6\cos a+2a-2-T-\sqrt{T(T-2a)}\le0. \tag{1}
\]

### Rational contradiction

Use the partition \(9/10,1,11/10,7/6\) and \(P(x)=1-x^2/2+x^4/24-x^6/720\). By the alternating series \(P(x)\le\cos x\) here. On each interval interpolate \(6P(x)+2x-2-T\) at its endpoints by \(mx+c\). Concavity of cosine makes this a lower bound for \(6\cos x+2x-2-T\). All three slopes are negative. With \(y=\sqrt{T-2a}\), completing the square gives
\[
 ma+c-\sqrt{T(T-2a)}
 =c+mT/2-my^2/2-\sqrt T\,y
 \ \ge\ c+mT/2+T/(2m).
\]
The three rational lower bounds exceed \(23/1000,\ 10/1000,\ 19/1000\), respectively. This contradicts (1). The rational checks and a deliberately excessive trial cutoff are in [check_sweep.py](check_sweep.py). In particular each individual knotted annulus has \(L>7/3\), so its infimum is at least \(7/3\). This separate argument covers arbitrarily many finite folds, including nested folds and transverse projected crossings.


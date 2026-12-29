# Handedness, a review and a sharp quantitative crossing bound

29 December 2026 UTC. Independent desk audit of the final section of [the parallelogram review](parallelogram.md) and the unequal-strip and breadth arguments in [the rhombus review](rhombus.md). I checked the mathematics by hand. No external sources, computation or global area certificate were checked. I found no substantive error in these additions. In particular fixing the narrow width at the exact maximum breadth precludes any homothetic saving, but reducing just the wider width is possible. The distinction is material.

## New result from this audit

The strict saving in the wider width admits a **sharp** value. For full isometries at normal line separation \(\pi/3\), the only obstructions needed are the broadest path and the unit segment.

Let \(w\) denote the maximum minimum width over all unit paths, or over paths with at most \(n\ge2\) links. The proof needs only \(\sqrt3/4\le w<1/2\). For narrow and wide widths \(b\le a\), a parallelogram of the specified angle covers all paths in that class allowing reflections if and only if
\[
 b\ge w,\qquad a^2+ab+b^2\ge3/4.                                             \tag{H1}
\]
Thus the exact worst scale is
\[
 \rho_{\rm all}=\max\left\{\frac wb,\ \frac{\sqrt3}{2\sqrt{a^2+ab+b^2}}\right\}. \tag{H2}
\]
At the best direct widths \(B=w,\ 1-B\), it is possible to decrease the wide side of the strip pair to
\[
 A=\frac{\sqrt3\sqrt{1-B^2}-B}{2},\qquad
 (1-B)-A=1-\cos(\arccos B-\pi/3)>0.                                      \tag{H3}
\]
The full-isometry least area at this angle is \(w\sqrt{1-w^2}-w^2/\sqrt3\), strictly below the direct optimum even among parallelograms of arbitrary angles in Theorem 14. This comparison uses \(n\ge3\) for that direct theorem. No claim here concerns optimality over other angles for full isometries, or over arbitrary convex sets.

When \(w\le B<1/2\) and \(A\) is as in (H3), the paths needing the full scale under full isometries are precisely the segment and all paths of minimum width \(B\). The second set is empty for \(B>w\).

### Proof

The breadth condition is necessary. The longer diagonal has length \(2\sqrt{a^2+ab+b^2}/\sqrt3\), giving the second condition. For \(b\ge1/2\), the direct rhombus result suffices. Otherwise take \(B=b\) and \(A\) as in (H3), since the wide width in (H1) is at least \(A\). Write
\[
 \eta=\arccos B-\pi/3,\qquad B=\cos(\pi/3+\eta),\quad
 A=\cos(\pi/3-\eta),\quad H=1-A-B=1-\cos\eta .
\]
Then \(A>B,\ A>1/2,\ 0<\eta<2/25\), and \(H\le\eta^2/2\). The angle bound follows from
\(\cos(\pi/3+2/25)\le 1/2-(\sqrt3/2)\sin(2/25)<\sqrt3/4\)
by \(\sin x\ge x-x^3/6\) and \(\sqrt3>173/100\).

Parametrize by length with endpoint displacement horizontal to the right, allowing zero. Let \(V\) be the vertical range, \(M=\tfrac12\int|T_y|\ge V\), and \(T\) the unit tangent. Write \(F(e)=\int (e\cdot T)_+\) for the positive variation. As in the other notes, for rightward normals the width is at most \(F\). At a given angle pair the two assignments of narrow and wide correspond exactly to the two allowed handednesses.

**Case \(V<B\).** Let \(f(t),g(t)\) be the two widths at normals \(u_t,v_t\) inclined at \(t+\pi/3,t-\pi/3\), respectively, for \(-\pi/6\le t\le\pi/6\). Assume there is no strict fit under either assignment. Since \(g(-\pi/6)=V<B\) and \(f(\pi/6)=V<B\), let \(t_1\) be the first \(g=B\), \(t_2\) the last \(f=B\). Before the first equality \(f\ge A\) and after the last equality \(g\ge A\). Continuity gives
\[
 t_1<t_2,\qquad (f(t_1),g(t_1))\ge(A,B),\qquad (f(t_2),g(t_2))\ge(B,A)
\]
componentwise. Put \(\Delta=t_2-t_1\). The two wide normals have angular separation \(2\pi/3-\Delta\). Comparing the sum of their positive projections to the largest norm of the four subset sums gives
\[
 2A\le F(u_{t_1})+F(v_{t_2})\le 2\cos(\pi/3-\Delta/2).
\]
Consequently \(\Delta\ge2\eta\). Equality forces a constant tangent almost everywhere, because the sum of the two normals has length \(2A>1\) and is the unique maximizing subset sum. This gives the segment.

For each \(t\), the sum of the two positive projections is the maximum dot product with
\[
 \mathcal S_t=\{0,u_t,v_t,u_t+v_t\}.
\]
The three nonzero vectors are unit, at inclinations \(t-\pi/3,t,t+\pi/3\). The least angle between nonzero vectors of the two sets is \(\min\{\Delta,\pi/3-\Delta\}\). Summing all four widths and integrating the pointwise bound yields
\[
 2\cos\eta\le\sum_{i=1}^2\big(F(u_{t_i})+F(v_{t_i})\big)
 \le 2\cos\big(\tfrac12\min\{\Delta,\pi/3-\Delta\}\big).
\]
If \(\Delta>2\eta\), then \(\pi/3-\Delta\le2\eta\). The two scan parameters are close to opposite endpoints, with the sum of their distances to those endpoints at most \(2\eta\). Each width is 1-Lipschitz in angle since every chord has length at most one. The nearer endpoint therefore gives \(M\ge V\ge B-\eta\).

Add \(\tfrac14\int |T_y|\) to the four positive variations. The result is at least
\[
 2\cos\eta+\tfrac12(B-\eta)>217/100 ,
\]
using \(\cos\eta\ge1-\eta^2/2\) and \(B\ge\sqrt3/4>.433\). On the other hand its integrand is bounded by the largest length of
\[
 s_1+s_2\ \pm\tfrac14 e_y,\qquad s_i\in\mathcal S_{t_i}.
\]
If either is zero this is at most \(5/4\). For two nonzero vectors with angle at least \(\pi/3-2\eta\), the bound is
\(2\cos(\pi/6-\eta)+1/4\le\sqrt3+2\eta+1/4<217/100\).
For all other nonzero pairs the directions differ by \(\pi/3-\Delta\), and their mean inclination is
\((t_1+t_2)/2\pm\pi/6\). Its absolute value is at most \(\pi/6+\eta\). Hence the squared norm is at most
\[
 4+1/16+\sin(\pi/6+\eta)\ \le\ 4+1/16+1/2+\eta < (217/100)^2.
\]
The contradiction rules out \(\Delta>2\eta\). Thus the only arc lacking a strict fit in this case is the segment, and it fits by the long diagonal.

**Case \(V\ge B\).** Use a normal of minimum width as narrow normal. Either of the two wider normals at offsets \(\pm\pi/3\) is available. I claim one has width strictly less than \(A\). If both widths were at least \(A\), each would give a time interval \(I\) with chord length \(D\ge A\) and projection at least \(A\) on its normal, after choosing the sign for that interval. Let \(Y\) be the absolute vertical chord coordinate. The vertical-variation argument in [the parallelogram proof](../strips/parallelogram.md) gives the unrelaxed quadratic bound
\[
 A^2\le D^2\le (1-V)^2-(5V-2+Y)(V-Y).
\]
Indeed the horizontal square is at most \((1-2V)(1+2V-2Y)\), to which one adds \(Y^2\). In particular
\[
 (5V-2+Y)(V-Y)\le 2(1-B)H\le (5/4)H .
\]
Since \(5V-2>4/25\) and \(H\le2/625\), first \(V-Y\le1/40\), then \(Y>2/5\), hence \(V-Y\le(9/4)H\). The complement of \(I\) has length at least \(Y\), as the endpoints have the same height. Therefore
\[
 A\le |I|\le 1-Y\le A+(13/4)H,\qquad
 \int_I(1-n\cdot T)\le (13/4)H
\]
for the appropriately signed normal \(n\). The two intervals overlap in length at least
\(2A-1=\sqrt3\sin\eta-H>(3/2)\eta\).
On their overlap the two integrands sum to at least \(2-\sqrt3>1/4\), since the signed normals make angle at least \(\pi/3\). This implies
\[
 (3/8)\eta < (13/2)H\le (13/4)\eta^2 ,
\]
impossible for \(\eta<2/25\). Thus the chosen minimum-width direction allows strict slack on the wide side. It gives a strict fit precisely when the minimum width is below \(B\). Together with the first case this proves (H1) and the critical-path statement. Scaling gives (H2).

At fixed \(B\in[w,1/2]\), the least possible area is \(B\sqrt{1-B^2}-B^2/\sqrt3\). This function has strictly negative second derivative and zero first derivative at \(1/2\), so is strictly increasing to \(1/2\). For \(B\ge1/2\) the area is at least \(1/(2\sqrt3)\). This proves the claimed minimum and its strict comparison with the direct optimum.

## Review details

* In the original strict-saving argument with \(V<B\), use the first and last crossings as specified above to ensure that the strict inequalities persist on the correct sides. The equality of positive variations at the two distinct internal parameters then forces disjoint sets of possible tangents. In the \(V\ge B\) case, if an approximating sequence has a limiting path of length below one, the diameter estimate is still valid by bounding its length by one. Saturation forces actual length one by the two complementary length lower bounds. Taking the minimum-width directions on the approximants is essential, since a limiting narrow width exactly \(B\) need not give strict slack there. The new argument avoids this compactness issue altogether and handles \(V=B\) directly.
* The limiting three-link test in the parallelogram review is correctly ordered for its specified handedness. At \(s=1/2\), \(qc=B_{\rm wide}\tan(\pi/6)\) while \(qc>B_{\rm narrow}\tan(\pi/6)\). This yields the indicated unique orientation modulo \(\pi\). On the exchanged assignment the two variations add to \(\cos t\) for \(0\le t\le\pi/6\). The incident tangent projections keep their signs there, up to zeros at the endpoints. The endpoint displacement has nonnegative projections in both test normals throughout. Its inclination lies between \(-\pi/6\) and zero, since the displacement is \(((1+q)/2,(\sqrt3/2)(2B_{\rm narrow}-1))\) and \(B_{\rm narrow}\ge\sqrt3/4\). Therefore the variation crossing really gives a strictly feasible direct fit of the mirror.
* In the unequal classification I use \(A\) wide, \(B\) narrow, \(A+B=1\), as in the rhombus review. For \(M<B\) the argument by positive-variation crossing is sound. The two disjoint exterior parts of the positive-time intervals have respective lengths \(A-q/2,B-q/2\); their common part has length \(q\). Positive endpoint projections force the intervals in the asserted orientation. When the second exterior mass vanishes, the narrow interval is precisely the horizontal block and the other times split freely. This applies to arclength parametrizations, disregarding pauses. At \(q=0\) both variations decrease under a small common turn. At \(q>0\), each drops on one side, so both actual widths must saturate. In the three-direction test, at \(q\ge\kappa B\) the vertical width is bounded by \((\sqrt3/2)(A-\kappa B/2)=\sqrt3/2-B<B\). The tests for \(q\ge\kappa A\) and for the split endpoint use the stated endpoint chord and concavity of positive sinusoids on the tested intervals. In particular the split endpoint uses \(3B\ge A\). I found no lost order or boundary case.
* For \(M\ge B\) the final universal-placement proof by pairing normals with the opposite vertical and the two elementary \(k\)-bounds is valid. The sharper alternative is to use the unrelaxed diameter bound when \(V\ge B\), and the actual-width crossing when \(V<B\). In the final ratio argument with \(M\ge B\), the minima of width may be used with a strict margin only for breadth below \(B\). Equality in the wide bound at \(1/2<s<1\) forces the two indicated tangents, so its width becomes strictly smaller upon a small turn. At \(s=1/2\) turn into the strict estimates. A unit path with minimum width \(w\) is automatically critical for the normalized direct pair \((1-w,w)\), as well as for full isometries at these widths. Thus there is no contradiction between the strict homothetic saving at \(w<B<1/2\) and the saving solely in the wide strip at \(B=w\). At a ratio below \(w\), the only full-scale paths are the maximum-breadth paths since the wide strip has extra slack. The three-link classified families are distinct from the broadest paths. For the first family the vertical width is at most \((\sqrt3-1)A<\sqrt3/4\), and for the split family it is \((\sqrt3/2)(A-B)<\sqrt3/4\).
* The tangent-mass test of chirality is sound after turning the reversed traversal by \(\pi\). The three distinct directions have one unique complementary angular gap, so no nontrivial rotation of that set is possible. The two-direction set in the split family would require exchanging the distinct masses \(A-B,2B\). With \(w<B<1/2\), (H2) also proves the strict saving directly. At \(B=w\) only the wider strip can shrink.
* The breadth lemma checks independently. With \(\sin d=2\sin a_0\), the given tangent integrand reduces to \(\cos(d-z)+\int_{a_0}^d(\sin(\theta-z))_+\,d\theta\), hence to the three stated functions. The constructed measure has total mass one directly from \(\tan a_0+(1-\sin d)/\cos d=\cos d\). Its vertical and horizontal moments are \(2b_*\) and \(b_*/\cos a_0\), respectively. In the middle angular interval the extra integral equals \(2b_*[\tan a_0\sin(\theta-a_0)+1-\cos(\theta-a_0)]\), cancelling the nonconstant part of the endpoint term. The monotonicity of tangent inclinations implies that the positive variation there is the actual width, with negative inclinations following by reversal and symmetry. No source attribution beyond that already supplied in the project was checked here.

The new quantitative theorem is my derivation as a reviewer. It has not yet had an additional independent review.

# Further result of this review, optimizing the full-isometry angle

The preceding calculation suggested that the angle could be improved again. I obtain the following sharper result by a weighted version of the crossing argument. This section is a new mathematical derivation and needs a separate independent audit. It supersedes the earlier scope restriction about other angles for full isometries.

**Theorem H.** Let \(B=w\) be the breadth of the broadest unit path. The same argument works for \(B=w_n\), \(n\ge4\). Define \(0<\psi<\pi/6\) by
\[
 R=(\cos\psi+\sqrt3\sin\psi)^{-1},\qquad B=R\sin(2\psi).
\]
Then the least area of a universal parallelogram under arbitrary isometries is exactly
\[
                         B R .                                      \tag{H4}
\]
One optimizer has strip widths \(B,A=R\sin(2\alpha)\) and normal line separation \(\delta=2\alpha\), where \(\psi<\alpha<\pi/6\) is specified by
\[
 \tan^2(\alpha-\psi)\tan(\alpha+\psi)=\tan(\pi/6-\alpha).             \tag{H5}
\]
The lower tests are a path of maximum breadth and a symmetric three-link cup, with the segment also used for the larger angles. This is a restricted full-isometry theorem, not an improvement to the unrestricted area lower bound.

## Parameters and arithmetic

All finite decimal constants below are exact rationals in inequalities. By the four-link example in [the width note](../width/finite.md),
\[
 7/16<B<11/25.
\]
Indeed \(13/8+176/267<16/7\). For the upper bound use the integrated breadth inequality in the preceding review with \(d=3/5,\ a_0=\arcsin(\sin(d)/2)\). The inequality holds for every such \(d\) by its pointwise proof. Here \(\cos d>.825,\ a_0<.287\), so \(2(\cos d+d-a_0)>25/11\).

Write \(t=\tan\psi\). The function \(2t/[(1+\sqrt3 t)\sqrt{1+t^2}]\) increases on \(0\le t\le1/\sqrt3\) from zero to \(1/2\) by differentiation, since its derivative has the sign of \(1-\sqrt3 t^3\). Direct substitution at the endpoints of the following interval, and monotonicity of \(R=\sqrt{1+t^2}/(1+\sqrt3 t)\), give
\[
 .396<t<.404,\qquad .377<\psi<.385,\qquad .634<R<.639 .
\]
Equation (H5) has a unique root by the opposite strict monotonicities of the two sides. It satisfies
\[
 .5035<\alpha<.510,\quad .843<\sin\delta,\quad
 \cos\delta>.52,\quad \cot\delta<.634,\quad \sin\alpha<.49 .
\]
For the lower bracket in (H5) the left side is below \(.1273^2(1.235)<.02009\), whereas the right exceeds \(.02009\). For the upper bracket the left side exceeds \(.125^2(1.2)>.014\), whereas the right is below \(.014\). In particular \(A>B,\ A>1/2,\ A+B>.9719>\cos(.24)\). The elementary trigonometric bounds here and below can be checked by the alternating Taylor sums of degrees 9 and 11 for sine and 10 and 12 for cosine, with \(3.14159<\pi<3.14160,\ 1.73205<\sqrt3<1.73206\). Arguments of tangent can be checked by positive cosine cross multiplication. No optimization or floating-point assumption is needed.

## Lower bound for every angle

Let \(b\le a\) be the strip widths of a cover and let \(\delta'\in(0,\pi/2]\) be their normal line separation. Always \(b\ge B\). If \(\delta'\ge\pi/3\), the segment gives
\[
 \frac{ab}{\sin\delta'}\ge b\sqrt{1-b^2}-b^2\cot\delta'
                   \ge b\sqrt{1-b^2}-b^2/\sqrt3
\]
when \(b<1\), by the long diagonal. For \(b\ge .531\) simply use \(b^2\ge .531^2>.44(.639)>BR\). On \([B,.531]\) the last function is concave. At \(B\) use \(\sqrt{1-.44^2}-.44/\sqrt3>.639\). At \(.531\), use \(\sqrt{1-.531^2}>.847\) and \(1/\sqrt3<.578\), giving a value above \(.44(.639)\). This handles all larger angles.

Suppose \(\delta'\le\pi/3\). Then \(b\ge1/2\) implies area at least \(1/(2\sqrt3)>BR\). For \(B\le b\le1/2\) define \(\psi_b,R_b\) by the same equations as \(\psi,R\) with \(b\) in place of \(B\), allowing \(\psi_b=\pi/6\). Use the unit arc with directions \(+\pi/3,0,-\pi/3\) and lengths \(p,1-2p,p\), where \(p=2R_b\sin\psi_b/\sqrt3\). The two consecutive two-link chords are \((R_b\cos\psi_b,\pm R_b\sin\psi_b)\) since \(R_b(\cos\psi_b+\sqrt3\sin\psi_b)=1\). Thus at any unsigned inclination \(\theta\in[0,\pi/2]\) the width is at least \(R_b\cos(\theta-\psi_b)\), unchanged by reflection of the cup. The narrow normal must be at least \(\pi/2-\psi_b\) from the horizontal, since \(b=R_b\sin(2\psi_b)\). At \(\psi_b=\pi/6\) the chord bound allows equality also at \(\theta=0\), but \(b=1/2\) is already covered by the preceding area argument, so take \(\psi_b<\pi/6\).

If \(\delta'\le\psi_b\), \(a\ge b\ge R_b\sin\delta'\) directly. Otherwise the wide normal has unsigned inclination at most \(\pi/2-\delta'+\psi_b\). At both ends of this interval the chord bound is at least \(R_b\sin\delta'\), using \(\cos\psi_b\ge\sqrt3/2\ge\sin\delta'\). Concavity gives \(a\ge R_b\sin\delta'\). Hence area is at least \(bR_b\ge BR\) since \(2t/(1+\sqrt3 t)^2\) is increasing up to \(1/\sqrt3\).

## Placement when vertical variation is large

Return to \(A,B,\delta\) from (H5). Align the endpoint displacement horizontally to the right and keep the notation \(M=\frac12\int |T_y|\), \(F(n)=\int(n\cdot T)_+\). First suppose \(M\ge B\). Choose any direction of minimum width as narrow normal. The two possible wide normals are at offsets \(\pm\delta\) from this narrow normal. Turn each to the right half-circle. Their angular separation is either \(2\delta\) or \(\pi-2\delta\).

For separation \(2\delta\), the sum of their positive variations is at most \(\max\{1,2\cos\delta\}<2A\), using \(\cot\delta<R\). For separation \(\pi-2\delta\), at least one absolute inclination \(|\theta|\) is at most
\(\max\{\pi/2-\delta,2\delta-\pi/2\}=\pi/2-\delta\).
I show that its positive variation is below \(A\).

Write \(s=|\sin\theta|,\ c=\cos\theta,\ C=\sqrt{1-2B}\). For \(k\ge0,\ 0\le L\le s\) we have
\[
 F_\theta\le\max\{\sqrt{c^2+(k+s-L)^2}, k+L\}-2kM .
\]
Indeed choose the vertical sign so the inclination is positive, then add \(k|T_y|-L T_y\) to the positive projection and bound the two branches separately. For \(0\le s\le1/4\), use \(k=2,L=s\) to obtain \(F_\theta\le9/4-4B\le1/2\). For \(1/4\le s\le .36\), use \(k=(1-2s^2)/(2s),L=s\) to get \(2Bs+(1-2B)/(2s)\). This is convex in \(s\) and decreasing in \(B\) there. Both endpoint values at \(B=7/16\) are below \(1/2\). Finally for \(s\ge.36\) take
\[
 k=(c/C-s)/2,\qquad L=(s+Cc)/2.
\]
These parameters are admissible since \(C<.354,\ c\ge\sin\delta>.843\). The two branches agree and yield \(F_\theta\le Bs+Cc\). This expression increases up to the allowed angle \(\pi/2-\delta\), since \(Bc-Cs>0\) there. Thus
\[
 F_\theta\le B\cos\delta+C\sin\delta < R\sin\delta=A,
\]
using \(\cot\delta<R\) and \(C<.354<.56(.634)<(1-B)R\). Either separation gives a valid choice of handedness.

## The two-crossing bound for \(M<B\)

Use the scan of width pairs \(f(t),g(t)\) at inclinations \(t+\beta,t-\beta\), with \(\beta=\pi/2-\alpha\) and \(-\alpha\le t\le\alpha\). Both normals are rightward. As the vertical range is below \(B\), if there is no fit under either assignment there exist \(t_1<t_2\) with
\[
 f(t_1)>A,\qquad g(t_1)=B,\qquad f(t_2)=B,\qquad g(t_2)>A,
\]
by the first crossing of \(g=B\) and the last crossing of \(f=B\). Write \(z=(t_2-t_1)/2\), \(0<z\le\alpha\), and \(x=\sin(\alpha+z), y=\sin(\alpha-z)\).

Take the mean of the two wider positive variations and the mean of the two narrower ones. They exceed \(A\) and meet or exceed \(B\), respectively. In coordinates rotated by \((t_1+t_2)/2\), the wide normals are at \(\pm(\beta-z)\) and the narrow ones at \(\pm(\beta+z)\). Replacing each tangent component by its absolute value can only increase these two pointwise means, since the pairs are symmetric and rightward. Write the resulting tangent as \((\cos\phi,\sin\phi)\) for \(0\le\phi\le\pi/2\). Denote the pointwise means by \(W,N\). Direct evaluation gives
\[
 \begin{array}{c|cc}
  &W&N\\ \hline
 0\le\phi\le\alpha-z&x\cos\phi&y\cos\phi\\
 \alpha-z\le\phi\le\alpha+z&x\cos\phi&\tfrac12\sin(\alpha-z+\phi)\\
 \alpha+z\le\phi\le\pi/2&\tfrac12\sin(\alpha+z+\phi)&\tfrac12\sin(\alpha-z+\phi).
 \end{array}
\]
Consequently for any \(r>0\),
\[
 2(rA+B)<\max\big\{2(rx+y),\
         \sqrt{1+4r^2x^2+4rxy},\
         \sqrt{r^2+1+2r\cos(2z)}\big\}.                             \tag{H6}
\]
These are bounds for \(2(rW+N)\) on the three successive regions, obtained by the Euclidean norm of the sine and cosine coefficients. I rule out (H6) in three ranges.

**Small rotations.** Put \(h=\pi/6-\alpha>0\). If \(z\le h\) then \(W\le1/2<A\). For \(h<z\le .24\), put
\[
 r_1=\frac{\cos h}{\cos z}+\frac{\sin h}{\sin z},
 \qquad r_2=\frac{\cos h}{\cos z}-\frac{\sin h}{\sin z},
 \qquad r=r_1/r_2.
\]
Here \(r_1>r_2>0\) and \(r>1.1\) by \(\tan h>.013,\ \tan z<.25\). The first and third terms in (H6) both equal \(2/r_2\), since
\[
 r_1 x+r_2 y=2\sin(\alpha+h)=1,\quad
 (r_1+r_2)^2\cos^2 z+(r_1-r_2)^2\sin^2 z=4.
\]
The square of the first exceeds that of the second by \(4y^2+4rxy-1>0\). Indeed \(xy=\sin^2\alpha-\sin^2 z\) and \(y\) are minimized for the comparison \(\alpha=.50,z=.24\), where \(x>.674,y>.257\), and \(.257^2+1.1(.674)(.257)>1/4\).

It remains to check \(r_1 A+r_2 B\ge1\). This function of \(z\) is
\[
 (A+B)\cos h\sec z+(A-B)\sin h\csc z .
\]
It is strictly convex on \(0<z<\pi/2\). Its stationary point is \(z_*=\alpha-\psi\), since
\((A-B)/(A+B)=\tan(\alpha-\psi)\cot(\alpha+\psi)\) and (H5) gives \(\tan^3 z_*=(A-B)\tan h/(A+B)\). At that point the value is \(2R\sin(\alpha+\psi+h)=1\). This excludes (H6).

**Intermediate rotations.** If \(.24\le z\le .30\) use \(r=1\). The first term of (H6) is \(4\sin\alpha\cos z\le2\cos z\), the third is \(2\cos z\), and \(A+B>\cos(.24)\). The middle term squared is \(1+4x(x+y)\). The product \(x(x+y)=2\sin\alpha\sin(\alpha+z)\cos z\) increases in both variables here since \(\alpha+2z<\pi/2\). At \(\alpha=.51,z=.30\) use \(x<.73,\ x+y<.98(.956)\), giving a value of the square less than \(4(.9719)^2\).

**Large rotations.** If \(.30\le z\le\alpha\) put \(r=.85\). The left side of (H6) exceeds \(2(.85(.9719)+.15(7/16))>1.78\). Its first candidate bound is at most \(2(1+r)\sin\alpha\cos z<2(1.85)(.49)(.956)<1.78\). Its last has square at most \(1+r^2+2r\cos(.6)<1.78^2\). For the middle use \(y=\sin\delta\sqrt{1-x^2}-\cos\delta\,x\). Thus the square is at most
\[
 1+2r\big(r-\cos\delta+\sqrt{r^2+1-2r\cos\delta}\big)
 \le 1+1.7\big(.33+\sqrt{.8385}\big)<1.78^2 .
\]
The first inequality follows by writing \(x=\sin v\) and bounding the resulting combination of \(\cos(2v),\sin(2v)\) by its amplitude. This last contradiction finishes the placement proof. Translating to center both projection intervals gives a single placement because the normals are independent. \(\square\)

## Uniqueness and all critical paths in Theorem H

The optimizer is unique up to congruence. At this optimizer the only critical paths, meaning those needing full scale under arbitrary isometries, are the broadest paths and the cup in the lower proof at \(b=B\), up to the natural symmetries and arclength reparametrization.

Indeed the strict steps in the lower proof force \(b=B,\ \psi<\delta'<\pi/3,\ a=R\sin\delta'\) at any optimum. For \(\xi\) near \(\psi\), use instead the nearby cup with \(R_\xi=(\cos\xi+\sqrt3\sin\xi)^{-1}\) and \(p_\xi=2R_\xi\sin\xi/\sqrt3\). Its narrow normal must be within \(\arcsin(B/R_\xi)-\xi\) of the vertical, by the same chord estimate. The strict ordering at \(\xi=\psi\) ensures the same endpoint gives the minimum of the wide chord estimate throughout this neighborhood. Thus
\[
 a\ge R_\xi\sin\big(\delta'+2\xi-\arcsin(B/R_\xi)\big),
\]
with equality at \(\xi=\psi\). Set \(k=\tan(\pi/3-\psi)>0\), so that \(R'_\psi/R=-k\). Differentiating at the local maximum gives
\[
                  \tan\delta'=2/k-\tan(2\psi).
\]
This determines \(\delta'\) uniquely in the stated interval. Since (H5) already supplies an optimum, its angle is that solution. This also gives an alternative expression for the optimal angle.

The large-\(M\) argument supplies strict slack on the wide side, so only breadth-\(B\) paths there are critical. For \(M<B\) assume no strict fit is possible. Use again the first and last crossings. Now both strict inequalities become weak, by approaching the crossings from the scan endpoints. All strict upper estimates in (H6) still apply. Hence \(z=z_*=\alpha-\psi\), and both wide and both narrow positive variations must equal their actual widths \(A,B\) respectively, since a positive weighted sum attains its bound.

At this \(z\) the angle \(\phi\) after taking absolute values of tangent components must be either zero or \(\pi/3\) almost everywhere. In the first region of the table only \(\phi=0\) attains equality. The middle estimate is strict. In the last region the weighted sum is
\[
 2(r_1W+r_2N)=2\sin(\alpha+h+\phi)=2\sin(\pi/6+\phi).
\]
Also the horizontal tangent in mean coordinates cannot be negative on a positive-measure set. Both pairs of normals are strictly rightward, so replacing a negative horizontal component by its absolute value strictly increases a positive-part sum there. Thus the original tangents in these coordinates are horizontal to the right or at angles \(\pm\pi/3\). The two wide variations coincide, forcing equal masses \(p\) on the exterior directions. Indeed each wide normal projects positively on only the matching exterior direction and on the horizontal. The endpoint displacement is nonzero horizontal in mean coordinates, so the scan midpoint is zero.

Writing \(X_0=1-3p/2,\ Y_0=\sqrt3 p/2\), the positive variations in the upper wide and upper narrow directions give
\[
 A=X_0\sin(\delta-\psi)+Y_0\cos(\delta-\psi),\qquad
 B=X_0\sin\psi+Y_0\cos\psi .
\]
The determinant is \(\sin(\delta-2\psi)>0\). The unique solution is \(X_0=R\cos\psi,\ Y_0=R\sin\psi\). Therefore \(p=2R\sin\psi/\sqrt3\), with \(0<p<1/3\). In each wide projection the total positive variation is strictly larger than the negative one, and equals the width. As in [the rhombus proof](../strips/rhombus.md), the positive times must form one interval modulo null sets. The two intervals have the horizontal times as their nonempty intersection and exterior times as their nonempty exclusive parts. This forces the three successive blocks \(+\pi/3,0,-\pi/3\), or the reversed order after a half-turn. Conversely the lower cup at \(b=B\) cannot fit strictly at this optimizer because its wide chord estimate already forces width at least \(A\) whenever its narrow width is at most \(B\). Paths of breadth \(B\) are critical by the narrow width alone. This proves the classification.

## Three links also suffice for the finite-budget version of Theorem H

The formula, uniqueness and critical-path description extend to \(B=w_3\). Here are the slightly wider estimates, so the finite version holds for **every \(n\ge3\)**. The interval below could alternatively replace the narrower estimates used in the main proof.

First \(B>.435\). Consider the consecutive vertices
\[
 (0,0),\qquad (1/2,1),\qquad
 ((3\sqrt5-5)/2,\,5-2\sqrt5),\qquad (\sqrt5/2,0).
\]
The three edge lines are \(2x-y=0,\ 4x+3y=5,\ 2x+y=\sqrt5\). These are consecutive sides of the convex quadrilateral completed by the horizontal closing edge. Every side normal has width at least one by testing the other vertices, and so the same holds in every direction by concavity between changes of support vertices. The three-link length is \(11\sqrt5/2-10<1/.435\). Normalize to unit length. The same upper bound \(B<.44\) as before applies.

For \(.435\le B\le.44\), use the earlier \(t\)-formula to get
\[
 .392<t<.404,\qquad .373<\psi<.385,\qquad .634<R<.641.
\]
In fact \(t<.393\) and \(R>.639\) at \(B=.435\), and \(t>.396,\ R<.639\) at \(B=.44\). Hence \(BR<.44(.639)\) over this range by the earlier product monotonicity. For the angle, (H5) gives directly
\[
 \cot\delta=\frac{(\sqrt3-t)(1-t^2)}{2(1-\sqrt3 t^3)}.
\]
Indeed multiplying (H5) through by cosines first gives
\(\sin(\delta+\psi-\pi/6)=\cos(\delta-2\psi)\sin(\psi+\pi/6)\);
expanding and collecting the sine and cosine of \(\delta\) gives the result. The rational function displayed is decreasing on the interval because
\[
 \frac1{\sqrt3-t}+\frac{2t}{1-t^2}>\frac{3\sqrt3\,t^2}{1-\sqrt3 t^3}
\]
by direct bounds at the stated endpoints. Substitution gives \(.62<\cot\delta<.634\), whence \(.502<\alpha<.51\). In particular \(\sin\delta>.843,\ \cos\delta>.52,\ \sin\alpha<.49\). The two slightly delicate inequalities in the placement proof are still
\[
 A+B>.9719,\qquad C+B\cot\delta<R,\qquad C=\sqrt{1-2B}.
\]
To check them differentiate \(R\) with respect to \(B\):
\[
 \frac{dR}{dB}=-\frac{(\sqrt3-t)(1+t^2)}{2(1-\sqrt3 t^3)}>-1.
\]
Thus \(B+.843R\) and \(R-C-.634 B\) are increasing, and at \(B=.435\) use \(R>.639,\ C<.361\). In the large-angle lower bound use \(\sqrt{1-.44^2}-.44/\sqrt3>.641\).

In the large-variation upper bound the first small-inclination estimate is \(9/4-4B\le.51<A\). The two endpoint tests of \(2Bs+(1-2B)/(2s)\) at \(s=1/4,.36\) are still below \(1/2\) at \(B=.435\). The last range with \(k=(c/C-s)/2\) is valid because \(s\ge.36\) implies \(Cc<.361\sqrt{1-.36^2}<.36\). The upper estimate \(Bs+Cc\) is increasing in that angular range since \(Bc-Cs>0\). In the large-\(z\) crossing bound replace \(7/16\) by \(.435\) to obtain \(2(.85(.9719)+.15(.435))>1.78\). All remaining estimates already used the relaxed brackets or require no change.

## A concrete chiral obstruction at the full-isometry optimum

The new optimum gives a direct quantitative example of the effect of prohibiting reflections. In a frame where the narrow and wide normals of the optimal parallelogram are \(u=(s,c)\), \(v=(s,-c)\), respectively, with \(s=\sin\alpha,c=\cos\alpha\), put
\[
 U=B+1/1000,\quad W=(1-U)(1+4s)/3,\quad q=2(1-U)/3.
\]
Take a path of successive directions \(u,(1,0),v\) and lengths \(U-sq,q,W-sq\). If the prescribed frame has the opposite handedness, take the mirror image of this test. By (6) of [the direct proof](../strips/parallelogram.md),
\[
 (1-B)(1+4s)/3-A
 \ \ge\ \big(2(1-B)/\sqrt3-R\big)\sin\delta
 \ >\ (1.12/1.733-.641)(.843)>.004 .
\]
Since \(s<1/2\), replacing \(B\) by \(U\) on the left costs less than \(.001\). Thus \(W>A+.003>U\). This is precisely the positive three-link test of the direct proof with its prescribed widths \(U,W\). The two-chord and residual-interval estimates there give, at every direct placement, either narrow width at least \(U\) or wide width at least \(W\). In particular no direct placement works even after enlarging both prescribed strip widths by \(.0009\). The mirror of this very same test fits by a direct placement in the original parallelogram, since (H4) guarantees a full-isometry fit and one handedness has just been excluded. The sum of the three link lengths is one. All tangents have positive horizontal component, so the witness is simple.

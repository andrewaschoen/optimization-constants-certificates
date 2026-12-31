# Review and extension of the winding estimate

I checked the proof in [winding.md](winding.md). It is valid for nonnegative signed crease angles. Sections 2–5 progressively remove the individual sign restriction when the ruling angle is monotone. Section 6 permits small arbitrary tilts. **Sections 7–8 and [pair.md](pair.md) together give the general bound with no angular restrictions.** No layer ordering or knot assumption is used.

## 1. Audit

With the notation of [winding.md](winding.md), the outgoing sign \(\sigma_i=+1\) makes the actual signed material slope on the central gate equal to \(-b_i\). This explains the minus sign in the horizontal velocity. The two supporting lines at common normalized height \(t=y/g\), divided by the central gate length \(R\), have difference
\[
       1+X/A+Y/B-t(1/A+1/B-k).
\]
When \(kA,kB<1\) the coefficient of \(-t\) is strictly positive. Avoiding an interior crossing requires the unique zero to be at or beyond some endpoint of \([X,X+A]\) or \([Y,Y+B]\). The four resulting inequalities in the source have the correct directions, including \(Y\ge(1-kB)(A+X)\) for the far endpoint of the first gate. The excluded case of one or two positive-length panels cannot have nonzero winding. For two, closure gives opposite velocities and therefore perpendicular, parallel-to-each-other gates.

The summation argument is also correct. The affine portions in the maximum neighbor variable have slopes \(-pk\), \(\lambda-pk\), \(\lambda\), so testing \(q\) and \(b_0\) suffices. At \(p=1/5\) the two numerical tests use \((1-p^2-2pq)/(1+p^2)>0.70\) and \(p(p+3q)/(1+p^2)>0.37\), whose monotonicities on their respective intervals follow by differentiation. Each shorter rim is charged at most twice, and the separate possible charges to a surplus use at most its two neighbors. The strictness assertion is valid. The stated equality condition there is necessary. If a zero occurs with a positive tilt and all the shorter lengths vanish, the local noncrossing argument also rules out an isolated zero flanked by two positive tilts, by setting the central parameter to zero and \(k=0\) directly. This does not classify inserted zero-length panels.

## 2. Extension to shallow excursions with arbitrary sign changes

Write \(\gamma=\arctan p\), \(\eta=\pi/6\), \(q=\tan\eta\), \(c=2\sqrt3/\pi\), and \(f(x)=cx-\tan x\). Reflect the image if necessary. Suppose the lifted ruling angle \(\theta\) is nondecreasing, equivalently \(z_i+z_{i+1}\ge0\) for every adjacent pair. On every nonconstant panel,
\[
                        d\gamma=\sigma_i\,d\theta .
\]
Where \(\theta\) is constant, \(\gamma\) is constant as well. Work over two periods if the transverse label reverses. A lobe is an angular interval between consecutive zeros of \(\gamma\) on which \(\gamma\) has constant strict sign in the interior. Write \(2u\) for its angular length. In this section assume
\[
                 u\le\eta\quad\text{for every lobe}.           \tag{A}
\]
This does not require any upper bound on the number of creases per lobe. If the slope never vanishes the present result does not apply. Zero angular advance is trivial.

**Claim.** Under (A), \(L\ge\sqrt3\,m\). The following costs are taken on the true strip, and all disjointness tests involve only actual gates. There are no disjointness assumptions on the interpolated rulings. In fact \(|\gamma|\le u\le\eta\) in each lobe. If \(U\) is half the variation of \(p\) there, the total angular deficit satisfies
\[
             \sqrt3\,m-L=\sum_{\rm lobes}(cu-U)-\sum_iD_i ,
\]
with both sides multiplied by the period count when necessary. Here \(D_i\) is the shorter material rim on panel \(i\), since its signed angular change is nonnegative.

For every interval of consecutive panels let \(D\) denote its sum of shorter lengths. Let \(e(\theta)=(\cos\theta,\sin\theta)\) and \(\phi_i=\theta-\sigma_i\gamma\), constant on the panel. Its unit velocity is \(\sigma_i J e(\phi_i)\). On a positive-sign panel the top rim advances by \(D_i+|\Delta p_i|\) and the bottom by \(D_i\). On a negative-sign panel the bottom advances by \(D_i+|\Delta p_i|\) and the top by \(D_i\). Suppose the initial and final gate angles differ by an amount in \((0,\pi)\), and all the scalar products \(\cos(\phi_i-\theta_e)\) for the two endpoint gates \(e\) are nonnegative. Then
\[
 D\ \ge\ \min_{e,\sigma}\sum_{i:\sigma_i=\sigma}
                      |\Delta p_i|\cos(\phi_i-\theta_e).       \tag{1}
\]
Indeed, if all four sums exceeded \(D\), measured along either endpoint gate's positive normal the top-rim displacement would be positive and the bottom-rim displacement negative. This puts the two ends of each gate strictly on opposite sides of the other's line, a forbidden interior crossing. The case of zero angular span below needs no inequality because the variations then vanish.

Choose the transverse label so a given lobe is negative, and use angular coordinate \(\tau\in[0,2u]\) from its start. Let \(x,y\in(0,u]\) be the depths \(-\gamma\) at its first and last interior gates. Their angular coordinates are \(x,2u-y\). If there is only one gate take \(x=y=u\). Let \(D_{\rm in}\) count shorter lengths between these two gates. Let \(D_{\rm all}\) extend this count to the actual gate immediately preceding the first interior one and the actual gate immediately following the last one. The latter two gates have slopes \(\gamma=a,b\) in \([0,\eta]\) and angular coordinates \(-a,2u+b\). Their endpoint positions need not coincide with the lobe zeros. At zero-slope gates or constant-angle panels take the corresponding incident endpoint gate, leaving any extra constant parts unused.

### The outer pair

Throughout the extended span, \(\phi_i\) lies in \([0,2u]\). On the first and last panels it equals \(0,2u\), respectively, and in the lobe this follows from \(|\gamma|\le\min(\tau,2u-\tau)\). The total \(|\Delta p|\) with each of the two signs is at least \(U\ge u\). The first and last actual gates have angular separation at most \(4\eta<\pi\). Thus (1) gives
\[
 D_{\rm all}\ge u\cos(2u+\eta)=u\sin(2(\eta-u))\ge2f(u).     \tag{2}
\]
For the last comparison, concavity gives \(\sin(2(\eta-u))\ge[\sin(2\eta)/\eta](\eta-u)\). Also \(f(u)\le\min((c-1)u,(4/3-c)(\eta-u))\) by tangents at zero and \(\eta\). Use the first estimate for \(u\le\eta/2\) and the second for \(u\ge\eta/2\). In the second range one needs \(u\sin(2\eta)/\eta\ge2(4/3-c)\), which holds for \(u\ge0.29\). For the overlap up to \(0.29\) the first estimate still holds since \((\eta-0.29)\sin(2\eta)/\eta>0.38>2(c-1)\).

### The inner pair

Put \(E=\tan u-U\). On the ascending portions, write \(r\) for accumulated ascending angular motion, \(s\) for accumulated descending motion. At the point in question \(0\le r\le s\le u\), \(\tau=s+r\) and \(\gamma=r-s\). Along ascending portions \(d\tau=dr\). Since the terminal ascent from depth \(y\) has \(s=u\), one gets
\[
 E=\int_0^{u-y}\left(\sec^2(u-r)-\sec^2(s-r)\right)dr\ge0 .
\]
We show
\[
                              D_{\rm in}\ge2E .               \tag{3}
\]
For positive-sign panels between the two interior gates, the first endpoint projection in (1) is the integral over \(0\le r\le u-y\) of \(\sec^2(s-r)\cos(2s-x)\). This dominates twice the integrand of \(E\). Indeed \(s\ge x\), and
\[
  2+\cos(2s-x)\ge1+2\cos^2s
      \ge(8/3)\cos^2s\ge
       2\cos^2(s-r)/\cos^2(u-r).
\]
The last inequality uses \(\cos(s-r)/\cos(u-r)\le\cos s/\cos u\), by differentiation in \(r\), and \(\cos^2u\ge3/4\).

For the other endpoint the same positive-sign sum is at least \((u-y)\cos(2u-y)\), since \(0\le2s\le2u\). Also \(E\le\tan u-\tan y-(u-y)\). If \(y\ge\eta/2\), then \(\cos(2u-y)\ge1/\sqrt2>2/3\) while \(2E\le(2/3)(u-y)\). If \(y\le\eta/2\), convexity of tangent gives
\[
 2E/(u-y)\le2\left(\frac{\tan\eta-\tan(\eta/2)}{\eta/2}-1\right)<0.37<1/2
\]
when the denominator is nonzero, and \(\cos(2u-y)\ge1/2\). Reverse the angular interval and interchange ascent and descent for the other two endpoint sums. Equivalently \(\tau\mapsto2u-\tau\) sends each phase \(\phi\) to \(2u-\phi\), preserving the cosines. This proves (3).

Each panel between interior gates of a lobe belongs only to that lobe and is counted in both \(D_{\rm all}\) and \(D_{\rm in}\). A panel crossing zero belongs to at most two extended intervals, and is not interior to either. Consequently \(\sum (D_{\rm all}+D_{\rm in})\le2\sum D_i\). Combining (2) and (3) gives the claim since \(cu-U=f(u)+E\).

For the constant-slope degeneracies used here, zero-length angular intervals inside a lobe may be retained with their nonnegative shorter-rim costs. If one endpoint of a lobe is a zero plateau, use the nearest actual gate on the plateau. Positive angular separation prevents using the same projected crease at both ends of any of these comparisons.

The elementary constants use \(1.732<\sqrt3<1.733\), \(3.1415<\pi<3.1416\) and \(\tan(\pi/12)=2-\sqrt3\).

## 3. Large excursions and isolated negative angles

The preceding argument admits a second extension. In particular **the sharp winding estimate holds for monotone ruling angle and an isolated negative signed crease angle, without any tilt bound**. It also holds for many such angles simultaneously.

For a given lobe, again choose the label making it negative. The material slope magnitude \(|p|\) starts at zero, peaks at successive values \(P_1,\ldots,P_n\), with intervening dips to values \(t_1,\ldots,t_{n-1}\), and ends at zero. One may include weak peaks and weak dips on constant panels. In detail, count each change from \(\sigma=-1\) to \(+1\) as a peak, and the reverse as a dip, using the actual gate list strictly inside the lobe. Thus \(0<t_j\le\min(P_j,P_{j+1})\). Set
\[
 P=\max_j P_j,\qquad
 U=\sum P_j-\sum t_j,\qquad
 h_j=\min(P_j,P_{j+1})-t_j,\qquad
 B=\sum_{j=1}^{n-1}\frac{h_j}{1+2t_jh_j/(1+t_j^2)}.
\]
As before \(2u\) is the total angular span of the lobe. Assume for each lobe that either
\[
                 u\le\pi/6\quad\text{or}\quad
                 B\ge\tfrac13(u-\arctan P).                  \tag{4}
\]
In fact the factor \(1/3\) works exactly, with no rounding. A unimodal list of peak heights satisfies (4), including every list with at most two peaks. To see this, \(h/(1+h)\ge\min(h,\pi/2)/(1+\pi/2)\), so each term of \(B\) is at least \(1/(1+\pi/2)>1/3\) times the angular rise \(\arctan(t_j+h_j)-\arctan t_j\). For unimodal peaks these rises sum to \(u-\arctan P\) by telescoping. Since each dip corresponds to a negative signed crease angle, the conclusion covers a single negative angle on the cyclic word and, more generally, at most one such angle per lobe. If \(p\) has no zero and the negative-angle count is that small, monotonicity would require all positive, negative signs of \(z_i\) to alternate, leaving at most two gates per period, impossible for positive winding. The general condition (4) presupposes at least one material slope zero.

To handle lobes with \(u>\eta\), first note
\[
                        D_{\rm in}\ge B.
\]
Apply the two-panel computation of [winding.md](winding.md) at each dip, with central signed parameter \(-t_j\), and adjacent parameters \(P_j,P_{j+1}\). Now \(A=P_j-t_j\), \(B'=P_{j+1}-t_j\) are nonnegative and \(k=-2t_j/(1+t_j^2)<0\). If either difference vanishes the required estimate is zero. Otherwise the same line-intersection formula has strictly positive denominator. A far endpoint alternative gives \(X+Y\ge\min(A,B')\). A near endpoint alternative gives \(X\ge B'/(1-kB')\) or \(Y\ge A/(1-kA)\). By monotonicity of \(h/(1-kh)\) each implies the claimed summand. These two-panel intervals have disjoint interiors for distinct dips.

Put \(w=\arctan P\). Since \(U-P\ge u-w\) by deleting the ascent to a highest peak and using the variation of tangent, one has
\[
 cu-U\le f(w)+(c-1)(u-w).
\]
For clarity, first follow the path from zero to a highest peak and then from there to zero. On either part the variation of tangent beyond the net endpoint difference is twice the sum of its backtracking increments. Each such increment is at least the corresponding angular increment. This proves the inequality for \(U-P\). If \(w\le\eta<u\), the tangent to \(f\) at \(\eta\) bounds \(f(w)\le(4/3-c)(\eta-w)\), so \(cu-U\le(u-w)/3\). If \(w\ge\eta\), then \(f(w)\le-\lambda(P-q)\), with \(\lambda=1-3c/4\) as in the original proof. Consequently every large lobe satisfying (4) obeys
\[
                  cu-U+\lambda(P-q)_+\le D_{\rm in}.          \tag{5}
\]

Finally, an adjacent large peak may affect the outer-pair estimate (2) for a shallow lobe. Put \(v=\max(a,b,\eta)\). If \(v+2u<\pi/2\), (1) gives \(D_{\rm all}\ge u\cos(2u+v)\), as the endpoint angular separation is at most \(2v+2u<\pi\). Otherwise use only \(D_{\rm all}\ge0\). In both cases
\[
                 D_{\rm all}+\lambda(\tan v-q)\ge2f(u).
\]
Indeed \(\lambda(\tan v-q)\ge(4/3-c)(v-\eta)\). On \([\eta,\pi/2-2u]\) the sum of this linear lower bound and \(u\cos(2u+v)\) is concave. At the left endpoint use (2). At the right endpoint the linear term alone equals \(2(4/3-c)(\eta-u)\ge2f(u)\), which suffices for every larger \(v\) too. After adding (3) and dividing by two, charge at most \(\lambda(P-q)_+/2\) to the adjacent large lobe supplying this endpoint. Each large lobe has at most two such neighbors, so (5) pays both possible charges. Its internal panels are disjoint from the outer intervals of the shallow lobes, and the only shared panels are accounted for by the same half-weight convention as before. This proves the claim under (4).

## Interim scope after Section 3

The original proof and the extension are geometric estimates for the ruling-line winding. Neither determines the knot type from that winding. The case of monotone ruling angle with a large lobe violating (4), or a nonvanishing slope of constant sign throughout a material period, is not settled by this argument. Unrestricted signed angular changes are also open here. A proof confined to consecutive triples of gates cannot simply assume negative tilts give the same near-endpoint inequality as positive tilts, because the denominator changes in the unfavorable direction at a negative center.

## 4. Arbitrarily long lobes with all tilt magnitudes at most \(\pi/6\)

There is a further improvement to (4). **No restriction on lobe length or peak pattern is needed in a lobe with \(|\gamma|\le\eta\) throughout.** This section proves the large-lobe estimate \(D_{\rm in}\ge cu-U\) for those lobes.

Use angular units. A block is a consecutive list of peaks and their intervening dips, of angles \(x_i,r_i\) in \([0,\eta]\). Define
\[
  a=\sum x_i-\sum r_i,\qquad
  F=\sum f(x_i)-\sum f(r_i),\qquad
  X=\max x_i .
\]
For a whole lobe these are \(u,cu-U\) and \(\arctan P\). Write \(D\) for the shorter-rim sum between its first and last peak gates. The angular length between them is \(2a-x_{\rm first}-x_{\rm last}\). Treating the block as a lobe extends its first and last rays mathematically to slope zero. All separation tests use original gates between the two peak gates.

Two elementary bounds suffice.

* If \(a\le\eta\), then \(D\ge(a-X)/2\). The two endpoint projections have all cosines at least \(\cos(2a)\ge1/2\) by the phase bound of Section 2. The total angular motion of each sign is at least \(a-X\). Apply (1).
* Always \(F\le f(X)+(c-1)(a-X)\le0.022+0.104(a-X)\) by the backtracking estimate of Section 3. The maximum of \(f\) is \((1+t^2)\arctan t-t\) at \(t=\sqrt{c-1}<0.322\). This expression increases in \(t\), and putting \(t=0.322\) in the upper bound from \(\arctan t\le t-t^3/3+t^5/5\) gives less than \(0.022\).

We prove \(D\ge F\) for \(a\ge\eta\) by induction on the number of peaks. One peak gives \(X=\eta\), \(F=0\). If an internal peak splits the block into two overlapping subblocks of angular sizes at least \(\eta\) each, add their estimates. They share only that gate, and the duplicated \(f\) term is nonnegative.

Otherwise split at a dip of angular depth \(r\) into two nonoverlapping peak blocks each of angular size at most \(\eta\). If the first peak equals \(\eta\), take the first dip, unless the remaining proper subblock is large, in which case its inductive bound already suffices since \(f(\eta)=0\) and the omitted dip has nonnegative \(f\). Otherwise take the first peak whose inclusive prefix has size at least \(\eta\), and split immediately before that peak. Its inclusive suffix has size at most \(\eta\) by the absence of a proper overlapping split, including if this is the last peak.

Let the two subblock sizes be \(a_L,a_R\), and take their respective highest peaks \(X\ge Y\) by reversing the order if needed. Set \(d=Y-r\). These chosen actual peak gates cut the path into an outer part on either side and a middle portion between them. From \(X\) to the dip \(r\), let \(s_L\) be the total angular motion increasing the depth \(-\gamma\). From \(r\) to \(Y\), let \(s_R\) be the total angular motion decreasing that depth. Put \(s=s_L+s_R\) and
\[
             e=(a_L-X)+(a_R-Y)-s\ge0 .
\]
Here \(e\) sums the backtracking motions on the two outer parts. Applying the small-block estimate separately to the four pieces obtained by cutting the subblocks at the chosen peaks gives
\[
 D\ge (e+s)/2,\qquad D_{\rm outer}\ge e/2,\qquad D_{\rm middle}\ge s/2 .
\]
Indeed each piece includes its subblock's highest peak at one end. Also \(a=X+d+s+e\), and \(f(X)\le(4/3-c)(\eta-X)\le(4/3-c)(a-X)\), so
\[
       F\le\min\{(e+s+d)/3,\ 0.022+0.104(e+s+d)\}.
\]
Thus it suffices to show
\[
        D_{\rm middle}\ge\min\{(s+d)/3,\ 0.022+0.104(s+d)\}.       \tag{6}
\]
We can assume \(s<0.056+0.263d\), or \(D_{\rm middle}\ge s/2\) already gives (6). In particular \(s<0.194\).

Start the middle portion at angular coordinate zero. Its angular span is \(H_0=X+Y-2r+2s<\pi\). If the span is zero, (6) is immediate. If \(d\le0.046\), all projections in (1) have cosines at least \(1/3\), since every phase is within
\[
 H_0+X\le2\eta+d+2s < 2\eta+0.183
\]
of either endpoint. The smaller angular motion of one sign is \(d+s\), proving (6).

For larger \(d\), on the ascending portions from \(X\) to \(r\) the phase lies in \([X,X+2s_L]\). In fact it equals \(X\) plus twice the descending angular motion accumulated since the chosen peak. Its distance to either endpoint angle is at most \(X+2s\). The total angular ascent on this part is \(X-r+s_L\ge d\). By reversal the descending portions from \(r\) to \(Y\) supply the same bound for the other sign. Consequently every projection sum in (1) receives a main contribution at least \(d\cos(\eta+2s)\). Other contributions of that sign are from the backtracking portions, with total \(|\Delta p|\le(4/3)s\). The argument proving (1) still holds if some cosines are negative, since the shorter-rim error in any direction is bounded by \(D\) in absolute value. The other contributions can only reduce a projection sum when \(2\eta+d+2s>\pi/2\). In that event the reduction is at most \((4/3)s\sin(2s)\le(8/3)s^2\), since all phase distances are at most \(3\eta+2s\).

Here are explicit comparisons with the second bound in (6).

* For \(0.046<d\le0.10\), \(s<0.083\), so there is no reduction and the main contribution is at least \(0.77d\). This exceeds \(0.022+0.104(0.056+1.263d)\), already at the left endpoint.
* For \(0.10<d\le0.26\), \(s<0.125\), again with no reduction since \(d+2s<0.51<\eta\). The main contribution exceeds \(0.71d\), which suffices.
* For \(0.26<d\le\eta<0.524\), the main contribution exceeds \(0.61d\) and the reduction is at most \(0.2d\). Indeed \((8/3)(0.056+0.263d)^2/d\) is convex and below \(0.2\) at both endpoints \(0.26,0.524\). The difference \(0.41d\) suffices.

The cosine comparisons use \(\cos(2\eta+0.183)>1/3\), \(\cos(\eta+0.166)>0.77\), \(\cos(\eta+0.25)>0.71\), and \(\cos(\eta+0.388)>0.61\), all following from \(\pi<3.1416\) and the lower Taylor sum through degree 10. This proves (6) and closes the induction.

## 5. Removal of the tilt restriction

**Theorem.** For monotone ruling angle, equivalently \(z_i+z_{i+1}\ge0\) for every pair after a possible reflection, the sharp inequality \(L\ge\sqrt3\,|m|\) holds. No restriction on the signs of individual tilts, their magnitudes, or the number of peaks is needed. This supersedes the intermediate scope limitations in Sections 2 and 3.

Keep angular units. In a large lobe call a peak high when its angle exceeds \(\eta\). Group contiguous high peaks together whenever their separating dip is also high. In such a group the sum of \(-f\) over peaks minus the sum of \(-f\) over its internal dips is at least \(-f(X_*)\) for its highest angle \(X_*\). Indeed pair every other peak with the adjacent dip toward the highest peak, and use monotonicity of \(-f\) above \(\eta\). We reserve \(\lambda(\tan X_*-q)\) for the shallow-lobe charges of Section 3. The remaining credit is at least
\[
 G(X_*)=-f(X_*)-\lambda(\tan X_*-q)
       =c\left[\tfrac34(\tan X_*-q)-(X_*-\eta)\right].
\]
This is increasing for \(X_*\ge\eta\). Its value and derivative vanish at \(\eta\), and \(G''\ge2c/\sqrt3\) above \(\eta\). Hence
\[
                     G(X_*)\ge(2/\pi)(X_*-\eta)^2 .
\]

All remaining blocks of low peaks are taken maximal, and all dips between blocks have angles at most \(\eta\). Every such dip contributes a nonpositive term \(-f(r)\) to the total deficit. Low blocks of size \(a\ge\eta\) pay their own deficit by Section 4. If the entire lobe has only low peaks, this finishes the proof for the large lobe.

Consider a low block of size \(a<\eta\) and choose one neighboring high group. Let \(X>\eta\) be its bordering peak, \(r\) the separating dip, and \(Y\) a highest peak of the low block. Orient the path so that \(X\) precedes the low block. Allocate to it the interval from \(X\) through \(r\) and the low block, and at most \(G(X)/2\) of credit from the neighboring high group. All such intervals have disjoint interiors, and each high group pays at most twice, each time at most \(G(X_*)/2\).

For \(X\ge0.8\), the half-credit is more than \((0.8-0.524)^2/3.142>0.022\). The low block already supplies shorter-rim length at least \((a-Y)/2\), whereas its deficit is at most \(0.022+0.104(a-Y)\). This suffices even without subtracting \(f(r)\).

For \(\eta<X<0.8\), put \(d=Y-r\) and let \(s\) be the total angular motion decreasing depth from the dip \(r\) to the peak \(Y\). Let \(e=a-Y-s\ge0\). By applying the small-block estimate on either side of \(Y\) within the low block, the shorter-rim length from \(X\) to \(Y\) is at least \(s/2\), and the length after \(Y\) is at least \(e/2\). The deficit of the low block less the separating dip term is at most
\[
 f(Y)-f(r)+(c-1)(a-Y)\le0.104(d+s+e).
\]
Here \(f'\le c-1\). Thus \(s\ge0.263d\) suffices since \(0.396(0.263)>0.104\).

Otherwise \(s<0.263d<0.138\). Repeat the middle-interval projection argument of Section 4, now with only one edge from \(X\) to \(r\). The angular span from \(X\) to \(Y\) is \(H_0=X+Y-2r+2s\). For each sign the main ascent or descent has angular motion at least \(d\), with phases within \(X+2s<1.076\) of both endpoint angles. In detail the first ascent has phase \(X\), and the descending phases after the dip lie in \([H_0-Y-2s,H_0-Y]\). The only backtracking is inside the low block, of total \(|\Delta p|\le(4/3)s\). All phases have distances from either endpoint angle bounded by \(H_0+X<2.400\). Therefore each of the four signed projection sums of (1) is at least
\[
           0.47d-0.75(4/3)s>0.207d>0.104(d+s).
\]
The strict elementary comparisons \(\cos(1.076)>0.47\), \(\cos(2.400)>-0.75\) follow from the lower Taylor sum through degree 10. This pays the remaining deficit.

We have thus proved (5) for **every** large lobe, reserving at least the required amount for the largest peak. Section 3's outer-pair accounting then proves the theorem if the material slope has a zero.

If the material slope never vanishes, pass to a periodic label with the slope negative throughout. The nonzero winding case has a cyclic peak list. With at least one high peak the same grouping and allocation apply cyclically. When all peaks and dips are high, simply pair each peak with the following dip. The net deficit is nonpositive. If every peak is low, take an increasing number of periods in a single block, from a chosen peak to its translated copy. Its size equals the initial peak angle plus half the total ruling-angle advance, so is eventually at least \(\eta\). Its deficit equals the repeated cyclic deficit plus the initial peak's nonnegative \(f\) term. Section 4 then implies the required inequality. Every use of (1) in these repeated words compares gates at angular span strictly between zero and \(\pi\), so never relies on disjoint copies of the same crease.

Only the monotonicity of the ruling angle remains as an extra hypothesis on tilt in this theorem. For winding with arbitrary reversals, a negative-increment panel has a different longer-rim assignment. The proof does not cover that setting.

## 6. An arbitrary-sign result for small tilt

**If every crease satisfies \(|\arctan p_i|\le 0.24\) radians, the sharp coefficient \(L\ge\sqrt3\,|m|\) remains valid for arbitrary signed angular changes.** Reflect to have \(m>0\).

Use variation \(\tau\) of \(\gamma=\arctan p\) as parameter, including constant panels at their stations. Put \(a=0.24\). Each panel has variation at most \(2a=0.48\). On the infinite material cover cut at actual gates, taking each next cut at the first gate reaching variation \(0.64\) since the previous cut. Every interval has variation \(H\in[0.64,1.12]\). Let \(B\) denote angular variation on panels where \(\theta\) decreases, so the net angle advance is \(H-2B\). Let \(D\) sum the actual shorter rims.

Write \(q_0=\cos(H+a)>0\), \(S=\sec^2a\). Increasing and decreasing motions of \(\gamma\) each have total angular variation at least \(R=(H-2a)/2\), since the endpoints differ by at most \(2a\). Positive \(\gamma\) increments put the extra rim length on the top, negative ones on the bottom. On forward panels the directions have the signs used in (1). Every phase is at distance at most \(H+a\) from either gate angle, so the projected contributions of the extra rim lengths have factors at least \(q_0\) there. On backward panels the signs reverse and the extra length is at most \(S\) times their angular variation. Hence
\[
                       D\ge q_0(R-B)-SB .
\]
Use the same opposite-side test as (1) when the net angle is nonzero, since \(|H-2B|<\pi\). If the net angle vanishes the right side is negative. Combining with \(D\ge0\) gives \(D+cB\ge c q_0R/(q_0+S)\), since \(q_0+S>c\).

This exceeds \((c-1)H/2\), because
\[
             (1-2ac/H)\cos(H+a)>(c-1)S .
\]
The left side is concave, being the product of two positive concave functions with opposite derivative signs. At the endpoints lower bounds are \((1-0.48\cdot1.103/0.64)(0.637)\) and \((1-0.48\cdot1.103/1.12)(0.209)\). Both exceed \(0.103(1.061)\), bounding the right side. Use \(c<1.103\), \(\cos(0.88)>0.637\), \(\cos(1.36)>0.209\), \(\sec^2(0.24)<1.061\) by the cosine lower Taylor sum through degree 10.

The interval length is at least \(D+H/2\) by tangent variation. Thus it exceeds \(c(H-2B)/2\). Sum over whole intervals across many periods and divide by the number of periods. The omitted terminal variation is bounded by \(1.12\), proving the claim.

For the monotone theorem or this result a strict finite ribbon with disjoint closed planar creases and positive side lengths satisfies strict inequality by increasing the width slightly with midline and crease lines fixed, then normalizing. This preserves the normalized longitudinal tilt and all signed angles. Uniform opening is possible by finiteness and compact separation of the closed creases.

## 7. Arbitrary angular reversals inside homogeneous record blocks

This section uses the angular records of [records.md](records.md) and extends the lead's same-sign endpoint computation. It does not require monotonicity between selected records. A homogeneous block is a finite list in material order of positive signed creases all with the same \(\sigma\), whose intervals \([\theta_i-a_i,\theta_i+a_i]\), \(a_i=z_i>0\), have both endpoints strictly increasing and successive overlaps nonnegative. Put \(r_i\) equal to half the overlap. Thus \(0\le r_i<\min(a_i,a_{i+1})\). For a block from \(i\) to \(j\) define
\[
 w=\tfrac12(\theta_j-\theta_i+a_i+a_j)=\sum a_k-\sum r_k,\qquad
 C=L_{ij}+\tfrac12(\tan a_i+\tan a_j),
\]
where \(L_{ij}\) counts all intervening panels. The sums range over its records and its successive overlaps, respectively. Write \(\eta=\pi/6,\ c=2\sqrt3/\pi,\ \kappa=4/3-c\), as before.

**Homogeneous block theorem.** For every such block
\[
 C\ge\begin{cases}\tan w,&w\le\eta,\\ cw,&w\ge\eta.\end{cases}
\]
Moreover if \(w\le\eta\) and \(A=\max a_i\), then \(C\ge\tan A+(4/3)(w-A)\). If \(w\ge\eta\), the estimate can be strengthened to
\[
 C\ge c w+\tfrac12(\tan a_i-ca_i)_++\tfrac12(\tan a_j-ca_j)_+ .
\]
A singleton is allowed, including its two identical endpoint terms. The same-sign hypothesis concerns the selected records only.

### 7.1. Endpoint lemma

For two of the records, not necessarily consecutive, denote their angles in increasing order of magnitude by \(a\le b\), and put
\[
 x=w-a,\quad y=w-b,\quad h=b-a=x-y,\quad T=x+y.
\]
Both \(x,y\) are positive, by strict increase of both interval endpoints. Let \(X=C-\tan b\) be the shorter of the two advances on the material rims. The longer advance is \(X+\delta\), \(\delta=\tan b-\tan a\), since the endpoint shears have the same sign. We claim
\[
 \begin{array}{ll}
 X\ge(4/3)y &\text{if }b\le\eta,\ x\le0.62,\\
 X\ge c y   &\text{if }b\le0.716,\ x\le0.716 .
 \end{array}                                                     \tag{7}
\]
In these ranges \(T<\pi/2\). Direct each gate from its endpoint on the shorter rim toward its endpoint on the longer. Their lengths are \(r=\sec a,\ R=\sec b\). Write \(A=R-r\cos T\), \(A'=|r-R\cos T|\le A\).

Since there is no transverse interior crossing, some gate's supporting line puts both endpoints of the other gate on a common closed side. If this separator is the longer gate, the two signed normal components of the matched endpoint displacements differ in magnitude by the geometry of an interval of span \(r\sin T\) on one side of zero. At least one displacement thus has absolute normal component \(\ge r\sin T\). If it is the short-rim displacement, \(X\ge r\sin T\). Otherwise the matched long-rim displacement also has absolute tangential component at least \((A-X)_+\), giving
\[
                (X+\delta)^2\ge r^2\sin^2 T+(A-X)_+^2.         \tag{8}
\]
For the other separator replace \(r\sin T,A\) by \(R\sin T,A'\). This is at least as strong, because \(R^2\sin^2T+(A')^2=r^2\sin^2T+A^2\) and \(-s^2+(s-X)_+^2\) decreases for \(s\ge0\). The alternative \(X\ge r\sin T\) gives (7) directly by \(T\ge2y\) and \(\sin T/T\ge1-T^2/6>2/3\) in the first range, \(>c/2\) in the second.

If \(X\le A\), expansion of (8) gives
\[
 X\ge \frac{\cos h-\cos T}
 {\cos b(\cos h-\cos T)+(1+\sin b)\sin h}.
\]
Consequently
\[
 \frac yX\le y\cos b+\frac{1+\sin b}{2}(y\cot y-y\cot x)
             \le y+\frac{1+\sin b}{2}(1-y\cot x).
\]
Here \(0\le y\cot x\le1\). In the first range \(\cot x\ge4/3\) and \((1+\sin b)/2\le3/4\), giving \(y/X\le3/4\). In the second range \(\cot x>1.14\) and \((1+\sin b)/2<0.83\), giving \(y/X\le0.83+0.716(1-0.83\cdot1.14)<0.87<1/c\).

If \(X>A\), then \(X\ge\max(A,r\sin T-\delta)\). Put \(k=\tan(b/2)\). Since \(k\tan b=\sec b-1\), taking a weighted average cancels the term containing \(\sin h\) and yields
\[
 X\ge\frac{kA+r\sin T-\delta}{1+k}
   =2r\sin y\,\frac{\cos x+k\sin x}{1+k}.
\]
For the first range \(k<0.27\), and the fraction exceeds \(0.75\). Indeed it decreases in \(k\) for \(x<\pi/4\), and at fixed \(k=0.27\) its numerator is concave in \(x\), so test \(0\) and \(0.62\). Likewise in the second range \(k<0.38\) and the fraction exceeds \(0.72\), testing \(0\) and \(0.716\). Use \(\sin y/y\ge1-y^2/6\) to conclude (7). The decimal trigonometric bounds in this paragraph and the preceding one follow by the alternating Taylor bounds through degrees 7 and 9 for sine and 6 and 8 for cosine.

### 7.2. Accounting for a chain

For consecutive records with angles \(a,b\) and overlap parameter \(r_i\), one always has
\[
                      C_{i,i+1}\ge\tan a+\tan b-\tan r_i.      \tag{9}
\]
In fact the material angle \(\gamma\), oriented to be positive at both ends, has variation at least \(T=a+b-2r_i\). If its minimum is at most \(r_i\), tangent variation is at least \(\tan a+\tan b-2\tan r_i\). Otherwise let the minimum be \(t>r_i\). The variation beyond the descent and ascent to that minimum is at least \(2(t-r_i)\), and its tangent variation is at least \(2(t-r_i)\sec^2 t\). Adding the net excursion to the minimum and using convexity gives the same bound. Material length is at least half the tangent variation, proving (9).

Let \(e_i\ge0\) be the excess in (9). For any chain the definitions telescope to give the exact identity
\[
                    C=\sum\tan a_i-\sum\tan r_i+\sum e_i .     \tag{10}
\]
At a split with one shared record \(a_j\), the two costs add with subtraction of \(\tan a_j\), while masses add with subtraction of \(a_j\). For disjoint successive subblocks, costs add with subtraction of \(\tan r_i\) and addition of \(e_i\) at the joining edge. Masses add with subtraction of \(r_i\).

If \(w\le\eta\), the first endpoint bound (7) applies to the whole chain, since \(b\le w\), \(x\le w\). Applying it on both sides of a highest record \(A\), and adding, gives \(C\ge\tan A+(4/3)(w-A)\ge\tan w\) since the tangent derivative is at most \(4/3\) up to \(\eta\).

### 7.3. Large chains of low records

Assume all \(a_i\le\eta\) and \(w\ge\eta\). Proceed by induction as in Section 4. A singleton is immediate. A split with a shared internal record having both submasses at least \(\eta\) suffices, since \(\tan a_j\le c a_j\). In its absence, split across an edge into two disjoint subblocks of mass at most \(\eta\) each. As above take the first prefix reaching \(\eta\) and split before its last record. If the first record itself equals \(\eta\), split after that singleton. When the remaining subblock is already large its inductive estimate and \(\tan r_i\le c r_i\) finish the proof.

Write \(r\) for the overlap at the split, \(A\ge B\) for the respective maxima after ordering the blocks, and \(A+u,B+v\) for their masses. The small-block estimate and (10) give
\[
 C-cw\ge\kappa(u+v)-f(A)-f(B)+f(r).
\]
If this is insufficient, then by the tangent bound on \(f(A)\) and the uniform bound of Section 4,
\[
 u+v\le\eta-A+0.022/\kappa .
\]
Consider the middle chain from the chosen maximum \(A\) to the chosen maximum \(B\), with mass \(w_0\). Its larger endpoint increment is
\[
       w_0-B\le A+u+v-r\le\eta+0.022/\kappa<0.62 .
\]
Thus (7) gives \(C_{\rm middle}\ge\tan A+(4/3)(w_0-A)\). On either outer part the small-chain endpoint bound applies, measured from its own maximum at the shared record. Adding with the shared-record correction gives
\[
           C\ge\tan A+(4/3)(w-A)\ge c w ,
\]
where the last step follows from \(f(A)\le\kappa(\eta-A)\). This proves the claim for low records.

### 7.4. High records

Use (10) and write \(s(z)=\tan z-cz\) with its sign, so the desired surplus is \(\sum s(a_i)-\sum s(r_i)+\sum e_i\). Group adjacent high records \(a_i>\eta\) whenever their overlap parameter is also high. The surplus within such a group is at least \(s(A_*)\) for its highest record \(A_*\), matching each other record against the adjacent overlap toward that maximum. Remaining overlap parameters are at most \(\eta\), hence their negatives in the surplus are favorable.

Take maximal chains of low records. Large ones pay their own required cost by Section 7.3. A small one with mass \(B+u\) and highest record \(B\) has a neighboring high record \(A\), unless the entire theorem is already settled. Allocate to it the adjoining edge and at most \(s(A)/2\) of the high-group surplus. Each high group faces at most two such charges by construction.

The surplus on the low chain alone is at least \(\kappa u-f(B)\). Thus if \(s(A)/2+\kappa u\ge0.022\) this allocation suffices. Otherwise \(s(A)\ge\kappa(A-\eta)\) yields
\[
                       A+2u\le\eta+0.044/\kappa<0.716 .
\]
For the chain from \(A\) to the chosen maximum \(B\) the largest endpoint increment is at most \(A+u<0.716\). The second estimate in (7) and the small-block bound from \(B\) through the remainder of the low chain give, on adding with the shared-record correction,
\[
              C_{\rm joined}\ge\tan A+c(w_{\rm joined}-A).
\]
Thus the joined chain retains the whole surplus \(s(A)\). In (10) this means the low chain and its adjoining edge pay their requirement without any transfer. All assigned edges are distinct. A high group at either end of the original chain can spend at most one half-charge on that side, which is unused if the chain ends there. Reserve this half for the boundary record's stated surplus instead. For a chain consisting entirely of one high group, both halves are available. This proves the strengthened homogeneous block theorem.

As one consequence any periodic record cover consisting of a single sign on the cover gives the sharp winding bound by repeating the word and dividing the resulting estimate by the number of periods. The proof uses no assumptions on intermediate angle reversals or the unselected gates. It does not on its own combine neighboring blocks of opposite signs.


## 8. Independent audit of the mixed comparison in [pair.md](pair.md)

The suffix-minimum record choice in [the record selection proof](record-selection.md) works on a periodic lift, taking two material periods when the transverse vector is antiperiodic. The winning record intervals advance strictly at both ends, and cover the line. The two opposite-sign rim advances on each switching gap differ by the sum of the two endpoint shear magnitudes. Summing core lengths charges each homogeneous mass the stated two half tangents. Summing angular lengths subtracts precisely one overlap per switching gap. The flanking records of a shallow block have matching signs. Their total core separation is \(C+Z_1+Z_2+(\tan h+\tan k)/2\), so the shorter advance in (5) of [pair.md](pair.md) is correct even when the flanking records belong to the same neighboring block.

For the endpoint test, if the shorter displacement is the one reaching the requisite normal component \(s\), the inequality
\[
 (X+\delta)+\sqrt{X^2-s^2}\le X+\sqrt{(X+\delta)^2-s^2}
\]
holds whenever \(X\ge s\). This follows because \(v\mapsto\sqrt{v^2-s^2}-v\) increases for \(v\ge s\). Thus the tangential allowance used in [pair.md](pair.md) is valid whichever displacement is constrained. The reduction from the other supporting line is also valid by the decreasing function of \(A\) in Section 7.1.

The high-endpoint surplus rule of Section 7 supplies exactly the half-surpluses needed in (7). Each actual switch has two incident blocks, each receives at most half its advance and at most one quarter of \(c\) times the overlap. A high boundary record is amortized on its own side of its high group. This remains true for a singleton with the same physical record occurring at both ends. In the nontrivial branch \(c(w-u)+s(k)<2f(w)\), the bounds \(u>0.813w\), \(k<0.66\), and \(2u+k<\pi/2\) all hold. In particular the two flanking records cannot represent the same projected gate with a multiple-of-\(\pi\) angular displacement. Substitution in (7) leaves the sufficient condition (8) since \(C\ge\tan w\).

For the case \(X>A\) the weighted average has numerator \(\cos t\sec k-(1-\sin t)(1+\tan k)\) and denominator \(\cos t+1-\sin t\), giving the half-angle formula in the source. Its value at \(u=0\) is \(\sec k-1\). The derivative with respect to \(u\) is at least \((1+\sin k+\cos k)/(2\cos k)\). For the small-\(k\) tail, \(1-k(1+k)^3/6-0.4k>0.74\) through \(k=0.32\), stronger than necessary. The bound \(\sin(2\eta+0.32)-\tan(0.32)>0.647>1.23\eta\) follows from the sine addition formula using \(2\eta=\pi/3\), then alternating sums through degrees 7 and 8 at \(0.32\).

In the case \(X\le A\), the two useful expansions for (9) are
\[
 D/\cos h=(\tan h+\tan u)(\sin k+\sin t),\qquad
 (\cos h-\cos k\cos T+\sin(k-h))/\cos h
   =1+\sin k-\cos k\cos t-\cos k\tan h(1-\sin t).
\]
Subtracting \(\tan h+\tan u\) after division gives precisely the stated numerator. Omitting the terms involving \(\tan h\) weakens the lower bound. On the relevant positive-angle range the denominator is positive and \(\cos k\cos t\ge1-\sin t\). The derivative sign in (10) is correct. The three polynomials used to prove the linear bounds have second derivative \(-B_0(1+3dp)/3\), so endpoint tests suffice. At \(p=0\) each exceeds \(0.06\), and at the listed upper endpoints they exceed \(0.003,0.037,0.017\), respectively.

For the final splits in [pair.md](pair.md), on \([0.19,0.40]\) the smallest endpoint value of \(0.90u(\eta-u)\) exceeds \(0.04449\). The corresponding minima for the two displayed estimates in the case \(0.60<k<0.66\) exceed \(0.0497\) and \(0.0448\). Subtraction of \(0.231u\) leaves the claimed nonnegative endpoint comparisons on \([0,0.19]\) as well. Finally \(2\tan(0.4)\sec^2(0.4)>0.98\) and \(f\) decreases thereafter. The residual comparison \(2\rho(0.60\rho-0.028)_+\le0.98\rho^2\) follows already from \(0.22\rho\le0.056\). These bounds use the same rational enclosures as [pair.md](pair.md).

**Verdict.** I find the mixed-block assembly of [pair.md](pair.md) valid with Section 7 above. Taken together they establish \(L\ge\sqrt3\,|m|\) for arbitrary signed tilt and angular backtracking in the stated disjoint-interior model. Sections 2–6 here are intermediate restricted results and are unnecessary for the final general proof, except for elementary notation and the explicit \(f\)-maximum bound in Section 4. The global estimate depends on the ruling winding, without constraining that integer from knot type. My review checked the lead's argument against the homogeneous-block proof I supplied. A separate review of that proof itself is appropriate.

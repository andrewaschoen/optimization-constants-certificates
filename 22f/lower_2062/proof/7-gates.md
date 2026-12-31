# Gates

Selected derivations from the earlier band notes. Section numbers and local notation are retained within each named excerpt. The target and scope are set in [the proof](../PROOF.md).

## DOUBLE-TRIOD

### 1. The partition

In standard T coordinates, suppose \(0<u<x,\ 0<w<y\) and each of \(X=-u,\ X=w\) cuts the whole base \(ADB\) transversely just once. Let \(J\) be the intervening base strand. Its first hit (from \(A\)) lies on \(AD\), its second on \(DB\), and its other points lie strictly between the verticals. Choose \(z_-,z_+>0\) strictly above the respective hits and an outward ray at each origin
\[
                 O_-=(-u,z_-),\qquad O_+=(w,z_+)
\]
going up and strictly to the left or right respectively, meeting the boundary in just one transverse point on \(AC\) or \(BC\), respectively. Assume there is a positive continuous piecewise affine concave function \(R\) on \([-u,w]\), with
\[
   R(-u)\ge z_-,\quad R(w)\ge z_+,\quad
   Y<R(X)\text{ on }J,\qquad
   Y>R(X)\text{ on }ACB\text{ when }-u\le X\le w.                \tag{1}
\]
Write \(D=\{-u\le X\le w,\ Y\le R(X)\}\) in space.

**Then either the edge is unknotted or every cutting arc of the band meets \(D\).** In the latter case any test with the localization hypothesis of [SECTOR-GATE](1-foundations.md#sector-gate) applies to a slight thickening of a compact truncation of \(D\). In particular (1)–(2) of that note together with
\[
                \max_{AC} X\le y,\qquad \max_{BC}(-X)\le x             \tag{2}
\]
give the unknot, with both extra slopes zero.

**Proof.** Extrude the following planar tree vertically, that is, in the normal direction to the T plane. Use the two downward rays, the two specified outward rays, and the connector joining the two origins by going first straight up to the roof, along it, then straight down to the other origin. A zero vertical segment is omitted. The connector misses the knot by (1), since the only base points on either vertical are below its origin. Each downward ray meets just the stated base point, and all four outer edges have one knot hit each. The four cells, truncated by a sufficiently large box, are balls. The left and right ones stay in \(X\le-u\) and \(X\ge w\) and miss the stem \(CD\). The upper cell stays in \(Y>0\) and misses \(AB\). The fourth is the truncation of \(D\).

Each cell contains just one proper strand, by the hits and the endpoint locations. By STEP §1 the three exterior strands are boundary-parallel, and so is the central one if some cutting arc misses \(D\). In this case straighten all four strands relative to the faces to arcs projecting simply inside their respective cells. The projected pieces have disjoint interiors and form one simple closed plane curve. Otherwise every ruling meets \(D\), and the apex arc misses it by (1). Truncate and thicken slightly so every ruling meets the interior, keeping strict exclusions and the bounds \(-x<X<y\) on the body. This gives precisely the required localization. The hypotheses do not require concurrency of the separating sheets. In particular, the vertical steps near the roof create no extra knot crossings.

## SINGLE-GATE

### 1. Information on the other half of the base

Orient the base \(B\to D\to A\). Write \(l=|BD|_\partial,\ l_-=|DA|_\partial\) and
\[
 W=(l+l_--a)/2,\qquad \Delta=(l_--x)/2,\qquad E=l^2-y^2-v^2 .
\]
Suppose \(W<x\) and let \(h\) be the infimum of positive \(u<x\) for which \(-u\) is a regular level hit just once on this base. The set is nonempty and \(h\le W\), by the area formula as in [SIGNED-PREFIX §1](5-contact.md#signed-prefix). Put
\[
                   N=\int_{BD,\ X<0}(X')_+\,ds .
\]
Almost every level in \((-h,0)\) needs at least one positive crossing. The contribution from \(DA\), even without the restriction to negative \(X\), is at most \(\Delta\). Thus
\[
                        N\ge(h-\Delta)_+.                         \tag{1}
\]

### 2. Unfold the horizontal variation at the mate

Fix **any** \(P=(X,Y,Z)\) on \(AC\) at time \(j\) from \(A\), and its ruling mate \(Q\) on \(BD\) at time \(s\) from \(B\). Let \(q_0=X_Q\). Write \(V_0,V_1\) for total horizontal variations of \(BQ,QD\). Then
\[
                  |Q-B'|\le s,\qquad |Q-D'|\le l-s               \tag{2}
\]
whenever \(B',D'\) are obtained from \(B,D\) by replacing their abscissae by \(b,d\) with \(|b-q_0|\le V_0,\ |d-q_0|\le V_1\). Indeed integrate \((|X'|,Y',Z')\) on each part. For every \(0\le m\le N\) one can achieve (2) with one of the choices
\[
 \begin{array}{ll}
  b=y,\quad d=-2m, &\text{or}\\
  b=-y-2\theta,\quad d=2(m-\theta),&0\le\theta\le m .
 \end{array}                                                       \tag{3}
\]
Both have \(|b-d|=y+2m\).

Split \(N=N_0+N_1\) at \(Q\). If \(q_0\ge0\) and no negative abscissa has yet occurred, \(V_0\ge|y-q_0|\), \(V_1\ge q_0+2N\). This gives the first choice. If \(q_0\ge0\) and a negative abscissa has occurred, the positive variation already spent in \(X\ge0\) is at least \(q_0\) by returning from zero. Hence \(V_0\ge y+q_0+2N_0,\ V_1\ge q_0+2N_1\), and the second choice works with \(\theta=\min(m,N_0)\). Finally for \(q_0=-r<0\), \(N_1\ge r,\ V_0\ge y+r+2N_0,\ V_1\ge-r+2N_1\). Take \(\theta=\min(m,N_0+r)\). Then \(2(m-\theta)+r\le 2N_1-r\) and \(|y+2\theta-r|\le y+r+2N_0\).

Only the vertices of a time-dependent distance comparison have changed. The actual mate and all times stay fixed. No spatial deformation of the paper is needed.

### 3. An improved forbidden region

Use full endpoint deficits \(K_B=1+(j-t)^2-|P-B|^2,\ K_D=1+(p+\beta-j)^2-|P-D|^2\), so \(0\le K_B\le J\). Take any lower bounds \(U,V\) for them. When \(\beta\ge0\) one may use [QUADRANT §1](2-rays.md#quadrant)
\[
 U=2(a-tx/p)(X+x)-(t/p)(F+2HY),\qquad V=2(K+\beta)(H-Y).            \tag{4}
\]
Suppose \(E\le4,\ 0\le m\le N,\ X\le-m\), and
\[
             U>0,\qquad V>4m(m-X),\qquad
               y\{V-4m(m-X)\}\ge2mJ .
\]
Then **at every such point on the actual arc**
\[
               \boxed{\quad UV+4m(y+m)\le E .\quad}                 \tag{5}
\]
At \(m=0\) this is the usual product test with no abscissa restriction.

Indeed the changes of deficits are
\[
         K_{B'}-K_B=2X(b-y)+y^2-b^2,\qquad
         K_{D'}-K_D=2Xd-d^2 .
\]
In (3) the first choice gives \(K_{B'}=K_B,\ K_{D'}\ge K_D\). In the second choice the changed deficits are concave functions of \(\theta\). At \(\theta=m\), \(K_{B'}-K_B=-4(y+m)(X+m)\ge0\) and \(K_{D'}=K_D\). At \(\theta=0\) the changes are \(-4yX\) and \(-4m(m-X)\). The product change at zero is at least
\[
             4y(-X)\{V-4m(m-X)\}-4m(m-X)J\ge0
\]
since \(m-X\le2(-X)\). The deficits at both endpoints are positive. Their product is log concave on the interval, so at the actual choice its value is at least \(K_BK_D\). Apply [LORENTZ §1](1-foundations.md#lorentz) to (2), retaining the exact ruling between \(Q\) and \(P\) at their actual times. The changed excess is \(l^2-v^2-(y+2m)^2=E-4m(y+m)\). It is nonnegative by (2), at most 4 by hypothesis, and bounds the changed product from above. This proves (5).

For a point with \(X>-m\) or failure of the simple guard, use the three corner products themselves. In a proposed forbidden region require both factors positive and the product greater than \(E-4m(y+m)\) for each pair
\[
 (U,V-4m(X+m)),\quad (U-4yX,V-4m(m-X)),\quad
 (U-4(y+m)(X+m),V).
\]
The same proof excludes the region. These factors are affine whenever \(U,V\) are affine, so polygon vertex tests suffice.

### 4. A single difficult gate

Choose the regular unique left level \(u\downarrow h\). On a subinterval \(s\le u\le w\), \(u-h<\epsilon\), a disk radius \(d>0\) at \(O=(-u,z)\) admits
\[
              0\le m\le \min(s-d,\ s-\epsilon-\Delta)
\]
whenever the right side is nonnegative. One can always take zero for the original test. In [DISK-CODE](2-rays.md#disk-code) use the original gradients and lower bounds for \(U,V\) but replace \(E\) by \(E-4m(y+m)\) and require the two \(V\) guards in §3, using \(X\ge-w-d\). This works for the disk centered at the actual \(O\). For example the old disk minimum at \((-w,z)\) is still a lower bound by the gradient signs. For the slit use the **downward** ray from \(O\). Along that ray the test only improves, as \(X\) is fixed and both lower factors increase. The lift between the endpoint directions is then the same smaller spacing from \(C-O\) to \(A-O\) through the upper and left quadrants, for \(u/x+z/H<1\). There is no need to extrapolate (5) to arbitrarily large positive \(X\). The regular unique level and signed price of the disk leaf can be chosen with the extra restriction \(u-h<\epsilon\), by the defining infimum and strict price margin. The same \(m\) need not be used on the right arm or at another test point.

Here is an alternative to the opposite diagonal requiring just one difficult outward test. Assume \(W<\min(x,y)\), and take any regular unique positive level \(w_+\) arbitrarily close to its infimum, so \(w_+<W+\epsilon\). If desired \(w_++u<W+2\epsilon\) by the joint variation account. Let a left outward arm be proved at \((-u,z)\) strictly above the base hit by the disk or another method. Suppose actual supports on the two upper arcs are
\[
            -X+nY>S\ \text{ on }AC,\qquad X+bY>T\ \text{ on }BC
\]
for \(n,b>0\). Let \(Z\) bound the whole base height and \(Z_-\) bound \(AD\). Choose \(Z'>Z\ge z>0\), and require
\[
 \begin{split}
 G&<4(Z'-Z)(H+Z'-Z),\quad Z'<H,\\
 S&>\max\{u+n\max(Z_-,z),\ nZ',\
                 \max_{BD,\,-u\le X\le0}(-X+nY)\},\\
 T&>w_++bZ' .                                                     \tag{6}
 \end{split}
\]
Only the indicated portion of \(BD\) needs the extra support. The uncharged pointwise caps of DISK-CODE can likewise be used on \(AD\) in that slab.

Some horizontal line \(Y=c\in(Z,Z')\) meets \(BC\) just once and transversely. Otherwise the total vertical travel would be at least \(H+2(Z'-Z)\) by parity and coarea, contradicting the first inequality after retaining horizontal displacement \(y\). Its hit has \(X>T-bZ'>w_+\). The rightward horizontal ray at \((w_+,c)\) misses \(AC\) by (6) and misses the base by height. A small upward inclination preserves the crossing and the exclusions, using compactness. The concave roof
\[
                 \min\{(S+X)/n,\ (T-X)/b\},\qquad -u\le X\le w_+
\]
is strictly above both origins and the intervening base and below both upper arcs by (6). Thus [DOUBLE-TRIOD §1](7-gates.md#double-triod) applies with [SECTOR-GATE (1)–(2)](1-foundations.md#sector-gate) and its actual-support hypotheses. The auxiliary positive unique level needs no angular or disk estimate of its own.

If the left diagonal already has strict support \(S\) as well, the original single-vertical stepped proof works directly by following this same roof from \(-u\) to 0, then stepping down to \(c\) and out horizontally. In this version use \(w_+=0\) in the bounds, with no second unique level. The right lower cell remains in \(-X+nY\le S\), and the vertical step misses all arcs by strict supports and height. The left and upper cells still miss \(CD\) and \(AB\), respectively.

## SINGLE-CODE

* **Orientation and levels.** The new leaf only tries \(0\le\beta,\ G\le.25,\ 0\le t<p\), in either orientation. In its notation \(A\) describes \(BD\), \(B\) describes \(AD\). The recursive cover partitions the **infimum** \(h\) in \([0,W]\) with common binary endpoints. Here \(W\) strictly exceeds the true budget. For \(h\in[{\tt lo},{\tt hi}]\) choose a regular unique \(u\) as close to \(h\) as needed so \({\tt lo}\le u<w={\tt up(hi)}\). Then \(N\ge M=({\tt lo}-\Delta)_+\) with downward rounding. This needs no allowance for the choice of \(u\). Both recursive covers return success only on complete coverage.
* **Product.** Lower stores \(E\) and the coefficients of (4), so \(U=p_x(X+x)-p_yY-tF/p,\ V=v_0(H-Y)\). Its guards bound \(V\) from below and \(-X\) from above in the two tests preceding (5). Both disk and support try the ordinary product first. For the improvement each uses \(0<m\le M\) with \(X\le-m\) on the entire piece under consideration. The alternative .125 truncation is simply another valid \(m\).
* **Actual support.** After the existing actual() test, exclude \(X=nY-S\) with both endpoints strictly above. On that line let \(\rho_A,\rho_C\) be the projected distances. The ellipse gives \(\rho_A\le(p^2+\rho_A^2-\rho_C^2)/(2p)=j_0+j_1Y\). Squaring gives \(aY^2+2bY+c\le0\) in the code. The outward roots are further clipped by \(U\le J\) when the sign of its slope is certified. On each closed subinterval the two factors are affine positive and their product is log concave, so checking the endpoint products suffices. Here \(m\le S-nY_{\max}\), and \(R=S-nY_{\min}\) in the guard. Different ordinate intervals may use different \(m\)'s.
* **Outward arm.** Use a horizontal cap on \(AD\), without a signed prefix. For \(d_0=-X\ge{\tt lo}\) the [WINDOWS §3](2-rays.md#windows) cap is \(K(Y-v)\le\min(j,f/(x-d_0))-\beta d_0\), using just \(j=J_-/2\) in the minimum for \(d_0\ge x\). Its maximum is bounded by the larger of the first-branch value at lo and the switch value at \(x-f/j\), by convexity before the switch and decrease thereafter. Intersect with the global cap and raise slightly. The angular calculation is [DISK-CODE §2](2-rays.md#disk-code) with inclination zero, checking the derivative guard, both endpoint gains and the quadratic correction. Lower::disk uses QUADRANT (3) at \((-w,z)\), which bounds the product from below on each disk centered at \((-u,z)\) by monotonicity in \(X\). Here \(m\le{\tt lo}-d,\ R=w+d\). Use the downward slit of SINGLE-GATE §4. A fallback support above \(w+nz+d\sqrt{1+n^2}\) clears the disk and slit too.
* **Inward arm.** Since \(BD\) has horizontal variation at least \(y+2M\), its height is at most \((v+\sqrt{l^2-(y+2M)^2})/2\) by pairing absolute horizontal and vertical speeds. This gives zr, which is intersected with the old cap. Use \(Z'\) strictly above \(Z\) with the horizontal travel test rechecked. The quantity reach is a lower bound on the right ellipse support minus \(bZ'\) for at least one tested slope. The lower bound required of the left support uses the uncharged convex \(AD\) cap from DISK-CODE §3, and the minimum of the ellipse, cornerSupport and \(w+n\,{\tt zr}\) on negative \(BD\) abscissae. The test \(nZ'\) handles positive abscissae of either half. The verified strict upper-arc margins allow increasing the tested thresholds slightly when constructing the roof.
* **Two ways to close.** Positive reach suffices at \(X=0\) when the left diagonal also clears the tested threshold, the single-vertical case of SINGLE-GATE §4. Otherwise require the explicit [SECTOR-GATE](1-foundations.md#sector-gate) inequalities (1), zero-slope supports by \(F<4ay,\ G<4ax\), and a nonempty strict height interval (2) at a verified section abscissa. The opposite infimum, taking \(y\) if empty, is at most the true budget minus \(h\) by the joint variation account. Hence it is strictly below wp, which is checked below both \(y\) and reach. A regular positive unique level below wp therefore exists and the two-vertical proof applies. The proposals for section abscissae, slope choices and recursive cutoffs have no independent exclusion force.

## DOUBLE-HORIZONTAL

Only in this note, take subscript \(R\) for the right side and \(L\) for the left. Define
\[
\begin{array}{c|cc}
 &R&L\\\hline
 X_i &X&-X\\
 y_i &y&x\\
 l_i &l&l_-\\
 q_i &q&p\\
 G_i &G&F\\
 F_i &F&G\\
 J_i &J&J_-\\
 \beta_i&\beta&-\beta .
\end{array}
\qquad \Delta_i=(l_i-y_i)/2,\qquad W=\Delta_R+\Delta_L.
\]
Use \(i'\) for the other side. In particular the half of the base at the right side is \(BD\) and the one at the left side is \(AD\), both parametrized from the exterior endpoint toward \(D\). The **upper** arc on side \(i\) is ruled to the **base** on side \(i'\). We work on a positive trim with \(W<\min(x,y),\ t\ge0\) and all the ordinary hypotheses of [QUADRANT](2-rays.md#quadrant), [SINGLE-GATE](7-gates.md#single-gate) and [SECTOR-GATE (1)–(2)](1-foundations.md#sector-gate), including its two zero-slope supports.

### 1. A geometric test with only one scalar per side

Let \(h_i\) be the infimum of regular positive levels of \(X_i\) hit just once by the base. Coarea gives \(h_L+h_R\le W\) as in [DOUBLE-TRIOD](7-gates.md#double-triod). In particular each set is nonempty, and we can choose actual levels \(u_i\) arbitrarily close to both infima from above, independently. The corresponding hits lie on their respective base halves. The other base half cannot enter \(X_i\ge u_i\), and the base strand \(J_0\) between the hits is in the central slab \(-u_L\le X\le u_R\).

Suppose \(Z_0\ge0\) bounds the height of \(J_0\) in the limit. On side \(i\) use a bound \(Z_{\rm out,i}\) on the base height at \(X_i\ge u_i\). Set
\[
  d_i=(\sqrt{H^2+G_i}-H)/2,\qquad
  z_i=\max\{Z_0,\ \max(0,Z_{\rm out,i})+d_i\}.
\]
Require \(z_i<H\) and each of the following with strict slack, working at the limiting levels:

1. The upper arc on side \(i\) misses \(X_i\le h_i,\ Y\le z_i\).
2. The upper arc on side \(i'\) misses \(X_i\ge0,\ Y\le z_i\).

These exclusions force the unknot. Indeed choose a regular horizontal line at a height \(c_i\) in a band of width strictly greater than \(d_i\) just above \(\max(0,Z_{\rm out,i})\), with the upper endpoint still below \(H\). Some such line meets the side-\(i\) upper arc transversely exactly once. Otherwise vertical variation on this arc is at least \(H+2\,\text{width}\) by parity and coarea, whereas retaining horizontal displacement gives at most \(\sqrt{q_i^2-y_i^2}=H+2d_i\). By the two exclusions the crossing is at \(X_i>u_i\), and this outward horizontal ray hits no other part of the knot. Compactness and strict slack permit the small increases of the height ceilings, the choice of the \(u_i\), and the treatment of upper limits in the base bounds.

Join the two verticals horizontally at the common height \(c_0\) just above \(Z_0\), and use each complete downward vertical from height \(\max(c_i,c_0)\) together with its outward horizontal ray at \(c_i\). Each vertical meets the edge just once, below both heights. The four extruded cells are the rectangle below the connector, the two exterior quadrants below their horizontal rays, and the upper region above this stepped graph. The order of \(c_i,c_0\) does not matter. If \(c_i>c_0\), the segment between those heights separates the upper region from the exterior quadrant. If \(c_i<c_0\), it separates the upper region from the central cell. There is no crossing between the heights. All cells truncate to balls, and the outer three miss \(AB\) or \(CD\) exactly as in DOUBLE-TRIOD. Thus either every strand straightens or the central rectangle supplies the localizing body for SECTOR-GATE. Its two functional conditions hold at zero slope. This proves the test.

The point of the separate heights is that the outer quadrants may use heights **strictly above** the central roof. No angular estimate and no diagonal clearance of a cutting arc at an outer endpoint are required.

### 2. Two simultaneous consequences of a large infimum

For any one side set \(h=h_i,\ l_0=l_i,\ y_0=y_i,\ \beta_0=\beta_i\). Define
\[
 e=2(h-\Delta_{i'})_+,\qquad
 m_*= (h-\Delta_i)_+ .
\]
The subtractions use **different sides**. A high \(h\) forces both excess travel after the sole hit on this side and return travel on the other base half.

First, take \(E\) on the side-\(i\) base half with \(X_i(E)=X_0\ge u_i\). Write \(s\) for its time from the exterior endpoint. Almost every level in \((0,h)\) costs at least one positive crossing on the whole base oriented in the decreasing \(X_i\) direction. The other base half contributes at most \(\Delta_{i'}\). The prefix to \(E\) contributes none, because of the unique hit. Thus the suffix horizontal variation is at least \(X_0+e\). In the half-deficit \(V(E)\) relative to \(C\), this gives
\[
 K(Y_E-v)\le V(E)+\beta_0(l_0-s)-X_0e-e^2/2,
 \qquad V(E)\le J_i/2 .
\]
Consequently the following bound suffices, with \(b=(\beta_0)_+\), \(b'=(-\beta_0)_+\):
\[
 Z_{\rm out,i}=
 \min\left\{Z_i,\ v+
 \frac{J_i/2+b l_0-h e-e^2/2-b'(h+e)}K\right\},
 \qquad Z_i=v+\frac{J_i/2+b(l_0-v)}{K+|\beta_0|}.                 \tag{1}
\]
Here \(Z_i\) is the usual independent global cap on this base half. For the central strand use the maximum over \(i\) of
\[
 \min\left\{Z_i,\ v+
       \frac{F_i/[4(a+t)(y_i-h_i)]+(\beta_i)_+(l_i-y_i+h_i)}K\right\}.
                                                                      \tag{2}
\]
This is [TENT §3](3-variation.md#tent), applied where \(X_i\le u_i\). Replacing \(h_i\) in (2) by \(W\) is valid and removes all coupling from this cap. One may also use the independent total-variation constraint on either half \(k\), for either fixed \(h_i\),
\[
      2\max_{k}Y-v\le
       \sqrt{l_k^2-\max(y_k,l_k-2(W-h_i))^2}.
\]
Here \(\max_k Y\) means the maximum over points of half \(k\). In fact the sum of the two horizontal deficits is at most \(2(W-h_i)\), and vertical variation on the specified half is at least \(2\max_kY-v\).

Second, on the opposite base half there is at least \(m_*\) additional positive variation on the tested levels, by bounding the contribution from the full side-\(i\) half by \(\Delta_i\). This is exactly the \(N\) of [SINGLE-GATE §1](7-gates.md#single-gate) for the upper arc on side \(i\), after the corresponding reflection. Both inferences are necessary consequences, so neither needs a residual budget from the other.

### 3. A quadrant check per side

Choose any \(0\le m\le m_*\). Use an ordinary focal support at slope \(n>0\) to show
\[
          X_i+nY>m+n z_i\quad\text{on the side-}i\text{ upper arc}.   \tag{3}
\]
This excludes \(X_i\le m,\ Y\le z_i\) there. An analogous ordinary support at \(X_{i'}=0\) and the height \(z_i\) proves the second exclusion of §1.

For the remaining slab \(m\le X_i\le h,\ Y\le z_i\), evaluate \(U,V\) from [QUADRANT §1](2-rays.md#quadrant) at \(X_i=h,\ Y=z_i\), using the upper side \(i\) paired to the base half \(i'\). Both factors only improve throughout the slab by the gradient signs. Write \(E_{i'}=l_{i'}^2-y_{i'}^2-v^2\). Require
\[
\begin{gathered}
 U>0,\quad V>4m(m+h),\qquad
 y_{i'}\{V-4m(m+h)\}\ge2mJ_{i'},\\
                   UV>E_{i'}-4m(y_{i'}+m).                       \tag{4}
\end{gathered}
\]
These are precisely the guards and the strict contradiction in SINGLE-GATE (5). This proves the first exclusion. All upper tests can be done with a fixed \(m\) and enlarged \(h,z_i\) on an interval of infima, with \(m\) certified at its lower endpoint. Since all operative inequalities can be taken strict, passing to the actual nearby unique levels is legitimate.


### 6. Optional sharper height bounds

For the outward half in §2 retain the full abscissa in the loss. Put \(A_*=F_i/[4(a+t)]\). For \(h\le X_0<y_0\) one has
\[
 K(Y_E-v)\le
  \min\{A_* /(y_0-X_0),J_i/2\}
    +b(l_0-y_0+X_0)-b'(X_0+e)-X_0 e-e^2/2 .
\]
For \(X_0\ge y_0\) use \(J_i/2\) and replace \(b(l_0-y_0+X_0)\) by \(bl_0\). Hence only \(h,y_0\) and the switch \(y_0-2A_*/J_i\), if interior, need testing by convexity on each portion. When \(J_i=0\) use just its constant branch. The strict margin in §1 permits taking limits at \(h\).

For the central cap at \(0\le X_0\le h\), the loss from the fixed suffix is unavailable. Instead write \(d=y_0-X_0\) and let the prefix and suffix horizontal variations equal \(d+\alpha,\ X_0+\nu\). Then \(\alpha,\nu\ge0,\ \alpha+\nu\ge e\) by the same level count on the full half. The initial half-deficit relative to the opposite endpoint is at least
\[
               U_0=(a+t)d+(t+d)\alpha+\alpha^2/2
\]
by retaining the prefix horizontal variation in its squared slack. The product and suffix estimates now give
\[
 K(Y_E-v)\le \frac{F_i}{4U_0}+b(l_0-d-\alpha)-b'(X_0+\nu)-X_0\nu-\nu^2/2 .
\]
The right side can only increase on shortening \(\alpha,\nu\) until their sum is \(e\). At fixed shortened pair the right side is convex in \(X_0\), so test \(X_0=0,h\). If \(7t\ge a\), the reciprocal \(1/U_0\) is convex in \(\alpha\), since \(2(t+d)^2\ge8td\ge(a+t)d\) and the remaining terms of \(2(U_0')^2-U_0\) are nonnegative. Otherwise drop \(\alpha^2/2\) from \(U_0\) to obtain convexity. Write \(A,B\) for the values of \(F_i/(4U_0)\) at \(\alpha=0,e\). Its secant gives for \(e>0\) the upper bound
\[
 B+b(l_0-d-e)-b'X_0+
   \max_{0\le\nu\le e}
       \left(\left[(A-B)/e+\beta_i-X_0\right]\nu-\nu^2/2\right).
\]
This is one clipped quadratic per endpoint. For \(e=0\) use (2), and for \(X_0\le0\) use its uncharged bound at zero. The estimate can be applied at either actual limiting infimum, or on a subinterval by using its lower endpoint in \(e\) and its upper endpoint for the tested range of \(X_0\).

## DOUBLE-PRICE

### 1. Account for the two intervals actually needed

Assume the common guards of DOUBLE-HORIZONTAL including \(W<\min(y_R,y_L)\). With \(h_i\) the infimum of regular positive unique levels in local coordinates on side \(i\), choose \(h_i\le w_i<y_i\). These are bounds on the geometric infima, before any prefix adjustment. On base half \(i\) oriented from its outer end toward \(D\), its total positive horizontal variation is
\[
 \Delta_i-\tfrac12\int_0^{l_i}(1-|X_i'|)\,ds,\qquad
                   \Delta_i=(l_i-y_i)/2.
\]
For \(i=L\) the sign reversal of the coordinate and reversal of traversal cancel. Thus both local counts refer to the same positive variation on the full base. For \(s_i\le y_i-w_i\), the entire prefix \(0\le s\le s_i\) lies at \(X_i\ge w_i\) and misses both forced open windows. The positive variation on the retained part is exactly
\[
 \Delta_i-\tfrac12\left(s_i+X_i(s_i)-y_i+
                       \int_{s_i}^{l_i}(1-|X_i'|)\,ds\right).
\]
Call any lower bound on the parenthesis \(f_i\). It may be the old prefix price (including recovery) or a direct charge (3) of NULL-PREFIX using \(s_i\le y_i-w_i\). Choose one of the two, with its own certified time, independently on either half. Then
\[
 h_R+h_L\le W-(f_R+f_L)/2,\qquad
 e_i= (2h_i-2\Delta_{i'}+f_{i'})_+,\qquad
 m_{*,i}=(h_i-\Delta_i+f_i/2)_+ .
\]
Here the replacements \(e_i,m_{*,i}\) retain all properties used in DOUBLE-HORIZONTAL §§2,3,6. The first gives twice the forced positive variation on the same half at levels in \((0,h_i)\). That variation is after every point of its outer portion with \(X_i\ge u_i\) for an actual unique level \(u_i\) close above \(h_i\), by uniqueness. The second counts required positive variation on the opposite half in those same levels, so is a lower bound for \(N\) of SINGLE-GATE in the appropriate lift. These are simultaneous necessary conditions for the given strip. They are not added to one another.

### 2. Implementation

In a bracket \([\ell,r]\) for \(h_i\), use \(w_i=r,\ w_{i'}=\min(W,W-\ell)\) with upper enclosures. In earned, the reset of P.w to the actual geometric bracket before NullTable::apply ensures \(s_i\le y_i-w_i\), independently of the old prefix price. The selected time only witnesses the rate, so it need not be retained between calls. If \(W_1=W-(f_i+f_{i'})/2<\ell\), the bracket is void. Otherwise contract the two upper bounds by \(W_1,W_1-\ell\) respectively, keeping the original prices. Use \(\ell\) in the lower bounds on \(e_i,m_{*,i}\). All comparisons in this branch are outward interval comparisons. The fallback to the unpriced branch loses only sharpness. Its iteration order and depth do not matter. The paired asymmetric branch of the program uses the distinct accounting in NULL-PREFIX §3.

## DOUBLEH-CODE

* The function test checks \(W<\min(x,y)\), positive denominators, the two excess bounds and the signs of all quadrant gradients. It uses the pre-existing single_gate::section for SECTOR-GATE (1)–(2) and the zero-slope supports. Each side stores its own base data and the upper arc on the same side. In the product test this upper arc pairs with the **other** base, hence the other stem slope, excess and \(J\).
* After these checks, **R.clear(L,W,lo,hi)** tests a fixed bracket \([l,r]\) for the right infimum and the exchanged call tests the left. The function cover independently covers \([0,W]\) for each infimum using shared binary endpoints. Each bracket uses lower bounds \(e=2(l-\Delta_{i'})_+\), \(m_0=(l-\Delta_i)_+\) and upper bounds \(r,W-l\) for the two infima. The full horizontal variations are at least \(y_i+e,\ y_{i'}+2m_0\), so whole can bound both heights by retaining vertical variation. The two calls may bound the same central strand by different numbers. For the actual pair both bounds hold and one chooses the common connector just above the true maximum.
* The functions base and outer apply (2) and (1), respectively. The latter also tests the §6 switch \(y_i-f/j\) with \(f=F_i/[4(a+t)]\) and \(j=J_i/2\). Including an exterior switch in the maximum can only weaken the test. The inner calculation uses the §6 secant. If \(U=(a+t)d,\ P=t+d+e/2,\ B=F_i/[4(U+eP)]\), then its slope is \(BP/U\). Omit \(e/2\) from \(P\) when \(7t\ge a\) is unconfirmed. The quadratic is increasing in its linear coefficient at every \(\nu\ge0\), so the maximizer for the **upper** coefficient clipped to \([0,e]\) gives a valid upper endpoint. The separate uncharged bound at zero covers negative abscissae.
* The width dy is \(d_i\) rationalized. Strict clearance at the computed \(z_i\) allows the small increases in §1. The function focal replaces the slope trial (3) by its geometric form. For \(m,z\ge0,\ H(y_i-m)>y_i z\), both partial derivatives of the focal sum \(\sqrt{(y_i-m)^2+z^2}+\sqrt{m^2+(H-z)^2}\) are negative, by squaring. Convexity excludes the whole lower-left quadrant if this sum exceeds \(q_i\). This also handles the opposite support at abscissa zero.
* On the tested side, focal clearance at the enlarged outer corner suffices. Otherwise the code inserts \(X=-r,\ Y=z_i\) in QUADRANT in the reflected chart. Either \(U>J_{i'}\) or \(UV>E_{i'}\) excludes the quadrant directly, the latter with positive factors. Failing these, the inverse quadratic for \(m\) is only a proposal. The code rechecks \(0<m\le m_0,\ m\le l\), the focal comparison at \(m\), and all strict inequalities in (4). No failed trial or exhausted subdivision excludes a box.

## DOUBLEH-REVIEW

### 1. All orders of the three heights

The hypotheses in [DOUBLE-TRIOD §1](7-gates.md#double-triod) as written need an adaptation here. Its stated roof dominates the two ray origins, whereas in this leaf the common central roof can be below either or both origins. The following direct partition proves the adaptation. No angular trial, diagonal avoidance at a ray, or inference by taking a limit of inclined arms is needed.

Fix the actual strip. Write \(X_R=X,\ X_L=-X\). For \(i=R,L\) let \(h_i\) be the positive unique-level infimum in its own coordinate. The open levels below each infimum require an extra positive crossing almost everywhere by parity from one exterior end of the base to the other. Counting both disjoint intervals gives \(h_R+h_L\le W\), even if using \(y_i\) for an empty set. Thus \(W<\min(x,y)\) gives two nonempty sets. Their regular unique levels can be approached from above since an interior regular level with one preimage has a neighborhood with the same property. Choose \(u_i>h_i\) independently and arbitrarily close. Each level is hit on its own half by continuity between that half's exterior end and \(D\). The remaining three pieces of the base, after cutting at both hits, occupy the respective open left, central and right slabs except at their cut ends. This also holds for highly folded projections.

For clarity, allow a *different* proven upper bound \(Z_{0,i}\) on the limiting central maximum in each of the two calls. Each side has strict upper-arc exclusions through
\[
 z_i=\max\{Z_{0,i},\ \max(0,Z_{{\rm out},i})+d_i\}<H.
\]
Take small enlargements of \(h_i,z_i\) preserving the two exclusions. This is possible by compactness of the upper arcs and strict clearance of the closed quadrants. Choose both \(u_i\) sufficiently close that the actual maximum on the central strand is below both enlarged ceilings, and the actual maxima on the exterior pieces plus \(d_i\), with the maxima clipped below by zero, are below their respective enlarged ceilings. Equivalently choose slack in the height bounds first, then in the exclusions. The pointwise bounds in §§2–3 below have this limiting property even at bracket endpoints.

Take \(c_0>0\) just above the true central maximum, below both enlarged ceilings. For each \(i\), take a band of positive heights above the nonnegative exterior maximum with width \(>d_i\) and top below the corresponding enlarged ceiling. Along the side-\(i\) upper arc,
\[
 (\operatorname{Var} Y)^2+y_i^2\le q_i^2,\qquad
 \sqrt{q_i^2-y_i^2}=H+2d_i .
\]
The first inequality follows by integrating \((X_i',|Y'|)\). If almost every level in the band had at least three preimages, coarea and the compulsory one crossing on \((0,H)\) would contradict this bound. Thus a positive measure of regular levels in it have a single transverse hit. Choose one \(c_i\), avoiding any desired finite exceptional set. The side's exclusion puts its hit strictly in \(X_i>u_i\). The opposite exclusion forbids any hit there by the other upper arc. No part of the base reaches that outward ray.

Use the connector \(Y=c_0\) on the closed central slab, the two outward horizontal rays \(Y=c_i,\ X_i\ge u_i\), and the two verticals \(X_i=u_i,\ Y\le\max(c_0,c_i)\). On each vertical there is exactly one rim hit, at a height strictly below **both** \(c_0\) and \(c_i\), since the base hit belongs to the closures of both relevant pieces. Neither upper arc hits the vertical. The connector misses both upper arcs by their own exclusions and misses the base by the choice of \(c_0\).

The central cell is the slab below \(c_0\), and each exterior cell is \(X_i\ge u_i,\ Y\le c_i\). The remaining upper cell has as its lower frontier the staircase of three horizontal pieces with vertical steps. If \(c_i>c_0\) the step separates the exterior cell from the upper cell. If \(c_i<c_0\) it separates the central cell from the upper cell. In either case the actual two lower cells meet only below the smaller height, where their common edge has the one base hit. Equal heights simply delete the step. Clipping by a remote rectangle gives four polygonal disks, including the upper one with any reflex corners, hence four tame product balls after extrusion and truncation. The rim has one proper strand per cell, respectively through \(D,A,B,C\). The exterior balls miss \(CD\) by their abscissae. The upper ball misses \(AB\) since all heights are positive.

By [STEP §1](2-rays.md#step), the three outer strands are boundary-parallel. Its disk surgery applies to the upper ball regardless of convexity. A missed cutting arc opens the strip to a disk, on which the proper sphere-intersection arc and the given strand bound a subdisk. The remaining sphere circles on that subdisk can be removed using innermost spherical disks away from the arc and both endpoints, leaving a spanning disk in the ball. If the central strand is boundary-parallel as well, straighten all four rel boundary to arcs projecting simply in their respective planar disks. They glue to a simple projected knot. Otherwise every ruling meets the closed central ball, since any missed ruling would be a missed cutting arc. Compactness permits a small convex enlargement and smoothing keeping \(ACB\) outside and the whole body strictly in \(-x<X<y\). Every ruling then meets its interior.

### 2. The winding step and absence of any angular-arm requirement

The only supports still needed for [SECTOR-GATE](1-foundations.md#sector-gate) are the two *horizontal* ones. For example on \(AC\),
\[
 X\le(-x+\sqrt{x^2+F})/2\le y
 \quad\Longleftrightarrow\quad F\le4ay
\]
where the equivalence concerns the second inequality. The reflected condition is \(G\le4ax\). These apply to the upper arcs and the smoothed body has strict support by the preceding paragraph.

I rechecked the dependencies of this step. In the \(AC\) trapezoid, a point strictly beyond \(A\) needs the sum of the two square roots in SECTOR-GATE §2 to be less than \(p-t\), impossible by concavity and the first two endpoint comparisons. The extension past \(B\) cannot occur along the homotopy from \(AC\) to the sphere entries since the functional \(X\) is at most \(y\) at both ends of each such segment. For the whole material triangle use the two closed disks there, with \(p^2-a^2\le c g_c\) for the point on the diagonal. The same statements hold with both sides exchanged. This gives the required comparison of angular increments, using the constant inward limiting unit direction on each copy of the seam, supplied by the positive trim.

The two triangles use one common transverse plane \(X=\tau\). The inequalities for the height in SECTOR-GATE (2) are strict, so the same small generic perturbation works for both. Their slice components through the seam must reach the test height by the four remaining-side length comparisons. The three open material disks cover each triangle by the boundary cover and the point \((U,h)\) in the two closed base disks and the open apex disk, or its reflection. Thus from the first stops to \(C\) the material segments remain in \(Y>0\) by reflection. The stopped arcs are disjoint except at the base point since projection along the seam is injective on the common transverse plane and the two triangles meet only along the seam and at \(C\). The horizontal closing segment gives a Jordan curve regular at the projected seam point. The lifted angle change there has magnitude \(\pi\). This is exactly the case \(|k|=1\) on the unknotted core of [LOCAL-SPHERE](1-foundations.md#local-sphere). No comparison involving the order of \(c_i,c_0\) enters the argument.

In single.h, section uses \(g_b=g(B.r),\ g_c=g(A.r)\), checks all six inequalities (1) and both horizontal supports, and compares the larger of zero and the two upper-enclosed lower thresholds for \(h\) with the smaller lower-enclosed upper threshold. Either trial for \(\tau\) is therefore sufficient. The separate positive-stem-slope restriction on other functions in that header does not enter section.

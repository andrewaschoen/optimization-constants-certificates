# Two horizontal arms with separately charged outer heights

Private lower-bound work, 29 December 2026 UTC. No runs. This gives a simple new leaf for the small-\(t\), large-diagonal regime. Section 4 covers a neighborhood of the fifth printed length-2.055 miss in [7a2cb89fcd54](../results/7a2cb89fcd54/run.log), \(t=.274098\ldots,\ \beta=.149646\ldots\). It is a local exclusion. In particular I have no computer cover at 2.055.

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
Use \(i'\) for the other side. In particular the half of the base at the right side is \(BD\) and the one at the left side is \(AD\), both parametrized from the exterior endpoint toward \(D\). The **upper** arc on side \(i\) is ruled to the **base** on side \(i'\). We work on a positive trim with \(W<\min(x,y),\ t\ge0\) and all the ordinary hypotheses of [QUADRANT](QUADRANT.md), [SINGLE-GATE](SINGLE-GATE.md) and [SECTOR-GATE (1)–(2)](SECTOR-GATE.md), including its two zero-slope supports.

## 1. A geometric test with only one scalar per side

Let \(h_i\) be the infimum of regular positive levels of \(X_i\) hit just once by the base. Coarea gives \(h_L+h_R\le W\) as in [DOUBLE-TRIOD](DOUBLE-TRIOD.md). In particular each set is nonempty, and we can choose actual levels \(u_i\) arbitrarily close to both infima from above, independently. The corresponding hits lie on their respective base halves. The other base half cannot enter \(X_i\ge u_i\), and the base strand \(J_0\) between the hits is in the central slab \(-u_L\le X\le u_R\).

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

## 2. Two simultaneous consequences of a large infimum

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
This is [TENT §3](TENT.md), applied where \(X_i\le u_i\). Replacing \(h_i\) in (2) by \(W\) is valid and removes all coupling from this cap. One may also use the independent total-variation constraint on either half \(k\), for either fixed \(h_i\),
\[
      2\max_{k}Y-v\le
       \sqrt{l_k^2-\max(y_k,l_k-2(W-h_i))^2}.
\]
Here \(\max_k Y\) means the maximum over points of half \(k\). In fact the sum of the two horizontal deficits is at most \(2(W-h_i)\), and vertical variation on the specified half is at least \(2\max_kY-v\).

Second, on the opposite base half there is at least \(m_*\) additional positive variation on the tested levels, by bounding the contribution from the full side-\(i\) half by \(\Delta_i\). This is exactly the \(N\) of [SINGLE-GATE §1](SINGLE-GATE.md) for the upper arc on side \(i\), after the corresponding reflection. Both inferences are necessary consequences, so neither needs a residual budget from the other.

## 3. A quadrant check per side

Choose any \(0\le m\le m_*\). Use an ordinary focal support at slope \(n>0\) to show
\[
          X_i+nY>m+n z_i\quad\text{on the side-}i\text{ upper arc}.   \tag{3}
\]
This excludes \(X_i\le m,\ Y\le z_i\) there. An analogous ordinary support at \(X_{i'}=0\) and the height \(z_i\) proves the second exclusion of §1.

For the remaining slab \(m\le X_i\le h,\ Y\le z_i\), evaluate \(U,V\) from [QUADRANT §1](QUADRANT.md) at \(X_i=h,\ Y=z_i\), using the upper side \(i\) paired to the base half \(i'\). Both factors only improve throughout the slab by the gradient signs. Write \(E_{i'}=l_{i'}^2-y_{i'}^2-v^2\). Require
\[
\begin{gathered}
 U>0,\quad V>4m(m+h),\qquad
 y_{i'}\{V-4m(m+h)\}\ge2mJ_{i'},\\
                   UV>E_{i'}-4m(y_{i'}+m).                       \tag{4}
\end{gathered}
\]
These are precisely the guards and the strict contradiction in SINGLE-GATE (5). This proves the first exclusion. All upper tests can be done with a fixed \(m\) and enlarged \(h,z_i\) on an interval of infima, with \(m\) certified at its lower endpoint. Since all operative inequalities can be taken strict, passing to the actual nearby unique levels is legitimate.

## 4. Hand check at \(t=.274098\ldots\)

Take the following closed ranges, which contain the fifth printed length-2.055 diagnostic tuple. Parameters satisfy the exact T relations in addition to the ranges.
\[
\begin{gathered}
 .274\le t\le.275,\quad .149\le\beta\le.151,\quad 0\le v\le.0001,\quad
 1.036\le a\le1.038,\quad 1.011\le K\le H\le1.012,\\
 .519\le x\le.520,\quad .517\le y\le.519,\quad
 1.162\le p\le1.164,\quad 1.166\le q\le1.167,\\
 l_R\le1.040,\qquad l_L\le.744,\quad W\le.373,\qquad
 F\le.060,\quad G\le.071,\quad J_R\le.501,\quad J_L\le.508 .
\end{gathered}
\]
Here \(\Delta_L\le.113,\ \Delta_R\le.262,\ E_L<.285,\ E_R<.815\). The global heights obey \(Z_R<.352,\ Z_L<.220\), and \(d_R<.0176,\ d_L<.015\). The central cap (2) gives \(Z_0=.220\), even using \(W\) on the right and the global bound on the left. At slope \(1/2\), both actual focal supports exceed .36, since
\[
           4(y_i-.36)(.5H-.36)>1.25G_i
\]
on each side. This covers all the uses of (3) and the opposite supports below.

For the left upper arc take \(z_L=.237\) on the entire range, and \(m=\min(.24,(h_L-.113)_+)\). We have
\[
 U\ge 1.824(.519-h_L)-.015-.48z_L,\qquad V\ge2.32(1.011-z_L)>1.795 .
\]
The guards in (4) hold even with \(m=.24,\ h_L=.373\) since \(.517(1.795-.96(.613))>.48(.501)\). On \(.113\le h_L\le.353\) subtracting the right side of (4) from the product gives at least \(.282-1.21m+4m^2>0\). The smaller levels follow at \(m=0\). For \(h_L\ge.353\), \(UV>.246\) whereas the right side is below .089.

For the right upper arc use
\[
 U\ge 1.825(.517-h_R)-.017-.478z_R,\qquad V\ge1.69-1.77z_R .
\]
The latter follows from \(2K(H-z_R)-2\beta(q-j_0)\) and \(j_0\ge Hz_R/q\) in the reflected chart. The guards hold even with \(m=.058,\ h_R=.373,\ V=1.028\). The following upper ceilings use (1) at the left endpoint with \(e\ge2(h_R-.113)_+\), together with the central ceiling .220. Product lower bounds use the right endpoint.
\[
\begin{array}{c|cc|cc}
 h_R&z_R&m&UV\text{ above}& E_L-4m(x+m)\text{ at most}\\\hline
 [0,.220]&.374&0&.355&.285\\
 [.220,.263]&.354&0&.294&.285\\
 [.263,.290]&.301&0&.292&.285\\
 [.290,.320]&.262&.028&.266&.224\\
 [.320,.373]&.225&.058&.178&.152
\end{array}
\]
For example at .263 the loss is at least \(.263(.30)+.30^2/2=.1239\), so the outer height plus \(d_R\) is below \(.0001+(.2505+.151(1.04)-.1239)/1.011+.0176<.301\).

Finally the preliminary inequalities of SECTOR-GATE (1) hold by its §4, and its support guards hold by the small upper excesses. For its (2) choose \(\tau=0\) and section height .12. Both diagonal maxima are below 1.342, the two lower inequalities have left sides above .50 and right sides below .30, and both upper ceilings exceed .18. This proves the local unknot exclusion, using no simultaneous cuts on the two upper diagonals.

## 5. A balanced neighborhood at length 2.10

The same test survives considerably larger upper excesses. Take \(L=2.10\), with the following bounds on both sides:
\[
\begin{gathered}
 .2999\le t\le.3001,\qquad |\beta|\le.0002,\quad 0\le v\le.0001,\quad
 1\le K\le H\le1.0002,\quad 1.0439\le a\le1.0442,\\
 .5219\le y_i\le.5221,\qquad 1.1999\le q_i\le1.2001,\quad
 .8998\le l_i\le.9002,\qquad F_i\le.168,\quad J_i\le.538 .
\end{gathered}
\]
These include the balanced \(t=.30\) limiting tuple with equal upper lengths and \(v=\beta=0\), and nearby positive heights. We have \(\Delta_i\le.1892,\ W\le.3784,\ E_i\le.5385\). In (2) one can take \(Z_0=.219\), using \(.168/[4(1.3438)(.1435)]\) and the small positive slope term. From (1) and \(d_i\le .042\), the following choices suffice for a fixed \(h=h_i\):
\[
 m=\min(.16,(h-.1892)_+),\qquad
 z_i=\max(.219,.312-.3784m-4m^2).
\]
Indeed \(e\ge2m\), so for \(m>0\) the loss \(he+e^2/2\) is at least \(.3784m+4m^2\). When using the lower bound on the loss inside (1), its proposed upper numerator \(.269+.0002(.9002)-.3784m-4m^2\) is positive, permitting \(K\ge1\) in the denominator.

Both focal supports at slope \(1/2\) exceed .280 by \(4(.5219-.280)(.5-.280)>1.25(.168)\). For \(m\le.12\), \(m+z_i/2\le.276\), and for \(m>.12\) one has \(z_i=.219\). At the tested outer corner the two lower factors satisfy
\[
 U\ge1.826(.5219-h)-.0421-.501z_i,\qquad
 V\ge2(1-z_i)-.0005 .
\]
For a negative paired slope use \(j_0\ge0\) here. The guards in (4) hold with \(V\ge1.375,\ h\le.3784,\ m\le.16\). On \(h\le.3492\) one has \(h\le.1892+m\). For the decreasing branch of \(z_i\), \(U\ge.409-1.638m,\ V\ge1.375\), and hence
\[
             UV-E_{i'}+4m(y_{i'}+m)\ \ge\ .023-.166m+4m^2>0.
\]
At \(z_i=.219\) the stronger bounds \(U\ge.455-1.826m,\ V\ge1.561\) give a lower bound \(.171-.764m+4m^2>0\). On \(h\ge.3492\) simply use \(m=.16,\ z_i=.219,\ UV>.171\), with the right side of (4) below .103. The SECTOR-GATE test again uses \(\tau=0\) and section height .12. The diagonal maxima are below 1.346, with lower inequalities having left sides above .51 and right sides below .36. Thus this entire local parameter region also forces the unknot.

## 6. Optional sharper height bounds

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

# Möbius diameter exclusion at 3.3088

## Coupled deficits

Assume \(3.27<L\le T=3.3088\) for a nontrivial Möbius core, using the [width restriction](../README.md) for the lower endpoint. Let \(D\) be the projected diameter, \(D_L=(L+1/L)/2\) and \(p_L=(L-1/L)/2\). To contradict \(D\ge D_L-.03625\), set \(z=D_L-D\). The diameter occurs at two rim points. The shorter rim arc \(P\) between them has length \(S\), and the complementary developed diagonal \(C\) has length \(R=\sqrt{1+g^2}\), where \(g=L-S\). Both \(S,R\) are at least \(D\). Define \(t=R-D\) and \(E_P=S-D\).

Write \(g_{\max}=p_L+z=L-D\) and \(R_{\max}=\sqrt{1+g_{\max}^2}\). The two chord constraints give \(t=\lambda t_{\max}\) for \(0\le\lambda\le1\), with
\[
 t_{\max}=\frac{2Lz}{R_{\max}+D},\qquad
 E_P=(1-\lambda)t_{\max}\frac{R_{\max}+R}{g_{\max}+g}.
\]
The formula includes \(z=0\). These identities keep the two deficits coupled even in the boxes near zero. For \(P,C\) placed between \((0,0)\) and \((D,0)\), an upper bound on their combined ordinate range is
\[
 W=\min\!\left\{\sqrt{(S+R)(E_P+t)/2},
                  \sqrt{(S+D)E_P/4}+\sqrt{(R+D)t/4}\right\}.
\]

Indeed each of the two arcs has horizontal variation at least D. By the triangle inequality for the integral of the two absolute velocity components its vertical variation is at most \(\sqrt{S^2-D^2}\) or \(\sqrt{R^2-D^2}\), respectively. Each vertical range is at most half the corresponding variation since the endpoints have equal ordinate. Both ranges contain zero, so add these bounds. Replacing each sum of length and D by twice the length and applying Cauchy–Schwarz gives the other bound.

Put \(s=L-2\), \(\gamma=1/(R+g)=R-g\), \(c=\gamma-2t\), and \(B= .22\). In the notation of [diameter lines §§1–3](../gate/diameter-lines.md) the omitted gate vector \(Q_i\) obeys \(Q_{i,x}\ge c-p_i\), with \(|p_i|\le s\). For \(Q_{i,x}<0\), the bound on its unsigned horizontal component relative to gate length is
\[
 \kappa=\frac{(s-c)_+}{\sqrt{1+s^2}}.
\]
Indeed \(p_i>c>0\) there, and the ratio \((p_i-c)/\sqrt{1+p_i^2}\) increases on that range. For every \(Q_{i,x}\le B\) the squared vertical component is at least \(b_0=1-B^2\). Also
\[
 A_x(i)\le K\tau_i|Q_{i,y}|,\qquad
 K=\max\!\left\{\frac{R}{\sqrt{b_0}},
 \frac{g+s}{\sqrt{1-c^2+2cs}}\right\}.
\]
For \(Q_{i,x}\ge0\), use \(A_x(i)\le\tau_iR\). For \(Q_{i,x}<0\), use \(A_x(i)\le\tau_i(g+p_i)\) and \(|Q_{i,y}|^2\ge1-c^2+2cp_i\). The ratio on this branch increases up to \(p_i=s\) because \(1-cg>0\) and \(p_i>c\). Here \(\tau_i\) is the fraction along \(Q_i\) where it crosses the developed diagonal.

For the multiplicity estimate write \(x=\kappa^2\) and use \(V=\rho E_P+10^{-6}\), \(m=(D-V)/2\). In the multiplicity-two proof in [§6](../gate/diameter-lines.md) the pointwise requirement is
\[
 (d+\rho-\mu w)^2+\mu^2w^2x/(1-x)\le\rho^2
 \quad(d=0,1,\; w=1,2).
\]
The subcover and integration portions require only \(\rho\ge1/2\), \(\mu\ge0\) and this inequality. Use the same argument with either of the following choices on each box.

* If the entire box has \(x\ge3/8\), set \(r=\sqrt{1+8x}<3\), \(\rho=r/(3-r)\), \(\mu=2(1+\rho)(1-x)/3\). Then \(\rho\ge2\), so \(\mu\le\rho(1-x)\) and the comparisons at \(d=0\) follow by expansion. For \(d=1\), both left sides equal \((1+\rho)^2(1+8x)/9=\rho^2\).
* Otherwise require \(2x<1\) throughout the box. Use \(\mu=\rho(1-x)\) and
\[
 \rho=\max\left\{\frac{x+\sqrt{x^2+1-x}}{1-x},\frac1{2(1-2x)}\right\}.
\]
This satisfies both comparisons at \(d=1\) by the two quadratic tests in §6. The cases at \(d=0\) hold as above.

In both cases \(\rho\ge1\). Use the central interval \((m,D-m)\) of width \(V\).

## Rim-return comparisons

The cover verifies \(D>g>s\) and \(m>0\). At a regular singleton level \(x_0\in(m,D-m)\), each piece of \(P\) has horizontal span at most \((D+V)/2\), since the rim lies between the diameter support lines. For points \(p,q\) in order on a piece put \(d=|p-q|\) and \(\Delta x=q_x-p_x\). The two outside parts of the path have lengths summing to at most \(S-d\), so
\[
 S-d\ \ge\ |p+(D,0)-q|=\sqrt{D^2-2D\Delta x+d^2}.
\]
Squaring yields \(d\le(S^2+DV)/(2S)<1\), with the strict inequality certified on the box. This also bounds the diameter of the convex hull of either piece.

The cover also verifies \(KW<m\) and \(\kappa/\sqrt{1-\kappa^2}<K\).

For the localized comparison, suppose \(A(i)\) is in the hull of \(P\), or lies on a segment between a point of \(P\) and a diagonal point of fraction at least \(\tau_i\). The desired inequality is \(A_x(i)<m\). The preceding \(KW\) bound handles \(Q_{i,x}\le B\). Otherwise assume \(A_x(i)\ge m\). With \(\tau=\tau_i\), write \(C=C(\tau)=A(i)+\tau Q_i\) so \(m<C_x\le\min(\tau R,D)\). The upper bound D holds because every point of the strip projects to the rim hull. Hence \(\tau\ge m/R\). Set \(X=\min(\tau R,D)-m\), \(h=(1-\tau)R\), \(e=\min(h,t)\), \(A=(S+D)E_P/4\).

The diagonal subarc to any later point has length \(h'\le h\) and forward deficit \(0\le e'\le t\). Its squared ordinate change is bounded by \(2h'e'-(e')^2\le H=2he-e^2\), maximizing the quadratic at \(e=\min(h,t)\). Also \(|C_y|\le Y=h\). When \(|2\tau-1|R^2\le D^2\), decrease Y to the smaller of h and
\[
 \sqrt{\frac{(R+D)t}{4D^2}\left(D^2-(2\tau-1)^2R^2\right)}.
\]
Indeed C belongs to the disks of radii \(\tau R,h\) at the diameter endpoints. The two bounds on the squared ordinate intersect at \(x_*=(D^2+(2\tau-1)R^2)/(2D)\in[0,D]\). On this interval the first bound decreases and the second increases, giving the formula at their intersection.

When \(R>S\), the absolute ordinate difference from C to the indicated convex combination is at most \(\max(\sqrt A+Y,\sqrt H)\). This follows by applying the triangle inequality to the ordinate differences with each endpoint of that combination. No abscissa restriction on either constituent is needed.

When \(R\le S\), both arcs and their convex hull lie in the ellipse with foci the diameter endpoints and sum of distances at most S. Writing \(x=A_x(i)\in[m,C_x]\), the squared ordinate is at most \(A(1-(2x-D)^2/S^2)\), including the degenerate segment by continuity. Add \((C_x-x)^2\) to this expression. The resulting quadratic has positive leading coefficient \(D^2/S^2\), so its maximum occurs at an endpoint. The upper bound is \(\max(X^2+A_m,A)\) with \(A_m=A(1-V^2/S^2)\).

The verifier uses this \(A_m\) only when the entire box satisfies \(R\le S\), and \(A_m=A\) otherwise. It verifies both
\[
 X^2+H<\tau^2,\qquad
 \max(X^2+A_m,A)+2\sqrt A\,Y+Y^2<\tau^2 .
\]
These contradict \(|C-A(i)|=\tau|Q_i|\ge\tau\) in either case. The intervals cover from a rounded-down lower bound on \(m/R\) through 1, sharing endpoints at each subdivision. Reflect to obtain the right-hand comparison.

For the final mixed rim return of [diameter lines §§3, 5, 7](../gate/diameter-lines.md), put \(a=m/(g+s)\). The closing gate fraction \(\tau_d\) exceeds \(a\). The proven inequality \(a\gamma>t\) puts \(A(i)\) between \(C_d\) and \(A(j)\). The localized comparison implies \(Q_{d,x}<0\) and \(C_{d,x}\le A_x(i)\). The cover verifies \(Q_{i,x}\le t/a<B\). Moreover \(s_0=\tau_i>(aR-t)/(g+s)\). Failure of the ordinate order would imply
\[
 b_0s_0^2\le 2(s-\gamma)_+s_0t+t^2.
\]
For this step the diagonal piece from \(\tau_i\) to \(\tau_d\) has length at most \(s_0(s-\gamma)+t\), by \(\tau_d R\le A_x(i)+t\) and the left rim advance bound. Maximizing the ordinate estimate over deficits in \([0,t]\) gives the displayed inequality. The checker excludes it at a lower bound on \(s_0\) and verifies that the left-minus-right side is increasing thereafter. With the ordinates in order, the slope bound and the \(K\) estimate give \(A_x(j)\le KW<m\), a contradiction. Reflection handles the other mixed case.

For clarity, use [diameter lines §§1–6](../gate/diameter-lines.md) with central *level* denoted by \(x_0\in(m,D-m)\), so that its half-margin is m. Get an interior return through the singleton from [Möbius order](../gate/mobius-order.md). When both marks are outside P, §3 yields \(D<g\), excluded above. When only the left mark is outside and its mate is on the suffix, the suffix diameter estimate contradicts a gate of length at least one. When the closing crease starts on the suffix, or the contact is ordinary, the mark in the suffix hull has abscissa above \(x_0\), contrary to the localized comparison. The last mixed case and the reflection were just treated. With both marks on P, §4 forces the closing gate onto the omitted interval and gives the horizontal chord bound with factor \(\kappa\). Apply the multiplicity-two argument in §6 to these returns. The two multiplier choices above replace the numerical range and scalar tests in that section.

This puts both return marks on \(P\) at every regular singleton central level. The multiplicity estimate gives \(V\le\rho E_P\), contrary to the positive increment in \(V\). Thus \(D<D_L-.03625\). The exact enclosure covers \([3.27,3.3088]\times[0,.03625]\times[0,1]\) in \((L,z,\lambda)\) by 1,995 accepted leaves. [Möbius verifier](../verify_class_ab_mobius_33088.py)

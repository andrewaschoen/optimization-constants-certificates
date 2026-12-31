# Möbius diameter exclusion at 3.3083

## Coupled deficits

Assume \(3.27<L\le T=3.3083\) for a nontrivial Möbius core, using the [width restriction](../README.md) for the lower endpoint. Let \(D\) be the projected diameter, \(D_L=(L+1/L)/2\) and \(p_L=(L-1/L)/2\). To contradict \(D\ge D_L-.0358\), set \(z=D_L-D\). The diameter occurs at two rim points. The shorter rim arc \(P\) between them has length \(S\), and the complementary developed diagonal \(C\) has length \(R=\sqrt{1+g^2}\), where \(g=L-S\). Both \(S,R\) are at least \(D\). Define \(t=R-D\) and \(E_P=S-D\).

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

For the multiplicity estimate choose
\[
 \rho=\max\!\left\{
 \frac{\kappa^2+\sqrt{\kappa^4+1-\kappa^2}}{1-\kappa^2},
 \frac{1}{2(1-2\kappa^2)}
 \right\},\qquad
 V=\rho E_P+.0001,\qquad m=(D-V)/2.
\]
The cover checks \(2\kappa^2<1\). Both scalar inequalities of the inherited multiplicity-two argument then hold by the definition of \(\rho\), and \(\rho\ge1\). Use the central interval \((m,D-m)\) of width \(V\).

## Rim-return comparisons

The cover verifies \(D>g>s\) and \(m>0\). Both pieces of \(P\) at a regular singleton level in the central interval have squared diameter at most \(((D+V)/2)^2+(S+D)E_P/4<1\). This follows from their x-span and the ordinate variation of \(P\). The cover also verifies \(KW<m\) and \(\kappa/\sqrt{1-\kappa^2}<K\).

For the localized comparison, suppose \(A(i)\) is in the hull of \(P\), or lies on a segment between a point of \(P\) and a diagonal point of fraction at least \(\tau_i\). The desired inequality is \(A_x(i)<m\). The preceding \(K W\) bound handles \(Q_{i,x}\le B\). Otherwise, if \(A_x(i)\ge m\), necessarily \(\tau=\tau_i\ge m/R\), and using \(|Q_i|\ge1\) gives the concave lower bound
\[
  \tau^2Q_{i,y}^2\ge G(\tau)=\tau^2-(\tau R-m)^2.
\]
Put \(A=(S+D)E_P/4\), \(h=(1-\tau)R\), \(e=\min(h,t)\). An upper bound on \(\tau^2Q_{i,y}^2\) is
\[
 \left(\sqrt A+\sqrt{2he-e^2}\right)^2 .
\]
The first term bounds the absolute ordinate of any point of \(P\). A diagonal subarc starting at fraction \(\tau\) has length at most \(h\) and forward-x deficit at most \(t\). For its actual length \(h'\) and deficit \(e'\), its squared ordinate difference is at most \(2h'e'-(e')^2\). Maximizing with \(h'\le h\) and \(0\le e'\le t\) gives the second term. The same sum bounds the difference against any of the indicated convex combinations.

The check splits at \(\tau=1-t/R\), where \(h=t\). On the \(h\ge t\) branch the upper bound is \(A+t(2h-t)+2\sqrt{At}\sqrt{2h-t}\). On each checked subinterval, with midpoint \(h_{\rm mid}\), replace the last square root by its affine tangent \(\tfrac12(\sqrt{2h_{\rm mid}-t}+(2h-t)/\sqrt{2h_{\rm mid}-t})\). On the last branch the upper bound is the convex quadratic \((\sqrt A+h)^2\). On every subinterval it therefore suffices to compare endpoints to \(G\). The code checks strict dominance. Reflect to obtain the right-hand comparison.

For the final mixed rim return of [diameter lines §§3, 5, 7](../gate/diameter-lines.md), put \(a=m/(g+s)\). The closing gate fraction \(\tau_d\) exceeds \(a\). The proven inequality \(a\gamma>t\) puts \(A(i)\) between \(C_d\) and \(A(j)\). The localized comparison implies \(Q_{d,x}<0\) and \(C_{d,x}\le A_x(i)\). The cover verifies \(Q_{i,x}\le t/a<B\). Moreover \(s_0=\tau_i>(aR-t)/(g+s)\). Failure of the ordinate order would imply
\[
 b_0s_0^2\le 2(s-\gamma)_+s_0t+t^2.
\]
For this step the diagonal piece from \(\tau_i\) to \(\tau_d\) has length at most \(s_0(s-\gamma)+t\), by \(\tau_d R\le A_x(i)+t\) and the left rim advance bound. Maximizing the ordinate estimate over deficits in \([0,t]\) gives the displayed inequality. The checker excludes it at a lower bound on \(s_0\) and verifies that the left-minus-right side is increasing thereafter. With the ordinates in order, the slope bound and the \(K\) estimate give \(A_x(j)\le KW<m\), a contradiction. Reflection handles the other mixed case.

For clarity, use [diameter lines §§1–6](../gate/diameter-lines.md) with central *level* denoted by \(x_0\in(m,D-m)\), so that its half-margin is m. Get an interior return through the singleton from [Möbius order](../gate/mobius-order.md). When both marks are outside P, §3 yields \(D<g\), excluded above. When only the left mark is outside and its mate is on the suffix, the suffix diameter estimate contradicts a gate of length at least one. When the closing crease starts on the suffix, or the contact is ordinary, the mark in the suffix hull has abscissa above \(x_0\), contrary to the localized comparison. The last mixed case and the reflection were just treated. With both marks on P, §4 forces the closing gate onto the omitted interval and gives the horizontal chord bound with factor \(\kappa\). Apply the multiplicity-two argument in §6 to these returns. Its two scalar hypotheses are \((1-\kappa^2)\rho^2-2\kappa^2\rho-1\ge0\) and \(2\rho(1-2\kappa^2)\ge1\).

This puts both return marks on \(P\) at every regular singleton central level. The multiplicity estimate gives \(V\le\rho E_P\), contrary to the positive increment in \(V\). Thus \(D<D_L-.0358\). The exact enclosure covers \([3.27,3.3083]\times[0,.0358]\times[0,1]\) in \((L,z,\lambda)\) by 8,198 accepted leaves. [Möbius verifier](../verify_class_ab_mobius_3308.py)

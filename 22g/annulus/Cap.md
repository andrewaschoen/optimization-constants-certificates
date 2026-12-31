# The remaining near pair and the short arc

Use the labeling in [Annulus §4](Annulus.md), with a the larger angle on the far pair and \(\alpha=\pi/2-a\). Write \(\epsilon=(k-1)\alpha\). We have \(D>.07\alpha\) by [Separation §3](Separation.md). The tangent of h at \(\pi/2\) gives \(h(a)\ge2F-\epsilon\). Thus
\[
 h(b)+h(c)+h(d)+\delta\le S_0+\epsilon,\qquad
 h(b)+h(c)+h(d)+\sum E_i<S_0<.008761,                            \tag{1}
\]
since \(2D>\epsilon\). By convexity and checking h at .74, 1.20 and 1.13, each of b,c,d lies in \((.74,1.20)\) and \(\min(c,d)<1.13\). The high pair cannot be far by (4) of Separation, since \(2\cos(.46/2)-(S/2)\tan(1.20)>T/2\).

Put \(x=\max(c,d),\ y=\min(c,d)\), and \(Z=\sin x+\cos x\tan y\). The high near alternative gives
\[
                 A_1-A_3\ge Z-D\tan x                             \tag{2}
\]
in tangential coordinates. Indeed the lesser of the two possible angular terms is \(\sin(c+d)/\cos y\).

## 1. Use the signed material lengths

Take \(p_i\) to be the longitudinal difference B minus A in cyclic order. The edges 01 and 23 run upward in this traversal. Write
\(u=(p_1-q_d)_+,\ w=(q_b-p_2)_+\).
By (5) of [Diagonal](Diagonal.md), a deviation reaching .17 would already cost \(.327(.17)^2>S_0\), contrary to (1). Hence
\[
 2D+.327(u^2+w^2)<\delta,\qquad p_1-p_2\le q_d-q_b+u+w.            \tag{3}
\]

For twice the respective core lengths use lower bounds
\(K_{01}=M(a)+M(d),\ K_{30}=k(a+c)-2F\)
and upper bound \(U_{23}=M(b)+M(c)+\delta\). The last one uses the **full** \(\delta\), as explained after (1) of Annulus.

Set \(t=1.8,\ \lambda=1.7,\ v=.9,\ R=\sqrt{(1+\lambda)^2-v^2},\
 W=\sqrt{4-t^2}+R\). For the middle two edges,
\[
 2P_{12}+2P_{23}\ge
 t(Z-D\tan x)+W C_2+R C_3+v(S_2-S_3)+p_2-p_1-\lambda U_{23}.    \tag{4}
\]
To see this, write \(j=A_2-A_3\). Then \(A_1-A_2\ge Z-D\tan x-j\) and \(B_2-B_3=j+S_2-S_3\). On 12, twice the core length equals twice the A rim length **plus** \(p_2-p_1\), since the A advance is \(P_{12}+(p_1-p_2)/2\). Use support weights \(t,\sqrt{4-t^2}\) on the tangent difference \(A_1-A_2\) and normal separation at least \(C_2\). On 23, multiply both rim lengths by \(1+\lambda\). Use tangent weights \(t-v=v\) on \(A_2-A_3,B_2-B_3\), and normal weight R on their normal separations, at least \(C_2,C_3\) respectively. The terms in j cancel. Subtract \(\lambda U_{23}\). This proves (4) without assigning an independent horizontal displacement to either short arc.

The coefficients of \(r_2,r_3\) are nonnegative since \((1+\lambda)\cos(1.20)>v\). Use both at one. Add the other two bounds, use \(ka+M(a)\ge\sqrt3-\epsilon\), and define
\[
 \begin{aligned}
 P={}&tZ+W\cos b+R\cos c+v(\sin b-\sin c)+q_d+q_b\\
    &+\sqrt3+kc-2F-2T-\lambda(M(b)+M(c)),\\
 J={}&P+45(h(b)+h(c)+h(d)-S_0).
 \end{aligned}
\]
It follows that \(P<\epsilon+u+w+5D+\lambda\delta\), using \(t\tan(1.20)<5\). Hence by (1) and (3),
\[
 \begin{aligned}
 J&<46\epsilon+u+w+5D-43.3\delta\\
  &\le [46(k-1)-81.6\cdot .07]\alpha+
                        1/(2\cdot43.3\cdot.327)<.036 .           \tag{5}
 \end{aligned}
\]
Here we completed the two squares separately. The coefficient of \(\alpha\) is negative.

## 2. Two supporting planes contradict (5)

Use the two convex domains \(.74\le b,c,d\le1.20\) with either \(c\ge d,\ d\le1.13\) or \(d\ge c,\ c\le1.13\). We verify convexity of J separately. Before adding \(tZ\), the three diagonal curvatures are bounded below respectively by
\[
 (43.3/2-W)\cos b-v\sin b>3,\qquad
 (43.3/2-R)\cos c+v\sin c>7.5,\qquad
 22.75\cos d>7.5 ,
\]
since \(h''=2\cos z/(1+\sin z)^2\ge\cos z/2,\ q''=h''/2\). Put \(s=\sec^2 y\le5.5\). The derivatives of Z are
\[
 Z_x=\cos x-\sin x\tan y,\quad Z_y=\cos x\,s,\quad
 Z_{xx}=-Z,\quad Z_{yy}=2\cos x\,s\sqrt{s-1},\quad Z_{xy}=-\sin x\,s .
\]
Since \(Z\le2\sin x\), the final x,y diagonal curvatures exceed \(4.1,\ 7.5+1.30s\sqrt{s-1}\), and the squared mixed entry is at most \(2.82s^2\). Up to \(s=3\) use \(4.1\cdot7.5>9\cdot2.82\). On \([3,4],[4,5],[5,5.5]\) use \(\mu=1.83,2.25,2.59\) respectively as lower bounds on \(1.30\sqrt{s-1}\). Each concave quadratic \(4.1(7.5+\mu s)-2.82s^2\) is positive at both ends. This proves convexity.

For the respective rows below direct substitution gives \(J-.46\sum|\partial_i J|>.13\) at the displayed point. This is a global lower bound on the corresponding domain by its supporting plane and the maximum coordinate displacement .46. It contradicts (5).

| order | b | c | d |
|---|---|---|---|
|\(c\ge d\)|1.031|.970|.850|
|\(d\ge c\)|1.031|.812|1.037|

For reproduction the gradients are
\[
 \begin{aligned}
 J_b&=-W\sin b+v\cos b+(\lambda-1/2)(1+q_b^2)+45h'(b),\\
 J_c&=tZ_c-R\sin c-v\cos c+k+\lambda(1+q_c^2)+45h'(c),\\
 J_d&=tZ_d-(1+q_d^2)/2+45h'(d).
 \end{aligned}
\]
The formula at a tie is only needed from the indicated side. No differentiability across that interface is assumed.

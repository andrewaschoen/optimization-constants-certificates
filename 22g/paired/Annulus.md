# Annular bound at 3.363 by keeping two ruling lengths

Use the definitions and proved inequalities of the [3.361 annular argument](../annulus/Annulus.md), with the changes below. They concern the endpoint costs, signed disjointness comparison and the final two supporting planes. The topology, angular bounds and relabelings are unchanged.

Assume an admissible competitor of length below \(T=3.363\) after normalization to width one, trimming slightly first as in the earlier argument. Keep \(k=2\sqrt3/\pi,\ F=k\arctan\sqrt{k-1}-\sqrt{k-1},\ m=\sqrt3-2F,\ M(x)=2q_x=2\cos x/(1+\sin x),\ h(x)=kx+M(x)-m\). Put
\[
 K=2T+4F,\quad S=K-4m<.055754,\qquad S_0=S-2F<.012761 .
\]
As before \(r_i=\sqrt{1+p_i^2}\) for the signed longitude difference B minus A, and D is total nearest depth.

## 1. Selection and the four prices

The lifted oscillation is below 3.09. In the [diagonal lemma](../annulus/Diagonal.md) use \(|p_i|<1.6815,\ r_i<1.96\), which preserves the argument through §2. In the [selection](../annulus/Annulus.md) use .570 in place of .573, since \(2\cos(.570)>T/2\). The nonextreme angles at the first endpoint are still below 1.52. In the \(z\ge.10\) test substitute 3.350 for 3.345, as
\[
 K-k\pi<3.350<2M(1.52)+2m+\min(0,h_*(.10)).
\]
The other test gives \(2\sqrt{4\cos^2(.10)-1}+2m>2T\). To exclude alternating signs use the same splits at 1.44 and 1.77 with \(2\cos(.315)>1.90\) on the large-large edges. Obtain the four acute signed inclinations \((-a,-d,b,c)\), starting with slot 0 low.

In the crossing-by-crossing estimate of §3, the four endpoint tests with weights \(1,1/3\) in fact give \(J>3.40\) on a crossing with a magnitude at most .40. The other crossing pays at least 3.335. These still contradict \(2L<2T\).

For each remaining endpoint x write G for its charge on the same-sign arc. As in §3 the sum of \(h_*(x)\), the excesses \(G-M_*(x)\), twice the depths and the excesses of the two doubled crossing lengths over open span is below S. A magnitude \(.40<x\le\pi/6\) pays \(h_*(x)\ge2F\). Hence there cannot be two of them, and the other three magnitudes lie in \((.70,1.25)\) by convexity and the values of h at those endpoints. Put \(z=2\cos x\in[\sqrt3,1.872]\). By the diagonal inequality (2) the excess at x is at least
\[
 \sqrt{z^2(1+p^2)-1}-p-z+1/z .
\]
This decreases up to \(p=1/z\). At \(p=.36\) rationalization gives
\[
 \frac{(z^2-1)(.36-1/z)^2}
      {\sqrt{z^2(1+.36^2)-1}+.36+z-1/z}
 \ge 2(.534-.36)^2/3.5>S_0 .
\]
Thus \(p>.36\) and \(r_x>1.062\). For its crossing partner y, the rim displacement bound with the two actual lengths is at least \((r_x+r_y)\cos((y-x)/2)\). Project the sum of the two vectors \(r_i(\sin x_i,\cos x_i)\) on the bisector to see this. Its gain over open span is greater than
\[
 2.062\cos((1.25-\pi/6)/2)-k(1.25+\pi/6)+2F>S_0 ,
\]
since the expression decreases in both variables, using \(k>1.031\). This is impossible. Thus all magnitudes exceed \(\pi/6\) and the earlier budget holds,
\[
               2D+\sum E_i<\delta=S-\sum h(x_i),\qquad E_i=G_i-M(x_i).    \tag{1}
\]

## 2. A far pair

In [Separation](../annulus/Separation.md) use the total bound .055754 instead of .055. At the tangent cap \(h(1.50)>.03575\) gives \(h(x)<.020004<h(1.35)\) and \(D<.028\). All the coefficient signs persist. The average upper comparison becomes
\((K+7.5\cdot.055754)/2<3.615071\).
Each of the same four rational cubics has \(f(l)-.002|f'(l)|>3.616\), and the negative coefficient branch still pays above 3.625. Hence there is a far pair. Its magnitudes differ by less than one as before, by \(h(1.50)+h(.60)>.055754\). Since \(2\cos(.5)-T/2>.07\), relabel exactly as before to obtain
\[
 D>.07\alpha,\quad \alpha=\pi/2-a,\qquad
 h(b)+h(c)+h(d)+\delta\le S_0+(k-1)\alpha .
\]
Consequently \(h(b)+h(c)+h(d)+\sum E_i<S_0\). Thus \(.70<b,c,d<1.25\), and with \(x=\max(c,d),y=\min(c,d)\) we have \(y<1.16\) by \(2h(1.16)>S_0\). The high pair must be near since \(2\cos(.275)-.028\tan(1.25)>T/2\). Retain the length in (2) of Separation. For some \(i\in\{1,3\}\),
\[
       A_1-A_3\ge r_i Z-D\tan x,\qquad Z=\sin x+\cos x\tan y .            \tag{2}
\]
Indeed the lesser of the two angular factors is \(\sin(c+d)/\cos y\).

## 3. Shear range

For each of the last three endpoints at magnitude z, the \(H\le R\) case of the diagonal lemma is impossible. For \(z\le\pi/4\) the charge there is at least \(\sqrt{4\cos^2z-1}\ge1\) whereas \(1-M(.70)>S_0\). For \(z\ge\pi/4\), \(2\cos z\sec u-\tan u\) decreases up to \(u=\pi/2-z\). The charge is therefore at least \(\cot z\), including the separate case \(p>C\). But \(h(z)+\cot z-M(z)=kz+\cot z-m\ge F>S_0\), using the definition of F at \(\pi/2-z\).

We can now use §3 of Diagonal with deviations \(0\le v\le.22\) and coefficient .29. Here are the changes in its hypotheses. In the plus test the threshold \(q_z+v\ge\cot z\) cannot be reached, since \(u\le W-z<\pi/2-z\). In the minus test e may be negative, but \(z+e>0\) and \(e\le(\pi/2-z)/2\). In both tests \(e<z\), and \(\tan e\ge\cot(2z)\) since \(q_z-\cot(2z)\) is increasing and exceeds .292 at .70. Its derivative is \(2\csc^2(2z)-(1+q_z^2)/2>0\). Thus the W and u derivative arguments are unchanged. The coefficient
\[
 \frac{2q_z}{1+q_z^2\pm2q_zv}>.29
\]
uses \(q_z>.161\) and monotonicity. At .22 this already costs more than \(S_0\). With \(u_j=|p_j-q_{x_j}|\) at slots 1,2,3, we obtain
\[
                       .29\sum_{j=1}^3 u_j^2+2D<\delta .                 \tag{3}
\]

## 4. Signed comparison with both actual lengths

Keep \(t=1.8,\lambda=1.7,v=.9,R=\sqrt{(1+\lambda)^2-v^2},W=R+\sqrt{4-t^2}\) as in [Cap](../annulus/Cap.md). Write
\[
 \begin{aligned}
 P={}&tZ+W\cos b+R\cos c+v(\sin b-\sin c)+q_d+q_b\\
     &+\sqrt3+kc-2F-2T-\lambda(M(b)+M(c)),\\
 J_*={}&P+45(h(b)+h(c)+h(d)-S_0)+.4(q_b+q_x)-.085 .
 \end{aligned}
\]
Apply (4) there with (2), still using \(U_{23}=M(b)+M(c)+\delta\) and the actual signed difference \(p_2-p_1\). The two multipliers \(tZ\) and \(W\cos b+v\sin b\) are at least 2.15 and 1.90 respectively. Use \(\tan y\ge\tan(.70)\) and concavity in x and b, testing the two endpoints .70 and 1.25. The two terms saved by keeping \(r_i,r_2\) above one are at least
\[
 tZ(r_i-1)+(W\cos b+v\sin b)(r_2-1)
              \ge .4(p_i+p_2)-.085 .
\]
Indeed the sum of \(A-\sqrt{A^2-.4^2}\) at \(A=2.15,1.90\) is below .085 and each summand decreases. The additional \(r_3\) coefficient \(R\cos c-v\sin c\) exceeds \(-.052\) and is positive for \(c\le1.16\). Since \(r_3-1<1\), allow a loss \(\chi=.052\) for \(c\ge d\), and zero for \(d\ge c\). This estimate applies also when \(i=3\), since the multipliers are distinct.

By \(q_x=\min(q_c,q_d)\), for either i
\[
 p_1-p_2-.4(p_i+p_2)\le q_d-q_b-.4(q_x+q_b)+u_1+1.4u_2+.4u_3 .
\]
In particular the coefficient on \(p_1\) for \(i=1\) is .6. Combining as in Cap §1 gives, since \(t\tan(1.25)<5.5\),
\[
 \begin{aligned}
 J_*&<46(k-1)\alpha+u_1+1.4u_2+.4u_3+5.5 D-43.3\delta+\chi\\
 &\le[46(k-1)-81.1\cdot .07]\alpha+
 \frac{1+1.4^2+.4^2}{4\cdot43.3\cdot.29}+\chi < .063+\chi .
 \end{aligned}
\]
This uses (3) once, completing the square in each deviation.

## 5. Convexity on the allowed angles

In each order take the box \([.70,1.25]^3\) intersected with the order half-space and \(h(c)+h(d)\le.012761\). This set is convex, and \(y\le1.16\) throughout. The added q terms are convex in each order. As in Cap §2, the b curvature is positive and the c and d curvatures before \(tZ\) are at least
\(19.10\cos c+.9\sin c,\ 22.75\cos d\).
The one at y exceeds 8. With \(w=\sec^2y\le6.3\), the final squared mixed entry is at most \(2.92 w^2\). The x diagonal is at least
\[
       \min(19.10\cos x-2.7\sin x,\ 22.75\cos x-3.6\sin x)
\]
by \(Z\le2\sin x\). The y diagonal is at least \(8+3.6\cos x\,w\sqrt{w-1}\). The following are upper bounds on x and lower bounds A and \(8+Cw\) on the diagonals.

| w | x upper | A | C | lower bound on y used |
|---|---|---|---|---|
|[1,3]|1.25|3.45|0|.70|
|[3,4]|1.25|3.45|1.59|.70|
|[4,4.8]|1.23|3.80|2.07|\(\pi/3\)|
|[4.8,5.5]|1.21|4.20|2.47|1.09|
|[5.5,6.3]|1.18|4.77|2.90|1.13|

In the last three rows use the left w endpoint for the stated y threshold and \(\sqrt{w-1}\). At the two angle thresholds in each row the sum of the h values exceeds .012761, and h increases from the indicated y threshold onward. Each quadratic \(A(8+Cw)-2.92w^2\) is positive at both endpoints of its interval, hence throughout. This proves convexity.

At the following points, which belong to their respective domains, use the displayed function \(J_*\) and the gradients in Cap §2 with an extra \(.4q'\) in b and x. The last column is a strict lower bound on \(J_*-.55\sum_j|\partial_jJ_*|\).

| order | b | c | d | lower bound |
|---|---|---|---|---|
|\(c\ge d\)|1.052|.992|.854|.2570|
|\(d\ge c\)|1.052|.815|1.058|.0770|

The supporting planes therefore give these lower bounds on the whole domains. They exceed .115 and .063 respectively, contradicting §4. This proves the annular claim.

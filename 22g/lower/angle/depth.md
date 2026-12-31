# Depth and diameter tests on four alternating annular creases

This strengthens [pair balance](balanced.md). See the [rounding conventions](depth/README.md). All the geometric tests here apply without reference to that computation.

Suppose an annulus has four cyclically alternating actual creases strictly separated by a line as in [the angular reduction](balanced.md). At a proposed length upper bound T with
\[
 T<2\sqrt3,\qquad (T+.044)/1.10265\le 2r<\pi
\]
the same proof gives lifted inclinations \(x,y,z,w=(-a,-d,b,c)\), in cyclic order, with (2) of that note replacing \(3.048\) by \(2r\). In particular \((|x_i|+|x_j|)/2\le r\) on every adjacent pair. Take the first and third gates low, the second and fourth high, in the sense that their entire segments are strictly on the respective side of the line. If necessary invert the plane centrally and exchange the rim labels, preserving the ruling inclinations. At gate i write
\[
    s_i=\sin x_i,\quad c_i=\cos x_i,\quad
    p_i=\text{signed shear},\quad r_i=\sqrt{1+p_i^2}.
\]
The vector from the negative to the positive rim has tangential and normal components \(r_i(s_i,c_i)\). Denote by \(b_i\) the positive distance of the nearer endpoint to the separating line and put \(B=\sum b_i\). This notation for depths is separate from the angle variable b.

## 1. How much depth is available?

For each transition ij use \(m=(x_i+x_j)/2,\ h=(x_i-x_j)/2\). Denote by \(K_{ij}\) the [previous lower bound on twice the core length](balanced.md), meaning the maximum of (4)–(6), with any finite set of admissible weights in (6). Let \(C_{ij}\) be the same maximum omitting the angular test (4), and put \(d_{ij}=2\cos h>0\). Then
\[
       2\ell_{ij}\ge K_{ij},\qquad
       2\ell_{ij}\ge C_{ij}+d_{ij}(b_i+b_j).                   \tag{1}
\]
Indeed in the phase proof the added normal distance \(b_i+b_j\) contributes at least twice that amount before any endpoint minimization, since it is divided by a sine at most one. In the weighted proof the added coefficient is
\[
 (1+\rho)\cos(|h|-\gamma)+(1-\rho)|\cos(|h|+\gamma)|
 \ \ge\ 2\sqrt{\cos^2 h+\rho^2\sin^2 h}\ \ge\ 2\cos h
\]
where \(\gamma=\arctan(\rho\tan|h|)\) and \(\rho\ge0\), by expansion and omission of the inner absolute value. These costs add before dropping the endpoint shear terms.

Summing the second inequality on each of the two adjacent-edge perfect matchings and using the first on its complement gives
\[
 B\min_{ij\in M}d_{ij}
    \le 2T-\sum_{ij\in M} C_{ij}-\sum_{ij\notin M} K_{ij}.
\]
One can use the second inequality everywhere, with the sum of the two matching minima multiplying B.

For \(\sigma_i=-1\) on low and \(+1\) on high gates, set
\[
  W_\pm=\sum_i(\pm\sigma_i c_i)_+,\qquad l=T/2,\qquad
            D_\pm(B)=\sqrt{l^2-(W_\pm+B)^2}.
\]
By [rim diameter](rim-diameter.md) the two individual tangential ranges are bounded by \(D_\pm(B)\) and \(B\le l-\max(W_+,W_-)\). Indeed the rim normal variation is at least \(2(W_\pm+B)\), the tangent variation at least twice the tangential range, and the norm of this pair of variations at most the rim length T. Moreover
\[
                     D_+(B)+D_-(B)\ \ge\ \max_i s_i-\min_i s_i .   \tag{2}
\]
This follows from the difference of the tangential displacements between the two extreme sines, which have weakly opposite signs.

## 2. The matching lower bound on depth

Consider an opposite pair i,k with acute inclinations of opposite weak signs. Their far endpoints are on a common rim F and their near endpoints on N. Write \(u=|s_i|,v=|s_k|\) and
\[
        t_i=u/c_i,\quad t_k=v/c_k,\quad t=\max(t_i,t_k).
\]
If \(t>0\) then
\[
 t(b_i+b_k)\ \ge\
 \min\bigg\{ u+v-D_F(B),\
       \min\{u+t_kc_i, v+t_ic_k\}-D_N(B)\bigg\}.                \tag{3}
\]
Here \(D_F,D_N\) mean the corresponding two diameter budgets. To see this take normal coordinates pointing out from the separating line on the selected side and orient the tangent so the near-to-far directions have slopes \(-t_i,t_k\) in tangential displacement per unit normal advance. If Z is near tangential coordinate i minus k, their difference on the level y equals
\[
                   Z-t_i(y-b_i)-t_k(y-b_k).
\]
This is strictly decreasing. Unless the relative interiors cross transversely, it is nonpositive at the larger of \(b_i,b_k\), or nonnegative at the smaller of \(b_i+r_ic_i,b_k+r_kc_k\). These alternatives also cover disjoint normal ranges. In the first case \(Z\le t(b_i+b_k)\) and the far tangential displacement has magnitude at least \(r_i u+r_k v-Z\), yielding the first term. In the second case \(Z\ge\min\{u+t_kc_i,v+t_ic_k\}-t(b_i+b_k)\), yielding the second. This proves (3).

Start with lower bound \(B'=0\). In both (2) and (3) use the upper diameter bounds evaluated at this \(B'\). Add the nonnegative parts of the two lower bounds on the two opposite pair depth sums from (3), using zero for any ineligible pair. The result is another lower bound on B. Repeat any finite number of times, rejecting if a lower bound exceeds an upper bound or (2) fails.

## 3. Two-edge path and common weight

For an opposite pair i,k with nonzero cosines of the same sign put \(a_i=|c_i|,\ a_k=|c_k|\). Either of the two paths connecting them has core length P satisfying
\[
 2P\ \ge\ 2\sum_{j=i,k}\sqrt{(1+\lambda)^2a_j^2-1/4}
                     -\lambda T \qquad(\lambda\ge0)             \tag{4}
\]
when both radicands are nonnegative. Indeed the common outward rim pays at least \(a_i r_i+a_k r_k\) on either path by normal projection. Its material length on either path is at most \(P+(|p_i|+|p_k|)/2\). Summing the two paths on this same rim gives \(2(a_i r_i+a_k r_k)\le T\). Thus \(2P\ge2(1+\lambda)(a_i r_i+a_k r_k)-|p_i|-|p_k|-\lambda T\), and minimization in the two endpoint shears gives (4). Combine with the sum of K on the complementary two edges.

For each edge now name the low endpoint i and high endpoint j, independent of traversal. Fix one signed number \(-1\le\rho\le1\) over all four edges, and take any individual \(|\rho|\le\lambda_{ij}\le1\) with \(\lambda_{ij}>0\). Writing \(\lambda=\lambda_{ij}\) on the right, we have
\[
 2L\ \ge\sum_{ij}\left[
 (1-\lambda)K_{ij}+
       2\lambda\left(\cos\left(m-\arctan((\rho/\lambda)\tan h)\right)\right)_+
             \right].                                          \tag{5}
\]
Indeed apply the [common weight bound](support.md) to the two rim lengths with weights \(\lambda+\rho,\lambda-\rho\). Its arc proof gives the second term. To recall the sign, for \(\rho\ge0\) the heavier rim is the positive one, outward at j if \(c_j>0\). Use equal and opposite signed tangential coefficients \(k=(\lambda+\rho)\sin(h-\gamma)=(\lambda-\rho)\sin(h+\gamma)\), where \(\gamma=\arctan((\rho/\lambda)\tan h)\), assigning +k on the negative rim and −k on the positive rim for the displacement from i to j. Normal coefficients are \((\lambda+\rho)\cos(h-\gamma),(\lambda-\rho)|\cos(h+\gamma)|\). The heavier coefficient is nonnegative and dominates the lighter one by their equal tangential magnitudes. A negative \(c_j\) only weakens the normal bound, and if \(c_i<0\) the heavier coefficient also pays enough at i. Combining the two components gives
\[
 \cos(m-\gamma)((\lambda-\rho)r_i+(\lambda+\rho)r_j).
\]
For \(\rho<0\) interchange low and high, exchanging the two material rims in the proof. Use \(r_i,r_j\ge1\) or nonnegativity as appropriate. After adding the first term of (5), the available cost on each edge is its unweighted sum of rim lengths plus \(\rho\) times their signed difference. The latter sums to zero since both complete rims have length L. This proves (5).

## 4. Developed diagonals to midpoints

For each triple i,j,k of consecutive marks let F be the positive rim if j is high and the negative rim if j is low. Its endpoint on j lies at least \(\beta=(c_j)_+\) beyond the separating line on that side. The midpoint of mark i lies on the opposite side at distance at least \(\alpha_i/2\), where one may take \(\alpha_i=|c_i|\) or the weaker \((c_i)_+\). Write \(W_i=\alpha_i+2\beta\). If \(W_i,W_k\ge1\), then
\[
          2(\ell_{ij}+\ell_{jk})\ge
                      \sqrt{W_i^2-1}+\sqrt{W_k^2-1}.            \tag{6}
\]
Indeed orient the material development from i toward j and let \(p_j^*\) denote the developed shear from the opposite rim to F at j. The **signed** longitudinal displacement from the midpoint of i to the F end of j is \(\ell_{ij}+p_j^*/2\). It is positive. To see this, start on the F end of i and move a transverse fraction \(u\in[0,1/2]\) toward its midpoint. The displacement starts strictly positive by positive rim lengths. Its physical normal projection in absolute value is greater than \(\beta+u\alpha_i\), since both depth margins are positive. This uses the fact that the F tip of i is either at its near endpoint, or the far one with residual normal contribution \((1-u)|c_i|r_i\ge u\alpha_i\). But \(\beta+u\alpha_i\ge u\) by \(W_i\ge1\). The displacement therefore cannot vanish by the intrinsic straight chord of transverse size u. At the midpoint that chord gives \(2\ell_{ij}+p_j^*\ge\sqrt{W_i^2-1}\). Use the same argument in reversed orientation for k. The two shear terms cancel, proving (6).

## 5. The transformed endpoint test

Use [the transformed ruling](../gate/boost.md) when \(x_i,x_j\) have opposite weak signs. In (1) above include the following contribution in **K only**, leaving C unchanged. With common \(0\le u<1,\ k=\sqrt{1-u^2}\), use each endpoint's \(a=|x|,\ c=\cos a,\ s=\sin a\), and independently choose \(0\le\beta\le\pi/2\). Set
\[
  H=u|c|-c\sin\beta+k s\cos\beta,\qquad
  \beta_0=\operatorname{atan2}(s,kc)\in[0,\pi].
\]
Whenever \(\beta\le\beta_0,\ H\ge u\sin\beta\), include
\[
         K=\sum_{i,j} \left(k\beta+\sqrt{H^2-u^2\sin^2\beta}\right). \tag{7}
\]
This weakens the endpoint angle test in [boost (4)](../gate/boost.md) while giving the very same lower cost. In particular for acute a, taking \(\beta\le a\) suffices for the angle condition. One still checks \(H\ge u\sin\beta\) separately.

Here is a direct check. Follow the proof there. At the endpoint after reflection of the second coordinate write \(Z=(x,y)=(r c+u p,k r s)\), \(r=\sqrt{1+p^2}\), and let \(\alpha\in[0,\pi]\) be its polar angle. If \(\alpha\ge\beta\) the radial and projection proof works unchanged, giving transformed cost at least
\[
                          f(\beta)=k\beta-x\sin\beta+y\cos\beta.
\]
If \(\alpha<\beta\), instead observe that
\[
          x\cos\beta_0+y\sin\beta_0
              =k\frac{r+u c p}{\sqrt{1-u^2 c^2}}\ \ge\ k .
\]
Consequently \(x\cos t+y\sin t\ge k\) for \(\alpha\le t\le\beta\le\beta_0\) by monotonicity of \(\cos(t-\alpha)\). This yields \(f(\beta)\le f(\alpha)=k\alpha\), paid by ordinary angular variation on the exterior of the disk. Thus \(f(\beta)\) is always available. Add the height debit \(u|c|r\) and minimize in p to obtain (7).

## 6. Two extra charges for arcs and rims

Use [the phase line](../gate/phase-line.md) whenever \(.75\le |x_i|,|x_j|\le\pi/2,\ |x_i|+|x_j|\ge1.78\). Include
\[
                   K=3.346-1.1026(|x_i|+|x_j|)                     \tag{8}
\]
in (1), changing only the K estimate. The cited proof bounds absolute intermediate inclinations by angular travel when (8) would fail, so an acute chart is needed only at the endpoints.

The second addition uses [the two-pair ellipse](../gate/rim-ellipse.md) **separately** on each rim \(R=A,B\). Denote by \(u_R,v_R\) the absolute tangential displacements between the two low and the two high marks, respectively. With \(l=T/2\),
\[
      0\le u_R,v_R\le l,\quad
          (l^2-u_R^2)(l^2-v_R^2)\ \ge\ l^2(W_R+B)^2,             \tag{9}
\]
where \(W_A=W_-,W_B=W_+\). For clarity, the alternating sum of normal coordinates has absolute value at least \(W_R+B\) on that rim. Summing the two chord matchings from the cited proof and using that their corresponding ellipse enlarges with the length budget gives (9).

For a low pair qualifying for (3), write
\[
 S=u+v,\qquad M=\min\{u+t_k c_i,v+t_i c_k\},\qquad B_x=b_i+b_k
\]
in the notation of that section. Then
\[
             u_A+u_B\ge S,\qquad
             u_A\ge S-t B_x\quad\text{or}\quad u_B\ge M-t B_x. \tag{10}
\]
Indeed the total tangential displacement estimate is given by the difference of the two signed ruling vectors. The alternatives follow respectively from the far and near branches before bounding the rim ranges in (3). For a qualifying high pair there are corresponding alternatives with the roles of A and B exchanged, v replacing u, and \(B_y\) replacing \(B_x\). If a pair does not qualify one may use \(S=M=t=0\) with either one fixed choice of the branch. In every case \(B_x+B_y=B\) with \(B_x,B_y\ge0\).

These are simple box tests. Fix the two branch choices in (10), writing one as \(u_i\ge m-t B_x\). Start with upper bounds \(U_i=V_i=l\) for both rims. Derive \(B_x\ge(m-U_i)_+/t\) if \(t>0\), likewise for \(B_y\). Upper bound \(B_x\) from an upper bound on B minus the lower bound on \(B_y\), and similarly for \(B_y\). Hence lower bounds on each \(u_i\) follow from (10), retaining at least \(u_i\ge (S-U_{\text{other}})_+\) even on the unselected rim. Apply the same update to v. From (9) use the lower bounds on \(W_R+B\) and on v to improve the upper bound on u, and conversely. A negative radicand or any violation of these inequalities rejects this branch. Repetition any finite number of times is valid. Only rejection of every branch rules out the pose by this test.

## 7. Matching the two opposite displacements

Use [the earlier matching bounds (2)](../gate/rim-ellipse.md) while keeping arc-specific prices in (9). Define
\[
            J=2T-\max(K_{xy}+K_{zw}, K_{xw}+K_{zy})
\]
for cyclic marks x,y,z,w with x,z on the low side. Write \(Z_R=W_R+B\). Then
\[
   \boxed{\sqrt{Z_A^2+(u_A-v_A)^2}+\sqrt{Z_B^2+(u_B-v_B)^2}\le J .} \tag{11}
\]
Indeed take the cheaper available matching of adjacent arcs, meaning the one complementary to the larger displayed K sum. The sum of all four rim lengths along its two arcs is at most J. On each rim project its two chords low to high, reversing the sign of the tangential coordinate on just one. The normal sum is at least \(Z_R\). The tangential sum is the sum or difference of the signed opposite tangential differences, so its magnitude is at least \(|u_R-v_R|\). The triangle inequality on the two chords of each rim proves (11).

Thus given lower and upper estimates \(r_R\le u_R\le U_R,\ q_R\le v_R\le V_R\), set
\[
       D_R=\max(0,r_R-V_R,q_R-U_R), \qquad
       L_R=\sqrt{Z_R^2+D_R^2}.
\]
If \(L_A+L_B>J\) the box is infeasible. Otherwise on A
\[
                |u_A-v_A|\le g_A=\sqrt{(J-L_B)^2-Z_A^2}
\]
and similarly on B. In each rim independently use these bounds to replace \(r_R\) by \(\max(r_R,q_R-g_R)\), \(U_R\) by \(\min(U_R,V_R+g_R)\), and the symmetric replacements for the other pair. Apply this at each step of the two-ellipse update following (10).

These extra charges apply without any assumption on the signs of the tangential displacements. Keeping the sign data might improve them further.

# A two-chord diameter bound from missing single crossings

**Sections 5–7 improve the diameter gap to .030 on this range.**

For \(3\le L\le3.1\) in the strict folded Möbius model with nontrivial core I obtain
\[
       \boxed{\ \operatorname{diam} F(M)<(L+1/L)/2-.013\ }.        \tag{1}
\]
This uses [the all-gate bound](mobius-gate.md), [strict interior loops](mobius-order.md) and the complementary developed diagonal of [short lap §5](short-lap.md). It does not require a lower bound on the spacing between consecutive folds.

## 1. A physical arc and the complementary diagonal

The diameter of the whole projected band occurs between boundary points since the band is in the rim hull. Suppose two boundary points at projected distance D violate (1). Call the shorter physical arc P, of length S, and set
\[
 D_L=(L+1/L)/2,\quad p_L=(L-1/L)/2,\quad
 g=L-S,\quad R=\sqrt{1+g^2},\quad E_P=S-D,\quad E_C=R-D .
\]
Both deficits are nonnegative by the two chords in the developed strip. In particular \(D\le D_L,\ \sqrt{D^2-1}\le g\le L-D\). We shall use
\[
   D>1.653,\quad g<1.402,\quad R<1.723,\quad S<1.728,\qquad
   E_P+E_C<.0295 .                                                \tag{2}
\]
Indeed \(g\le p_L+.013\), and \(\sqrt{D^2-1}>.987p_L\) by squaring, using \(p_L\ge4/3,\ D_L<1.712\). Thus \(p_L-\sqrt{D^2-1}\le .026D_L/(1.987p_L)<.0164\) by \(D_L/p_L\le1.25\), so \(S\le D_L+.0164<1.728\) by \(D_L\le(3.1+1/3.1)/2\). Finally \(E_P+E_C=L-g+\sqrt{1+g^2}-2D\) decreases with g, so it is at most \(L-\sqrt{D^2-1}-D<.0295\).

On a development let \(P=A[a,b]\) start at \((0,0)\) in the image and end at \((D,0)\), with \(A(s+L)=B(s)\). Use longitude zero at the initial point of P on the material A rim. The complementary straight material diagonal C travels from that point to the lift of the other point on the B rim at longitude \(-g\). Its B fraction is denoted by \(\tau\in[0,1]\), so its longitude is \(-g\tau\). Use an ordinary continuous foliation by ordered rulings, with signed shear p from A to B. Then \(|p|\le L-2\le1.1\), strictly below g by (2) and the lower bound on g. Consequently C crosses the rulings strictly backwards in station, from a to \(b-L\), with no tangencies. Indeed its longitude decreases faster across the width than the longitude of any ruling, and the rulings strictly increase in longitude at each fixed fraction.

Use \(d\in[b-L,a]\) for a station on this omitted interval, \(\tau_d\) its fraction on C, \(Q_d=B(d)-A(d)\), \(r_d=|Q_d|=\sqrt{1+p_d^2}\). Write \(C_d=A(d)+\tau_dQ_d\). The left and right extensions of P in the rim are the A and B sides of this interval. Their lengths measured from the respective ends of P are
\[
          l_d=\tau_d(g+p_d),\qquad q_d=(1-\tau_d)(g+p_d).       \tag{3}
\]
These formulas follow by subtracting the material longitudes at the two ends of that ruling.

The x coordinate of each \(C_d\) belongs to \([\tau_dR-E_C,\tau_dR]\) by the arclength to either end. Both projected paths P and C are contained together in a horizontal strip of height
\[
       W\le\sqrt{SE_P/2}+\sqrt{RE_C/2}<.226.                     \tag{4}
\]
In fact the vertical range of a path of length S from \((0,0)\) to \((D,0)\) is at most half its vertical variation, bounded by \(\sqrt{S^2-D^2}/2\) using the absolute coordinate velocities. The two ranges contain zero, and Cauchy–Schwarz gives (4).

## 2. A restriction on the omitted rulings

Throughout the omitted interval,
\[
             Q_{d,x}\ \ge\ R-g-p_d-2E_C\ >\ .26-p_d .            \tag{5}
\]
For \(\tau_d\ge1/2\), use \(A_x(d)\le l_d\) and \(C_{d,x}\ge\tau_dR-E_C\). For \(\tau_d\le1/2\) use \(D-B_x(d)\le q_d\) and the reflected bound from the other endpoint. The numerical estimate uses \(R-g=1/(R+g)>.32\). In particular
\[
      Q_{d,x}<0\quad\Longrightarrow\quad
       \frac{|Q_{d,x}|}{r_d}\le\frac{1.1-.26}{\sqrt{1+1.1^2}}<.57 .
                                                                    \tag{6}
\]
The ratio \((p-.26)/\sqrt{1+p^2}\) increases in the indicated positive range.

Let H be the horizontal strip in (4). If a left extension point \(A(i)\) belongs to H, then
\[
\begin{array}{ll}
       A_x(i)<.77, &\\
       A_x(i)<.47 &\text{if } Q_{i,x}\le.10 .
\end{array}                                                       \tag{7}
\]
Indeed \(\tau_i|Q_{i,y}|\le W\). If \(Q_{i,x}<0\), then by (5)
\[
      A_x(i)\le l_i\le W\,\frac{g+p_i}{\sqrt{.9324+.52p_i}}
                 \le .226\,\frac{2.502}{\sqrt{1.5044}}<.47 .
\]
The fraction with \(g=1.402\) increases on \([.26,1.1]\) by differentiation. If \(0\le Q_{i,x}\le .10\), then \(A_x(i)\le\tau_i R\le WR/\sqrt{.99}<.40\). Finally for any \(Q_{i,x}\ge0\) and \(A_x(i)\ge.77\) we would have \(\tau_i\ge.77/R\) and
\[
                 W^2\ge\tau_i^2-(\tau_iR-.77)^2 .
\]
The right side is concave on \([.77/R,1]\) and its minimum is at least \(\min\{(.77/R)^2,1-(R-.77)^2\}>.09\), contradicting (4). There is an analogous right-extension assertion with \(D-x\) in place of x, obtained by reversing station order, swapping the omitted A and B ends, and reflecting x.

## 3. What can close across a central level?

Take a regular vertical line \(x=m\) with
\[
                       .77<m<D-.77
\]
crossing P just once, at a station s. Every earlier point of P has x below m and every later one above m. Both arcs of P to this crossing have length at most \(D-.77+E_P<1\) by (2). As usual regular lines avoid the finitely many vertex and endpoint values.

Use [Möbius order](mobius-order.md) through \(A(s)\), giving a rim interval \(A[i,j]\), \(i<s<j,\ j-i<L\). The projected points \(A(i),A(j)\) agree or lie in that order along a directed crease from \(A(k)\) to \(B(k)\) for \(j<k<i+L\). We show that **both ends must be in P**.

### Both ends outside

Suppose \(i<a,\ j>b\). Set \(d=j-L<i\), so both d and i are on the omitted interval. Write \(\lambda=|A(i)-B(d)|\). There is a passage from \(B(d)\) to \(A(i)\). For a directed link the intermediate crease \(k-L\) runs from the B side toward the A side, with the \(A(i)\) mark first and \(B(d)\) second. In the ordinary case use any station between d and i. Denote that intermediate station by z. The advanced lengths on B from d to z and A from z to i sum to \(g-l_i-q_d+p_z\), by the material longitudes in (3). They are at least \(r_z+\lambda\), by the two marked chord distances in the directed case and the triangle inequality in the ordinary case. Thus
\[
              D\le l_i+\lambda+q_d\le g+p_z-r_z<g ,
\]
contrary to (2).

### Only the left end outside

Suppose \(i<a,\ j\le b\). If \(i+L\le b\), then \(i+L>j>s\) and the point \(A(i)=B(i+L)\) belongs to the convex hull of the P suffix from s. In fact it is \(A(j)\) or lies between \(A(k)\) and \(A(j)\) with \(j<k<i+L\). Its own A mate is in this same suffix, of diameter below one. This is impossible.

Thus \(b-L<i<a\), so \(A(i)\) is on the left extension. In the ordinary case, or for a closing crease \(k\le b\), it belongs to the same suffix hull by the same argument, so it lies in H with \(A_x(i)>m\), violating (7).

It remains that \(k>b\). Write \(d=k-L\), so \(b-L<d<i\). In the direction from \(B(d)\) toward \(A(d)\) the closing crease contains \(A(i)\) then \(A(j)\). Put
\[
        A(i)=A(d)+t Q_d,\qquad A(j)=A(d)+t'Q_d,\qquad 0\le t'<t\le1 .
\]
The length from \(A(d)\) to \(A(i)\) bounds their distance, so
\[
               l_i+t r_d\le l_d=\tau_d(g+p_d).
\]
Also \(l_i+(t-t')r_d\ge |A(j)|>m\). In particular
\[
                    \tau_d\ge .77/2.502>.307 .
\]
If \(t\ge\tau_d\), the route from the origin to \(A(i)\) and back along the ruling to \(C_d\) gives
\[
            \tau_dR-E_C\le |C_d|\le l_i+(t-\tau_d)r_d
                \le\tau_d(g+p_d-r_d)<\tau_d g ,
\]
which contradicts \(R-g>.32\). Thus \(t<\tau_d\), and \(A(i)\) lies between \(A(j)\) and \(C_d\). In particular \(A(i)\in H\). By (7), \(A_x(i)<.77<A_x(j)\), so
\[
                A_x(i)\ge C_{d,x}\ge\tau_dR-E_C>.47 .
\]
But \(0<\tau_i<\tau_d\), and hence
\[
   Q_{i,x}=\frac{C_{i,x}-A_x(i)}{\tau_i}
          \le R-\frac{\tau_dR-E_C}{\tau_i}
          \le\frac{E_C}{\tau_d}<.10 .
\]
This contradicts (7). Reversing the physical arc and x coordinate gives the case where only the right end lies outside. The directed order reverses together with the transverse labeling of the closing crease: on the reversed lift the closing station is the old one shifted by one period. Thus all the remaining possibilities have \(a\le i<s<j\le b\).

## 4. Paying for all central levels

The endpoints now have \(A_x(i)<m<A_x(j)\), so an ordinary contact is impossible. For a closing crease \(j<k<i+L\), we cannot have \(k\le b\), since \(A(i)\) would then be between two points \(A(k),A(j)\) with x greater than m. Nor can \(k\ge a+L\), since \(A(j)\) would be between \(A(i),B(k)=A(k-L)\) with x below m. Therefore \(b<k<a+L\). The crease is on the omitted interval and directed from the B side toward the A side there. Its x component in that direction is positive. By (6),
\[
        A_x(j)-A_x(i)\le .57|A(j)-A(i)|
                        \le .57\,\operatorname{len} A[i,j].
\]
For a subinterval I of P let \(\mu(I)\) be its length minus its forward x displacement. This is a nonnegative additive measure with total \(E_P\). Thus
\[
                  A_x(j)-A_x(i)\le(.57/.43)\mu([i,j]).           \tag{8}
\]

The regular central levels with more than one crossing have measure at most \(E_P/2\), since all levels between zero and D have odd crossing count almost everywhere and the total x variation is at most S. The remaining regular levels have just one preimage in P. Cover these preimages by the open intervals \((i,j)\) supplied above. For a compact subset of those levels their preimage in P is compact, so a finite minimal subcover exists with multiplicity at most two as in [Möbius gate §2](mobius-gate.md). For every preimage covered by a selected interval its own level is strictly between the projected endpoint values of that interval by uniqueness of the crossing. Consequently (8) bounds the measure of the compact subset by \(2(.57/.43)E_P\). Exhaust the regular singleton levels by such compact subsets. One obtains
\[
           D-1.54\le \left(\tfrac12+2(.57/.43)\right)E_P
                         <.094 ,
\]
impossible since \(D>1.653\). This proves (1).

## 5. Improved constants by localizing the vertical displacement

Under the same hypotheses
\[
             \boxed{\quad\operatorname{diam}F(M)<D_L-.025.\quad}    \tag{9}
\]
Here is the modification of the preceding argument. Suppose \(D\ge D_L-.025\). The new constants are
\[
 D>1.641,\quad g<1.414,\quad R<1.732,\quad S<1.744,\quad
     E_P+E_C<.057,\quad W<.316,\quad R-g>.317 .
\]
In fact \(\sqrt{D^2-1}>.975p_L\) by squaring, whence
\(p_L-\sqrt{D^2-1}\le .05(1.25)/1.975<.03165\). Use the same estimates as in §1 including \(W^2\le1.744(.057)\). Replace the lower endpoint .77 of the central levels by
\[
                   m_0=D/2-.080>.740 .
\]
Thus \(m_0<m<D-m_0\) is an interval of length .160. Both parts of P at a singleton crossing still have length below one since \(D/2+.080+E_P<1\).

From (5) we retain
\[
       Q_{d,x}>.20-p_d,\qquad
       Q_{d,x}<0\ \Longrightarrow\
       \frac{|Q_{d,x}|}{r_d}<\kappa:=.53+1.35E_C<.607 .           \tag{10}
\]
For the second bound use \((1.1-.317+2E_C)/\sqrt{1+1.1^2}\). In particular if \(Q_{d,x}<0\), then \(|Q_{d,x}|/|Q_{d,y}|<.77\).

### A left-extension point with a controlled ordinate

The following two comparisons replace (7). Whenever \(Q_{i,x}\le.20\),
\[
            |Q_{i,y}|>.979,\qquad
            A_x(i)\le 2.13\,\tau_i |Q_{i,y}| .                  \tag{11}
\]
For \(Q_{i,x}<0\), \(|Q_{i,y}|^2\ge .96+.40p_i>1\) by (10). Use (3) and the same monotonicity as in (7) to obtain the ratio at most \(2.514/\sqrt{1.40}<2.13\). For \(0\le Q_{i,x}\le.20\) use \(A_x(i)\le\tau_i R\) and \(|Q_{i,y}|\ge\sqrt{.96}\).

Suppose now that \(A(i)\) lies either in the P hull or on the segment between a P point and a diagonal point \(C_d\) with \(\tau_d\ge\tau_i\). Then
\[
                              A_x(i)<m_0 .                       \tag{12}
\]
For \(Q_{i,x}\le .20\), apply (11) and \(W<.316\). For positive \(Q_{i,x}\), put \(\tau=\tau_i\). We have the localized bound
\[
     \tau^2 Q_{i,y}^2\le
       \left(\sqrt{SE_P/2}+\sqrt{2(1-\tau)RE_C}\right)^2
                    \le 2(1.744)(.057)(1.25-\tau).
\]
Indeed the absolute P ordinates are bounded by the first square root. The vertical variation on the part of C from fraction \(\tau\) to its terminal point is at most the second, since the integral of one minus forward x speed on that part is at most \(E_C\). Thus the displayed sum bounds the vertical separation from \(C_i\) to either the P hull or any such \(C_d\), and hence to their indicated convex combinations.

If \(A_x(i)\ge m_0\), then \(\tau\ge m_0/R\) and \(\tau^2 Q_{i,y}^2\ge \tau^2-(\tau R-m_0)^2\). The latter concave quadratic exceeds the displayed affine upper bound at both endpoints of \([m_0/R,1]\). At the first use \(m_0/R>.427\). At the second note that
\[
      R-m_0=R-D/2+.080\le (1.732+.057)/2+.080=.9745
\]
since \(R-D=E_C\). Here \(1-.9745^2>.050\), whereas \(1.744(.057)/2<.050\). This proves (12).

### Closing through an omitted crease

The exclusions in §3 up to the last indirect case are unchanged, using (12) for the suffix hull. In that last case the notations \(d<i,\ t'<t\) are the same, and \(\tau_d>.740/2.514>.294\). Again \(t<\tau_d\) since \(.294(.317)>.057\). Hence \(A(i)\) lies between \(A(j)\) and \(C_d\) and satisfies (12). Thus \(A_x(i)<m_0<A_x(j)\), giving
\[
      C_{d,x}\le A_x(i),\qquad Q_{d,x}<0,\qquad
             Q_{i,x}\le E_C/\tau_d<.20 .
\]
Put \(s_0=\tau_i\). From
\[
      2.514s_0\ge l_i\ge A_x(i)\ge\tau_dR-E_C>
                         .294(1.641)-.057>.425
\]
we have \(s_0>.169\). The ordinate of \(A(i)\) is **strictly between** the ordinates of \(C_i\) and \(A(j)\). Otherwise \(C_i,C_d\) would be on opposite sides in y of \(A(i)\), since \(A(i)\) is between \(C_d,A(j)\) and \(Q_{d,y}\ne0\). This would force
\[
    .96s_0^2\le |C_{i,y}-C_{d,y}|^2
       \le 2E_C R(\tau_d-s_0)
       \le .114(.783s_0+.057).
\]
Here the first inequality uses the squared bound in (11), the second is the vertical variation estimate on this piece of C, and the last uses
\(\tau_dR\le l_i+E_C\le s_0(g+p_i)+E_C\). The inequality fails at .169 and the left side grows faster thereafter.

Consequently (10) and (11) give
\[
 \begin{split}
       A_x(j)&\le A_x(i)+.77|A_y(j)-A_y(i)|\\
        &\le 2.13|A_y(i)-C_{i,y}|+.77|A_y(j)-A_y(i)|\\
        &\le2.13W<.740 ,
 \end{split}
\]
contrary to \(A_x(j)>m_0\). The right-end reversal is unchanged.

### Counting the remaining levels

As in §4, the central interval would satisfy
\[
             .160\le \left(\tfrac12+\frac{2\kappa}{1-\kappa}\right)E_P
                \le \left(\tfrac12+\frac{2\kappa}{1-\kappa}\right)(.057-E_C).
\]
The final expression decreases in \(E_C\). Indeed the derivative of its first factor is at most \(2.70/(1-.607)^2<18\), while the factor itself exceeds 2.75. At \(E_C=0\) the expression is below .158, proving (9).

## 6. A stronger interval-cover estimate

In the count in §4 suppose more generally the diameter of the central level interval is V, and each regular singleton level has a containing return interval with x displacement at most \(\kappa\) times the **Euclidean chord** of that interval. Assume \(.53\le\kappa\le.622\). Then
\[
         V\le\rho E_P,\qquad \rho=1.64+10(\kappa-.53).            \tag{13}
\]
As in §4, first take a compact set of singleton levels and a minimal finite subcover of their preimages. Let J be the union of these intervals. On each connected component of J the end abscissa exceeds the start abscissa, since the component contains a singleton and the crossing is from left to right. Thus every regular level attained on J has a forward crossing there, including any level outside the range of the two terminal values. Indeed a lone backward crossing would force the opposite endpoint order. Omit the finitely many endpoint levels of the selected intervals. The central regular levels not attained on J are either omitted singletons or have at least one backward crossing off J. Consequently after adding the measure of the omitted singletons, an upper bound for V is
\[
               \int_J (x')_+\,ds+\tfrac12\int_{P\setminus J}(1-x')\,ds ,
\]
where s now denotes rim arclength. The second term is valid since \(({-x'})_+\le(1-x')/2\).

Put \(c=\kappa/\sqrt{1-\kappa^2}\). For each selected interval choose \(\sigma_i=\pm1\) with \(\Delta x_i\le c\sigma_i\Delta y_i\), which is precisely the chord condition with sign chosen by its y displacement. At an interior point of J off the selected endpoints let w be the multiplicity, either 1 or 2, and g the sum of the corresponding signs. Then
\[
                    \int_J(w x'-c g y')\,ds\le0 .
\]
Take \(\mu=\rho(1-\kappa^2)\). For each unit tangent vector \((x',y')\) we have
\[
       (x')_+\ \le\ \rho(1-x')+\mu(w x'-c g y').
\]
To see this, it is enough that for \(d=0,1\) and \(w=1,2\) the vector
\((d+\rho-\mu w,\mu c w)\) have length at most \(\rho\), since \(|g|\le w\). For \(d=0\) the squared norms are \(\rho^2\kappa^2,\rho^2\). For \(d=1\) the two required comparisons reduce to
\[
       (1-\kappa^2)\rho^2-2\kappa^2\rho-1\ge0,\qquad
                       2\rho(1-2\kappa^2)\ge1 .
\]
The first left side is positive at .53 and has derivative
\(\rho[20(1-\kappa^2)-2\kappa\rho-4\kappa]-20\kappa^2>0\), using \(1.64\le\rho\le2.56\). The second left side is concave and exceeds one at both endpoints. Integrate and exhaust the singleton levels to get (13).

## 7. Diameter gap .030

For \(3\le L\le3.1\), the stronger conclusion is
\[
                    \boxed{\quad D<D_L-.030 .\quad}              \tag{14}
\]
Here are the replacement constants in §5 and the one refinement of the mixed-link comparison. If \(D\ge D_L-.030\), then
\[
 D>1.636,\quad g<1.419,\quad R<1.737,\quad S<1.750,\quad
 E_P+E_C<.0681,\quad W<.346,\quad R-g>.316 .
\]
Use \(\sqrt{D^2-1}>.97p_L\) by squaring and \(p_L-\sqrt{D^2-1}\le.06(1.25)/1.97<.0381\). Take \(m_0=D/2-.057>.761\); both P lengths to a singleton are below \(D/2+.057+.0681<1\).

The replacement for (10) is \(Q_{d,x}>.179-p_d\) and
\[
       |Q_{d,x}|/r_d<\kappa=.53+1.35E_C<.622
                 \quad\text{if }Q_{d,x}<0.
\]
In that case \(|Q_{d,x}|/|Q_{d,y}|<.80\). In (11) take the threshold \(Q_{i,x}\le.23\), the squared lower bound \(Q_{i,y}^2>.947\), and the factor 2.17. For negative horizontal component use
\[
          (g+p_i)/|Q_{i,y}|\le
              2.519/\sqrt{1+.358(1.1)-.179^2}<2.17 .
\]
The monotonicity check is the same as in (7). Thus \(A_x(i)\le2.17W<.761\) when the point is in H and the component is below the threshold.

For (12), the new affine upper bound is \(2(1.750)(.0681)(1.25-\tau)\). At the first comparison endpoint use \(m_0/R\ge(D/2-.057)/(D+.0681)>.446\). The squared lower bound exceeds \(.446^2\) and the affine bound is below .192. At the second use \(R-m_0\le(1.737+.0681)/2+.057<.960\), with \(1-.960^2>.078\) and affine bound below .060.

In the last mixed case \(\tau_d>.761/2.519>.302\), still giving \(t<\tau_d\). Also \(Q_{i,x}\le E_C/\tau_d<.23\), and \(2.519s_0\ge\tau_dR-E_C>.302(1.636)-.0681>.425\), so \(s_0>.168\). In the opposite-side contradiction retain the squared deficit in the vertical estimate. With \(h=R(\tau_d-s_0)\), the deficit e on that diagonal piece satisfies \(0\le e\le E_C\). Its vertical displacement squared is at most \(2he-e^2\). Moreover
\[
     h\le s_0(g+p_i-R)+E_C\le.784s_0+E_C .
\]
Consequently the opposite-side case would require
\[
      .947s_0^2\le 2(.784s_0+E_C)e-e^2
                    \le2(.784s_0)(.0681)+.0681^2 ,
\]
which fails at .168 and thereafter by the derivative comparison. The last step maximizes the quadratic in e up to \(E_C\). Thus the vertical order holds and \(A_x(j)\le2.17W<.761\), impossible.

The remaining intervals meet the chord hypothesis of §6 by (10) with its new constants. Thus
\[
           .114\le(1.64+13.5E_C)E_P
                   \le(1.64+13.5E_C)(.0681-E_C)<.112 .
\]
The last quadratic decreases from zero argument. This proves (14).

## 8. A diameter gap at the new length scale

For the same strict nontrivial Möbius model the following implication holds.
\[
   \boxed{ \quad 3.23\le L\le3.30\quad\Longrightarrow\quad
                   \operatorname{diam} F(M)<D_L-.023 .\quad}             \tag{15}
\]
This section replaces the constants in §§1–6, retaining the more accurate vertical order test of §7. Assume \(D\ge D_L-.023\) and put \(z=D_L-D\). Then
\[
\begin{gathered}
 D>1.746,\quad D_L<1.802,\quad g<1.522,\quad R<1.821,\quad S<1.830,\\
 E_P+E_C<.0512,\qquad E_C\le1.837 z<.0423,\qquad W<.307,\qquad R-g>.299 .
\end{gathered}                                                        \tag{16}
\]
Indeed \(p_L>1.460,\ D_L/p_L<1.213,\ g\le p_L+z\) and
\[
  g\ge\sqrt{D^2-1}>.98p_L,\qquad
  p_L-\sqrt{D^2-1}\le .046(1.213)/1.98<.0282 .
\]
For the first square-root comparison use \((1-.98^2)1.460^2>.046(1.802)\). The function \(\sqrt{1+g^2}\) has derivative below .837 up to 1.522, giving the bounds on R and \(E_C\) from \(D_L=\sqrt{1+p_L^2}\), with \(D_L\le(3.30+1/3.30)/2\). For the total deficit maximize \(L-g+\sqrt{1+g^2}-2D\) at \(g=\sqrt{D^2-1}\). Now \(W^2\le1.830(.0512)\) and \(R-g=1/(R+g)\). The shear bound \(|p|\le L-2\le1.30\) is strictly below g.

Take \(m_0=D/2-.054>.818\). At a regular singleton crossing of \(m_0<m<D-m_0\) both subarc lengths in P are below one, since
\[
       D/2+.054+E_P\le D_L/2+z/2+.054+.0282<1 .
\]
The replacements for (10) are
\[
 Q_{d,x}>.20-p_d,\qquad
 \frac{|Q_{d,x}|}{r_d}<\kappa=.611+1.22 E_C<.663
                      \quad\text{if }Q_{d,x}<0.
\]
Indeed (5) and the increasing ratio in p give the second bound using
\((1.30-.299+2E_C)/\sqrt{1+1.30^2}\). Thus in the negative case
\(|Q_{d,x}|/|Q_{d,y}|<.89\). For (11) use \(Q_{i,x}\le .20\) as before, giving
\[
       Q_{i,y}^2\ge .96,\qquad A_x(i)\le2.33\,\tau_i |Q_{i,y}|.
\]
For a negative x component the factor is at most
\((1.522+1.30)/\sqrt{.96+.40(1.30)}<2.33\) by monotonicity in p. For a nonnegative component it is at most \(1.821/\sqrt{.96}\).

To verify (12) when \(Q_{i,x}\le.20\), use \(2.33 W<.818\). For a positive component with \(A_x(i)\ge m_0\), write \(\tau=\tau_i\). As in §5 one needs
\[
 \tau^2-(\tau R-m_0)^2
  \le\left(\sqrt{S E_P/2}+\sqrt{2(1-\tau) R E_C}\right)^2
  \le 1.647(.0512-E_C)+4.5(1-\tau)(1.821) E_C.                     \tag{17}
\]
The last inequality uses \((a+b)^2\le1.8a^2+2.25b^2\). The concave left side exceeds the affine right side at both endpoints of \([m_0/R,1]\). At the first endpoint
\[
      m_0/R\ge\frac{D/2-.054}{D+.0423}>.457 .
\]
The right side is below .204, substituting \(1-\tau\le.543\) and \(E_C\le.0423\) in the resulting increasing affine expression. At the other endpoint
\[
    R-m_0\le .955+E_C-z/2\le .955+.728 E_C .
\]
The concave quadratic \(1-(.955+.728E_C)^2-1.647(.0512-E_C)\) is positive at 0 and .0423. This proves (12).

The cases in §3 now carry through until the last indirect comparison of §5. There \(\tau_d>.818/2.822>.289\), so \(\tau_d(R-g)>E_C\) and \(t<\tau_d\) as before. Thus \(A(i)\) lies between \(A(j)\) and \(C_d\), giving \(A_x(i)<m_0<A_x(j)\) by (12) and \(Q_{d,x}<0,\ Q_{i,x}\le E_C/\tau_d<.20\). Write \(s_0=\tau_i\). Then
\[
     2.822s_0\ge\tau_d R-E_C>.289(1.746)-.0423,\qquad s_0>.163 .
\]
Failure of the vertical order as in §7 would give
\[
   .96s_0^2\le2(1.001s_0)(.0423)+.0423^2 ,
\]
since \(g+p_i-R\le1.30-.299\). This fails at .163 and the left side has larger derivative thereafter. Hence \(A_x(j)\le2.33W<.818\), impossible. This and the reversed comparison leave only the directed closures wholly on P treated in §4.

Finally apply the proof of §6 with
\[
                       \rho=2.04+55 E_C .
\]
It suffices to check the same two scalar inequalities there, with the new \(\kappa\). The first left side, \((1-\kappa^2)\rho^2-2\kappa^2\rho-1\), is positive at \(E_C=0\). Its derivative is positive throughout by
\[
       110\big[(1-.663^2)2.04-.663^2\big]
                 -2(1.22)(.663)(4.37)(4.37+2)>0 .
\]
The second left side \(2\rho(1-2\kappa^2)\) is concave and exceeds one at both 0 and .0423. Consequently
\[
       .108\le \rho E_P\le(2.04+55E_C)(.0512-E_C)
           \le\frac{(2.04+55\cdot.0512)^2}{220}<.108 .
\]
This contradiction proves (15).

## 9. Improved enclosing radius

In the range of (15), put
\[
 M=D_L-.023,\qquad P'=\sqrt{M^2-1},\qquad q=L-2P' .
\]
The enclosing radius is at most
\[
                     \mathcal R=\frac{M^2}{\sqrt{4M^2-1-q^2}}.   \tag{18}
\]
Indeed the argument of [radial floor §1](radial-floor.md) now uses the cap \(P'\) instead of \(p_L\) and the extremal triple \((P',P',q)\). Here \(0<q<P'\) since \(P'<p_L\) and \(P'>.98p_L>1.43\). The comparison triangle has sides \(M,M,\sqrt{1+q^2}\) and is acute, since its third side is smaller than M. Its circumradius is (18) by its altitude, so the sum of the three arcsines at that radius is exactly \(\pi\), and is strictly smaller at any larger radius. The two-point support case is automatic.

# Geometry and audit of the two angular orders

I checked polar order §§1–3. The collar formula is a continuous family of decreasing homeomorphisms with continuous inverse. On each radial segment the distance from every supporting line of the convex quadrilateral is bounded below by a positive multiple of the distance in y from its gate end, by linear interpolation to the strict interior point O. This supplies the needed uniform room for the small rank perturbations. In the proof with two arms the two cross-arrows of a hypothetical cycle have forced opposite classes. The exchange of arms takes \((i,j,k,l)\) to \((k,l,i,j)\), preserving both required arm inequalities. The disjoint directed pair follows. I find no gap.

The rest of this note derives necessary conditions on the four gates. Use the occupied-center hypotheses at \(L\le3.30\), and write \(R<.983\) for an enclosing radius about O. The notation here is local. Set \(J(x,y)=(-y,x)\) and \(e(t)=(\cos t,\sin t)\). Use the same lift of \(\theta=\arg Q\) on the whole annulus, with \(Q=B-A\) and \(r=|Q|\).

## 1. The four inward tips

In a common traversal name the positive arrow \(i\to j\) and negative arrow \(k\to l\). Their order is \(i,j,k,l\). The four tips
\[
                  A_i,\quad B_j,\quad A_k,\quad B_l
\]
are strictly upper, upper, lower, lower, respectively, for **every** axis in the open dual sector. Indeed a separated pair in either clipped list must already be separated before clipping, since the full intervals each meet the open clipping interval. Its two facing endpoints are necessarily in the open clipping interval. In particular the choice of the two arrows and their ordering are unaffected by changing the axis, provided the origin is unchanged.

Denote the lengths of the four tips from O by \(a_i,a_j,a_k,a_l\). There are four angles \(\delta_u\in(\arccos R,\pi/2)\) with
\[
\begin{aligned}
 A_i &= a_i J e(\nu_i), & \nu_i &= \theta_i+\delta_i,\\
 B_j &= a_j J e(\nu_j), & \nu_j &= \theta_j-\delta_j,\\
 A_k &=-a_k J e(\nu_k), & \nu_k &= \theta_k-\delta_k,\\
 B_l &=-a_l J e(\nu_l), & \nu_l &= \theta_l+\delta_l .
\end{aligned}
\]
The origin is O throughout. The angular orders say
\[
       \theta_i<\nu_i\le\nu_j<\theta_j,\qquad
       \theta_l<\nu_l\le\nu_k<\theta_k.                         \tag{1}
\]
In particular the two intervals of possible separating normals are
\([\,\nu_i,\nu_j\,]\) and \([\,\nu_l,\nu_k\,]\). Write
\[
                q_u=a_u\sin\delta_u,\qquad f_u=a_u\cos\delta_u .
\]
They are the foot distance measured from the inward tip and the perpendicular distance to the gate. The other tip has distance \(\sqrt{(r_u-q_u)^2+f_u^2}\) from O. Thus
\[
 0<q_u<r_u,\qquad
 \max(q_u,r_u-q_u)^2+f_u^2\le R^2,\qquad
 a_u<2\sin\delta_u.                                            \tag{2}
\]
For the last inequality expand \(r_u^2+a_u^2-2r_u a_u\sin\delta_u\le R^2\) at \(r_u=1\), using \(a_u<1\) for monotonicity on \(r_u\ge1\).

## 2. Two aggregate prices and the separate rim tests

Choose any rotated coordinate frame with first axis of angle z. This calculation does not require that z belong to the dual sector. Define
\[
 x_i=z-\theta_i,\quad x_j=\theta_j-z,\quad
 x_k=\theta_k-z,\quad x_l=z-\theta_l,\quad w_u=x_u-\delta_u .
\]
Write \(C_u=r_u\cos x_u,\ S_u=r_u\sin x_u,\ h_u=a_u\sin w_u,\ v_u=a_u\cos w_u\).
The four inward tips in this frame are
\[
 (h_i,v_i),\quad(-h_j,v_j),\quad(h_k,-v_k),\quad(-h_l,-v_l).
\]
The other endpoints are obtained by adding or subtracting \(Q_u\), whose second components in order are \(-S_i,S_j,S_k,-S_l\).
Define
\[
                 X=\sum_u(C_u+2h_u),\quad S=\sum_u S_u,\quad D=\sum_u v_u .
\]
With \(\ell_{uv}\) the core length of a successive arc, put
\(P=\ell_{ij}+\ell_{kl},\ H=\ell_{jk}+\ell_{li}\). Then
\[
              2P\ge\sqrt{X^2+S^2},\qquad
              2H\ge\sqrt{X^2+(S-2D)^2}.                          \tag{3}
\]
Here are the full separate vectors before summation. The entries are the respective rim chords, oriented or reflected independently to preserve their norms.

| Arc | A | B |
|---|---|---|
| \(ij\) | \((C_j+h_i+h_j,S_j+v_i-v_j)\) | \((C_i+h_i+h_j,S_i-v_i+v_j)\) |
| \(kl\) | \((C_l+h_k+h_l,S_l+v_k-v_l)\) | \((C_k+h_k+h_l,S_k-v_k+v_l)\) |
| \(jk\) | \((C_j+h_j+h_k,S_j-v_j-v_k)\) | \((C_k+h_j+h_k,S_k-v_j-v_k)\) |
| \(li\) | \((C_l+h_l+h_i,S_l-v_l-v_i)\) | \((C_i+h_l+h_i,S_i-v_l-v_i)\) |

Each row has sum of norms at most \(2\ell_{uv}\). Each column has sum of norms at most L. Summing the vectors of the first two rows, then the last two, gives (3). For a fixed oriented development with \(p_u\) the B longitude minus the A longitude, the individual row bounds on the respective norms are \(\ell_{uv}\mp (p_v-p_u)/2\) in columns A and B. Also \(P\) is bounded below by the sum of both open-span costs from (1).

If the two normal intervals in (1) meet, any z in their intersection gives \(w_u\ge0\) for all u and thus \(h_u\ge0\). In general choose \(m\in[\nu_i,\nu_j],m'\in[\nu_l,\nu_k]\). If necessary exchange rims and reverse the horizontal coordinate, reversing both arrows and the traversal, so that \(m\le m'\). With \(z=(m+m')/2,\ d=(m'-m)/2\), we get
\[
             w_i,w_k\ge d,\qquad w_j,w_l\ge-d.
\]
The formulas in (3) retain the signed trigonometric terms, without an acuteness assumption.

## 3. The two independent nonintersection tests

For \(m\le m'\) as above write \(\Delta=\theta_k-\theta_i\). Then
\(\delta_i+\delta_k\le\Delta<\pi\). In particular the two whole supporting lines are nonparallel. Put
\[
\begin{aligned}
 U &= a_i\cos(\Delta-\delta_i)+a_k\cos\delta_k
    =q_i\sin\Delta+f_i\cos\Delta+f_k,\\
 V &= a_k\cos(\Delta-\delta_k)+a_i\cos\delta_i
    =q_k\sin\Delta+f_k\cos\Delta+f_i.
\end{aligned}
\]
The two supporting lines intersect at distances
\(U/\sin\Delta,\ V/\sin\Delta\) measured in the directed unit directions from \(A_i,A_k\). Indeed take determinants with \(e(\theta_k)\) and \(e(\theta_i)\) in the equation for the intersection. Thus the disjoint closed actual creases imply
\[
         U<0\quad\text{or}\quad U>r_i\sin\Delta\quad\text{or}\quad
         V<0\quad\text{or}\quad V>r_k\sin\Delta.                \tag{4}
\]
For the first alternative one necessarily has
\[
      \Delta>\pi/2+\delta_i,\qquad
      f_k<1-\sin\Delta,\qquad f_k<f_i .
\]
Indeed \(f_k<-a_i\cos(\Delta-\delta_i)<2\sin\delta_i\,\sin(\Delta-\pi/2-\delta_i)\le1-\sin\Delta\) by (2) and the product identity. The \(f_i\) estimate follows directly from the second expression for U. For the second alternative,
\[
          a_i+a_k>\frac{r_i\sin\Delta}{\cos\delta_k},
\]
since \(\cos(\Delta-\delta_i)\le\cos\delta_k\). Exchange i and k for the other two cases.

Apply the supporting-line test to the other pair by replacing \((i,k)\) by \((j,l)\) and \(\Delta\) by \(\theta_j-\theta_l\). This is reflection in a vertical line and exchange of rim labels. For positive \(\Delta\) the same formulas for U,V and test (4) hold, even without \(\Delta\ge\delta_j+\delta_l\). If \(\Delta<0\), the two excluded closed intervals for U,V have endpoints 0 and \(r_u\sin\Delta\) in reverse order. The lower bound on \(a_i+a_k\) from the second alternative used the extra hypothesis \(\Delta\ge\delta_i+\delta_k\). At a parallel pair the distance formulas dividing by the sine should be omitted.

For example, when the four \(\nu_u\) are equal and all the \(\delta_u\) equal a common t, take z to be that common normal. Nonintersection gives
\[
       a_i+a_k>2\sin t,\qquad a_j+a_l>2\sin t .
\]
More exactly the right sides can be multiplied by \(\min(r_i,r_k)\) and \(\min(r_j,r_l)\) respectively. The table alone gives \(P\ge2\), by either row with \(h=0\) and all angles t. The conclusion \(H\ge2\) requires attention to the radii. For instance if they are all one common r, then the sharper tests give \(D>4r\sin t=S\), so (3) gives \(H>2r\) and \(L>4r\). This verifies the symmetric case only. The asymmetric alternatives in (4), particularly an intersection behind a gate, remain open.

# A transformed ruling curve for separated gates

Original approach, using the width-one folded equations and the [balanced pose](../angle/balanced.md). The formula applies to any open chain including auxiliary endpoints. Neither winding nor projected nonintersection of the transformed gates is assumed.

## 1. Transformation and length

Let n be a fixed unit direction and use coordinates with n first. Along a closed or open interval orient station so the centerline x advances from high to low in this coordinate. Write \(Q=B-A,\ p\) for the shear from A to B, \(e=x'\), and let \(0\le u<1,\ k=\sqrt{1-u^2}\). Define a planar path Z and a scalar h by
\[
               Z=(Q_x+up,k Q_y),\qquad h=p+u Q_x .
\]
Then
\[
 \begin{split}
        |Z|^2&=k^2+h^2,\\
        |Z'|&=|p'|(1+u e_x)\le2(1+u e_x).
 \end{split}                                                        \tag{1}
\]
These follow from \(|Q|^2=1+p^2,\ Q'=p'e,\ |e|=1,\ |p'|\le2\). Thus Z lies outside the open disk of radius k. For each planar gate angle relative to n chosen continuously along the interval, a visit to angle 0 forces Z to reach the positive horizontal ray, at abscissa at least k. In fact the whole argument lift of Z is homotopic to the Q angle by varying u from zero. Each moving straight piece of Z lies on a line tangent to that disk, since its squared distance is \(k^2+h^2\) with h affine of speed \(|Z'|\).

Suppose the first gate lies wholly above the line \(n\cdot X=0\), and the last wholly below. Let \(b_i\ge0\) be the nearest depth at each of these two gates, let \(\ell\) be core length and write \(Q_i=r_i(\cos\theta_i,\sin\theta_i)\). Integrating (1) gives
\[
          2\ell\ \ge\ \operatorname{len} Z
                   +u\sum_i(r_i|\cos\theta_i|+2 b_i).               \tag{2}
\]
On reversing station the shear changes sign. No endpoint station or panel speed enters this inequality beyond the chosen stationary data.

## 2. An angular charge for each endpoint

Suppose the inclination visits zero on the arc. Split Z there. At each endpoint let \(a=|\theta|\in[0,\pi]\), \(c=\cos a,\ s=\sin a,\ 0\le\beta\le\pi/2\). Define
\[
 z=\sin\beta,\qquad H=u|c|-zc+k\cos\beta\,s,\qquad
 F(a;u,\beta)=k\beta+\sqrt{H^2-u^2z^2}.                         \tag{3}
\]
Use independent \(\beta_i\) with a common u at the two endpoints whenever
\[
           H\ge uz,\qquad k s\cos\beta\ge(c+u)z .                 \tag{4}
\]
Then
\[
           \boxed{2\ell\ge 2u(b_1+b_2)+
              F(a_1;u,\beta_1)+F(a_2;u,\beta_2).}               \tag{5}
\]

Reflect the second coordinate separately on each piece from the positive ray to its endpoint so that \(Q_y\ge0\) there. The endpoint of Z lies at angular distance at least \(\beta\) from the positive ray by
\[
 Z_y\cos\beta-Z_x\sin\beta
       =r(k s\cos\beta-cz)-u p z\ \ge\ u z(r-p)\ \ge\ 0 .
\]
If \(\beta>0\), take the first point at angular distance \(\beta\), either above or below. The cost to this point is at least \(k\beta\) by the radial bound. Its dot product with \((-z,\cos\beta)\) is zero on the upper ray, and nonpositive on the lower. Projecting the remaining path therefore costs at least the endpoint dot product just displayed. For \(\beta=0\) use projection directly. After adding the endpoint height in (2) the cost is at least \(k\beta+H\sqrt{1+p^2}-uzp\), bounded below by (3). This proves (5). If only the first condition of (4) holds, replace \(k\beta\) by \(kz\) using the whole path projection from an abscissa at least k.

For acute equal absolute inclinations a of opposite signs and \(a>\pi/4\), this strictly improves the elementary two-rim bound \(2\ell\ge2\) even without using positive depths. Take \(u=\cos a,\ k=\sin a\). Then \(F(a;u,0)=1\) and \(F_\beta(a;u,0)=\sin a-\cos a>0\), with room in (4).

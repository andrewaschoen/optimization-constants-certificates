# Sharp winding cost when the signed crease angles are nonnegative

This is a geometric companion to the independent corrected-center estimate. It uses only disjointness of a crease and the crease two steps later. The extra sign condition is important. Ruling winding is not knot type.

For a width-one strip, write its directed ruling as \(Q=r e\), \(r=\sqrt{1+p^2}\), where \(p\) is the top endpoint's longitudinal coordinate minus the bottom's. Let \(J\) be counterclockwise rotation by a right angle. The outgoing velocity on panel \(i\) is \((p e+\sigma_i Je)/r\) with \(\sigma_i\in\{1,-1\}\) constant on the panel. It changes sign across each crease in the sense that \(\sigma_{i+1}=-\sigma_i\). At gate \(i\) set
\[
 z_i=-\sigma_i\arctan p_i,\qquad b_i=\tan z_i.
\]
These are unchanged on reversing the transverse label. They are periodic on both types of strip. Reflecting the planar image negates all \(z_i\). With \(\theta\) the lifted angle of \(e\), linear interpolation of \(p\) on a panel gives
\[
 \theta_{i+1}-\theta_i=z_i+z_{i+1},\qquad
 m\pi=2\sum_i z_i,\qquad
 L=\sum_i b_i+\sum_i D_i .
\]
Here \(m\) is the signed winding on the line circle. The last identity uses the signed side difference: the two rim lengths in panel \(i\) are \(D_i,D_i+b_i+b_{i+1}\); both are nonnegative. Under the hypothesis below \(D_i\) is the shorter.

**Theorem.** If \(z_i\ge0\) at every crease, then \(L\ge\sqrt3\,m\). The inequality is strict for a strict finite ribbon. The same result with \(|m|\) holds if every \(z_i\le0\). Three equal equilateral triangles with unit altitude and repeated traversals give equality with endpoint contacts, with the usual requirement that the gates two apart do not cross in their relative interiors. In particular the nine-fold rotated trefoil construction is sharp at \(3\sqrt3\) under the nonnegative-angle and winding-three restrictions. This statement does not force those restrictions for a general Möbius trefoil.

## Two adjacent panels

Take a gate with \(0<p=b_i<q=1/\sqrt3\). Write \(a=b_{i-1}\), \(b=b_{i+1}\), \(A=a+p\), \(B=p+b\), \(X=D_{i-1}\), \(Y=D_i\). Put \(z=z_i\), \(u=z_{i-1}+z,\ v=z+z_{i+1}\), \(R=\sec z\), \(g=\cos z\). The gate is horizontal from \((0,0)\) to \((R,0)\), after choosing the transverse label to give \(\sigma_i=+1\). The two velocities at it are \((-\sin z,-g)\) and \((-\sin z,g)\). The previous and following gates are directed at angles \(-u,v\) respectively. The previous one runs between heights \(gX\) and \(g(X+A)\), its lower endpoint adjacent to the right endpoint of the horizontal gate. The following one runs between \(gY\) and \(g(Y+B)\), its lower endpoint adjacent to the left endpoint. The two supporting lines at height \(y\) have abscissas
\[
 R(1+X/A)-y\cot u,\qquad -RY/B+y\cot v .
\]
Indeed \(g(\tan z+\cot u)=R/A\), with the analogous formula on the right.

Set \(k=\sin 2z=2p/(1+p^2)\). We claim
\[
             X+Y\ \ge\ \max\{0,\min(A,B)-kAB\}.              \tag{1}
\]
If either \(kA\) or \(kB\) is at least one this is immediate. Otherwise \(u,v<\pi/2\), since \(\cot u=(1+p^2)/A-p>p\), and likewise for \(v\). At their intersection the common height is
\[
             y/g=\frac{1+X/A+Y/B}{1/A+1/B-k}.
\]
The preceding and following gates cannot cross in both relative interiors. If \(y/g\ge X+A\), multiplication gives \(Y\ge(1-kB)(A+X)\), which implies (1). If \(y/g\ge Y+B\), interchange the labels. If \(y/g\le X\), then \(B+Y\le X(1-kB)\), so \(X\ge B\). The case \(y/g\le Y\) is symmetric. This proves (1). For one or two gates the nonnegative-angle hypothesis with nonzero winding cannot arise in a closed strip with positive panel lengths, since two opposite core edges have perpendicular gates and zero tilts.

## Summation

Set \(c=2\sqrt3/\pi,\ s(x)=x-c\arctan x,\ \lambda=1-3c/4\), so \(s(0)=s(q)=0,\ s'(q)=\lambda\in(0,0.174)\). The function \(s\) is convex on the nonnegative axis. For \(0<p<q\) write \(d(p)=-s(p)>0\). We have \(d(p)\le\min((c-1)p,\lambda(q-p))\) and \(s(x)\ge\lambda(x-q)\) for \(x\ge q\).

Write \(B_*=\max(a,b)\). By (1) and \(\min(A,B)\ge p\),
\[
 X+Y\ge p[1-k(p+B_*)]_+.
\]
We will show
\[
        2d(p)\ \le\ X+Y+\lambda(B_*-q)_+.                    \tag{2}
\]
As a function of \(B_*\ge0\) the proposed right side, with \(X+Y\) replaced by its lower bound, has its minimum at \(q\) or \(b_0=1/k-p=(1-p^2)/(2p)>q\). At \(b_0\) the value is at least \(2\lambda(q-p)\), because \(b_0+2p=(1+3p^2)/(2p)\ge\sqrt3=3q\). At \(q\) the value is
\[
 p\frac{1-p^2-2pq}{1+p^2}
   =(q-p)\frac{p(p+3q)}{1+p^2}.
\]
For \(p\le1/5\) the fraction multiplying \(p\) on the left exceeds \(0.69>2(c-1)\). For \(p\ge1/5\) the fraction multiplying \(q-p\) on the right is increasing up to \(q\) and is larger than \(0.37>2\lambda\) already at \(1/5\). These rational comparisons use \(1.732<\sqrt3<1.733\) and \(3.1415<\pi<3.1416\). This proves (2).

Sum (2) over all deficient indices \(0<b_i<q\). Each \(D_j\) can occur at most twice. A surplus at \(b_j>q\) can be charged by at most two neighbors, each using at most \(\lambda(b_j-q)\le s(b_j)\). Dividing by two gives
\[
       \sum_i D_i+\sum_i s(b_i)\ \ge\ 0,\qquad
       L\ \ge\ c\sum_i z_i=\sqrt3\,m .
\]
For \(0<p<q\) both endpoint tests for (2) are strict (the arithmetic-geometric mean inequality is strict at \(p\ne q\)). In the absence of any deficient gate, positive side lengths give strictness directly. In equality all \(D_i=0\) and every \(b_i\) is \(0\) or \(q\). A zero next to a \(q\) would make a zero-angle gate at a reversal, a case to check separately if classifying equality with extra zero panels. No uniqueness is needed for the numerical result.

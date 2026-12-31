# Sharp angular cost of the oblique variation inequality

For every \(3+\sqrt5/3\le T\le4\), put
\[
 H=\pi/2,\qquad \rho=T/4,\qquad
 A=\arccos\frac{1+\rho}{2},\quad B=\arccos\frac{3\rho-1}{2}.
\]
Then
\[
 \boxed{\displaystyle
 L\ge T\pi/4+2(\sin A-A\cos A+\sin B-B\cos B).}                 \tag{1}
\]
Only the lower estimate is needed here.

Write \(t(\theta)\) for half the variation of the projected rim in unit direction \(\theta\). We use only its support-function property, its period \(\pi\), and
\[
 \max(t(\theta),t(\phi))\ge2|\sin(\theta-\phi)|,\qquad
 S(\theta)=t(\theta)+t(\theta+H)\ge T,\qquad
 \int_0^H S=2L .                                                \tag{2}
\]
Indeed t is a sum of absolute linear projections. The set \(D=\{S\ge4\}\) on the circle of circumference H is nonempty by an equal orthogonal pair and (2). For \(T=4\), (1) follows by integration and \(t=2\) gives scalar equality. Henceforth suppose \(T<4\).

## 1. Concentrating the large sums

Set \(\alpha=\arccos\rho\) and \(L_0=TH/2+4\sin\alpha-T\alpha\). We may suppose \(L<L_0+.38A^3\), since the answer in (1) is smaller than this cutoff, as checked in §3. We claim D lies in a closed arc of length strictly less than A. We use
\[
 0<A<.254,\qquad 3.97 A^2< 4-T=8(1-\cos A)\le4 A^2,
 \qquad \sin\alpha=2\sqrt{\cos A(1-\cos A)}>1.38 A ,
\]
directly from the cosine series and \(\rho=2\cos A-1\).

First \(\max S<4\sec(.38 A)\). Otherwise the symmetric cosine envelope about a maximum, integrated up to \(\alpha\) and using T outside, gives
\[
       L\ge L_0+4(\sec(.38 A)-1)\sin\alpha
          \ge L_0+2(.38 A)^2\sin\alpha>L_0+.38 A^3 .
\]
Here \(\sec x\ge1+x^2/2\) follows by twice integrating \(\sec''x\ge1\). Every angle of D has a supporting vector of S of length at least four and direction within \(.38A\) of that angle. In detail, choose a linear form attaining S there. Its coefficient vector has length at most \(\max S\), and S majorizes the projection of that vector in every direction.

If two angles in D are at circular distance at least A, their supporting vectors have angular distance \(d\ge A-2(.38A)=.24A\) modulo H, with \(d\le H/2\). Thus S majorizes \(4\cos s\) for s the distance to the nearer vector direction modulo H. In the longer complementary arc of these two directions, each half has length at least \(H/4>\alpha\). In the shorter arc each half has length at least \(.12 A\). Integrating above T gives
\[
    L\ge L_0+4\sin(.12 A)-.12 A T>L_0+.38 A^3 ,
\]
using \(\sin x\ge x-x^3/6\). This is impossible. Since \(3A<H\), the pairwise distance bound puts D in one arc of length less than A. Indeed lift the compact set D within A on either side of a fixed member, then the two extremes must be within A of each other on this lift.

## 2. Balance the oblique pair before integrating

Choose the containing arc \([a,b]\) with endpoints in D. On \((b,a+H)\) one orthogonal variation is below two and the other is at least two, by \(S<4\) and (2). By continuity their order is fixed. Changing the lift by H if needed, take \(t\ge2\) and \(t(\cdot+H)<2\) there.

Use parameters \(0<u<.05,\ z<.36,\ z-2u\ge A\), and put \(w=z-u,\ v=z+u\). There is a c in \([a-u,b+u]\) with
\[
                  t(c-u)=t(c+H+u)\ge2\cos(2u).
\]
Indeed at \(c=a-u\) the first value is below two and the second at least two, by the order on the complementary arc and its one-sided limits. At \(c=b+u\) the reverse holds. Apply continuity, then (2).

Define \(X(s)=(t(c-s)+t(c+H+s))/2\) and \(Y(s)=X(-s)\). For \(w\le s\le v\) both \(c+s\) and \(c+H-s\) lie in \((b,a+H)\), because \(w>b-a+u\) and \(v+u+b-a<H\). Hence \(Y(s)\ge2\) there. Also \(X+Y\ge T\) everywhere. Most importantly \([-w,v]\) is centered at u, so the support-function inequality \(X(u+r)+X(u-r)\ge2X(u)\cos r\) applies directly. Therefore
\[
\begin{split}
 L&=\int_0^{H/2}(X+Y)
   =\int_{-w}^v X+\int_w^v Y+\int_v^{H/2}(X+Y)\\
  &\ge 4\sin z\cos(2u)+4u+T(H/2-z-u)=:F(z,u).                 \tag{3}
\end{split}
\]
No symmetry of t about the chosen center is assumed.

## 3. Exact and rounded constants

Writing \(p=z-2u,\ q=z+2u\), the right side of (3) is
\[
       TH/2 + 2(\sin p-p\cos A)+2(\sin q-q\cos B).
\]
Both terms are maximized at \(p=A,\ q=B\). These parameters are admissible. In fact
\[
         \sin(B/2)=\sqrt3\sin(A/2),\qquad \sqrt3 A<B<1.75 A .
\]
The lower bound follows from the decrease of \(\sin t/t\), and the upper from \(\sin(.875 A)\ge .875 A-(.875 A)^3/6>\sqrt3 A/2\). Thus \(z=(A+B)/2<.35,\ u=(B-A)/4<.05\), and \(\sin z\ge z(1-z^2/6)>1.33 A\).

At those parameters the excess above \(L_0\) is bounded by
\[
    (4-T)u-4(1-\cos(2u))\sin z
      \le (4-T)u-4(1.99)(\sin z)u^2
      \le\frac{(4-T)^2}{16(1.99)\sin z}
      <\frac{A^3}{1.99(1.33)}<.38 A^3 .
\]
Indeed \(4\sin z-Tz\) is maximized at \(\alpha\), and \(1-\cos(2u)\ge1.99u^2\) on this range. This verifies the cutoff in §1.

For the numerical corollaries one can insert any test p and q in the separated expression since A and B maximize the respective terms on \([0,\pi/2]\). The test parameters themselves need not satisfy the restrictions in §2.

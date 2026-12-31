# The sharp uniform debit for an open angular span

This extends [the open-arc theorem](../gate/span.md) using the same [homogeneous record bound](../gate/winding-audit.md), [two-gate distance bound and interior mixed test](../gate/pair.md). The new step is to use the **actual initial gate** as the outside neighbor of the first shallow block, even when its material shear has the same sign as the block. The final gate is treated symmetrically.

## Statement

Let a finite chain of trapezoids come from a width-one folded ribbon with no transverse crossing of the relative interiors of actual projected gates. Require positive core lengths and nonnegative longitudinal rim lengths on panels. Let \(T=|\theta_j-\theta_i|\) be the absolute lifted angular advance of the directed ruling Q between two actual gates and \(\ell\) the corresponding open core length. Define
\[
 \eta=\pi/6,\quad c=2\sqrt3/\pi,\quad f(q)=cq-\tan q,\quad
 s(q)=(-f(q))_+,\quad \chi=\arctan\sqrt{c-1},\quad F=f(\chi).
\]
Then
\[
                     \boxed{\ell\ \ge\ cT/2-F.}                 \tag{1}
\]
Here \(.021<F<.022\). This constant cannot be reduced for arbitrary open chains. Indeed start with one panel with signed endpoint shears of opposite signs and common magnitude \(\tan\chi\). Prescribe mean length \(\tan\chi+\epsilon\), \(\epsilon>0\). Its two longitudinal sides have lengths \(\epsilon,2\tan\chi+\epsilon\) and its angular span is \(2\chi\). Thus the deficit tends to F. This sharpness refers to the open chain alone.

An immediate application on a closed zero-winding circuit gives
\[
              L\ge c\,\operatorname{osc}\theta-2F.
\]
On any cyclic sequence of actual marks it gives a debit of only F per open span. It does not by itself estimate the oscillation needed for knotting.

## 1. Accounting at the ends

Reflect the plane to work with positive angular advance. Let the tilt of a gate be \(q=\arctan|p|\), for p the signed longitudinal shear. Run the record selection of [the open-arc argument](../gate/span.md) from \(\theta_i-q_i\) to \(\theta_j+q_j\), without truncating end records. The first full record has left endpoint \(\theta_i-d\) with \(d\ge q_i\), and the last has corresponding overhang \(d'\ge q_j\). Consecutive retained records have strictly increasing left and right endpoints, with overlaps \(\Delta\ge0\). Split them into maximal blocks of equal material shear sign. Recall the following accounting from that argument.

* A block has mass w, half the total angular interval between its first left endpoint and last right endpoint. With endpoint tilts \(a,b\), its augmented cost C is its core length plus \((\tan a+\tan b)/2\), including \(C=\tan a\) for a singleton.
* A switch to the next block, with next initial tilt k, costs \(Y+c\Delta/2\), where Y is the intervening core length minus \((\tan b+\tan k)/2\). This Y is the shorter intervening rim advance, hence nonnegative.
* The contribution at the initial end, whose tilt is \(q=q_i\), is
\[
                        H=\ell_0+(cd-\tan a)/2 ,
\]
where \(\ell_0\) is the length from i to the first record. The other end is analogous.

The sum of \(C-cw\), the switch contributions and the two H contributions is exactly \(\ell-cT/2\). In fact the block intervals total \(T+d+d'\) plus the switch overlaps, and the added half-tangents cancel. Every block with \(w\ge\eta\) supplies nonnegative surplus and can reserve half the positive \(s\) at each of its two end records. Every shallow block \(w<\eta\) satisfies \(C\ge\tan w\). Each strictly interior shallow block has its debt covered by half of each adjacent switch contribution and the corresponding \(s/2\) reservations of its neighbors, by [the mixed test (7)](../gate/pair.md). If both ends are high in that test only the larger reservation is needed. These are the cited block estimates, unchanged.

At a nonshallow exterior block the estimate
\[
 H+\tfrac12s(a)\ \ge\
 \tfrac12(f(q)+s(a))+(\tan q-\tan a)_++\tfrac c2(d-q)\ge0
\]
is [the previous endpoint bound (4)](../gate/span.md), by nonnegative rim advances. At a shallow exterior block there is no \(s(a)\) to add since \(a\le w<\eta\). For \(q\ge\chi\) that bound and the preceding argument give a debit at most \(F/2\) without other resources. In detail, for \(\chi\le q\le\eta\) and \(w\ge q\) one has \(f(w)\le f(q)\le F\), and for \(w<q\) one has \(f(w)-(\tan q-\tan a)\le f(q)+c(w-q)\). For \(q\ge\eta\), the outward H alone is at least \(\tan\eta-\tan a\ge f(w)\). These bounds apply at either end. If there is just one block and it is shallow, it has debt at most F and both H are nonnegative, already proving (1).

It remains to handle a shallow exterior block with a following switch and \(0\le q<\chi\). For its inner end available resources include half the switch contribution and \(s(k)/2\) from the next block. If the next block is shallow, \(s(k)=0\). We prove
\[
                C-cw+H+\tfrac12(Y+c\Delta/2+s(k))\ge -F/2.    \tag{2}
\]
The corresponding resources at the final end do not conflict even when there are precisely two blocks.

## 2. Opposite sign at the initial gate

Suppose i has material shear of opposite sign to the first block, taking either sign at zero. Put
\[
 Z=\ell_0-(\tan a+\tan q)/2\ge0,\qquad
 B=C+Z+Y,\quad e=d+q+\Delta.
\]
The initial gate and first gate of the next block have material shears of the same sign. Their signed angle difference is \(2w+q+k-e\), and their shorter rim distance is \(B+\min(\tan q,\tan k)\) by telescoping the panel advances. These are precisely the endpoint data of [the mixed test (5)–(7)](../gate/pair.md), with the initial gate serving as the outside neighbor. That proof uses only these two actual gates, \(C\ge\tan w,\ Z,Y,e\ge0\), and \(0<w<\eta\). In particular no positive walk step is needed at i and its angular interval need not be a retained record. The test gives
\[
                   2(cw-C)\le Z+Y+ce/2+s(k)
\]
since \(s(q)=0\). Now \(H=Z-f(q)/2+c(d+q)/2\ge Z+c(d+q)/4\) by \(d\ge q\). Thus (2) holds even with zero debit.

## 3. Same sign at the initial gate

Now i has shear of the same sign as the first block. Define
\[
 Z=\ell_0+(\tan q-\tan a)/2\ge0,\quad B=C+Z+Y,\quad
 e=d-q+\Delta\ge0,\quad u=w-e/2.
\]
In this case \(H=Z+f(q)/2+c(d-q)/2\). The initial gate and the first gate of the next block have **opposite** material shear signs. Their two total rim advances and signed angular gap are
\[
                   B-\tan q,\quad B+\tan k,\quad 2u-q+k .      \tag{3}
\]
These identities use the actual material lengths. In particular when i itself is the first retained gate, \(q=a\) and \(Z=0\).

Suppose (2) fails. Then, since \(C\ge\tan w\),
\[
                    2f(w)>F+f(q)+s(k).
\]
This implies \(q<w\), since f is increasing up to \(\chi\) and \(f(q)\le F\). Also \(w<.48,\ k<.62\), using \(f(.48)<.01<F/2,\ s(.62)>.022>F\). A second consequence of failure is
\[
 B+s(k)<cu+f(w)-f(q)-F
             \le cu-f(q)=\tan q+c(u-q).
 \tag{4}
\]
Indeed the doubled left side of (2) plus F is
\(C-cw+B-cu+f(q)+s(k)+Z+c(d-q)/2+F\).
Put \(y=u-q\). Since \(B\ge\tan w>\tan q\), one has
\(0<y\le w-q<.48\). With \(X=B-\tan q\), (4) says
\[
                               X+s(k)<cy.                     \tag{5}
\]

We now show that the gate pair in (3) forbids (5). Write \(h=\min(q,k)\), \(K=\max(q,k)\). Since \(q<\chi\), \(s(K)=s(k)\). The gate lengths are \(r=\sec h,\ R=\sec K\); their angular separation is
\(T_*=2y+h+K\in(0,\pi)\).
The rim lengths are \(X,X+\delta\) with \(\delta=\tan h+\tan K\). Put \(S=r\sin T_*,\ A=R-r\cos T_*\). The supporting-line argument of [the two-gate distance bound (1)](../gate/pair.md) applies verbatim, since it uses only these gate lengths, the directed vector angle and the two advances, regardless of shear sign. It gives
\[
                        (X+\delta)^2\ge S^2+(A-X)_+^2 .
 \tag{6}
\]

If \(X>A\), both \(X\ge A\) and \(X\ge S-\delta\). Write \(t=2y+K\), so that these two bounds read
\[
              \sec K-\cos t+\tan h\sin t,\qquad
              \sin t-\tan K-(1-\cos t)\tan h .
\]
Average with weights proportional to \(1-\cos t,\sin t\), respectively. The result simplifies to
\[
 X\ge\frac{(1+\sec K)\sin y}
              {\cos(K/2)[\cos(t/2)+\sin(t/2)]}
       \ge\sqrt2\sin y\ge(3\sqrt2/\pi)y>cy .
\]
This contradicts (5).

If \(X\le A\), expand (6), using \(S^2+A^2-\delta^2=2rR(\cos(K+h)-\cos T_*)>0\). Put \(x=y+h+K\), so \(x\le w+k\le\eta+K<\pi/2\). One obtains
\[
 \frac{y}{X}\le
 y\cos K+\frac{1+\sin K}{2}\,y(\cot y-\cot x)
 \le y\cos K+\frac{1+\sin K}{2}\,y(\cot y-\cot(\eta+K)).
 \tag{7}
\]
For instance the denominator after solving for X and dividing by \(rR\) is
\(\cos K(\cos(K+h)-\cos T_*)+(1+\sin K)\sin(K+h)\), while
\(\cos(K+h)-\cos T_*=2\sin x\sin y\). This gives the first expression.

## 4. A scalar comparison

The last expression in (7) increases with K, since its derivative divided by y is
\[
 -\sin K+\tfrac12\cos K(\cot y-\cot(\eta+K))
          +\tfrac12(1+\sin K)\csc^2(\eta+K)\ge0.
\]
We can therefore increase K to \(\eta\) whenever \(K<\eta\), without affecting \(s(K)\). For \(\eta\le K\le.62\), use \(y\cot y\le 1-y^2/3\). This follows by differentiating \((1-y^2/3)\sin y-y\cos y\), whose derivative is \(y(\sin y-y\cos y)/3\). The resulting upper quadratic in y increases on \([0,.48]\), since
\[
       \cos K-\tfrac12(1+\sin K)\cot(\eta+K)
       >.813-.8(.578)>.35
       \quad\text{and}\quad (1+\sin K)(.48)/3<.256 .
\]
Consequently \(y/X\le G(K)\), where
\[
 G(K)=.48\cos K+\tfrac12(1+\sin K)
                        (.9232-.48\cot(\eta+K)).
\]
This G is concave on \([\eta,.62]\). Indeed
\[
 G''=-.48\cos K-\tfrac12\sin K(.9232-.48\cot(\eta+K))
       +.48\csc^2(\eta+K)\{\cos K-(1+\sin K)\cot(\eta+K)\}.
\]
The last term is at most \(.48(4/3)(.867-1.5(.435))\), smaller than \(.48(.813)\). Put \(v=K-\eta\). Substitution and the tangent inequality give
\[
 G(K)<.901+.522v<.9068+.392v+1.30v^2
          <\frac1c+\frac{s(K)}{.48 c^2}.
\]
The middle inequality uses a quadratic with negative discriminant. The last uses
\(s(K)\ge(4/3-c)v+4v^2/(3\sqrt3)\) by Taylor's formula at \(\eta\).

Finally (5) requires \(s(K)<cy\) and implies
\[
 \frac yX>\frac1{c-s(K)/y}\ge \frac1c+\frac{s(K)}{c^2 y}
                  \ge\frac1c+\frac{s(K)}{.48 c^2}.
\]
This contradicts (7) and proves (2). Adding the block estimates completes (1).

All decimal comparisons here use \(3.14159<\pi<3.14160,\ 1.73205<\sqrt3<1.73206\), and the alternating sine and cosine sums through degrees eleven and ten with the next term bounding the remainder. In particular \(\cot(\eta+.62)>.435\), \(\cos(.62)>.813\), and \(F\ge f(.30)>.021\). The upper bound \(F<.022\) is in [the scalar audit](../gate/pair-audit.md).

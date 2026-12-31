# Independent audit and two improvements to directed passage bounds

[Three passages](three-passages.md) §§1–4 pass. I obtain the following under the same strict width-one Möbius assumptions with disjoint projected actual creases.

* Three station-disjoint directed passages, including ordinary coincidences and allowing common endpoints, require **\(L>3.38\)**. For this improvement one can use just the open angular bound once on the complement of a negative passage.
* If \(L\le3.38\), **every** directed passage of duration below L has positive net ruling turn when the period has been oriented to turn by \(+\pi\). This uses a displacement estimate on the complementary interval in addition to the angular bound. It holds independently of the number of loops needed to cover the rim.

## 1. Checks of the source argument

Use the notation of the source. In the directed case the order along the intervening gate gives the two rim chord estimates with the additional total cost \(2\lambda\) before dividing by two. For instance on A, from a to the crease k the advance pays the distance from \(A(a)\) to \(A(k)\), and from k to b it pays at least \(r_b-|A(k)-B(b)|\). Their sum is at least \(r_b+\lambda\). The B estimate is the reverse argument. The opposite chord identity is
\[
                B(a)-A(b)=Q_a+Q_b+\lambda Q_k/r_k .
\]
The angle of any intermediate ruling differs from the mean lifted endpoint angle by at most d. Nonexpansion on the developed chord from \(B(a)\) to \(A(b)\) gives exactly (2). The chord stays in the closed developed trapezoid bounded by the two end cuts, since that trapezoid is convex. Optimizing over q gives the derivative sign in §1 of the source and the breakpoint \(2/\sqrt3\), where the endpoint also solves \(q(q+d)=1\). The first branch of (3) and the support (4) are valid. In particular \(2(.387)<2\sqrt{1-.922^2}\), so the stated speed bound is strict.

The lift of the ruling angle over a Möbius period changes by an odd multiple of \(\pi\), necessarily \(\pm\pi\) for the lengths under discussion. Label reversal adds a constant half turn and preserves every signed increment. The two-positive upper estimate uses the **lifted** open span theorem with at most three endpoint debits of .0216, not any projected disjointness of auxiliary rulings. The final numerical upper estimate is below 3.129. The three-loop to three-disjoint-interval step is correct with closed station passages and open rim intervals, including endpoint cases. In §4 the inversion of the unrestricted q maximum remains valid to 1.50, and the complementary bound also holds when that complementary piece is a single partial panel.

## 2. A direct packing improvement

Put \(k=2\sqrt3/\pi\) and \(c(d)=(\sqrt{d^2+4}+d)/4\). For \(L\le3.38\) reflect to make the period turn \(+\pi\). If a directed passage of length d has signed net turn \(-2u\le0\), the complementary arc turns by \(\pi+2u\). The lifted [open span bound](../angle/sharp-span.md) with the two partial-panel estimates of [Time pairs §2](../gate/time-pairs.md) implies
\[
           d+ku\le L-\sqrt3+.0648<1.713 .                       \tag{A}
\]
This one use of the complementary bound includes any intervening gaps.

No such passage has \(d\le1.38\). For \(1\le d\le1.08\), the bound \(d+(k/2)\arcsin(1/d)\) is decreasing and is above 1.72 at 1.08. For \(1.08\le d\le1.38\), use
\[
                       d+ku\ge d+k\arccos c(d).
\]
The right side is concave since c is convex increasing and arccos is concave decreasing here. At 1.08 and 1.38 the arccosines exceed .575 and .304 respectively, by direct cosine comparison. Both endpoint bounds exceed 1.713, contradicting (A).

For three disjoint passages each d is at most 1.38. Hence all three turns are positive. Source (4) continues to hold through 1.38. Indeed on the second branch the difference from the affine minorant is concave, and at 1.38 the lower bound \(2(.304)\) exceeds \(\pi/2-.235-.76\). Thus the net turn including all remaining gaps is at least
\[
               3(\pi/2-.235)-2(.38)>\pi .
\]
This contradiction proves the packing improvement. In particular at \(L\le3.38\) the whole family has station packing number at most two, and any interior rim cover requires at least four intervals.

## 3. A complementary displacement inequality

I give the additional argument that excludes a negative or zero net turn even for longer individual passages. Still assume \(L\le3.38\) and \(\Delta=-2u\le0\). By §2 and (A),
\[
       1.38<d<1.713,\qquad 0\le u<.303 .
\]
Let n point along the mean lifted endpoint angle. In coordinates relative to n the two endpoint arguments are \(+u,-u\). In the continuous physical labeling the complementary arc has arguments \(-u,\pi+u\), initial and terminal shears \(p_b,-p_a\), and duration \(D=L-d\). Its center displacement along n is at least
\[
                    R\cos u+\lambda\cos d,\qquad R=(r_a+r_b)/2 .
\]
Indeed the complement has exactly the opposite center displacement to the passage, and the same bisector test applies to the intermediate crease even if \(\cos d\) is negative.

Set \(\delta=D-\pi/2-u\). On the complementary arc let \(\alpha\) denote the lifted argument from n, \(r=\sqrt{1+p^2}\), \(x=p/r\), \(a_*=\operatorname{arsinh}p\). As in Contact angle §1, for a sign \(\sigma=\pm1\) on each panel the velocity along n is \((p\cos\alpha-\sigma\sin\alpha)/r\), and \(\alpha'=\sigma p'/r^2\). Put
\[
 v=\sigma p'/2,\qquad Z=(1-v)/r^2,\qquad
       1-\alpha'/2=x^2+Z,\qquad \int(x^2+Z)=\delta .
\]
Here \(Z\ge0\). Integrating by parts gives the exact displacement
\[
 -\tfrac12[a_*\sin\alpha]_{0}^{D}
 +\int (p/r+a_*\alpha'/2)\cos\alpha
 -\int (\sigma-p'/2)\sin\alpha/r .                              \tag{B}
\]
The first term is at most \(\sqrt{2(R-1)}\sin u\), by \(a_*^2\le2(r-1)\). The last integrand has absolute value \(rZ|\sin\alpha|\).

Here is the improvement to a crude Cauchy bound. For \(|x|<1\) set
\[
 H(x)=\frac{(1-x^2)\operatorname{artanh}x}{x}
          \le1-2x^2/3,\qquad H(0)=1.
\]
This follows by expanding the power series, since all further even coefficients are negative. The middle coefficient of (B) is \(x(1+vH(x))\). Hence for any positive h
\[
 |x(1+vH(x))\cos\alpha|
     \le h x^2+h^{-1}(1-5x^2/9)\cos^2\alpha ,
\]
using \((1-x^2/3)^2\le1-5x^2/9\). Also
\[
 \int\cos^2\alpha
  = W+\int(x^2+Z)\cos^2\alpha,\quad
 W=\frac12\int_{-u}^{\pi+u}\cos^2 t\,dt
  =\pi/4+u/2+\sin(2u)/4\le\pi/4+u .
\]
Choose \(h=5/3\) and \(B=h+4/(9h)=29/15\). After integration the \(x^2\) charge is at most B. The coefficient of Z is bounded by
\[
  h^{-1}\cos^2\alpha+r|\sin\alpha|
    \le .6(1-y^2)+1.84y\le1.84<B,\qquad y=|\sin\alpha| ,
\]
since the [Möbius chord cap](../gate/model.md) gives \(r\le(L+1/L)/2<1.84\). Thus
\[
 R\cos u-\sqrt{2(R-1)}\sin u
    +\lambda\cos d+B(d-1.5)
       \le .6(\pi/4+u)+B(L-1.5-\pi/2-u)
       < 1.07-\tfrac43u .                                      \tag{C}
\]
Only the bound (A) needed actual-crease disjointness in this argument.

## 4. Contradiction in the remaining range

By completing the square in \(\sqrt{R-1}\),
\[
 R\cos u-\sqrt{2(R-1)}\sin u
      \ge \cos u-\sin^2u/(2\cos u)\ge1-1.03u^2 .
\]
If \(d\ge\pi/2\), use \(\lambda\le d-1<.713\) and \(\cos d\ge-(d-\pi/2)\). The last two terms on the left of (C) then pay at least \(B(\pi/2-1.5)\), giving a contradiction throughout the indicated range.

Hence \(d<\pi/2\) and the \(\lambda\) term can be dropped. Optimizing (2) of the source over all q gives
\[
 d\ge 2\cos u-1/(2\cos u)\ge1.5-1.27u^2 .
\]
For \(.08\le u\le.303\), (C) would require
\[
          -.07+\tfrac43u-(1.03+1.27B)u^2<0 ,
\]
whereas this concave quadratic is positive at both endpoints.

Finally let \(0\le u\le.08\) and retain \(q=\sqrt{R^2-1}\) in source (2). Then
\[
 d\ge\sqrt{4R^2\cos^2 u-1}-q
     \ge\sqrt{3+4q^2}-q-2u^2.
\]
For the second step rationalize the difference of the roots and use \(R\le d<\pi/2\), so the coefficient of \(u^2\) is at most \(2R/\sqrt{4\cos^2 u-1}<2\). Also \(R\ge .94+.34q\) since \(.94^2+.34^2<1\). Minimizing a linear term plus a square root gives
\[
 R+B(\sqrt{3+4q^2}-q-1.5)
 \ge .94+\sqrt{3(B^2-(B-.34)^2/4)}-1.5B>1.09 .
\]
As \(\sqrt{2(R-1)}<1.07\) and \(R/2<.786\), the left side of (C) exceeds
\[
                  1.09-1.07u-(.786+2B)u^2 .
\]
This is greater than \(1.07-4u/3\) by the two endpoints of the concave difference on \([0,.08]\). This finishes the proof that **every passage has positive net turn** for \(L\le3.38\).

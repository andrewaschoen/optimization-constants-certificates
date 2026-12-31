# A two-crease distance bound and assembly by record blocks

As in [records.md](records.md), use the periodic records retained by the suffix-minimum rule of the audit. Their positive tilt angles are \(z\), their left and right angles \(\theta-z,\theta+z\) strictly increase, and successive intervals overlap or touch. No monotonicity is needed between records.

## 1. Exact endpoint test

Consider two actual gates with the same sign of longitudinal shear. Let their tilt magnitudes be \(0\le a\le b<\pi/2\) in angular units. Use one lift, so that the matching of endpoints is fixed. Write \(r=\sec a,R=\sec b,\ \delta=\tan b-\tan a\). Their two total material rim advances are \(X,X+\delta\), and the absolute angle difference is \(T\in[0,\pi]\). Set
\[
 S=r\sin T,\quad A=R-r\cos T,\quad D=\cos(b-a)-\cos T.
\]
Then no transverse intersection of relative interiors implies
\[
                   (X+\delta)^2\ge S^2+(A-X)_+^2 .               \tag{1}
\]

Indeed the two matched endpoint displacements are bounded in length by \(X,X+\delta\). Their difference vector has length \(H=|Q_i-Q_j|\). For some normal to one gate their normal components do not have strictly opposite signs, by the supporting-line test for segment intersection. The absolute difference in this direction is either \(S\) or \(R\sin T\), say \(s\). Thus one displacement has normal component at least \(s\) in absolute value. Their combined tangential reach is at most
\[
             X+\sqrt{(X+\delta)^2-s^2}.
\]
If the shorter one needs normal reach \(s\), use \((X+\delta)+\sqrt{X^2-s^2}\le X+\sqrt{(X+\delta)^2-s^2}\), by differentiation. The tangential component of the difference is \(\sqrt{H^2-s^2}\). Consequently the right side of (1) with \(S\) replaced by \(s\) and \(A\) by \(\sqrt{H^2-s^2}\) cannot exceed \((X+\delta)^2\). This right side is nondecreasing with \(s\), since \(H^2-u^2+(u-X)_+^2\) is nonincreasing in \(u\ge0\). Put \(s=S\), for which \(\sqrt{H^2-S^2}=A\). For parallel gates the same proof has zero normal reach.

If \(X\le A\), (1) simplifies to
\[
 X\ge X_0=\frac{D}{\cos a-\cos b\cos T+\sin(b-a)}
    =\frac{D}{\cos b\,D+(1+\sin b)\sin(b-a)},                  \tag{2}
\]
provided the denominator is positive. Indeed \(S^2+A^2-\delta^2=2rR D\). If \(X>A\), use \(X\ge\max(A,S-\delta)\). Equivalently the optimum is \(X_0\) when \(S\le A+\delta\) and \(D\ge0\), and \(S-\delta\) when \(S>A+\delta\). We only use positive angle spans.

## 2. Block estimate

Consider two retained records with the same sign \(\sigma\) and tilts \(a\le b\) in either time order. Define their mass \(w=(T+a+b)/2\), half the angle interval from the first left endpoint to the last right endpoint. Set
\[
 x=w-a,\qquad y=w-b,\qquad \eta=\pi/6,\qquad c=2\sqrt3/\pi .
\]
Thus \(x\ge y>0\) by strict record advancement, \(T=x+y,\ b-a=x-y\). If \(b\le\eta\) and \(x\le\eta\), then
\[
                        X\ge (4/3)y .                            \tag{3}
\]
For \(X\le A\) use (2) and the identity
\[
 y/X_0=y\cos b+\tfrac12(1+\sin b)y(\cot y-\cot x)
 \le \tfrac12(1+\sin b)+y[\cos b-\tfrac{\sqrt3}2(1+\sin b)].
\]
The last expression is at most \(3/4\). If the coefficient of \(y\) is nonpositive this follows from \(\sin b\le1/2\). Otherwise \(1+\sin b<2/\sqrt3\), and the upper bound is at most \(1/\sqrt3+\eta(1-\sqrt3/2)<3/4\).

For \(X>A\), dividing its two lower bounds by \(r\) gives
\[
 X/r\ge \max\{D+\tan b\sin(b-a),\ \sin T-\sec b\sin(b-a)\}.
\]
Average the first with weight \(1/4\) and the second with weight \(3/4\), using \(\tan b\ge3(\sec b-1)\) since \(\cot(b/2)\ge 2+\sqrt3\). The result is at least
\[
 [D+3(\sin T-\sin(b-a))]/4
       =(\sin x+3\cos x)\sin y/2\ge(3/2)\sin y\ge(4/3)y.
\]
Here the concave function \(\sin x+3\cos x\) is at least three on \([0,\eta]\), and \(\sin y/y\ge3/\pi\). This proves (3).

Define the augmented length of any block with endpoints of the same sign to be the core length between them plus half the sum of their tilt tangents. Thus \(C=X+\tan b\), and a singleton has \(C=\tan b\). Under the above size conditions
\[
 C\ge\tan b+\tfrac43(w-b)\ge
 \begin{cases}
 \tan w,&w\le\eta,\\
 c w,&w\ge\eta .
 \end{cases}                                                     \tag{4}
\]
Indeed \((\tan t)'\le4/3\) up to \(\eta\), and \(\tan\eta=c\eta\). In particular (4) holds for every shallow block with \(w\le\eta\), regardless of how many omitted creases intervene.

## 3. Exact accounting

Take maximal homogeneous blocks (constant \(\sigma\) on the retained records). Assume first that there is at least one switch per period, using a double period when needed. Across each switch the rim advances are \(Z,Z+\tan a+\tan b\) for the tilts at the two ends of the switch gap. Let \(\Delta\) be the angular overlap of the two records. Then
\[
     L=\sum C+\sum Z,\qquad
     m\pi=2\sum w-\sum\Delta.
\]
For a shallow block of mass \(w\), consider the last record of the preceding block and the first of the following one. They have the same sign. Let \(h\le k\) be their tilts in either order, \(Z_1,Z_2\) the two gap costs, and \(e\) the sum of the two angular overlaps. Their angular separation and shorter material rim distance are exactly
\[
           T=2w+h+k-e,\qquad X=C+Z_1+Z_2+\tan h .               \tag{5}
\]
Indeed each switch changes the sign of the actual material shear. Summing the corresponding same-rim advances gives (5). Thus (1) constrains the full cost of a shallow block and both switches without needing the displacement of an approximate virtual crease.

## 4. Mixed-sign theorem

**Theorem.** Every finite folded ribbon with no transverse intersection of relative interiors of projected creases satisfies
\[
                           L\ge\sqrt3\,|m| .                    \tag{6}
\]
It suffices that the material panels have nonnegative rim lengths and positive mean lengths. Signs of the angular steps, shear magnitudes and numbers of folds are unrestricted. No layer order is required. This is sharp for repeated equilateral triangles with unit altitude and endpoint contacts. For the strict convention of [model.md](model.md), strict inequality follows by widening, or simply by decreasing all normalized lengths after a slight width increase preserving strict fold separation. The estimate concerns ruling winding, not directly knot type.

Throughout this proof use \(\eta=\pi/6,\ c=2\sqrt3/\pi,\ \kappa=4/3-c\) and
\[
 f(z)=cz-\tan z,\qquad s(z)=(-f(z))_+.
\]
Reflect the plane for positive winding, the only case needing proof. The record selection is justified in [the record audit](record-selection.md). Apply the **homogeneous block theorem** [winding-audit.md, §7](winding-audit.md). This gives \(C\ge cw\) on every large block \(w\ge\eta\). In addition one can reserve half \(s(z)\) for each exterior end record of a large block. Indeed the high group in §7.4 has its maximum surplus \(s(A_*)\) before transfers, and at most one half can be used on either side. If an endpoint of that group is at the exterior end of the entire block, its half is available for this reservation. A singleton high block can consequently reserve its whole surplus. With no sign switches apply the homogeneous theorem to arbitrarily many periods and divide by their number, which proves (6).

By (4), a shallow block has \(C\ge\tan w\). In view of (5) we need just the following inequality at each shallow block:
\[
            2(cw-C)\le Z_1+Z_2+ce/2+s(k).                      \tag{7}
\]
Indeed divide by two and add. Each switch cost and each overlap charge is used at most twice before division, and each exterior end reservation is used at most once. With §3 this proves (6).

### Reduction of the exterior comparison

Take \(u=w-e/2\le w\). We may assume \(c(w-u)+s(k)<2f(w)\), else (7) already holds. The estimates
\[
 0\le f(w)\le\min\{(c-1)w,\ \kappa(\eta-w),\ 0.022\}
\]
use the tangents at \(0,\eta\) and the calculus bound of [winding-audit.md, §4](winding-audit.md). In particular \(u> (2/c-1)w>0.813w\). Also \(k<0.66\), since at \(k\ge\eta\) the Taylor bound
\[
 s(k)\ge\kappa(k-\eta)+\tfrac4{3\sqrt3}(k-\eta)^2
\]
gives \(s(0.66)>0.044\). We have \(t=2u+k<\pi/2\). Otherwise \(k\ge\pi/2-2w\) would imply \(s(k)\ge 2\kappa(\eta-w)\ge2f(w)\). Thus \(T=t+h<\pi\), and (1) applies with \(a=h,b=k\).

Set \(B=X-\tan h=C+Z_1+Z_2\). To prove (7) it suffices to show
\[
 B+s(k)\ge cu+f(w),\quad\hbox{or equivalently}\quad
 B-\tan u+s(k)\ge f(u)+f(w).                                    \tag{8}
\]
Here we used \(C\ge\tan w\). Useful upper bounds on the right side of the second inequality are
\[
 f(u)+f(w)\le\min\{0.231u,\ 0.044,\ 2\kappa(\eta-u)\}.
\]
Indeed \((c-1)(1+1/0.813)<0.231\). The first inequality in (8) follows already from \(B\ge1.23u\), since \(c+(c-1)/0.813<1.23\).

### The case \(X>A\)

We have
\[
 B\ge\max\{\sec k-\cos t-(1-\sin t)\tan h,\
                 \sin t+\cos t\tan h-\tan k\}.
\]
Average these bounds with weights proportional to \(\cos t,1-\sin t\), respectively. The result is
\[
 B\ge\frac{1-\sin k-\cos k+(1+\sin k+\cos k)\tan(t/2)}{2\cos k}
 \ge \sec k-1+(1+k/2)u.
\]
The last expression uses the value at \(u=0\) and the lower derivative bound \((1+\sin k+\cos k)/(2\cos k)\ge1+k/2\). This suffices for \(B\ge1.23u\) if \(k\ge0.32\), since \(\sec k-1\ge k^2/2\), \(u\le\eta\), and \(0.16+0.32^2/(2\eta)>0.24\). It also suffices for \(u\le k^2/2\).

For \(0\le k\le0.32\) and \(k^2/2\le u\le\eta\), use \(B\ge\sin(2u+k)-\tan k\). By concavity in \(u\) it suffices to compare with \(1.23u\) at the two endpoints. At \(u=k^2/2\) use
\[
 \sin(k+k^2)-\tan k
 \ge k^2-(k+k^2)^3/6-0.4k^3>0.62k^2
\]
for \(k>0\), with equality of the zero quantities at zero. Here \(\tan k-k=\int_0^k\tan^2 s\,ds\le k^3\sec^2(0.32)/3<0.4k^3\). At \(u=\eta\) the expression decreases with \(k\); at \(0.32\) one has \(\sin(2\eta+0.32)-\tan(0.32)>0.647\). This is larger than \(1.23\eta\), proving (8) in this case.

### The case \(X\le A\)

Expand (2), using \(D=2\sin(u+h)\sin(u+k)\). With \(t=2u+k\) this gives
\[
 \begin{aligned}
 B-\tan u
 &\ge (\tan h+\tan u)
 \frac{\cos k\cos t-(1-\cos k\tan h)(1-\sin t)}
 {1+\sin k-\cos k\cos t-\cos k\tan h(1-\sin t)}\\
 &\ge \tan u\, R(k,t),\\
 R(k,t)&=\frac{\cos k\cos t-1+\sin t}{1+\sin k-\cos k\cos t}.
 \end{aligned}                                                   \tag{9}
\]
The denominator in the fraction on the first line is the positive denominator of (2) divided by \(\cos h\). The second inequality drops only favorable terms, since \((1-\sin t)/\cos t=\cos t/(1+\sin t)\le\cos k\) for \(k\le t\le\pi/2\).

Let \(p=\pi/2-t\). The following elementary lower bounds will suffice:
\[
\begin{array}{c|c}
 \text{range}& R(k,t)\text{ is at least}\\\hline
 k\le0.60&\min(0.24,\ 0.45p)\\
 k\le0.66&\min(0.17,\ 0.40p)\\
 k\le0.66,\ p\le0.25&0.45p .
\end{array}                                                       \tag{10}
\]
For completeness, at fixed \(t\) the ratio decreases with \(k\), by its numerator and denominator. At fixed \(k\) on \([k,\pi/2]\) it attains its minimum over any subinterval at an endpoint. Indeed \(R+1=(\sin k+\sin t)/(1+\sin k-\cos k\cos t)\) has derivative of sign \((1+\sin k)\cos t-\cos k(1+\sin k\sin t)\), which is decreasing. At \(t=k\), \(R=(1-\sin k)/(1+\sin k)\).

For the linear parts in (10), use the following rows \((K,B_0,B_1,d,p_0)\), where \(B_0\le\cos K,\ B_1\ge\sin K\):
\[
 (0.60,0.825,0.565,0.45,8/15),\quad
 (0.66,0.789,0.614,0.40,0.425),\quad
 (0.66,0.789,0.614,0.45,0.25).
\]
To prove \(R\ge d p\) for \(k\le K,\ p\le p_0\), it suffices that
\[
       B_0(1+dp)(1-p^2/6)-p/2-d(1+B_1)\ge0.
\]
This follows by concavity and direct rational substitution at \(0,p_0\), using \(\sin p\ge p(1-p^2/6)\), \(\cos p\ge1-p^2/2\) in (9). For the two constant parts, apply the endpoint-minimum observation to \(k\le t\le\pi/2-p_0\). At \(t=k\), \((1-B_1)/(1+B_1)>d p_0\) in both rows, and the other endpoint has just been checked. This gives (10).

Put \(\rho=\eta-u,\ z=(k-\eta)_+\), so \(p\ge2\rho-z>0\) and \(s(k)\ge\kappa z\).

* If \(u\le0.40\) and \(k\le0.60\), (10) gives either \(B-\tan u\ge0.24u\) or
\[
        B-\tan u+s(k)\ge0.90u(\eta-u)+(\kappa-0.45u)z
                     \ge0.90u(\eta-u).
\]
For \(u\le0.19\) the last expression exceeds \(0.231u\). On \([0.19,0.40]\) it exceeds \(0.044\), by testing the two endpoints of the quadratic. This proves (8).
* If \(u\le0.40\) and \(0.60<k<0.66\), the two alternatives instead give
\[
        0.17u+0.23(0.076),\qquad
        0.80u(\eta-u)+(0.23-0.40u)(0.076)
\]
as lower bounds on \(B-\tan u+s(k)\) in the respective cases. Here \(z>0.076\). Each bound exceeds \(0.231u\) up to \(u=0.19\), and \(0.044\) from \(0.19\) to \(0.40\), again by endpoint tests.
* If \(0.40\le u<\eta\), (10) gives \(R\ge0.45(2\rho-z)\). For \(k\ge\eta\) this follows from \(p\le2\rho<0.25\). For \(k<\eta\) use the first row and \(0.90\rho<0.24\). On \([0.40,\eta]\) we have \((\tan u)''\ge0.98\). As \(w\ge u\), \(f(w)\le f(u)\) there, and Taylor expansion at \(\eta\) gives \(f(u)+f(w)\le2\kappa\rho-0.98\rho^2\). By (9) and \(\tan u\ge1/\sqrt3-(4/3)\rho\) the left side of (8), in its second form, is at least
\[
 2\kappa\rho+
 \left(\frac{0.45}{\sqrt3}-\kappa-0.60\rho\right)(2\rho-z).
\]
Since \(0.45/\sqrt3-\kappa>0.028\) and \(\rho<0.124\), the possible loss is at most \(2\rho(0.60\rho-0.028)_+\le0.98\rho^2\). This proves (8) in the last case.

The numerical comparisons use \(3.14159<\pi<3.14160,\ 1.73205<\sqrt3<1.73206\). The sine and cosine bounds at decimal arguments follow from their alternating Taylor sums through degrees 9–12. This completes the proof of (6).

### Interpretation

This calculation gives a universal sharp cost per half-turn of the interpolated ruling line, even with angular backtracking. It rules out \(|m|\ge3\) for the eight-fold trefoil and any proposed competitor of length below \(3\sqrt3\). It gives \(2\sqrt3\) for annular winding two and \(\sqrt3\) for Möbius winding one. It does not rule out the zero-winding annulus or a Möbius trefoil of winding one. Nothing here identifies turning or ruling winding with knot type.

## Angle and endpoint conventions after audit

As detailed in [the second review](pair-audit.md), take the angle of a general pair of **directed**, consistently labeled vectors in \([0,\pi]\) for the scalar endpoint test. All record angles and masses use the full lifted advance. The arguments requiring the endpoint test on this advance first bound it by \(\pi\). In the general optimization of (1) use \(\max(0,X_0)\) when the denominator is positive and the numerator could be negative. The advancing record applications with span below \(\pi\) have \(D>0\). When using the two-period cover, both the total length and the total angular drift double before division.

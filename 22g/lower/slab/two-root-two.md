# An angular cost above \(2\sqrt2\)

**Proposed theorem.** A unit-width knotted folded Möbius ribbon under the [moving cuts](moving-cuts.md) hypotheses, including no transverse intersections of relative interiors of actual projected creases, satisfies
\[
                            L>2.82885>2\sqrt2 .
\]
This refines slab-cost.md. The new inputs are the two alternatives and minimum variation in [shear-slab.md](shear-slab.md).

## 1. Pair selection and range

Use the normalized preliminary trim of length l. We may suppose \(l\le2.84\). Use the pair of [rotating cuts](rotating-cuts.md) and rotate by 45 degrees to axes x,y, ordered so \(t_x\le t_y\), where \(t_i\) is half the rim variation in coordinate i. Put \(t_x=1+h\). By [shear slab](shear-slab.md) we have \(h\ge.31\). As in slab cost, §2, for absolute velocity components \(a=|e_x|, b=|e_y|\),
\[
  M=\tfrac12\int_K\max(a,b)\ge M_*=(3+\sqrt3/2)/\sqrt2,\qquad
  N=\tfrac12\int_K\min(a,b),\qquad M^2+N^2\le l^2 .
\]
Write \(R=M+N=t_x+t_y\). By the moving cuts bound,
\[
 R\ge R(h)=2+h+\sqrt{1-h^2/4}\quad (h\le 2/\sqrt5),
 \qquad R\ge 2+4/\sqrt5\quad(h\ge2/\sqrt5).
\]
The first expression increases on the stated interval. Thus if \(h\ge .5\),
\(l^2\ge M_*^2+(R(.5)-M_*)^2>2.8306^2\), since \(M_*>R(.5)/2\), and we are done. Work henceforth on \([.31,.5]\).

## 2. Both paths in the narrow slab

Use the selection in [shear slab, §1](shear-slab.md), increasing h by arbitrarily small amounts first for the strict hypothesis and then taking limits. Let E consist of both paths on I. Put \(d=\sqrt{1-h^2}\). We have, up to errors tending to zero,
\[
   \operatorname{Var}_E x\le4h,\qquad
   \operatorname{Var}_E y\ge (2\sqrt2-1)d,\qquad
   a\ge\gamma(h)b\quad\text{on E},\qquad
   \gamma(h)=\frac{1-h^2}{P+h\sqrt{1+P^2-h^2}},\quad P=1.25 .     \tag{1}
\]
The x variation follows from the choice of slab and the slope bound is [thin slab, (2)](thin-slab.md). For overlapping ranges, the y variation is at least \(2d\). In the peak case split at the maximum. On each of the two pieces with parameter \(t=t_i\) of [shear slab, (1)](shear-slab.md), the y variation on the two rims together is at least
\[
                       tv+\max(0,tv+d-v),\qquad v\ge d .
\]
For \(t\ge1/2\) this is at least \(2td\). For \(t\le1/2\) its minimum over v is \(td/(1-t)\), at \(v=d/(1-t)\). Hence, taking t to be the smaller of the two parameters, the total is at least
\[
  d\big(2(1-t)+1/(1-t)-1\big)\ge d(2\sqrt2-1).
\]
This proves (1).

## 3. An angular estimate on the selected paths

Use the constants and quadratic
\[
    A=.98629,\quad B=.165,\quad e=.2,\quad
    z=h-.44,\qquad k=.03125-.1894z+.24z^2 .
\]
The letter e here denotes a scalar, separate from the unit tangent with components \(e_x,e_y\). Everywhere
\[
       1\ge A\max(a,b)+B\min(a,b)
\]
since \(A^2+B^2<1\). On E we claim
\[
       1\ge A\max(a,b)+B\min(a,b)+k(b-ea).                    \tag{2}
\]
If \(a\ge b\), use \((A-ek)^2+(B+k)^2\le A^2+B^2\), which holds since \(0<k<.060<2(Ae-B)/(1+e^2)\).

If \(b\ge a\), then \(q=a/b\ge\gamma(h)\) and we need
\[
                \sqrt{1+q^2}-A-Bq-(1-eq)k\ge0.
\]
Use the lower bound \(q\ge g=.41841-.7635z\). Indeed
\[
  \gamma'=-(1+\gamma^2)/\sqrt{1+P^2-h^2},\qquad
  \gamma''=\frac{(1+\gamma^2)(2\gamma\sqrt{1+P^2-h^2}-h)}
                       {(1+P^2-h^2)^{3/2}}>0
\]
on this interval, using \(\gamma(.5)>.373\). At .44, \(\gamma>.418427,\ -.76348<\gamma'<-.76347\), which verifies the lower bound by a tangent. The desired expression increases in q starting at \(g>.372\). At \(q=g\) call it D(z). Then \(D(0)>.000042,\ |D'(0)|<.00006\), and
\[
 D''=\frac{.7635^2}{(1+g^2)^{3/2}}-.48(1-.2g)-.3054 k'>.012
\]
using \(.372<g<.518,\ k'\le-.1606\). The tangent at zero is positive on \([-.13,.06]\). This proves (2). If the slope estimate in (1) is first used with an arbitrarily small error, (2) has only a uniformly vanishing error by continuity.

## 4. Integration

Integrate with respect to projected rim arclength, with multiplicity. Use (2) on E and the simpler inequality elsewhere. Then
\[
 l\ge (A-B)M_*+B R(h)+k V(h)=F(h),
 \qquad V(h)=(\sqrt2-.5)\sqrt{1-h^2}-.4h .
\]
Direct differentiation gives \(F(.44)>2.828867,\ |F'(.44)|<.0023\). Also \(F''>.37\) throughout the interval, since
\[
 F''=-\frac B{4(1-h^2/4)^{3/2}}+.48 V+2 k'V'
                     -k\frac{\sqrt2-.5}{(1-h^2)^{3/2}},
\]
and \(V>.914(.866)-.2,\ V'<-.69,\ k'\le-.1606,\ k<.060\). Thus
\[
                   l>2.828867-\frac{.0023^2}{2(.37)}>2.82885 .
\]
The numerical comparisons here use only square roots and rational operations. For example, at the reference point .44 use lower and upper endpoints differing by \(10^{-10}\) for each root, obtained by squaring. For \(V'<-.69\) use the left endpoint \(h=.31\). The conclusion has a uniform strict margin and therefore passes to the limit of trims.

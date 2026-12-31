# Charge a large ordinate range only once

Use [VECTOR](VECTOR.md) for the Möbius branch, now at \(3.33999<L<3.340\). Keep its notation. First, the split between the two localization tests is now at \(Q_x=.50\). The shear estimate \(p\ge(h+b)/a>0\), for \(h=-Q_x\), is used only through \(Q_x\le .42\), since we check \(b>.42\). On \(.42\le Q_x\le .50\) use instead
\[
 m^2(1-Q_x^2)>W^2(R-Q_x)^2 .
\]
The difference is a concave quadratic, so checking both endpoints suffices. This supplies the same comparison \(W A_{i,x}\le m\tau_i|Q_{i,y}|\). The code tests \(t/\alpha_d<.50\), where \(\alpha_d=m/(g+s)\) is the mixed-return threshold in VECTOR. The positive-component vertical-order comparison uses \(J^2<1-.50^2\).

## Two choices of reference direction

For a central interval of width v with margins \(m=(D-v)/2\), suppose the localization and return arguments of VECTOR apply. The signed overlap count from §5, before its last relaxation, gives
\[
 v\le\int_{w=0}(-x')_+ +\int_{w=1}(x')_++\int_{w=2}x'
\]
in the limit of compact exhaustion. Denote the arclength tangent of P by T. Take any measurable unit reference vector F, allowed to change along P, with \(F_x\ge\alpha>0,\ |F_y|\le\beta\). Put
\[
 c=\kappa/\sqrt{1-\kappa^2},\qquad p_0=\alpha-c\beta>0 .
\]
If \(r>0\) satisfies
\[
 2rp_0\ge1,\quad 2(1+rp_0)\ge3(1+c^2),\quad
 8(1+rp_0)^2\ge9(1+c^2)(1+2r\alpha),
\]
then
\[
                  v\le r\int_P(1-F\cdot T).                         \tag{H}
\]

Indeed let \(\mu=2(1+rp_0)/(3(1+c^2))\ge1\) and G be the sum of the covering signs as in VECTOR. Bound the integrands by \(r(1-F\cdot T)+\mu(wx'-cG y')\). Off the cover this follows from \(|rF-(1,0)|\le r\), since \(2rF_x\ge1\). The zero comparison at \(w=1\) uses \(\mu(1+c^2)\le 2rp_0\). For comparison against \(x'\) at \(w=1,2\) the squared norm test after subtracting \(r^2\) is bounded above by
\[
 (1-\mu w)^2+\mu^2w^2c^2+2r((1-\mu w)F_x+\mu w c|F_y|)
 \le 1+2r\alpha-\frac{8(1+rp_0)^2}{9(1+c^2)}\le0.
\]
Here \(1-\mu w\le0\), and \(w^2-3w=-2\) at both values. The signed correction integrates to a nonpositive number. This proves (H).

## The dichotomy

First attempt the usual proof on the entire box, with \(V=\rho(S-D)+10^{-6}\), \(m=(D-V)/2\). If that does not suffice, take \(0<Y<\sqrt A\), where \(A=(S^2-D^2)/4\). Each box may use its own ratio \(Y/\sqrt A\).

* If the total ordinate **range** of P is at most Y, the prefix and suffix at a singleton each have diameter below one as soon as \((D-m)^2+Y^2<1\). Also \(|P_y|\le Y\), so use Y instead of \(\sqrt A\) in (6). Use the full W in (4) and (5). All remaining wide-window tests are unchanged, so VECTOR §5 gives a contradiction.
* If the range exceeds Y, select two points on P in order with ordinate difference exactly Y in absolute value. Write U for their displacement. By adding the two outer displacements, \(|U|+|E-U|\le S\). The ellipse with foci 0 and E gives \(U_x,D-U_x\ge X\), where
\[
     X=\frac{D-S\sqrt{1-Y^2/A}}2>0 .
\]
Choose F along U on the selected subarc and along \(E-U\) on its complement, in both cases normalized. Thus one can take
\[
 \alpha=X/\sqrt{X^2+Y^2},\quad \beta=Y/\sqrt{X^2+Y^2}.
\]
The total deficit against this F is \(S-|U|-|E-U|\le S-\sqrt{D^2+4Y^2}\), by adding the two vectors after reflecting the second ordinate. Now apply the full clearance tests on an interval of width **strictly greater** than \(r(S-\sqrt{D^2+4Y^2})\), using its own margin in every test, the original three-segment diameter test and the full \(\sqrt A\) in (6). This contradicts (H). The second interval need not have the same width as the first.

The vertical-range split is made only if \(A>0\). The two choices cover all ribbons, regardless of which pairs realize the ordinate extrema. No assumption that P is a graph occurs in (H).

## Successive bounds

Apply the [angular argument](FEEDBACK.md) at the new target, with unchanged test angles and the following consecutive steps.

| Upper endpoint of excluded gap interval | Proved center width | Cap for next step |
|---|---|---|
| .060 | .1645 | 3.929 |
| .066 | .1699 | 3.890 |
| .070 | .1734 | 3.864 |
| .073 | .1760 | 3.845 |
| .0752 | .1780 | final concentration |

The first gap interval starts at zero without an angular cap. The program checks the scalar implications at each step. The angular proof uses no joint lower estimate on perpendicular center widths.

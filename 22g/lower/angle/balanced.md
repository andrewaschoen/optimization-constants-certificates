# Pair balance and a four-angle criterion

This argument works in the [strict finite model](../gate/model.md) for width one, with the projected relative interiors of actual creases free of transverse intersections. The main geometric inputs are [the barrier of strict alternating lines](../gate/dual-lines.md) and [the sharp open span](sharp-span.md). No bound on the number of creases is needed.

## 1. A pose with four actual gates

Write \(Q(s)\) for the continuously transported straight ruling, with lifted angle \(\theta(s)\). On the developed cover let \(\theta(s+L)=\theta(s)+m\pi\), and place the station labels \(s_1<\cdots<s_4<s_1+L\). Let \(\nu\) be the lifted angle of a separating line's normal. Set
\[
             f=(\theta_1+\theta_3)/2-\nu,\qquad
             g=(\theta_2+\theta_4)/2-\nu .
\]
If \(4\nmid m\) or \(m=0\), there exist four cyclically alternating **actual** creases and a strictly separating oriented line with
\[
                              fg\le0 .                       \tag{1}
\]
The same conclusion holds with either average replaced by any continuous function of that pair which commutes with common angle shifts, with the same shift law as the average.

Indeed, follow [the one-gate replacements of §5](../gate/dual-lines.md). The signs of the slots remain fixed. A path to the opposite line changes \(\nu\) by \(k\pi\) for an odd k, while the stations shift by h slots for an odd h. Use four successive copies so that each individual slot advances by h periods. On each copy, motions of the line retain the same four actual creases. Jumps replace just one gate, keeping the strict signs at the same line, and interpolate the slot labels only to continue the lift. The other three gate labels are unchanged during that interpolation. In particular **one of f and g is unchanged at every jump**. The net change after four copies, for either function, is \((mh-4k)\pi\), nonzero under the stated hypotheses. Repeat in both directions. Some finite segment goes from both values positive to both negative or conversely. If their signs always agreed strictly on the actual poses, the common sign could not change during line motion by continuity or across a jump by its unchanged value. This proves (1). For \(m=0\) the same argument works for any two continuous functions of the two pairs of lifted angles, respectively, before subtracting \(\nu\), as both functions return to their original values.

For the special case \(m=0\) one needs only the ordinary essential loop on the oriented cylinder from [the first paragraph of the barrier proof, §3](../gate/dual-lines.md). Refine overlaps along this loop by the same one-gate replacements. Iterate the loop in both directions. The lifted normal angle diverges with opposite signs while all four ruling angles remain bounded by periodicity. The preceding common-sign argument then applies to every nontrivial knot without the antipodal-loop refinement.

## 2. Four variables when the core is annular

Suppose \(L<3.316\). [The sharp winding bound](../gate/pair.md) gives \(L\ge\sqrt3|m|\). An annulus has m even, hence here zero. [The sharp open angular debit](sharp-span.md) now gives
\[
 \operatorname{osc}\theta\le(L+2F)/c_0<3.048,
 \qquad c_0=2\sqrt3/\pi>1.10265,\quad 0<F<.0215 .
\]
Use an actual pose from §1. Write the inclinations \(x_i=\theta_i-\nu\) with their real lifts. One opposite pair has nonpositive sum, the other nonnegative. Reflect the angular coordinate if necessary to make the former pair contain an inclination of largest absolute value. After cyclically renaming and if necessary reversing the traversal, the four inclinations are
\[
                       (-a,-d,b,c)
\]
with
\[
       0\le c\le a,\quad |b|\le a,\quad |d|\le c,\quad
                         a+c\le3.048,\quad a+b\le3.048.              \tag{2}
\]
Indeed a pair of nonpositive sum with an extremal magnitude contains the negative of that magnitude, and c is the larger member of the other pair. Reflection exchanges the signs of both sums. All four arcs are between the two displayed pairs. In particular for adjacent inclinations \(x,y\),
\[
                    m_0=|x+y|/2\le1.524,\qquad h=|x-y|/2\le1.524 .
\]
Both bounds follow from \(|x|+|y|\le a+c\), with no acuteness requirement.

Let Y denote \(Q\)'s normal component, equal to \(r\cos x\), with \(r=\sqrt{1+p^2}\) where p is signed longitudinal shear. Each rim separately has length L. A high gate pays at least \(|Y|\) twice on its farther rim, once per adjacent arc. The same holds at a low gate. Thus when both members of one opposite pair have cosines of the same sign, their two farther ends lie on one material rim, and
\[
             L\ \ge\ 2(|\cos x_i|+|\cos x_{i+2}|).             \tag{3}
\]
In fact the variation of the normal coordinate on each adjacent rim arc dominates its distance from the separating line at the farther end. No other selected gate of that same sign lies on this arc. The verifier can use (3) when strict cosine signs are known and matching. A zero contribution is always harmless.

## 3. Three arc lower bounds

Write \(K(x,y)\) for any valid lower bound on twice the core length of a forced arc. It is legitimate to maximize the following alternatives independently on all four arcs.

First, the angular estimate and [open span](sharp-span.md) give
\[
                   K\ =\ \max(2h,\ 2.2053 h-.043).            \tag{4}
\]
Second, use [the one-dimensional phase bound](phase.md). It extends to the full range of present inclinations by setting
\[
 B_*(x)=
 \begin{cases}B_0(|x|),& |x|<\pi/2,\\|\cos x|,&\pi/2\le|x|\le3.048.\end{cases}
\]
Then
\[
                           K\ =\ B_*(x)+B_*(y).                \tag{5}
\]
To see the extension use \(z=\arccos(\cos\theta)\in[0,\pi]\) along the arc, with \(\theta\) measured relative to the selected normal. The favorable and unfavorable speeds are still \(\sin(z+u)\) and \(\sin(u-z)\) with \(u=\arctan(\lambda p)\). The former is at least the latter since \(2\sin z\cos u\ge0\). The proof of (1) of the phase bound with \(z_0=0\) works unchanged. Its integrand is used only where \(-\pi/2<w=z+u<W\le\pi/2\). Replace each endpoint height by \(|\cos x|\sec u\) since the whole gates are strictly separated. At an obtuse endpoint drop the nonnegative integral and use \(\sec u\ge1,\ \sin W\le1\). At an acute endpoint the old lower bound applies. At \(z=0,\pi\) on positive-length intervals, the shear derivative vanishes almost everywhere, as needed for the derivative argument.

For interval purposes \(B_0\) is nonincreasing. In the integral expression (1) of the phase bound with \(z_0=0\), fix u and W and divide the single-end bracket by \(\sin W\). Increasing x on \([0,\pi/2]\) decreases the endpoint height and cannot increase the nonnegative integral. The infimum over the same fixed ranges \(0\le u<\pi/2,\ 0<W\le\pi/2\) therefore has the same monotonicity.

Third, let \(0\le\rho<1\) and set
\[
              \gamma=\arctan(\rho\tan h),\quad C=\cos(m_0-\gamma).
\]
Whenever the radicands are nonnegative, use
\[
               K=\sum_{\pm}\sqrt{(1\pm\rho)^2C^2-\rho^2}.      \tag{6}
\]
In particular \(\rho=0\) gives \(K=2\cos m_0\). This is a version of [unequal endpoint weights](charges.md), now including obtuse inclinations.

Reflect and exchange the two endpoints for this calculation so that \(x=m_0+h\) and \(y=m_0-h\). The normal component at y is positive. Charge its outward rim with weight \(1+\rho\), the other with weight \(1-\rho\). Their material lengths have sum \(2\ell\) and absolute difference \(|p_x-p_y|\). Pair the absolute normal and transverse-coordinate speeds along each rim with the coefficients
\[
       (P,k)=((1+\rho)\cos(h-\gamma),(1+\rho)\sin(h-\gamma)),
 \qquad (|R|,k)=((1-\rho)|\cos(h+\gamma)|,(1-\rho)\sin(h+\gamma)).
\]
Here \(R=(1-\rho)\cos(h+\gamma)\). The two k values agree since \(\tan\gamma=\rho\tan h\). Also \(P\ge|R|\) by the lengths of the coefficient vectors. By Cauchy's inequality, the weighted total rim length dominates the sum of the integrated pairings.

The normal contribution is at least \(P r_y\cos y+R r_x\cos x\). When \(\cos x\ge0\), the outward ends lie on opposite rims and \(|R|\ge R\). When \(\cos x<0\), both outward ends are on the heavier rim and \(P\ge|R|\) suffices. The transverse contribution is at least \(k(r_x\sin x-r_y\sin y)\), by variation of the difference of the two rim coordinates. Combining terms gives
\[
  2\ell + \rho(|p_x|+|p_y|)
      \ge (1+\rho)C r_y + (1-\rho)C r_x .
\]
Finally \(C>0\), and \(M\sqrt{1+p^2}-\rho |p|\ge\sqrt{M^2-\rho^2}\) for \(M\ge\rho\). This proves (6).

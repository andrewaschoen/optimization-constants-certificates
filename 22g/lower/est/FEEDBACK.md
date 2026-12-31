# Iterating the diameter and angular estimates

Let \(T=3.340\), \(3.33999<L<T\), \(D_L=(L+1/L)/2\), and \(z=D_L-D\) for the actual projected diameter D. The following table lists the **inputs and outputs in order**. The cap c bounds \(\max \mathcal S-3v\) in [the crease estimate (2)](VECTOR.md). Every row uses at most the cap proved at the end of the preceding row.

| Interval excluded for z | Input cap c | Resulting lower bound v on every center width | Next cap |
|---|---|---|---|
| \([0,.060]\) | none | .1645 | 3.929 |
| \([.060,.066]\) | 3.929 | .1699 | 3.890 |
| \([.066,.070]\) | 3.890 | .1734 | 3.864 |
| \([.070,.073]\) | 3.864 | .1760 | 3.845 |
| \([.073,.0752]\) | 3.845 | .1780 | final integration |

Apply [the height argument](HEIGHT.md) in each row with the diameter, clearance and counting estimates of [VECTOR](VECTOR.md). The argument never uses an improved center width in the exclusion that establishes it. At the end of a row, the [radius, center and directional estimates](../README.md) give
\[
 F=3+\sqrt{3}/2+2v,\qquad
 \mathcal S(\theta)=t(\theta)+t(\theta+H)\ge F,
 \qquad \max(t(\theta),t(\phi))\ge2|\sin(\theta-\phi)|+v,\qquad H=\pi/2 .
\]
Here \(t\) is half the variation in that direction of the single Möbius rim. Both lower bounds are uniform. A larger sum available for a particular type of cut cannot be integrated as a uniform sum unless every direction has that improvement.

The rim length is \(2L\). Each edge contributes half its absolute scalar projection to t, a support function of period \(\pi\). Hence \(\mathcal S\) is a support function with period H, and
\(\int_0^H\mathcal S=2L\).
At an angle maximizing \(\mathcal S\), a supporting vector has length exactly \(\max\mathcal S\) and points along the maximizing direction. Indeed its length cannot exceed the global maximum and its projection already equals that maximum. Integrate its cosine projection on an arc of radius \(w=.25\), and use F elsewhere. This gives
\[
 L\ge(\max\mathcal S)\sin w+F(\pi/4-w).
\]
In the first four rows the verifier checks
\((c_{\rm next}+3v)\sin w+F(\pi/4-w)>T\),
so the next cap holds. The cap uses four rim marks and the six-crossing intervals through the center set. This is where the layer-order restrictions act on the slope of a returning crease.

## Final concentration

Here is an unscaled form of the [balanced oblique argument](../gate/oblique-cost.md). We use fixed rational test angles throughout, in radians. Write
\[
 M=4+2v,\quad r=.249,\quad k=.0685,\quad Z=.2437,\quad u=.0336,\quad
 p=Z-2u=.1765,\quad \delta=p/2-k=.01975 .
\]
On the circle of circumference H let \(\mathcal D=\{\mathcal S\ge M\}\). It is nonempty. The continuous function \(t(\theta)-t(\theta+H)\) reverses sign under a shift by H, and at a zero each term is at least \(2+v\).

The verified inequalities are
\[
 \begin{aligned}
  F(H/2-r)+M\sin r/\cos k &>T,\\
  F(H/2-r)+M\sin r+M\sin\delta-F\delta &>T .
 \end{aligned}                                                     \tag{1}
\]
By the same cosine integration as before, the first forces \(\max\mathcal S<M/\cos k\). Every point of \(\mathcal D\) has a supporting vector of length at least M and angle within k of that point. If two points of \(\mathcal D\) had circular distance at least p, these supporting directions would have circular distance at least \(2\delta\) modulo H. Each half of the shorter gap would admit a cosine interval of length \(\delta\), and each half of the longer one an interval of length r because \(0<\delta<r<H/4\). Use the rotated supporting vectors by periodicity, with F on the unused part. This contradicts the second inequality in (1).

Since \(3p<H\), the compact set \(\mathcal D\) lies in an arc \([a,b]\) of length strictly below p, with both endpoints in the set. Indeed lift members to within p of a fixed member. Their extreme separation is below \(2p<H-p\), so must be below p by the circular distance bound.

## Balance before integrating

On \((b,a+H)\), one orthogonal variation is at least \(2+v\), the other strictly smaller. By continuity the order is fixed. Choose the lift shifted by H if necessary so \(t\ge2+v\) there. At \(c=a-u\),
\(t(c-u)<2+v\le t(c+H+u)\), using \(a-2u+H\in(b,a+H)\) and the limiting value at \(a+H\). At \(c=b+u\) the order is reversed by the endpoint b and the interior point \(b+2u\). Thus some \(c\in[a-u,b+u]\) balances the pair. Define
\[
 X(s)=\tfrac12(t(c-s)+t(c+H+s)),\qquad Y(s)=X(-s).
\]
The oblique inequality at the balanced pair gives \(X(u)\ge2\cos(2u)+v\). This retains the full additive v. For \(Z-u\le s\le Z+u\), both \(c+s\) and \(c+H-s\) belong to the high interval \((b,a+H)\), since \(Z-2u>b-a\) and \(Z+2u+p<H\). Hence \(Y(s)\ge2+v\) there. Everywhere,
\[
 X(s)+Y(s)=\tfrac12(\mathcal S(c-s)+\mathcal S(c+s))\ge F.
\]
For each support function the sum at symmetric angles is at least twice the central value times the cosine of the offset, by testing a supporting vector for the central angle. Apply this to X about u. Because \(Z+u<H/2\), integration gives
\[
 \begin{aligned}
 L &= \int_0^{H/2}(X+Y)\\
   &= \int_{u-Z}^{u+Z}X + \int_{Z-u}^{Z+u}Y
                         +\int_{Z+u}^{H/2}(X+Y)\\
   &\ge 2(2\cos(2u)+v)\sin Z+M u+F(H/2-Z-u)>3.340 .
 \end{aligned}
\]
This contradicts \(L<T\). No reflection symmetry of the variation or of the ribbon has been assumed.

## Finite checks

The [primary checker](../height_integer.py) rounds every endpoint outwards on a grid of mesh \(10^{-18}\). It uses integer square roots, Machin's identity and alternating series with next-term enclosures. For each band it covers the full length interval on every box, subdividing only z and \(\lambda\) with shared endpoints. Choice of a splitting coordinate affects efficiency only. For positive horizontal component above .50 the inner subdivision covers from a rounded-down threshold through one. The two estimates tested in (6) of [the chord argument](VECTOR.md) use the same upper bound X on the displacement of the actual point. The controls require rejection of a truncated cover and an excessive center width.

The [second implementation](../height_decimal.py) reuses the directed 30-digit arithmetic of [the earlier Decimal checker](../checked_dec.py). It uses \(e=2Lz(1-\lambda)(1+t/(R_0+D))/(g_0+g)\), ten cap trials, a different outer split rule and a bisection starting from the full inner interval. For (4) it checks Bernstein coefficients on subintervals. For a quadratic with symmetric polar form P, the value at \((1-t)u+tv\) is
\((1-t)^2P(u,u)+2t(1-t)P(u,v)+t^2P(v,v)\).
For (6) it divides the distances by \(\tau\) first. Only the primary checker is required for the numerical proof. The second check uses the same mathematical reductions. In the large-height branch it solves the quadratic for a trial multiplier and checks every required inequality on that trial. The primary check instead tests a finite list of multipliers.

# Iterating the diameter and angular estimates

Let \(T=3.350\), \(3.34999<L<T\), \(D_L=(L+1/L)/2\), and \(z=D_L-D\) for the actual projected diameter D. The following table lists the **inputs and outputs in order**. The cap c bounds \(\max \mathcal S-3v\) in [the crease estimate (2)](VECTOR.md). Every row uses at most the cap proved at the end of the preceding row.

| Interval excluded for z | Input cap c | Resulting lower bound v on every center width | Next cap |
|---|---|---|---|
| \([0,.056]\) | none | .1562 | 4.030 |
| \([.056,.060]\) | 4.030 | .1598 | 4.004 |
| \([.060,.063]\) | 4.004 | .1625 | 3.984 |
| \([.063,.065]\) | 3.984 | .1643 | 3.971 |
| \([.065,.067]\) | 3.971 | .1660 | 3.958 |
| \([.067,.068]\) | 3.958 | .1669 | 3.952 |
| \([.068,.069]\) | 3.952 | .1678 | 3.945 |
| \([.069,.070]\) | 3.945 | .1687 | 3.939 |
| \([.070,.071]\) | 3.939 | .1696 | 3.932 |
| \([.071,.072]\) | 3.932 | .1704 | 3.926 |
| \([.072,.073]\) | 3.926 | .1713 | 3.919 |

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

## Final step

The last height band gives \(D<D_L-.073\). We will use \(D\le1.7513\) and \(R<.923\). The estimate of \(\max \mathcal S-3v\) can be applied again with any stronger uniform width proved on a subinterval of radii. In each use the two-wall and no-good-cut floors dominate \(3+\sqrt3/2+2v\) independently of the sector argument. This avoids using the new joint width to establish itself.

Use [the four-mark test](SECTOR.md). The [sector checker](../sector.py) uses a spatial mesh of a millionth, integer square roots and the same primary fixed-point functions as the diameter proof. The [second sector checker](../sector_alt.py) uses separate comparisons of the three angles and a one-dimensional subdivision. An offending point in a given vertical strip would have \(y>\sqrt{1-(x-a)^2}-b\). Substitute a lower bound on this y into the distance tests, which use only its nonnegative part and lower bounds nondecreasing in it. There is no assumption that the physical rim is a graph. The second checker compares sums of radicals by squaring and uses the Decimal routines for the trigonometric and scalar tests. Both checkers use the same table of rational parameters. The two-dimensional negative control asks for an excessive center ordinate of .3.

## Finite checks

The [primary checker](../height_integer.py) rounds every endpoint outwards on a grid of mesh \(10^{-18}\). It uses integer square roots, Machin's identity and alternating series with next-term enclosures. For each band it covers the full length interval on every box, subdividing only z and \(\lambda\) with shared endpoints. Choice of a splitting coordinate affects efficiency only. For positive horizontal component above .50 the inner subdivision covers from a rounded-down threshold through one. The two estimates tested in (6) of [the chord argument](VECTOR.md) use the same upper bound X on the displacement of the actual point. The controls require rejection of a truncated cover and an excessive center width.

The [second implementation](../height_decimal.py) reuses the directed 30-digit arithmetic of [the earlier Decimal checker](../checked_dec.py). It uses \(e=2Lz(1-\lambda)(1+t/(R_0+D))/(g_0+g)\), ten cap trials, a different outer split rule and a bisection starting from the full inner interval. For (4) it checks Bernstein coefficients on subintervals. For a quadratic with symmetric polar form P, the value at \((1-t)u+tv\) is
\((1-t)^2P(u,u)+2t(1-t)P(u,v)+t^2P(v,v)\).
For (6) it divides the distances by \(\tau\) first. Only the primary checker is required for the numerical proof. The second check uses the same mathematical reductions. In the large-height branch it solves the quadratic for a trial multiplier and checks every required inequality on that trial. The primary check instead tests a finite list of multipliers.

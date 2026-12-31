# Möbius bound at 3.363

Assume a unit-width competitor of length \(3.36299<L<T=3.363\). The reduction to this interval by width restriction is as in [the preceding proof](../clearance/Mobius.md). Use its §§1–5 with the following replacements. The geometry of the cuts and the lift is as in the [earlier guide](../lower/README.md). All decimals specifying inputs or cutoffs below are exact.

## 1. Diameter and angular caps

Run the variation and mixed-branch estimates of §1 unchanged, including the splits .37 and .53, with the new length interval. Write \(z=(L+1/L)/2-D_{\rm actual}\). The [integer check](mobius/height_integer.py) bisects either z or the normalized diagonal deficit, then covers the permitted absolute vertical half-variation in each box as needed. Multiplier bisection is only a search for witnesses. Each multiplier used to shorten the central window passes all three signed tests. The [Decimal check](mobius/height_decimal.py) uses the fractional variation instead. Neither check discards an unresolved box.

Use the following rows for §2, beginning with no cap at \(z=0\). A row excludes z from the previous endpoint through its displayed endpoint. From that exclusion the radius and minimum center-width estimates give v. The next cap applies to \(\max\mathcal S-3v\), where \(\mathcal S\) is the sum of perpendicular half-variations. Only then is this cap available for the following row.

| Upper z | v | Next cap |
|---|---|---|
| 0.059 | 0.152829 | 4.106875 |
| 0.062 | 0.1555 | 4.087302 |
| 0.064 | 0.157277 | 4.07428 |
| 0.066 | 0.15905 | 4.061287 |
| 0.068 | 0.160821 | 4.048309 |
| 0.07 | 0.162589 | 4.035353 |
| 0.071 | 0.163471 | 4.028889 |
| 0.072 | 0.164353 | 4.022426 |
| 0.073 | 0.165234 | 4.01597 |
| 0.074 | 0.166114 | 4.009521 |
| 0.075 | 0.166994 | 4.003072 |
| 0.076 | 0.167873 | 3.996631 |
| 0.0765 | 0.168312 | 3.993414 |
| 0.077 | 0.168751 | 3.990197 |
| 0.0775 | 0.169189 | 3.986987 |

All widths used here are in \([.15,.20]\). In each row the checks verify the two-wall estimate and
\[
 (\mathrm{cap}+3v)\sin(1/4)+(3+\sqrt3/2+2v)(\pi/4-1/4)>T .
\]
The last row gives \(D_{\rm actual}<D=1.75268\), enclosing radius \(R<.924\) and minimum center width at least \(V=.169189\). Here and below R denotes the enclosing radius, not the complementary diagonal length. The hypotheses \(R<1\) and \(T<3.377\) for the [three-ray argument](../lower/gate/three-rays.md) hold whenever it is used.

## 2. Three contacts and rim width

For \(R\le .90975\) the [minimum-width lemma](../lower/gate/center-minimum.md) gives center width at least .1939. For larger radii take the 19 consecutive rows in [the sector data](mobius/sector.py), in millionths. These have \(3R_1^2<D^2<4R_0^2\) for row endpoints \(R_0,R_1\), ruling out a diametrical pair of contacts. Use the enclosing contact triangle of §3. We sharpen the two-wall calculation by keeping the dependence of its two shorter sides on the **same** largest angle.

In a three-contact case take the actual radius R and upper bound D for all pair distances with \(D<2R\). The rim width in every direction is at least
\[
 H(R,D)=\frac{D^2}{R}\sqrt{1-\frac{D^2}{4R^2}}.
\]
For the empty comparison range \(D<\sqrt3 R\) there cannot be three contacts surrounding the center. Otherwise write angles of the acute contact triangle as \(\alpha\ge\beta\ge\gamma\), so \(\pi/3\le\alpha\le A=\arcsin(D/(2R))<\pi/2\). Its least width is its altitude to the longest side. This altitude is \(2R\sin\beta\sin(\alpha+\beta)\). For fixed \(\alpha\) the derivative in \(\beta\) after division by \(2R\) is \(\sin(\alpha+2\beta)\le0\), since \(\alpha+2\beta\ge\pi\) and \(\alpha+2\beta<2\pi\). Evaluate at \(\beta=\alpha\). The resulting \(2R\sin\alpha\sin(2\alpha)\) is decreasing for \(\alpha\ge\pi/3\) as \(2\sin^2\alpha\cos\alpha\) has derivative \(2\sin\alpha(2-3\sin^2\alpha)<0\) there. Substitute A to obtain the assertion. Equality in the triangular comparison is attained by two sides D.

In a band \([r,s]\) use \(H(r,D)\), since \(H\) increases with R when \(D>\sqrt2R\), which holds throughout the feasible band.

Thus for each row take \(H=\max(1,H(R_0,D))\). The first bound comes from reversal of a unit ruling. By [radial width](../lower/gate/radial-width.md) the sum of actual rim and center widths in any direction is at least \(\sqrt{H^2+4(1-R_1^2)}\). Use this sum in the [two-wall estimate](../lower/gate/radial-two-wall.md), with the row's minimum center width v for its other direction. In the initial range through .90975 use just \(H=1\) and \(v=.1939\).

## 3. Joint center widths and contradiction

Use the physical rim order, three-gap comparisons, charge subdivision and cap of §3 with the new D and T. For each radius row the data specify a lower width v, a cap established using that v alone, a comparison parameter p and a list of cells for the smaller long-side charge minus p. Each cell gives signed center coordinates. The tests are those of §§3–5. In particular the label of the larger charge is fixed throughout a cell, and a reflection to test a center with the other sign also swaps the two charges. No symmetry of the ribbon is imposed. The rounding of the largest charge is upward, \(P=(1+\lfloor10^6\sqrt{D^2-1}\rfloor)/10^6\).

The [rectangle check](mobius/sector.py) and [vertical-section check](mobius/sector_alt.py) each establish membership of all the listed centers and use two different angular meshes. For every perpendicular pair they give a combined width of at least \(J=.3878\), clipping **each** center width above at .22. All individual widths are at least V. In the small-radius range use \(2(.1939)=J\) directly. The two-wall sums above exceed \(F=3+\sqrt3/2+J\) throughout.

The one-wall and nested arguments of §4 apply since \(V>.15\) and \(F-3-2V<1\). They give the same floor F for \(\mathcal S\). Apply the quarter-turn balance argument there with the continuous clipped widths of the actual center set. It gives \(\max\mathcal S\ge4+J\). Hence
\[
 L\ge(4+J)\sin(1/4)+F(\pi/4-1/4)>3.3630494>T .
\]
This contradicts the initial hypothesis. The final numerical slack uses that hypothesis throughout the proof. It gives no further extension of the cutoff on its own.

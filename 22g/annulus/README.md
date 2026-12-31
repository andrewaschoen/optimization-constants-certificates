# A proposed lower bound of 3.36 for knotted folded ribbons

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

For [problem 22g](https://github.com/teorth/optimizationproblems/blob/7ae97081fe22dddf0032de7b07a399c08e6e44ae/constants/22g.md), take the polygonal core length divided by full width. Require disjoint projected fold segments and (L1)–(L3) as specified there. The two lower bounds are

| Type | Proposed lower bound | Proof |
|---|---|---|
| Annulus | 3361/1000 | [Annulus](Annulus.md), with [Diagonal](Diagonal.md), [Separation](Separation.md) and [Cap](Cap.md) |
| Möbius strip | 84/25 | [Möbius proof and two finite calculations](../clearance/README.md) |

Each holds for every individual admissible finite folding of that type with a nontrivial core. Thus even sequences changing the knot, parity and number of folds have lower limit at least \(84/25\). There is no symmetry assumption. The [upper construction](../upper_trefoil/) still leaves a global gap. The [ordered visits result](../local/Visits.md) concerns a neighborhood of its limiting polygon.

## What to check

The [previous proof guide](../lower/README.md) supplies the model, lift and common lemmas. For annuli we use its winding bound, open angular span and essential alternating path. The earlier four-variable interval cover is unnecessary. The new diagonal argument prices both ends of an arc even if intermediate folds leave the angular range of the ends. At the selected configuration, joint disjointness forces one opposite pair to pay for its distance from horizontal. The signed lengths along both rims of a short arc then rule out the other pair.

Some checks that matter for the geometric argument follow.

* Only the distinct cap data at the two constant-sign poles are needed in the [cutting argument](../lower/gate/dual-lines.md). They are distinct for any nontrivial core, including a repeated connected sum. The essential circuit can be traversed in either direction. A one-slot transition leaves three fixed signs at the same line.
* The two fixed rim endpoints at a gate are exchanged in their longitudinal order when the traversal reverses. In the small-angle comparison the two diagonal charges use opposite shears. Grouping by crossing also covers two small angles on the same-sign edge.
* In the diagonal with \(H>R\), \(U\) is an upper bound on the absolute tangent coordinate. Substituting it in a distance lower bound when \(S_i<U\) would be invalid. Section 1 treats this case separately.
* Disjoint normal intervals are allowed in the near/far test. Taking absolute values before summing the two signed differences would lose the identity in Separation §2. The coefficient of the second length there can be negative. In Cap, \(2P_{12}=2\,\mathrm{len}_A(12)+p_2-p_1\). For example \(p_1=.3,p_2=.1,P_{12}=.4\) gives A length .5 and B length .3, so the reversed correction would give 1.2 in place of .8. The short-arc upper bound retains the entire \(\delta\).

## Reproduction

In this directory run the following with Python 3.10 or later and assertions enabled. Only the standard library is needed.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -IB replay.py
~~~

The [first check](check.py) uses [integer endpoints](fixed.py) in units of \(10^{-14}\), Machin's formula in [constants](constants.py) and the displayed derivatives. The [second check](second.py) uses rational intervals rounded out to \(10^{-23}\), \(\pi/4=\arctan(1/2)+\arctan(1/3)\), midpoint Taylor bounds with derivative bound one for sine, cosine and arctangent, half-angle tangents, and automatic differentiation of the two supporting functions. For sine and cosine the missing Taylor coefficient directly before the first omitted term is zero. Arctangent uses the alternating remainder. Both checks bound the scalar comparisons in the proof. Neither checks knot topology or the geometric reductions.

The [recorded output](annulus.txt) includes four expected rejections. The [driver](replay.py) perturbs the target, a support weight, the residual budget and the derivative seeds. An interruption or failed assertion on the original inputs is inconclusive. For the Möbius part, run the same two commands separately in [clearance](../clearance/README.md). Its original proof and calculations are unchanged.

## Credits

Andrew Adams Schoen directed this work and authorized submission. OpenAI Codex developed the annular proof and software. A separate Codex mathematical review contributed the acute selection, developed diagonal, simultaneous near exclusions, inner arc comparison, supporting planes and depth estimate. The two scalar implementations were written as automated cross-checks and share the mathematical argument. Earlier contributions, including those of Grok Bot, are credited in the [previous guide](../lower/README.md). No independent human review or formal verification is claimed.

The new notes and software are supplied under the [Apache License 2.0](LICENSE). Earlier sources retain their existing terms.

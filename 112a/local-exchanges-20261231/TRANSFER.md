# Applying the second estimate for the same corner rule

Andrew Adams Schoen · 31 December 2026 · Unrefereed, conditional on the earlier computations

The [local exchange proof](https://github.com/andrewaschoen/optimization-constants-certificates/blob/007d1654b8345d18982fac708262cefaceda82de/112a/local-exchanges-20261231/PROOF.md) proves an additional saving above the realized gain of M. Gupta’s dominant-corner rule. Denote the unit-intensity Palm mean of that realized gain by $s_G$. The comparison gives

$$
 C_{112a}\le C_{109a}-s_G-0.00013839.
$$

Both programs in [Gupta’s stage 3 note, §§2–7](https://github.com/mnn31/random-steiner-tree-constant/blob/05a26509e4d444ed7a803293ebabf53ab28a9775/stage3/NOTE.md) bound the same accepted family. In each class and outer cell the integral of eligible gains less an upper estimate for rejected gains is a lower bound for accepted gains. Zero is another lower bound, so taking the larger of the two on that cell preserves the inequality. Different subdivisions and improvements to the rejection estimate can therefore change the numerical floor without changing the rule used in the comparison. Use one floor at a time.

Using [T. Coleman’s estimate](https://github.com/c1theo/c109a-euclidean-mst-certificate/tree/c6f1c38977c1128b96383a0eb01cb63433900478) of $328447/500000$ in both cases gives the following two implications.

| Assumed lower bound on $s_G$ | Conditional upper bound for $C_{112a}$ |
|---|---|
| 0.0072697, the value supported by both programs | 0.656894 − 0.0072697 − 0.00013839 = **0.64948591** |
| 0.0073627, from program 2 at mesh 1/64 alone | 0.656894 − 0.0073627 − 0.00013839 = **0.64939291** |

Gupta deliberately gives the smaller saving as the headline value. The stronger conclusion here uses the separately reported [program 2 estimate](https://github.com/mnn31/random-steiner-tree-constant/blob/05a26509e4d444ed7a803293ebabf53ab28a9775/stage3/program2/CHECK.md). The first conclusion remains available if a reader requires both programs to reach the adopted floor.

## Arithmetic check

Download the pinned [plaintext checkpoint](https://github.com/mnn31/random-steiner-tree-constant/blob/05a26509e4d444ed7a803293ebabf53ab28a9775/stage3/program2/ck64_t5.txt) without changing its bytes. The SHA-256 digest is 02b606ef44385acbf2e9369bf75af16fa20213a192c685afdd9147798a7b8955. From this directory run

    python3 -IB verify_sum.py ck64_t5.txt

The script checks all 8,704 cell addresses and sums the three positive net columns as exact binary rationals. Their sum exceeds the [logged downward estimate](https://github.com/mnn31/random-steiner-tree-constant/blob/05a26509e4d444ed7a803293ebabf53ab28a9775/stage3/program2/run64_t5.txt) of 8488725335833965 / 2⁶⁰, which exceeds 0.0073627. It also checks both subtractions. The checkpoint predates the settings header. This arithmetic check cannot certify the parameters used to produce each cell or the underlying integration. The numerical enclosures in the upstream computations remain assumptions.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex compared the definitions, checked the recorded numbers by two integer summations and prepared the note and checker. No human verification or new execution of either underlying integration is claimed. See the [original note](README.md) for the local exchange proof and its separate checks.

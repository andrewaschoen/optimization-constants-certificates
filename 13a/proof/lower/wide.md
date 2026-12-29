# A stronger finite obstruction from nine augmented lists

**Theorem L2 (computer-assisted).** With a fixed finite family of polygonal arcs and their mirrors, the minimum of the areas of the convex hulls of independent directly congruent copies exceeds \(4891/20000\). Consequently
\[
                   A^+>\frac{4891}{20000}.
\]
The gain over [Cutler's 22 December 2026 bound](https://hexagonmath.org/2612.06216v1) is \(1/10000\).

**Proof.** Use [the reduction and arithmetic of Theorem L](result.md) with \(q=244550000/10^9\) and the nine augmented path lists in [wide02](a8/wide02/) in place of the four in the last step there. The cap searches are unchanged. The exterior exhaustion is at the higher threshold \(244600000/10^9\). The interior base pass uses \(244700000/10^9\), and the earlier 673 fully accepted blocks used \(244550000/10^9\).

In place of the last **two** lines of the earlier exhaustion table, use a single continuation from the nine [original open obligations](a3/bandA05/gaps.json). It starts from the retained original input for each of six unfinished blocks and from the exact outstanding frontier of three partial passes. This time every partial pass and every continuation is at the desired interior threshold. In particular no decision at a smaller threshold is being imported. The [plan](a8/wide02/plan.json) includes the original checksums and the frame thresholds.

| Root | Offset | Initial boxes | Splits | Contractions | Rejections by an additional path |
|---|---:|---:|---:|---:|---:|
| D-3 | 40960 | 2177 | 0 | 0 | 2177 |
| D-3 | 81920 | 8192 | 12800 | 13901 | 13381 |
| D-3 | 90112 | 7795 | 13154 | 16977 | 12067 |
| D-2 | 180224 | 8192 | 29448 | 24319 | 27343 |
| D-2 | 188416 | 8192 | 19506 | 21341 | 16787 |
| D-2 | 196608 | 7862 | 6488 | 1582 | 14057 |
| B-1 | 319488 | 8192 | 34976 | 32167 | 29608 |
| B-1 | 327680 | 8192 | 24510 | 17485 | 24800 |
| B0 | 16384 | 4973 | 0 | 0 | 4973 |

The [arithmetic program](a8/mini-input/lazy.cpp) is the one used for the last pass in Theorem L with an explicit zero return after success. This also avoids a warning in a renamed function in the untrusted proposal helper. The [input builder](refine/wide.py) and [driver](a8/mini-input/resume.py) extend the search list and change the ordering heuristic. All coordinates, link lengths and integer comparisons are checked by the same verifier, with the simultaneous [transfer argument](cascade.md). The [ledger](a8/wide02/ledger.json) gives the counts above. The [audit](a8/wide02/audited) verifies the entire 682-block interior union with no outstanding cases. Together with the [outer audit](fullB/fullB02/join-outer) this proves the exclusion. The compactness argument in Theorem L yields strictness. \(\square\)

The triangle proof has a [separate exact check](triangle/check.py). An independent [four-sided checker](quadcheck/mini-input/check.cpp) now also confirms both spatial trees at the exact threshold \(531629/2097152\). Its [certificate](quadcheck/quad01/tree.gz) and [receipts](quadcheck/quad01/verified) cover 92,427,246 and 9,743,769 angular pieces. See the [proof and arithmetic bounds](quadcheck/README.md). Both negative controls passed. The verification scope for the earlier placement computation is described in [the assembly audit](../review/assembly.md). That audit predates this final nine-block run. A fully independent geometric check of the adaptive placements is still a separate objective.

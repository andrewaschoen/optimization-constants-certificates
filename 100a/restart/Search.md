# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The previous [48-table search](https://github.com/andrewaschoen/optimization-constants-certificates/blob/bc0b837656334703d9a811672311ee9b00c81ea1/100a/Search.md) kept existing table values after adding omitted masks. Here we restarted from zero after the first broad check to keep particularly large corrections from consuming the available bounds on the tables.

For discovery only, we kept representatives under the involution of each probe and checked against the masks within 5,000,000,000 score units of the original maxima. At first, only masks within 155,000,000 units were used to optimize. The target decrease per probe was 12,500,000. The initial 380 sweeps yielded a putative gain of 31,152,490 units on that subset. The broader check found 92 further representatives below the per-probe target, including one yielding a **negative** decrease of 887,177,340 units. We added the masks below four times the target and restarted from zero. After 380 more sweeps and a second enlargement, another 190 sweeps produced the 48 replacement tables with 566,789 nonzero keys. The final total decrease is 36,585,134 from the original v4 scores, or 15,332,318 from the previous 48-table bound.

The verifier starts from scratch without the discovery masks, sweeps or symmetry reduction. Only the pinned input, the replacement tables and the targets are required.

## Replay numbers

| Probe | Upper bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 2555111880 | 216422 | 60011596715 |
| D36 | 4942260434 | 1423030 | 23918841075 |
| D19_refl33 | 2931530038 | 1510589 | 4216549094 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. The [radial replay](radial.log) records the compact intervals and tail bound. Neither log is consumed by the checker.

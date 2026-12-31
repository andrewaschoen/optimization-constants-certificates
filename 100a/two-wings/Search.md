# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The previous [48-table search](https://github.com/andrewaschoen/optimization-constants-certificates/blob/bc0b837656334703d9a811672311ee9b00c81ea1/100a/Search.md) kept existing table values after adding omitted masks. Here we increased the budget for the changes and used a global check to identify missed patterns. We targeted an improvement of 102,000,000 on each probe. The initial pool used symmetry representatives of masks within 5,000,000,000 units of the original maxima, plus the 26 exterior masks from [the preceding search](../separation/Search.md). Only masks initially within 640,000,000 units were active on the first sweep.

A trial passed the pool check but violated the first cap on one mask and the second on 1,286 masks. For instance the second probe's mask 40882279334 exceeded its trial cap by 3,182,544,091. We kept all exterior masks whose adjusted score exceeded the trial cap or was within 900,000,000 units below it. This contributed 11 records on X36, 3,874 on D36 and none on D19_refl33 before symmetry reduction. Records from different stages need not be distinct.

The new search on the enlarged pool made three rounds of 545 shuffled sweeps each. We added representatives with adjusted gap below four times the target and restarted from zero after each of the first two rounds. All exterior records were active by the third round. The first two checks on the larger pool found 5,381 and 383 inactive representatives below target. After the third round there were none. We then enlarged the active set once more and made another 272 sweeps continuing with the current transfers. The resulting 48 tables have 927,906 nonzero keys. The total decrease is 302,626,873 from the original v4 scores, or 281,374,057 from the merged 48-table bound.

Both final maximizers start from scratch without any discovery masks, sweeps or symmetry reduction. There is no assumption that the search found every dangerous mask.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 30212032728 | 258920 | 61308081534 |
| D36 | 39611017024 | 869589 | 28947645671 |
| D19_refl33 | 27376278604 | 1592860 | 3682089381 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

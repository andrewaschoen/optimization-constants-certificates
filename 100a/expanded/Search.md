# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The previous [48-table search](https://github.com/andrewaschoen/optimization-constants-certificates/blob/bc0b837656334703d9a811672311ee9b00c81ea1/100a/Search.md) kept existing table values after adding omitted masks. Here we increased the budget for the changes and used a global check to identify missed patterns. Our target improvement was 166,000,000 units per probe in the new search. The initial pool used symmetry representatives of masks within 5,000,000,000 units of the original maxima and the exterior records identified in the preceding searches, including 11 and 2,686 near misses on the first two probes from the [preceding bound](../two-wings). We removed repeated masks before the symmetry reduction. Only masks initially within 950,000,000 units of the old maximum were active at first.

The first trial passed that pool but exceeded its proposed caps on 131 X36 masks and 1,204 D36 masks. For example X36 mask 43800474021 exceeded its cap by 2,140,428,191 and D36 mask 23933021070 exceeded its cap by 2,284,458,323. We expanded the pool with all exterior states scoring at least the trial cap less 900,000,000, contributing 570, 11,059 and 3 records respectively before deduplication.

After the additional records were supplied, we used four rounds of 545 shuffled sweeps each, restarting the coefficients at zero each round. Between rounds we added representatives whose adjusted gap was below four times the target. By the third round we included all exterior records. A large missed violation triggered a restart from zero on the enlarged pool. The full verification is independent of the discovery pools. The resulting 48 tables have 1,087,077 nonzero keys. The total decrease is 470,471,130 from the original v4 scores, or 449,218,314 from the merged 48-table bound.

Both final maximizers start from scratch without any discovery masks, sweeps or symmetry reduction. There is no assumption that the search found every dangerous mask.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 52081872666 | 716195 | 15711152860 |
| D36 | 62821898684 | 2380159 | 14557834858 |
| D19_refl33 | 45985532010 | 3199632 | 7812717395 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

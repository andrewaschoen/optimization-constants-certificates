# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The [previous certificate](../expanded) used the same 48 matches and a target of 166,000,000 gap units per probe. We increased that target to 255,000,000. The initial pool contained symmetry representatives of masks within 5,000,000,000 of the original maxima plus exterior records found in the earlier searches. We removed duplicate masks before the symmetry reduction. Only gaps of at most 1,250,000,000 were active initially.

The first trial passed the restricted tests. In a full separation it failed on 1,502 X36, 9,515 D36 and 125 D19_refl33 masks. For example X36 mask 13802812069 exceeded its proposed cap by 8,625,671,858, D36 mask 42392791430 by 5,135,080,669 and D19_refl33 mask 5263085406 by 1,724,165,067. We expanded the pool with all exterior states scoring at least the trial cap less 900,000,000, contributing 6,022, 39,378 and 604 records respectively before deduplication.

We used rounds of 640 shuffled sweeps when starting from zero and 320 when continuing with existing entries. Between rounds we added representatives whose adjusted gap was below four times the target. By the third round we included all exterior records. A missed violation of more than 20,000,000 in the pool could trigger a restart from zero. The full verification is independent of the discovery pools. The resulting 48 tables have 1,329,917 nonzero keys. The total decrease is 736,443,494 from the original v4 scores, or 715,190,678 from the merged 48-table bound.

Both final maximizers start from scratch without any discovery masks, sweeps or symmetry reduction. There is no assumption that the search found every dangerous mask.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 87782523354 | 2185975 | 15711152860 |
| D36 | 102291975926 | 7096901 | 44809288476 |
| D19_refl33 | 78881694652 | 7872431 | 8350635795 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

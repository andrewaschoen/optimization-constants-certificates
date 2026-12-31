# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

For speed, the discovery run kept a restricted set of masks and inserted any omitted masks that could defeat its target. We first enumerated all masks within 5,000,000,000 integer units of the original maxima. There were 715,822, 1,449,103 and 2,852,530 respectively before reducing by symmetry. A trial on a smaller set failed on 50 omitted masks. The final transfer file contains 48 tables with 539,513 nonzero keys. Its full verification starts over from the positions and integer scores. It uses neither the discovery mask files nor their symmetry reduction.

## Replay numbers

| Probe | Upper bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 4982500000 | 712731 | 42513009006 |
| D36 | 4982474712 | 1442977 | 23918841075 |
| D19_refl33 | 2944866012 | 1515183 | 6093952787 |

The printed mask is the integer with bit j set for occupied site j, starting at zero. Each witness can also be scored directly using the formula in the [proof](README.md). The [finite replay](finite.log) includes nine rejected controls. The [radial replay](radial.log) records the covered intervals and a tail enclosure. Neither log is consumed by the verifier.

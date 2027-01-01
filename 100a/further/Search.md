# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The initial tables came from [continued](../continued). We kept the 48 ordered matches, a pool of representatives with original gap at most five billion and additional masks from earlier full searches. We swept the integer updates with an initial target of 460 million units of gap per probe. After checking the resulting price tables on all admissible masks we added the violations and a buffer of other masks scoring within 900 million of each cap. Two correction passes used targets of 447 and 440 million. The final gaps can exceed these targets because a sweep may overshoot or leave earlier improvements intact.

| Full search after target | X36 violations | D36 violations | D19_refl33 violations |
|---|---:|---:|---:|
| 460 million | 374 | 3411 | 382 |
| 447 million | 0 | 156 | 2 |
| 440 million | 0 | 0 | 0 |

The largest excess in the second search was 328205287 on D36 at mask 53597236613. The first two provisional bounds are discarded. After the third search the verification programs started afresh with the final tables and the original input.

The final tables have 2,041,242 nonzero entries. Both verifiers maximize over all admissible masks without assuming symmetry or using the search pool.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 176606682250 | 13142476 | 33080954197 |
| D36 | 205344714900 | 48941934 | 49477856635 |
| D19_refl33 | 167424354314 | 47806387 | 2896136022 |

Bits are numbered from zero. The [first maximizer](finite.log) also runs nine rejection controls. The [second maximizer](audit.log) prunes in the other order. The [radial replay](radial.log) checks compact intervals and the infinite tail. No log is required as input.

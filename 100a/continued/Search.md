# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The initial tables came from [extended](../extended). Starting from the previous integer functions, we raised the search target to about 410 million gap units per probe. We retained representatives with original gap at most five billion together with exterior masks from earlier separations. New active sets also included masks near the current target. We swept the same 48 ordered matches using integer updates. After an unsuccessful full separation we stored the violating masks and a buffer of other masks scoring within 900 million of the cap. We repeated the correction with targets as low as 390 million.

The numbers of strict violations by probe at four intermediate stages were (11223,28797,5149), (159,625,38), (0,286,2) and (0,2,0). In the last stage, D36 mask 47364569956 exceeded the restricted target by 9760516. We raised the cap to the observed maximum 182670454959 and repeated the verification from scratch. The previous restricted endpoint is discarded.

The 48 final tables have 1,861,002 nonzero keys. Both maximizers operate on all admissible masks without any symmetry assumption or reliance on the discovery pool.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 161902158888 | 9739125 | 53008323875 |
| D36 | 182716149868 | 36246454 | 20390099229 |
| D19_refl33 | 146845582546 | 37343290 | 6081450821 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

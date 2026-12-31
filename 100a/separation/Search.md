# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The previous [48-table search](https://github.com/andrewaschoen/optimization-constants-certificates/blob/bc0b837656334703d9a811672311ee9b00c81ea1/100a/Search.md) kept existing table values after adding omitted masks. Here we retained representatives under the probe symmetries of masks within 5,000,000,000 integer units of the original maxima. After restricting initially to those within 375,000,000 units, we targeted a decrease of 56,000,000 on each probe. Two restarts after expanding the active set yielded a trial that passed this restricted test.

The worst possible added scores were now much larger than the search cutoff. Global separation found **four counterexamples** to the trial on D36. For example, mask 7864736654 had original gap 5,052,493,744 and its adjusted gap was negative. To correct this we took the 26 D36 masks outside the original search cutoff whose score lay within 560,000,000 units below the trial cap or exceeded it. No other probe had any such exterior masks.

With these 26 added before symmetry reduction, we ran three rounds of 515 shuffled sweeps each. We kept all previous active masks and added representatives whose adjusted gap fell below four times the target, restarting from zero after each of the first two rounds. The first two larger-set checks found 1,809 and 135 outside representatives below the target. The third check found none. We then included any remaining exterior examples from the 26 and the latest low-gap representatives and made 257 more sweeps with the current transfers. The resulting 48 tables have 788,821 nonzero keys. The total decrease is 166,403,459 from the original v4 scores, or 145,150,643 from the merged 48-table bound.

Both final maximizers start from scratch without any discovery masks, sweeps or symmetry reduction. There is no assumption that the search found every dangerous mask.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 15783735892 | 337159 | 53008323875 |
| D36 | 21368636186 | 1301904 | 26435851897 |
| D19_refl33 | 14379684372 | 3831937 | 5072271705 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

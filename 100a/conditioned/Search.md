# How the extra tables were found

The search started with the integer scores in Tiruviluamala's v4 certificate. We did not change their singles, pairs, auxiliary rows or spectral coefficients.

For two probes, match oriented unit segments, try both choices of handedness and collect all coincident sites. Reduce equivalent matches under the verified probe symmetries. The large intersections give information about rare patterns that is lost in a pair comparison. Some of these patterns use both outer blocks of the old decomposition. During search we used approximate coordinates to propose matches. The verifier checks every selected ordered congruence in exact arithmetic.

For each probe write the gap of a pattern as the original maximum minus the original score. Transfer a function of the projected pattern from the gap on one side to the gap on the other side, making the same change on their reflected or half-turned images. A positive transfer in the data increases the first gap. This sign is opposite to its score adjustment.

Fix one matched list on each side. For each projected pattern, compare the least current gap on side one with the least on side two. Transfer toward the side with lower gap. A useful update moves half the difference, bounded by the room to a target gap and downweighted for repeated occurrences. Sweep the matches in shuffled order and limit the sum of the worst possible losses on each probe. These are search choices, with no assumption of convergence.

The previous [48-table search](https://github.com/andrewaschoen/optimization-constants-certificates/blob/bc0b837656334703d9a811672311ee9b00c81ea1/100a/Search.md) kept existing table values after adding omitted masks. Here we restarted from zero twice and allowed larger transfers. For discovery we retained symmetry representatives of masks within 5,000,000,000 integer units of the original maxima. We started with masks within 218,000,000 units. After each of the first two rounds of 460 sweeps we tested the larger set. Respectively 390 and 43 omitted representatives fell below the per-probe target decrease of 27,000,000. We added representatives with adjusted gap below four times the target and restarted. The third round produced 48 tables with 661,582 nonzero keys. The final total decrease is 76,327,160 from the original v4 scores, or 55,074,344 from the merged 48-table bound.

The unconditional allowances now exceed the search cutoff. Passing the discovery check alone would give no valid inference about masks outside it. A more aggressive trial passed that check but failed global verification. Both final maximizers below start from scratch without discovery masks, sweeps or symmetry reduction.

## Replay numbers

| Probe | Unconditional bound on added score | Full masks scored after pruning | Maximizing mask |
|---|---:|---:|---:|
| X36 | 6135633562 | 91298 | 53008323875 |
| D36 | 10730240866 | 349643 | 42854050183 |
| D19_refl33 | 6748923398 | 1388239 | 2661084486 |

Bits are numbered from zero. The [finite replay](finite.log) also includes nine rejected controls. A [second maximizer](audit.log) uses different pruning. The [radial replay](radial.log) records the compact intervals and tail bound. None of the logs is consumed by a checker.

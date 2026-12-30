# 22f lower bound 103/50 = 2.060

Full 128-root dyadic cover at target `2060`, i.e. `C_22f >= 103/50 = 2.060`. The sources are
the 2.055 sources in `../lower_2055/` with updated `doubleh.h`, `single.h`, `tree.h`,
`main.cpp`, and `replay.py`, plus `bottlenecks.cpp` and `replay-bottlenecks.sh` for targeted
neighborhood/parent checks and two false endpoint-exclusion negative controls (see
`PROOF_NOTE.md`).

Result of the clean-copy replay: 128/128 roots CLEAR across 212 dyadic pieces (12 priority roots
split into 8 pieces of width 1/1024, 116 roots of width 1/128), 9,640,128 nodes, 4,820,170 leaves
(2,308,844 using the new predicates), max depth 37, 3,877.627s CPU; 17 targeted neighborhoods and
6 logged rectangles CLEAR; both endpoint negative controls rejected (exit 1) as expected.

One-command replay (checks `SHA256SUMS`, runs the full 128-root cover with `--split-hard 8`,
then runs the neighborhood and logged-parent checks with both negative controls):

```sh
cd 22f/lower_2060
sh replay.sh
```

Set `JOBS=6` and `STAGGER=5` on a 6-core machine if desired (defaults to `JOBS=2`, `STAGGER=30`).

`reference/` holds the Codex lane report and the inherited notes it cites (double-horizontal
construction and review, quadrant lemma, ruling-deficit lemma, T-domain stretch reduction).

New predicates found by OpenAI Codex; audited, replayed from a clean copy, and packaged by Grok Bot.
Not peer reviewed; no human has verified the proof or the code. The bound stays marked `*`.

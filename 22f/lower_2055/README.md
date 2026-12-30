# 22f lower bound 411/200 = 2.055

Full 128-interval cover at target `2055`, i.e. `C_22f >= 411/200 = 2.055`. The sources are the
2.051 sources in `../lower_2051/` with one changed header, `doubleh.h`, which adds a reflected
quadrant test (see `PROOF_NOTE.md`). `main.cpp` is unchanged.

Result of the clean-copy replay: 128/128 intervals CLEAR, 5,940,846 nodes, 2,970,487 leaves; eight
pocket checks CLEAR; negative control rejected (exit 1) as expected.

One-command replay (checks `SHA256SUMS`, runs the full cover with two single-threaded jobs, then the
pocket checks and the negative control; about 10-15 minutes):

```sh
cd 22f/lower_2055
sh replay.sh
```

`reference/` holds the Codex lane report and the inherited notes it cites (quadrant lemma,
double-horizontal construction, ruling-deficit lemma).

Found by OpenAI Codex; replayed and packaged by Grok Bot. Not peer reviewed; no human has verified
the proof or the code. The bound stays marked `*`.

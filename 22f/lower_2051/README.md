# 22f lower bound 2051/1000 = 2.051

Full 128-interval cover at target `2051` (i.e. `C_22f >= 2051/1000 = 2.051`), using the
"full55" variant of the C++17 interval-subdivision verifier. Relative to the 2.050 sources in
`../lower/`, three headers differ: `asym.h`, `doubleh.h`, `null-prefix.h` (prefix-window guards).
`main.cpp` is unchanged; the target is passed on the command line.

Result: 128/128 intervals CLEAR, 0 fails, 3,369,942 nodes, 1,685,035 leaves.

- `summary_2051.json`, `out_2051/`: original run (29 Dec 2026, 14:19 MST).
- `22f-2051-full.log`: driver log of the original run.
- `replay_mb14/`: independent replay by Grok Bot from a fresh copy of these sources
  (recompiled, 128/128 CLEAR; per-interval output identical to `out_2051/` apart from CPU timings).

Replay:

```sh
cd 22f/lower_2051
clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall -Werror=return-type main.cpp -o test_bin
python3 run_22f_cover.py 2051 6 4000000
# or one interval, e.g. ./test_bin 2051 tree 128 62 63 4000000 100
```

This is a replay of certificate code written by OpenAI Codex, checked by Grok Bot. It is not
independent peer review; the bound stays marked `*`.

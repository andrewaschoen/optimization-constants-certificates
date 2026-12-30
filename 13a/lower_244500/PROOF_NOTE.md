# Lower bound for C_13a (13a): C_13a > 0.244500

## Result
$$C_{13a} > \frac{244500}{1000000} = 0.244500$$
This improves the bound 0.244475* of open PR #1679, Cutler's published 0.244450, and the 0.2395* listed on the page.

## Why 0.244500 and not 0.244510
An earlier run recorded W1 as PASS at 244510 (`round3/logs/13a-w1-244510-loop.log` in the working archive, 343 s). That PASS did not reproduce. Replays of W1 at 244510 with the same binary and the same parameters (jobs 1, SECONDS13 1800, LIMIT 50000, EFFORT 10, SPAN 128) ended with one open box:
- `replay_mb14/w1_244510_replay_earlier_attempt.log`: FAIL after 452 s, open 1.
- `replay_mb14/w1_244510_replay.log` and `replay_mb14/w1_244510_replay_detailed.log`: FAIL after 310 s, open 1, `Reject line 101` (the check `opened == 0` in `finish_proof`). The run processed all 386912 leaves, so this is not a time-limit stop.

The cause of the discrepancy was not identified. The 0.244510 claim is therefore not made here.

## Root coverage
All 111 roots have a recorded PASS at a threshold of at least 244500/1000000 (see `roots_244500.md`):
- 107 roots passed at 244550: 94 in the initial run (`receipts/summary_244550.json`) and 13 on retry with the expanded candidate-path list (`receipts/13a-retry-244550.log`, `receipts/13a-last2-244550.log`).
- D-2, B-1, B0 and W1 passed at 244500 (`receipts/13a-244500.log`, detailed logs in `receipts/out_r2_244500/`). D-2, B-1 and B0 also passed at 244550 (`receipts/13a-244550.log`, `receipts/out_r2_244550/`).
- W1 at 244500 was replayed on 29 Dec 2026 with the packaged checker and reproduced exactly: the detailed trace agrees with the original receipt except for the CPU-time column (`replay_mb14/w1_244500_replay.log`, `replay_mb14/w1_244500_replay_detailed.log`).

A root accepted at 244550 is accepted at 244500, since a cover of area at most 0.244500 is also a cover of area at most 0.244550. Compactness gives the strict inequality.

## Checker changes (disclosed)
Relative to the checker pinned for PR #1679 (`13a/verifier/` @ 3d830ed), `check.cpp` and all headers except `adaptive.h` are byte-identical. `adaptive.h` changed; see `adaptive_changes.diff`:
1. The split-depth cutoff in `clear_box` was raised from 72 to 140.
2. The tail-recursive contraction step (`if (a > 0) { ...; return clear_box(r, next, depth + 1); }`) was rewritten as an explicit loop of at most 2000 contractions. Contractions no longer increase the split depth and no longer grow the call stack. If 2000 contractions do not finish, the box is reported as not cleared, which can only reject.

Both changes relax search limits or reorganize the same contraction step. A box is still cleared only by a contradiction, a completed contraction, a successful challenge path, or both halves of a split being cleared. The acceptance test is unchanged.

## Parameters
`run_w1_loop.py` takes THRESHOLD, jobs, SECONDS13, LIMIT, EFFORT, SPAN. The replay uses `244500 1 1800 50000 10 128`, that is LIMIT=50000, EFFORT=10, SPAN=128 and a CPU-time budget SECONDS13=1800 (the checker compares `clock()` with SECONDS13). The negative control uses `300000 1 120 50000 10 128`.

## Build flags matter
The recorded runs used a checker built with `clang++ -O3 -std=c++17` and no sanitizers. `build.sh` uses exactly those flags. A build with `-fsanitize=undefined -fno-sanitize-recover=all` (the flags in `13a/verifier/build.sh` for PR #1679) gave a different search on W1: W1 at 244500 then ended with one open box (`replay_mb14/w1_244500_ubsan_build_replay.log`). Replay with the flags in `build.sh`.

The packaged replay (`replay_mb14/packaged_replay_244500.log`) rebuilt the checker with `build.sh`, rejected the negative control, and passed W1 at 244500 with the same leaf, list and chord counts as the original receipt.

## Replay
```sh
shasum -a 256 -c SHA256SUMS
sh replay.sh            # uses ../../verifier for the trees and grid
```
`replay.sh` builds the checker with `build.sh` (C++20, undefined-behavior sanitizer), checks that W1 at the impossible threshold 300000 is rejected, and replays W1 at 244500 (about 5 minutes on one core). Replaying the other 110 roots takes several core-hours and is not part of the default replay; their logs are in `receipts/`.

The checking arithmetic is independent of Cutler's C++ code, but the proof still runs on Cutler's certificate trees (`13a/verifier/cert/`). Status: computer-assisted, not peer reviewed (*).

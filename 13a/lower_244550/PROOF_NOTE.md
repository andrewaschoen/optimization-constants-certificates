# Lower bound for C_13a (13a): C_13a > 0.244550 = 4891/20000

## Result
$$C_{13a} > \frac{244550}{1000000} = \frac{4891}{20000} = 0.244550$$
This improves the 0.244500* bound in `../lower_244500/` (PR #1679), the 0.244475* bound of PR #1679's first version, and Cutler's published 0.244450.

## Root coverage
The 111 roots in `../verifier/grid` tile the normalized parameter rectangle. Each root is excluded by its own certificate tree in `../verifier/cert/`.

- **110 roots other than W1** are accepted at 244550/1000000 by the receipts pinned at commit `8438e33` under `13a/lower_244500/receipts/`. Copies are in `receipts_110/`, byte-identical to that commit. They are 94 acceptances in the initial run (`summary_244550.json`), 12 in the expanded-list retry (`13a-retry-244550.log`), 1 more (`13a-last2-244550.log`, root 8_-3), and D-2, B-1 and B0 (`13a-244550.log`, detailed logs in `out_r2_244550/`). On 29 Dec 2026 these files were checked against `13a/SHA256SUMS` and `13a/lower_244500/SHA256SUMS` (all OK), the tracked `13a/` tree was identical to `8438e33`, and the 110 roots were confirmed to be distinct, to be exactly the grid roots other than W1, and to carry `INDEPENDENT ADAPTIVE ACCEPTED 244550/1000000` with `PASS` and no open box. These 110 roots were not recomputed for this note.
- **W1** is accepted at 244550/1000000 by the replay recorded here.

Compactness makes the bound strict.

## W1 replay (Grok Bot, 29 Dec 2026, Mac Studio)
Sources: the checker in `13a/verifier/` (unchanged since `3d830ed`), with one added line in `adaptive.h` (`depth17.patch`):

    if(depth>=17)k=int(v.size());

placed immediately before `partial_sort` in `challenge()`. `src/adaptive.orig.h` is the unpatched header. The pinned `relax.h` already contains the `::ratio` disambiguation disclosed for PR #1679. The W1 tree is `cert/W1.zst` (SHA-256 `31a4040b...e496`), decoded SHA-256 `a47d3dc7...f096288`. The candidate list is the original 79-path list from `prepare.py`. Defaults: EFFORT=4, SPAN=96, LIMIT=1500, SECONDS13=1800. Root arguments `14 -1428 0 2 1 2 1`.

| Run | Build | Result |
|---|---|---|
| W1 at 244550 | UBSan, original flags | PASS, exit 0, 386912 leaves, 256019 deferred, 0 open, max depth 23, 834910 visits, 364.9 s wall (`logs/ubsan_244550/`) |
| W1 at 244550 | same flags without UBSan | PASS, exit 0, same counts, 239.7 s wall (`logs/noubsan_244550/`) |
| W1 at 244550 | UBSan, unpatched `adaptive.h` | FAIL, exit 3, 386912 leaves, 18 open, max depth 72 (`logs/ubsan_unpatched_244550/`) |

Both patched runs match OpenAI Codex's recorded serial result line for line, apart from the CPU-time column. No sanitizer diagnostics were printed.

## Negative controls
- W1 at 244600, patched UBSan build: rejected. All 386912 leaves were processed, 1 box stayed open, exit 3, `Reject line 97` (`logs/ubsan_neg_244600/`).
- W1 at 244551, patched UBSan build: **accepted** (`logs/ubsan_neg_244551/`). A threshold one unit above 244550 is therefore not a negative control for W1. This does not extend the claim, which stays at 244550.
- W1 at 245600, patched UBSan build: 965 open boxes so far when the run was stopped before completion (`logs/ubsan_neg_245600/`). Not accepted.
- W1 tree truncated to 1000 bytes: rejected, `Reject line 46 after 24 leaves` (`logs/ubsan_neg_truncated/`).
- T=300000: rejected at argument validation, `Reject line 303`, because the checker only accepts thresholds from 244450 to 245600 (`logs/ubsan_neg_300000/`). This checks input validation only, not the geometry.

## Why the added line cannot weaken soundness
In `challenge()`, `k` is the number of ranked candidate paths that the loop `for(int i=0;i<k;i++) if(ask(v[i].second)) return true;` may try. Without the added line, `k = min(|v|, effort + (depth>=9 ? 2 : 0))`, which is 4 or 6. The added line replaces `k` by `|v|` when the split depth is at least 17, so at those depths every finitely scored candidate may be tried, in the same ranked order, instead of only the first `k`.

`challenge()` returns true only in these cases:
1. `e.avail<0` or `e.excess<0`, computed by the budget code before any candidate is chosen;
2. the previously successful path `prev` succeeds in `ask(prev)`;
3. some tried candidate succeeds in `ask(...)`.

The added line is executed after cases 1 and 2 and does not touch them. `ask(id)` calls `Pose{...}.all()` for the unchanged box, seeds, path and span. `Pose::all()` returns true only when every angular interval is excluded by a checked condition (a failed translation bound, a row test, or a contradiction in `Relax`). A candidate that is tried and fails returns false from `ask` and cannot clear the box. Trying more candidates can therefore turn a false result into a true one only through an actual successful, checked exclusion. It cannot make `challenge()` return true without one. If no tried candidate succeeds, `challenge()` returns false and `clear_box` continues exactly as before, by splitting or by failing.

The added line does not change the geometric predicates, the tree reader, the path-length check in `TestPath::load`, the split-depth cutoff 72, the visit budget, the span, or the final test `need(opened==0)` in `finish_proof`. A box is still cleared only by a contradiction, a completed contraction, a successful challenge, or two cleared halves.

There is an indirect effect: `ask` updates each path's `expense` and `hits`, and a success sets `last_path`. Extra trials change these search statistics and so can change which path is tried first later. That affects only the order and the set of candidates tried. Every acceptance still comes from one of the checked conditions above.

The same argument applies to the unpatched checker. The patch changes search order and effort, not the acceptance criterion.

## Replay
```sh
cd 13a/lower_244550
sh replay.sh          # uses ../verifier
```
`replay.sh` checks `SHA256SUMS`, builds the patched checker with and without UBSan, prepares the W1 tree, checks that W1 at 244600 is rejected, and checks that W1 at 244550 is accepted by both builds.

## Provenance and disclosure
The 111 trees are from David Cutler, Zenodo 10.5281/zenodo.25544530 (CC BY 4.0). Cutler reports 0.244450. The depth>=17 search change was found by OpenAI Codex. Grok Bot reproduced the W1 replay independently from the pinned sources, checked the receipts, and packaged these files. Andrew Adams Schoen directed the work and approved the submission. Not peer reviewed. No human has verified the proof or the code. The bound is marked `*`.

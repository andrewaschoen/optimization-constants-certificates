# 13a: Moser's convex worm cover, no reflections

Proposed lower bound: **C<sub>13a</sub> > 244475/1000000 = 9779/40000 = 0.244475**, marked `*` (unverified).

C<sub>13a</sub> is the infimal area of a convex domain that contains a translation and rotation of every planar arc of length 1.

## Result

The 111 closed roots in `verifier/grid` tile the normalized parameter rectangle [0, 20] × [-27, 27] in units of 1/64 for the segment angle and the horizontal coordinate of its midpoint.

- 107 roots were accepted at 244550/1000000: 94 in the initial run and 13 after retrying with an expanded list of candidate test paths.
- The remaining four roots, W1, D-2, B-1 and B0, were accepted at 244475/1000000 with the expanded list.
- A cover of area at most 0.244475 is also a cover of area at most 0.244550, so every root excludes the lower threshold. Compactness makes the bound strict.

Unsuccessful attempts are retained in `logs/` for transparency. Later, an additional attempt on W1 at 244499 also failed; it is not used here.

`roots.json` lists, for each root, its accepted threshold, the candidate-path list used, its detailed log, and the SHA-256 hashes of its compressed and decompressed tree.

## Attribution and scope

The 111 trees in `verifier/cert/` are taken unchanged from David Owen Horace Cutler's public archive [Zenodo 10.5281/zenodo.25544530](https://doi.org/10.5281/zenodo.25544530), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [Cutler's original description](https://hexagonmath.org/2612.06216v1) and `provenance/`. Cutler reports 0.244450 for direct motions; the optimizationproblems page records 0.2395* as its previous best.

The checker in `verifier/` is a separate C++20 implementation starting from the earlier `strict.cpp`. It reads Cutler's trees as input and uses mathematical lemmas from Cutler's paper (such as the cyclic-list lemma), but it does not execute Cutler's verification program. The only change to the checker when running it was a compiler disambiguation in `relax.h` (`ratio` to `::ratio`); the original header is in `proof/lower/independent/relax-original.h`.

The checker uses signed 128-bit integers and outward rounding for decisive comparisons. Floating-point arithmetic proposes search steps. It was compiled with nonrecovering undefined-behavior sanitization.

## Proof notes

- [`proof/lower/result.md`](proof/lower/result.md): finite test family, normalization, triangle and quadrilateral reductions, and the geometric argument.
- Related notes are in `proof/lower/`: `cascade.md`, `fan.md`, `rigidity.md`, `sections.md`, `wide.md`, `strict/README.md`, and `quadcheck/README.md`. Additional reviews are in `proof/review/`.
- The original notes also describe earlier multistage computations. Those earlier exhaustion tables and links to omitted working files are historical; the 111-root computation recorded here replaces that exhaustion. Some original links point to third-party files or intermediate files that are not included.
- The geometric reduction uses the width, triangle, and quadrilateral bounds, whose certificates and checkers are in `caps/`. It restricts the normalized segment angle to θ < 15/64. All 111 roots were nevertheless run.
- The supplementary files in `cone/` are local exact-rational dual-cycle tests of neighborhoods of specific polygons (see `proof/witness/fold/`). They are not the global 15/64 angle argument and are not needed for the 111-root replay.

## Build and replay

Requires a C++20 compiler with `__int128` and undefined-behavior sanitizer support (the recorded runs used Apple clang on macOS), and Python 3.14 or newer for the standard-library `compression.zstd` module. Run Python without `-O`, because the scripts use assertions.

From the `13a/` directory:

```sh
shasum -a 256 -c SHA256SUMS
cd verifier
clang++ -std=c++20 -O3 -ffp-contract=off -fsanitize=undefined -fno-sanitize-recover=all -Wl,-stack_size,0x4000000 -Wno-unqualified-std-cast-call check.cpp -o check_bin
nice -n 19 python3 -B replay.py 1 --roots 0_-27
nice -n 19 python3 -B replay.py 4
```

`verifier/build.sh` builds the checker on macOS and Linux; set `CXX=g++` to use GCC. On Linux, increase the stack limit if needed (for example `ulimit -s unlimited`, which affects only the current shell). `replay.py` rebuilds the checker, verifies the grid and input hashes, and checks each root at its recorded threshold. The first argument is the number of parallel workers. Each root must exit with 0, print `INDEPENDENT ADAPTIVE ACCEPTED <threshold>/1000000` and `PASS`, and produce no sanitizer diagnostics. The full computation took several hours across the initial run and retries.

The original drivers are preserved unchanged in `verifier/`: `run_all.py` expects the two original ZIP archives beside it, and the other retry drivers expect a compiled checker. Use `replay.py` for a combined replay.

All 111 trees are included, totaling about 726 MB. They are external input data; rerunning the verifier does not regenerate them. The original archives are `Multiplier_trees_A.zip` and `Multiplier_trees_B.zip` at the Zenodo record above; their hashes are in `roots.json`.

### Auxiliary reductions and supplementary tests

From `13a/`:

```sh
(cd caps/triangle && python3 -IB broad.py && python3 -IB check.py triangle.tree)
(cd caps/quadrilateral && clang++ -std=c++20 -O3 -fsanitize=undefined -fno-sanitize-recover=all check.cpp -o quad_check && gzip -dc tree.gz > /tmp/13a-quad-tree && ./quad_check /tmp/13a-quad-tree)
(cd cone && for x in A1 tuned; do python3 -Bs cone.py "$x.txt" "$x.json"; done)
```

The original `cone/cone.sh` writes into a directory given by `MINI_RESULTS_DIR`.

### Check performed when packaging

On 29 Dec 2026, Grok Bot recompiled the packaged checker and replayed roots `0_-27` (initial candidate list) and `12_9` (expanded candidate list); both passed. The triangle and width checks and both supplementary cone tests also passed. All 111 detailed logs were matched to the aggregate logs, and all 111 trees were matched to the hashes recorded during the original runs. The full 111-root computation was not repeated at packaging time.

## Disclosure

Andrew Adams Schoen directed the research and approved this submission. OpenAI Codex wrote the mathematical arguments, proof notes, and verifier. Grok Bot ran the verification and packaged these files. This is not peer review. No human has verified the mathematical proofs or the code.


# Problem 22f · proposed lower bound 1031/500

For a smooth isometric embedding of a flat paper Möbius band with knotted boundary, the infimum of length divided by width is at least **2.062**. See the [argument and code map](PROOF.md) and [derivations](proof/). This is an AI-assisted computer proof with the same binary64 assumptions as the [previous verifier](https://github.com/andrewaschoen/optimization-constants-certificates/tree/bdd59a6957bdd900d8849c39afa2be1e34cfc086/22f/lower_2060). Human and formal verification remain outstanding.

## Check the saved run

From this directory, using Python 3.10 or newer, run

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -IB verify.py
~~~

On systems with GNU coreutils, use `sha256sum -c SHA256SUMS` for the first command. This checks package integrity and the saved receipts. It does not execute the C++ proof search.

## Recompute every piece

Use an empty output path outside the package, a C++17 compiler and Python 3. No Python packages are required. For an eight-worker machine the commands are

~~~sh
python3 -IB replay.py ../fresh-2062 --jobs 8
python3 -IB verify.py ../fresh-2062
~~~

Set `--jobs 1` for serial execution. The runner also honors a smaller `MINI_THREADS` allocation as a limit. The default compiler is `clang++`. Set `CXX` to an executable path if needed. The recorded run used Apple Clang 21 on arm64. Keep IEEE binary64 nearest rounding, correctly rounded square root, gradual underflow and assertions. The driver disables fast math and contraction. The old sample-based mode is unused.

The driver builds once, runs the separate endpoint controls and starts one proof process per piece in decreasing order of historical CPU cost. Each process is limited to 12 million nodes, 10,800 CPU seconds and a wall timeout of 21,600 seconds. Each budget is per piece. The driver records process exit status, compiler flags and input and binary digests. It never retries. Require **both commands** to succeed. A cutoff, a crash or a mismatch needs investigation. Compiler-dependent witness selection could change tree details. This checker demands the recorded fingerprint even if another build would produce a valid alternative tree.

## Evidence

* `pieces.txt` specifies pairs \(N,i\) for \([i/N,(i+1)/N]\). There are 116, 36, 14, 16 and 8 pieces at denominators 128, 512, 1024, 2048 and 4096, respectively. All 128 original roots are reconstructed independently by exact rational adjacency. Endpoints are shared.
* `reference.tsv` was extracted from the earlier multi-run evidence before this new replay. Its columns are denominator, index, node count, maximum piece depth, counters 0 through 22 and the SHA-256 of the printed narrowest unsplit-parent line without trailing whitespace, or the empty string's digest if absent. CPU times are deliberately excluded. This reference is never an input to the C++ computation.
* `receipts/` contains the single fresh replay. Expected totals are 43,759,238 nodes and 21,879,714 leaves, with maximum depth 38 from the piece roots. Counter 22 is 13,396,135. It counts flagged uses of the refined double-horizontal test. It gives no separate count for each refinement or proof that each flagged leaf requires it.
* `control.cpp` sets the actual target 2062 and a feasible input to the data contraction with \(v=0\). It checks that closed sets containing the exterior base endpoint, inner base endpoint and upper endpoint cannot be excluded by the respective functions. The high-threshold cases must be excluded. The expected line is `excluded exterior 0 inner 0 upper 0 high 1` and the expected exit is zero. This checks the predicate logic on formal data. It does not assert existence of a strip at the target.
* `verify.py` checks the executed input hashes, exact target, denominator, endpoints, pass totals, absence of failures, binary-tree identities and per-piece reference values. Twelve deliberate corruptions of coverage and receipts must be rejected.

Andrew Adams Schoen directed the investigation. OpenAI Codex developed the underlying arguments and verifier. Grok Bot established the initial 2.062 cover in pieces. Codex performed the subsequent analytical audit, fresh replay and packaging. The replay reuses the same geometric implementation. Neither an independent solver nor human peer review is claimed.

# Optimization Constants Certificates

Supporting proof notes, sources, and verification programs for unverified (`*`) bound submissions by Andrew Adams Schoen to [teorth/optimizationproblems](https://github.com/teorth/optimizationproblems).

## Contents

Recent certificates are linked below. The earlier versions remain available for comparison.

- [22i, figure-eight lower bound](22i/784/) gives the proposed unrestricted bound $C_{22i}>8\pi+15.68$ at unit radius, with the geometric amendment and the complete arithmetic replay at cutoff 7.84.
- [29a, independent replay of Tomar’s bound](29a/tomar43/) checks $\tau_5\le 43$ from the rounded certificate. The scripts verify all 60 zonal kernels, 138 matrices and four polynomial residual bounds.
- [13c, Moser’s convex worm with reflections](13c/nonagon/) proposes $C_{13c}<0.243696575697$ using a rational nonagon. The exact Python checker covers all 350,074 leaves of the compressed certificate.
- [22g, disjoint projected folds](22g/lower/) proposes $C_{22g}\ge 3.35$ for both annuli and Möbius strips, across all nontrivial knot types under (L1)–(L3).
- [22g, local sharpness](22g/local/) proposes that the infimum is exactly $2+2\sqrt2$ near the eight-fold trefoil limit, allowing arbitrarily many additional folds of small total length.
- [22f, lower bound 2.062](22f/lower_2062/) gives $C_{22f}\ge 1031/500$ and includes the 190-piece replay.
- [22c, figure-eight note](22c/figure-eight/) proposes $R(4_1)>4\pi+7.822$ at unit diameter and supplies the nine changed tests.
- [22b, corrected 64-mode quadrature](22b/upper_k64_m65536/) preserves the ceiling 6.961909317127 using 65,536 midpoints.
- [22a, polynomial helicity bound](22a/upper_hermite/) gives $C_{22a}<8.56883079851632845$ on the existing field.
- [111a, twin Koch chain of height 58](111a/k58/) gives $C_{111}>9.083096580428$. From `111a/k58`, run `shasum -a 256 -c SHA256SUMS && sh replay.sh`.
- [22a, fourteen-strip upper bound](22a/upper_dx8/PROOF_NOTE.md) gives $C_{22a}<8.5688308144112$. From `22a/upper_dx8`, run `sh replay.sh` for a full replay. The note also describes two shorter checks.

- **`22f/`** — Shortest paper Möbius band with knotted boundary:
  - Upper bound: $C_{22f} < 2.78372114242498257877$ (pure Python 3 integer fixed-point interval arithmetic at $2^{160}$ scale). Replay: `cd 22f/upper && python3 -I -B check.py`.
  - Lower bound: $C_{22f} ge 41/20 = 2.050$ (C++17 conservative outward-rounded IEEE-754 binary64 interval arithmetic with $pm(1+|x|)2^{-44}$ inflation, 128/128 intervals, 1,499,604 leaves). Replay:
    ```sh
    cd 22f/lower
    clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall -Werror=return-type main.cpp -o test
    ./test 2050 tree 128 0 128 2000000 300
    ```
- **`13b/`** — Lebesgue's universal covering constant:
  - Upper bound: $C_{13b} < 0.844080985437062$ (pure Python 3 integer interval arithmetic at $10^{50}$ scale). Replay: `cd 13b && python3 -I -B limiting.py`.
- **`22b/`** — Tight alternating knot constant:
  - Lower bound: $C_{22b} ge 1.82106$ (pure Python 3 exact rational arithmetic). Replay: `cd 22b/checks && python3 -I -B check_lower.py`.
  - Upper bound: $C_{22b} le 7838459279528379/2^{50} < 6.961950375776$ (C++20 signed `__int128` integer interval arithmetic at $2^{-50}$ scale, plus negative control). Replay: `cd 22b/checks && python3 -I -B get_data.py && python3 -I -B run.py`.

- **`22f/lower_2051/`** — Lower bound $C_{22f} \ge 2051/1000 = 2.051$ (full55 variant of the C++17 cover; 128/128 intervals CLEAR, 3,369,942 nodes, 1,685,035 leaves). Replay:
    ```sh
    cd 22f/lower_2051
    clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall -Werror=return-type main.cpp -o test_bin
    python3 run_22f_cover.py 2051 6 4000000
    ```
- **`22a/`** — Tight knot constant: corrected lower bound $C_{22a} > 6.1156906$ with $\liminf_{c\to\infty} L/c^{3/4} \ge 6.15268$ (addressing issue #1641), and upper bound $C_{22a} < 8.5688308206471$. Replay instructions in `22a/README.md`.
- **`41b/lean/`** — Ambidextrous moving sofa: Lean proof `SingleZ.lean` of the exact single-Z value $1+4Y^2+\arctan Y$ (axioms `propext`, `Classical.choice`, `Quot.sound`), against vltanh/lean4-ambidextrous-sofa @ `0f24fe4`. Replay instructions in `41b/lean/README.md`.

- **`13a/`** — Moser's convex worm cover constant, no reflections: lower bound $C_{13a} > 0.244475$. Replay instructions in `13a/README.md`.

## Disclosure

Andrew Adams Schoen directed the research and requested independent checks and submission. AI systems (OpenAI Codex for research/drafts/code, and a second AI system for independent replay of the certificates) produced and replayed these artifacts. No human has independently verified the mathematical proofs or code.

## Additions, 29 Dec 2026 (later)

- **`111a/`** — Maximum number of triangulations of a planar point set: lower bound $C_{111} > 908309658009/100000000000 = 9.08309658009$ (twin-$K_{45}$ Koch chain, zero-float Python verifier, 10/10 planted-error negative controls rejected). Replay: `cd 111a && shasum -a 256 -c SHA256SUMS && sh replay.sh` (about 3 minutes).
- **`13a/lower_244500/`** — Moser's convex worm cover, no reflections: lower bound $C_{13a} > 0.244500$. Uses the `adaptive.h` loop change described in its `PROOF_NOTE.md`, and must be built with `build.sh` (`clang++ -O3 -std=c++17`, no sanitizers). Replay: `cd 13a/lower_244500 && shasum -a 256 -c SHA256SUMS && sh replay.sh` (about 5 minutes). An earlier recorded PASS of W1 at 244510 did not reproduce; see the proof note.
- **`22a/upper_dx7/`** — Tight knot constant: upper bound $C_{22a} < 8.5688308165463$ (exact-rational remainder post-check). Replay: `cd 22a/upper_dx7 && shasum -a 256 -c SHA256SUMS && sh replay.sh`.
- **`22b/upper_k48/`** — Tight alternating knot constant: upper bound $C_{22b} \le 7838413089272593/2^{50} < 6.961909350587$ (48 Fourier modes, twist 387/25). Replay: `cd 22b/upper_k48 && shasum -a 256 -c SHA256SUMS && sh replay.sh`.

- **`22f/lower_2055/`** — Shortest paper Möbius band with knotted boundary: lower bound $C_{22f} \ge 411/200 = 2.055$. Same sources as `22f/lower_2051/` except `doubleh.h`, which adds a reflected quadrant test that closes the pockets near $t \approx 0.49$; 128/128 intervals CLEAR, 5,940,846 nodes, 2,970,487 leaves, eight pocket checks CLEAR, negative control rejected. Replay: `cd 22f/lower_2055 && sh replay.sh` (about 10-15 minutes). Found by OpenAI Codex; replayed and packaged by Grok Bot.

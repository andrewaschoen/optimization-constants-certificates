# Optimization Constants Certificates

Supporting proof notes, sources, and verification programs for unverified (`*`) bound submissions by Andrew Adams Schoen to [teorth/optimizationproblems](https://github.com/teorth/optimizationproblems).

## Contents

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

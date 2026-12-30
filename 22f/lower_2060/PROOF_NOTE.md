# 22f lower bound 103/50 = 2.060: proof note

Status: computer-assisted and unverified. OpenAI Codex developed the three new local predicates and
wrote the verifier changes and `reference/CODEX-REPORT.md`. Grok Bot audited the diffs and
mathematical soundness of the new predicates against the inherited notes, replayed the complete
128-root cover from a clean copy of the sources (including roots 32 and 33 which had not previously
been cleared in full), ran the bottleneck and negative-control checks, and packaged this directory.
This is not peer review, and no human has verified the proofs or the code. The bound stays marked `*`.

## Claim

`C_22f >= 103/50 = 2.060`, where `C_22f` is the infimum of the aspect ratios of smooth
isometrically embedded flat Möbius bands of width one with knotted boundary (any centerline knot
type, any odd number of half-twists). This replaces the `411/200 = 2.055` lower bound in
`../lower_2055/`.

## What changed relative to the 2.055 certificate

All sources are byte-identical to `../lower_2055/` except:
- `doubleh.h` (upward exterior rays and coupled arclength/variation base-height bounds `outerBelow`
  and `innerBelow`),
- `single.h` (focal section-height cap in `section`),
- `tree.h` and `main.cpp` (separate leaf counter index 22 for leaves using a new predicate, and
  17-digit diagnostic output precision),
- `replay.py` (adds `--split-hard`, `--nodes`, `--seconds`, `--stagger`, `--logs`),
- `bottlenecks.cpp` and `replay-bottlenecks.sh` (17 targeted neighborhoods, 6 logged parent
  rectangles, and two false endpoint-exclusion negative controls).

Nothing from the 2.055 verifier is removed or weakened. Every leaf accepted by the 2.055 code is
still accepted for the same reason; the new predicates only add stricter sufficient conditions for
the same geometric exclusions.

## Summary of the three new predicates

1. **Upward exterior rays (`doubleh.h`).** On a side with outward abscissa `X` and unique
   base-crossing level `X = u`, the exterior ray uses the affine height `eta = Y - lambda (X - u)`
   with `lambda >= 0`, while keeping the central roof horizontal. Integrating the projected velocity
   components on the upper arc (endpoints `(y, 0)` and `(0, H)`, length `q`, excess
   `G = q^2 - y^2 - H^2`) gives `Var(eta)^2 + (y - lambda H)^2 <= (1 + lambda^2) q^2`, yielding a
   unique regular level in any band of width strictly greater than
   `b_lambda = (sqrt((H + lambda y)^2 + (1 + lambda^2) G) - (H + lambda y)) / 2`.
   On `X <= u`, `eta <= z` implies `Y <= z`, so the own-arc quadrant check places the unique hit
   strictly outside `X = u`. The opposite upper arc has outward reach at most
   `(sqrt(y_*^2 + G_*) - y_*) / 2`, and the reflected quadrant check uses the maximum ray height
   across that reach. Subtracting `lambda (X - u)` from the existing two-branch exterior bound in
   `outer` preserves convexity of each branch.

2. **Coupled arclength/variation base-height bounds (`doubleh.h`: `outerBelow`, `innerBelow`).**
   For a base point at `(X, Y)` with `Y >= Y_0 >= v`, prefix/suffix horizontal variation lower
   bounds `d + alpha` and `x + nu` give `s >= S = sqrt((d + alpha)^2 + Y_0^2)`,
   `l - s >= T = sqrt((x + nu)^2 + (Y_0 - v)^2)`, and endpoint slack bounds
   `d_B / 2 >= d alpha + alpha^2 / 2`, `d_D / 2 >= x nu + nu^2 / 2`. Any of `S + T > l`,
   `V > J / 2`, or positive lower factors `U, V` with `U V > F / 4` excludes the point.
   `outerBelow` also tests the coupled-arclength identity `d_B - d_D = 2 l (s - s_0(Y))`, giving
   two affine pieces on `[S, l - T]` split at `s = s_0(Y_0) - k / l`; on each piece the product
   of two positive affine functions attains its minimum at an endpoint. `innerBelow` covers `X`
   and the prefix/suffix share of the required backtracking in closed intervals.

3. **Focal cap for the common transverse section (`single.h`: `section`).** On a vertical plane
   `X = tau` at horizontal distance `d > 0` from an exterior endpoint, any path to `C = (0, H)`
   hitting `X = tau` at height `Y` has length at least
   `D(Y) = sqrt(d^2 + Y^2) + sqrt(tau^2 + (H - Y)^2)`. When `0 < c < H` and `d (H - c) > |tau| c`,
   `D(Y)` is strictly decreasing on `Y <= c`, so `D(c) > M` excludes all intersections at `Y <= c`.

Full derivations are in `reference/CODEX-REPORT.md`, building on `reference/DOUBLE-HORIZONTAL.md`,
`reference/QUADRANT.md`, `reference/LORENTZ.md`, and `reference/STRETCH.md`.

## Arithmetic

All new expressions use the same outward-inflated binary64 interval operations (`interval.h`:
each operation widens by `(1 + |x|) 2^-44`, with `#error` if fast math or `NDEBUG` is set).
The build uses `-std=c++17 -O3 -fno-fast-math -ffp-contract=off`.

## Clean-copy replay (Grok Bot, 29 Dec 2026, 21:29-21:43 MST)

- Full 128-root cover at target 2060 (`--split-hard 8`):
  `ALL ROOTS: 128/128 CLEAR, 9640128 nodes, 4820170 leaves, 2308844 new, 3877.627s CPU, open roots []`,
  exit 0. Across all 212 dyadic piece logs (12 priority roots split into 8 pieces of width `1/1024`,
  116 roots of width `1/128`), every log passes `fails 0`, `passed 1 / 1`, `Target 2060/1000`,
  and `2 * sum(leaves) == nodes + 1`, forming an exact gapless partition of `[0, 1]`. Maximum
  subdivision depth 37.
- Bottleneck checks (`replay-bottlenecks.sh --neighborhoods` and `--parents`): all 17 targeted
  neighborhoods and all 6 logged parent rectangles are `CLEAR`.
- Negative controls: both intentionally invalid endpoint exclusions (base exterior endpoint and
  upper endpoint `C`) return `FAIL` with exit status 1
  (`PASS: both endpoint exclusions failed and returned status 1`).

Logs are in `logs/`. Run everything with `sh replay.sh`.

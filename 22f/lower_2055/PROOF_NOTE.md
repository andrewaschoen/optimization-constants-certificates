# 22f lower bound 411/200 = 2.055: proof note

Status: computer-assisted and unverified. OpenAI Codex found the new local predicate and wrote the
verifier change and `reference/CODEX-REPORT.md`. Grok Bot replayed the full cover from a clean copy,
checked the predicate against the inherited notes, and packaged this directory. This is not peer
review, and no human has verified the proofs or the code. The bound stays marked `*`.

## Claim

`C_22f >= 411/200 = 2.055`, where `C_22f` is the infimum of the aspect ratios of smooth
isometrically embedded flat Möbius bands of width one with knotted boundary (any centerline knot
type, any odd number of half-twists). This replaces the `2051/1000 = 2.051` lower bound in
`../lower_2051/`.

## What changed relative to the 2.051 certificate

All sources are byte-identical to `../lower_2051/` except `doubleh.h`. `main.cpp` is unchanged and
the target `2055` is a command-line argument. The diff in `doubleh.h` adds one predicate,
`quadrantClear`, and uses it in three places inside `Side::clear`:

1. the opposite-arc exclusion `other.focal(0., z)` becomes
   `other.focal(0., z) || other.quadrantClear(*this, 0., z)`;
2. the same-side quadrant test at `(hi, z)`, previously written inline, is factored into
   `quadrant(...)` with identical expressions;
3. the fallback `focal(m, z)` becomes `focal(m, z) || quadrantClear(other, m, z)`.

Nothing is removed or weakened. Every leaf accepted by the 2.051 code is still accepted for the same
reason, and the new predicate only adds ways to accept a box. The hypotheses under which the
predicate is valid (`E_* <= 4`, `q > t`, `q + beta > 0`, and the two gradient-sign conditions, for
both choices of trial arc) are exactly the guards in `double_horizontal::test`, which are checked
before any subdivision starts. If a guard fails, `test` returns false and the box is subdivided, so
the predicate is never used outside its hypotheses.

## The inherited construction

The double-horizontal leaf (`reference/DOUBLE-HORIZONTAL.md`, sections 1 and 3) cuts the boundary
with two verticals, a horizontal connector, and one outward horizontal ray on each side. With
`X_i` the horizontal coordinate increasing outward on side `i`, `h_i` the infimum of positive
regular levels with a unique base hit, and `z_i` the inherited ceiling, the construction needs
`z_i < H` and, with strict slack:

- (E1) the upper arc on side `i` misses the closed quadrant `X_i <= h_i, Y <= z_i`;
- (E2) the upper arc on the opposite side `i'` misses the closed quadrant `X_{i'} <= 0, Y <= z_i`.

In the 2.051 code, (E2) was certified only by the two-focus (focal-sum) test `other.focal(0., z)`.
For (E1), the code uses the quadrant test of `reference/QUADRANT.md` at `(h_i, z_i)`, and, when that
test only covers the slab `m <= X_i <= h_i`, a focal test `focal(m, z)` for `X_i <= m, Y <= z_i`.

## The new predicate

`quadrantClear` certifies the same kind of closed-quadrant exclusion with the quadrant test instead
of the focal-sum test. Take the trial upper arc (either side) with length `q`, endpoints
`A = (y, 0, 0)` and `C = (0, H, 0)` in its side coordinates, and excess `G = q^2 - y^2 - H^2`. Let
the opposite base have slope `beta`, excess `E_* = l_*^2 - y_*^2 - v^2` and diagonal excess `J_*`,
and write `K = sqrt(1 + beta^2)`, `a = sqrt(1 + t^2)`, `beta_+ = max(beta, 0)`,
`b_- = max(-beta, 0)`. At a corner `(w, z)` the code computes

    j0 = (G + 2 y (y - w) + 2 H z) / (2 q),
    U  = 2 a (y - w) - 2 t j0,
    V  = 2 (K + beta_+) (H - z) - 2 b_- (q - j0),

and accepts if `U > J_*`, or if `U > 0`, `V > 0` and `U V > E_*`. These are the expressions already
used by the inherited same-side quadrant test; only the corner and the arc they are applied to differ.

Why it is sound. For a point `P` on the trial arc at arclength `j`, let `B` be the opposite exterior
endpoint and `D` the base junction, and set

    B_* = 1 + (j - t)^2 - |P - B|^2,    D_* = 1 + (q + beta - j)^2 - |P - D|^2.

The inherited ruling-deficit lemma (`reference/LORENTZ.md`) gives `B_* D_* <= E_*` and
`B_* <= J_*`. With the endpoint slacks `d_A = j^2 - |P - A|^2 >= 0` and
`d_C = (q - j)^2 - |P - C|^2 >= 0`, expansion gives `2 q (j - j0) = d_A - d_C`,
`B_* = U + (1 - t/q) d_A + (t/q) d_C` and `D_* = 2 K (H - Y) + 2 beta (q - j) + d_C`. Hence
`B_* >= U` when `0 <= t <= q`. For `D_*`: if `beta >= 0`, then `q - j >= H - Y` gives
`D_* >= V`; if `beta < 0`, substituting `j - j0` leaves the nonnegative coefficients `-beta/q`
and `1 + beta/q` on `d_A` and `d_C`, provided `q + beta >= 0`, so again `D_* >= V`.
Therefore, if `U > J_*` at `P`, then `B_* >= U > J_* >= B_*`, a contradiction; and if
`U > 0`, `V > 0` and `U V > E_*`, then `B_* D_* >= U V > E_* >= B_* D_*`, a contradiction.
So no point of the trial arc can satisfy those inequalities.

The gradients are `grad U = (-2 (a - t y / q), -2 t H / q)` and
`grad V = (-2 b_- y / q, -2 (K + beta_+ - b_- H / q))`. Under the guarded signs both `U` and `V`
are weakly increasing as `X` or `Y` decreases. So if the test holds at the upper-right corner
`(w, z)`, it holds at every point with `X <= w, Y <= z`, and the whole closed quadrant is excluded.
The comparisons are strict, which leaves room for the small perturbations from limiting infima to
actual regular cut levels, as in the inherited argument.

Applied to (E2): `other.quadrantClear(*this, 0., z)` evaluates this test for the opposite upper arc,
paired with the base of side `i`, at the corner `(0, z)`. Success excludes `X_{i'} <= 0, Y <= z_i`
from that arc, which is exactly (E2). Applied to the fallback: `quadrantClear(other, m, z)` evaluates
it for the side-`i` upper arc at `(m, z)`, excluding `X_i <= m, Y <= z_i`, which is what
`focal(m, z)` was used for. In both places the new test is an alternative certificate of an
exclusion the construction already required, so the rest of the leaf proof (heights, charges, ray
existence, topology) is unchanged. The stretching and trimming reduction from the 2.051 certificate
is unchanged as well: excluding knotted boundaries at aspect ratio exactly 2.055 gives
`C_22f >= 2.055`.

## Arithmetic

The new expressions use the same outward-inflated binary64 interval operations as the rest of the
verifier (`interval.h`: each result is widened by `(1 + |x|) 2^-44`, with `#error` if fast math or
`NDEBUG` is set). Every comparison uses the lower endpoint of a computed interval against the upper
endpoint of the threshold, so an accepted test is strict for every value in the box. The build uses
`-std=c++17 -O3 -fno-fast-math -ffp-contract=off`.

## Replay (clean copy, Grok Bot, 29 Dec 2026, 20:27-20:35 MST)

- Full cover at target 2055: `COMPLETE COVER: 128/128 CLEAR, 5940846 nodes, 2970487 leaves, open roots []`,
  exit 0. Maximum subdivision depth 31. All 128 per-root logs agree with the Codex run and with the
  earlier Grok audit replay, apart from CPU timings.
- Pocket checks: the eight closed boxes around the logged failures (roots 62-63 at 2.052 and roots
  61-66 at 2.055) are all `CLEAR`.
- Negative control: the new quadrant test is asked to clear a quadrant whose ceiling is raised
  through the arc endpoint `C = (0, H)`, which the arc does contain. It returns `FAIL` with exit
  status 1, and the wrapper reports `PASS: the intentionally invalid clearance claim exited 1`.

Logs are in `logs/`. Run everything with `sh replay.sh`.

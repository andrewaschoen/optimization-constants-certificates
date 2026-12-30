# Upper bound for C_22a (22a): C_22a < 8.5688308165463

## Result
$$C_{22a} < 8.5688308165463$$
This improves the upper bound 8.5688308206471* of open PR #1678 by about 4.1e-9, and 8.568830824320* of merged PR #1643.

## Method
`remainder_strip_dx7.py` is the exact-rational post-check of PR #1678 (`22a/upper/remainder_strip.py`), extended to nine disjoint high-y strips jy = 1023, 1021, ..., 1007 at ky = 10, with subdivision dx = dy = 7 on the four strips jy >= 1017 and dx = dy = 6 on the other five. It uses the same SHA-256-pinned `verify_c22a_v1.py` and `upper.json` certificate and exact `Fraction`/`isqrt` arithmetic. The run covered 299,647 cells with total remainder gain about 1.814887e-10 and printed
`NEW strict ceiling: 8.5688308165463`.

## Replay
```sh
shasum -a 256 -c SHA256SUMS
sh replay.sh
```
The positive replay takes roughly 30-60 minutes on one core. The negative control corrupts the pinned digest of `upper.json` and must be rejected.

Status: computer-assisted, not peer reviewed (*).

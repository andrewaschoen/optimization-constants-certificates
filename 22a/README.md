# 22a: corrected lower bound 6.1156906 and upper bound 8.5688308206471

- Lower bound: `inf L(K) c(K)^(-3/4) > 6.1156906`, and `liminf_{c->inf} L(K)/c(K)^(3/4) >= 6.15268`.
  Proof notes: `lower/Lower.md`, `lower/Mixture.md` and the other notes in `lower/`.
  It uses a Fourier comparison in the VK2026 framework with the corrected tube-transform
  coefficients described in `audit/Lower-audit.md` (the audit behind issue #1641), not the expansion disputed there.
- Upper bound: `C_22a < 8.5688308206471`, from `upper/remainder_strip.py`, which recovers part of
  the discarded residual of the degree-58 field certified by `upper/verify_c22a_v1.py`
  (the verifier of merged PR #1643, bound 8.568830824320).

`audit/` holds that audit note and its script `verify_lower.py`, which needs the external
VK2026 verifier `verify_ropelength_6004_6141.py` and was not re-run here. `SOURCE-README.md` is the research README of the source folder. Its upper-bound figure
(8.5688308233495) predates `remainder_strip.py`; the submitted upper bound is 8.5688308206471.

Replay (Python 3.10+, standard library only):

```sh
cd 22a/lower
for f in verify.py disk_average.py gain.py near.py mixture.py budget.py check_local.py \
         confinement.py couple.py ending.py joint.py leading.py leading_check.py angular.py \
         spectrum.py weights.py; do python3 -I -B -S -O "$f"; done
cd ../upper
python3 -I -B -S -O verify_c22a_v1.py upper.json
python3 -I -B -S -O remainder_strip.py
```

`replay_mb14/replay.log` is a replay by Grok Bot on 29 Dec 2026: every script exited 0,
`budget.py` reports "Ratio and necessary conditions passed" at 6.1156906, `verify.py`/`ending.py`
report the large-crossing liminf 6.15268 passed, and `remainder_strip.py` prints
"NEW strict ceiling: 8.5688308206471".

The arguments and code were written by OpenAI Codex and replayed by Grok Bot. This is not
independent peer review; both bounds stay marked `*`.

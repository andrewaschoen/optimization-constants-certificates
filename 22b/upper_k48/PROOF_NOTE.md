# Certified upper bound for C_22b (22b): C_22b <= 7838413089272593 / 2^50 < 6.961909350587

## Result
The periodic four-strand superhelix candidate `best_k48_387_25.json` at rational twist 387/25 with 48 Fourier modes has certified body cost
[7838413089236440, 7838413089272593] / 2^50, so
$$C_{22b} \le \frac{7838413089272593}{2^{50}} < 6.961909350587.$$
This improves the upper bound 6.961950375776* of open PR #1667 by about 4.1e-5.

## Method
Same construction and limiting argument as PR #1667 (sections 11-13.2 of the manuscript in `22b/`): a periodic rope at twist 387/25 closes to T(2, 1548n+1) up to reflection with bounded extra cap length, so the body cost bounds the constant in the limit. Only the Fourier coefficients, radius and pitch of the candidate change.

The verifier `verify_cand_k48.cpp` is the C++20 signed `__int128` fixed-point interval verifier `22b/checks/review.cpp` of PR #1667, generalized from 18 to 48 harmonics, with the radius, pitch and twist read from the input header. The separation (thickness) test covered 1,152,992 boxes, finest dyadic denominator 32,768.

## Replay
```sh
shasum -a 256 -c SHA256SUMS
sh replay.sh
```
Expected: `PASS_VERIFIED` with `STRICT_UPPER 6.961909350586908 (num=7838413089272593 / 2^50)`, and the negative control (R_num reduced by 100000) ending in `FAIL separation` with nonzero exit.

Note: the earlier staged `replay.sh` passed the JSON file name as an argument, but this verifier reads standard input, so that script stopped with `FAIL header`. `feed_k48.py` supplies the candidate on standard input.

The checks validate the numerical inequalities only. As for PR #1667, the geometric reduction, knot identification and end-cap estimates remain for mathematical review. Status: computer-assisted, not peer reviewed (*).

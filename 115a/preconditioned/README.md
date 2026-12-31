# A sharper upper bound for the kagome bond threshold

For independent bond percolation on the infinite line graph of the honeycomb lattice the new upper certificate and the [previous lower certificate](../overlap) give
$$
0.524370 < p_c < 0.524431.
$$
The bracket has width 61 millionths, down from 65 after [the rectangle comparison](../rectangles). The bound is computer-assisted and unrefereed. The exact value remains open.

| Side | $p$ | $r$ | $q$ | $\sigma$ | Minimum normalized floor in units of $10^{-12}$ |
|---|---:|---:|---:|---:|---:|
| Upper | 0.524431 | 0.80788397 | 0.8191 | −1 | 3610 |

The [proof](PROOF.md) gives the sign, the infinite-volume argument and the new change of variables. The signed inverse operators are used in the search only. The final table is checked in the original coordinates. All ten coefficient bounds hold for every one of 328,066 required orbits from 1,961,256 cofacial words. Neither the optimizer nor any prior numerical table is needed.

## Reproduction

Use a 64-bit C++17 compiler with signed 128-bit integers. From this directory verify the manifest, build the self-contained primary checker and check the parameter line, direction and final PASS with exit status zero.

```sh
shasum -a 256 -c SHA256SUMS
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG check.cpp -o check
./check 524431.txt
```

The second verifier uses Jason Pantano's combinatorial engine and a separate normalized arithmetic recurrence. To run it and the eight negative controls use the following commands with Clang and a POSIX shell. The script also checks the real table with undefined-behaviour sanitization enabled. The independent bound on truncation error in the [replay argument](../overlap/Replay.md) is 20,000 at the scale of the reported six-image sums.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
mkdir -p scratch
TMPDIR="$PWD/scratch" bash audit.sh 524431 80788397
```

See the [transcript](results.txt). The deliberate corruptions reduce q, reverse the martini sign, drop or repeat a row, supply an invalid word, exceed the coefficient bound, zero all weights, or zero all initial weights. Each must be rejected. Both unmodified checker sources are identical to those in [the earlier rectangle release](https://github.com/andrewaschoen/optimization-constants-certificates/tree/fcdd996aed9c5113c14025bdb54d0ba0853ee203/115a/rectangles).

## Primary directed lower bounds

We divide the homogeneous orbit sum by the relevant binomial coefficient, multiply by $10^{12}$ and round down. A displayed word is a minimizing representative from the primary enumeration.

| Index | Floor | Word in hex |
|---:|---:|---:|
| 0 | 3687 | `353433010332` |
| 1 | 9660 | `542322100222` |
| 2 | 12164 | `122542232220` |
| 3 | 18199 | `100000000` |
| 4 | 18096 | `100000000` |
| 5 | 17968 | `100000000` |
| 6 | 17839 | `100000000` |
| 7 | 17737 | `100000000` |
| 8 | 7257 | `363533140332` |
| 9 | 3610 | `330103343332` |

## Contributors and scope

Andrew Adams Schoen directed this investigation and authorized automated submission. OpenAI Codex developed the preconditioning, found the weights, prepared the proof and ran the integer checks. Gemini's preliminary coupling check and subsequent symmetry discussion were background. Neither was used as evidence of positivity. No human review of these new computations or proof is claimed. The bound carries an asterisk pending independent verification under the optimization problems repository's policy.

The comparison uses Lluis Eriksson's signed interpolation, Theo Coleman's time-dependent cancellations and Jason Pantano's 22-cell patch. The search used Pantano's earlier weights and transfer engine, with sources linked in [the overlap proof](../overlap/PROOF.md). The primary checker is self-contained. See [licensing](LICENSE.md) for the original contributions.

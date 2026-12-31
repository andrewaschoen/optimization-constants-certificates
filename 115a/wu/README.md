# A kagome bond threshold bound excluding the proposed Wu root

For independent bond percolation on the infinite line graph of the honeycomb lattice the new upper certificate and the [previous lower certificate](../overlap) give
$$
0.524370 < p_c < 0.52442970.
$$
The proposed bond threshold of [Wu (1979)](https://doi.org/10.1088/0022-3719/12/17/002) lies strictly between 0.52442971 and 0.52442972. The upper bound therefore excludes that value. The proof uses exact signs of the polynomial, including its transformation from Potts variables. The exact threshold remains open. The new bracket has width 0.00005970, down from 0.000061 in the [preceding calculation](../preconditioned). The result is computer-assisted and unrefereed.

**Input convention.** The first two integers in this directory's certificate both have denominator $10^8$. This differs from the six-place bond numerator in earlier directories. Use the two programs in this directory for this table.

| Side | $p$ | $r$ | $q$ | $\sigma$ | Minimum normalized floor in units of $10^{-12}$ |
|---|---:|---:|---:|---:|---:|
| Upper | 0.52442970 | 0.80788494 | 0.8191 | −1 | 521 |

The [proof](PROOF.md) gives the sign, the infinite-volume argument and the new change of variables. The signed inverse operators are used in the search only. The final table is checked in the original coordinates. All ten coefficient bounds hold for every one of 328,066 required orbits from 1,961,256 cofacial words. Neither the optimizer nor any prior numerical table is needed.

## Reproduction

Use a 64-bit C++17 compiler with signed 128-bit integers. From this directory verify the manifest, build the self-contained primary checker and check the parameter line, direction and final PASS with exit status zero.

```sh
shasum -a 256 -c SHA256SUMS
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG check.cpp -o check
./check 52442970.txt
```

The second verifier uses Jason Pantano's combinatorial engine and a separate normalized arithmetic recurrence. To run it and the nine negative controls use the following commands with Clang, Bash and Python 3. The script also checks the real table with undefined-behaviour sanitization enabled. The independent bound on truncation error in the [replay argument](../overlap/Replay.md) is 20,000 at the scale of the reported six-image sums.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
mkdir -p scratch
TMPDIR="$PWD/scratch" bash audit.sh 52442970 80788494
```

See the [transcript](results.txt). The deliberate corruptions substitute a six-place numerator, reduce q, reverse the martini sign, drop or repeat a row, supply an invalid word, exceed the coefficient bound, zero all weights, or zero all initial weights. Each must be rejected. Compared with the [rectangle release](https://github.com/andrewaschoen/optimization-constants-certificates/tree/fcdd996aed9c5113c14025bdb54d0ba0853ee203/115a/rectangles), the C++ changes concern only the scaling and range of P and the printed denominator. The eight-place scaling allows a strict separation of less than one millionth from the proposed root.

## Further independent checks

Run the following from this directory. The first command also runs inside the audit.

```sh
python3 -IB signs.py 52442970.txt
python3 -IB spots.py 52442970.txt
```

The second [transcript](spots.txt) evaluates both endpoint minimizing orbits with unrounded arbitrary-precision integers. It pushes a sparse distribution of exterior partitions inward one honeycomb vertex at a time, in a different order, using neither C++ implementation. The term at T has eight filled cells. The term at the central A cell has 21. To combine them in a single numerator we multiply the T term by thirteen extra powers of the single-cell denominator. The spot tests supplement the two exhaustive calculations and cover only the two indicated orbits.

## Primary directed lower bounds

We divide the homogeneous orbit sum by the relevant binomial coefficient, multiply by $10^{12}$ and round down. A displayed word is a minimizing representative from the primary enumeration.

| Index | Floor | Word in hex |
|---:|---:|---:|
| 0 | 521 | `635433010332` |
| 1 | 3643 | `125422232220` |
| 2 | 4501 | `125422232220` |
| 3 | 5141 | `125422232220` |
| 4 | 5593 | `125422232220` |
| 5 | 5887 | `125422232220` |
| 6 | 6051 | `300100200000` |
| 7 | 6085 | `300100200000` |
| 8 | 2641 | `542322100222` |
| 9 | 1288 | `330103343332` |

## Contributors and scope

Andrew Adams Schoen directed this investigation and authorized automated submission. OpenAI Codex developed the preconditioning, found the weights, prepared the proof and ran both full integer checks and the arbitrary-precision spot checks. Gemini's preliminary coupling check and subsequent symmetry discussion were background. Neither was used as evidence of positivity. No human review of these new computations or proof is claimed. The bound carries an asterisk pending independent verification under the optimization problems repository's policy.

The comparison uses Lluis Eriksson's signed interpolation, Theo Coleman's time-dependent cancellations and Jason Pantano's 22-cell patch. The search used Pantano's earlier weights and transfer engine, with sources linked in [the overlap proof](../overlap/PROOF.md). The primary checker is self-contained. See [licensing](LICENSE.md) for the original contributions.

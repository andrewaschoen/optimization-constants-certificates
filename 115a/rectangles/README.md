# Kagome bond percolation via rectangle crossings

For independent bond percolation on the line graph of the honeycomb lattice, our new upper bound is $p_c(K)<0.524435$. Together with the [lower bound](../overlap) this gives

$$
0.524370 < p_c(K) < 0.524435.
$$

The width is 65 millionths, down from 133 in Pantano's result and 103 in our first comparison. Both sides are computer-assisted and unrefereed.

## Argument

The [proof](PROOF.md) uses a family of nested rectangle crossing events. This allows us to test a smaller set of exterior wirings than for susceptibility. The two marked blocks must be joinable without a crossing. Near the boundary the reflection terms no longer cancel in pairs, so we use full and empty prescriptions to charge their contributions to a difference of two crossing probabilities. Exponential weights give a differential inequality that transports exponential decay in time increments independent of the incoming decay exponent.

The signed interpolation, reflected overlap and integer arithmetic come from the [first comparison](../overlap/PROOF.md). The new upper table is self-contained. It replaces the earlier upper table only for the rectangle argument. Neither the previous weights nor an optimizer are needed for verification.

## Reproduce

On a 64-bit platform with a C++17 compiler supporting signed 128-bit integers, run here for the upper bound and in the [overlap directory](../overlap) for the lower bound.

```sh
shasum -a 256 -c SHA256SUMS
c++ -O3 -std=c++17 check.cpp -o check
./check 524435.txt
(cd ../overlap && shasum -a 256 -c SHA256SUMS && c++ -O3 -std=c++17 check.cpp -o check && ./check 524370.txt)
```

Require exit status zero, the indicated parameters and sides, and a PASS for each supplied table. For the upper bound both programs enumerate the original 648,906 orbits. They use different tests to retain precisely the 328,066 cofacial orbits. The lower checker is unchanged and requires the sign on every orbit.

For an optional secondary verification of the upper bound use the [other recurrence and error estimate](../overlap/Replay.md) with the gap test described in the [proof](PROOF.md). The serial header comes from Jason Pantano's published transfer code.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
sed '/#include <omp.h>/d; /#pragma omp/d' bernstein_oracle.cpp > serial.hpp
c++ -O3 -std=c++17 replay.cpp -o replay
./replay 524435.txt
```

## Recorded checks

These are the primary lower bounds for the orbit sums at each index, divided by the binomial coefficient and rounded down in units of $10^{-12}$.

| Index | Upper table | Minimizing representative in hex |
|---:|---:|---:|
| 0 | 14144 | `330103343332` |
| 1 | 25048 | `987635140332` |
| 2 | 71317 | `987635140332` |
| 3 | 74012 | `100000000` |
| 4 | 75471 | `100000000` |
| 5 | 76083 | `100000000` |
| 6 | 75619 | `100000000` |
| 7 | 73852 | `100000000` |
| 8 | 70554 | `100000000` |
| 9 | 65497 | `100000000` |

The [transcript](results.txt) includes a run with undefined-behaviour sanitization and assertions disabled, the normalized second check, and eight rejected controls. The controls weaken the retention parameter, cross the martini threshold, delete a row, duplicate a row, insert a dead word, exceed the coefficient cap, remove every correction, or remove all corrections at the first time endpoint.

## Search and credit

The search followed the [original least-squares construction](../overlap), restricting the outer inequalities to cofacial representatives. Endpoint weights from earlier trials served as starting values for nearby parameters. A midpoint adjustment alone still left negative interior Bernstein coefficients. We then used each orbit's worst interior deficit, scaling the index $j$ by the reciprocal of $j(9-j)/18$, the degree-nine Bernstein coefficient of $4t(1-t)$. A linear solve using the sensitivity at the midpoint gave a new correction multiplied by $4t(1-t)$, preserving the endpoint weights. We encoded the result in a single integer quadratic table and checked all ten coefficients again. Only the sign verification enters the proof.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the rectangle comparison, found the weights, wrote the proof and ran the checks. Gemini contributed a preliminary check of three-terminal stochastic coupling. This work builds on the signed interpolation of Lluis Eriksson, the time-dependent weights of Theo Coleman and the 22-cell domain, tables and code of Jason Pantano, linked in the [first proof](../overlap/PROOF.md). There has been no independent human verification. Both bounds retain the repository's asterisks.

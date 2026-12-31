# Kagome bond bounds from joins conditioned on the exterior partition

For independent bonds on the infinite kagome lattice, the line graph of honeycomb, we obtain the computer-assisted bounds
$$
 0.52438100 < p_c(K) < 0.52442825 .
$$
The width is 0.00004725, down from 0.00004900 in the [fixed-rate comparison](../joins). The upper bound puts the threshold more than $1.46\cdot10^{-6}$ below the [prediction of Wu](../wu/PROOF.md#the-algebraic-prediction). The exact threshold is open. This work is unrefereed.

| Side | $p$ | $r$ | $\sigma$ | Smallest directed floor in units of $10^{-12}$ |
|---|---:|---:|---:|---:|
| Lower | 0.52438100 | 0.80792175 | +1 | 2412 |
| Upper | 0.52442825 | 0.80788603 | −1 | 2507 |

The [proof](PROOF.md) keeps the 22-cell triangle and the 14-cell overlap. On each side it reads which ends are unmarked singletons and whether the middle contact is still separate from both ends. Certain sides receive two extra chances to join, each with probability .0275. Then the individual end joins have probabilities .2875 or .316. The simultaneous rule requires a coupling with the hidden seven-terminal partitions, since a connection visible inside one path can disappear on projecting to the twelve contacts. This coupling works with arbitrary exterior identifications. The two independent calculations cover all seven coefficients on each of 100 local states and all nineteen coefficients on each of 328,066 cofacial orbits, representing 1,961,256 live words.

## Reproduction

Use Python 3 with assertions enabled and a 64-bit C++17 compiler with signed 128-bit integers. The exterior law check and the orbit test are both required. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB outer.py 52438100.txt 52442825.txt
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG check.cpp -o check
./check 52438100.txt 52442825.txt
```

Require both strict residual signs, both parameter lines, directions LOWER and UPPER respectively, both COFACIAL PASS lines and zero exit statuses. The first two header integers have denominator $10^8$. The third integer must be 2875 for the free end rate with denominator $10^4$. The other rates are fixed in the programs. The last two header integers are the common weight denominator and number of reflection pairs. Each subsequent row gives a hexadecimal word and three signed weight numerators. The tables suffice without the optimization code.

For additional tests run from a disposable copy with Bash and Clang. Only the pinned third-party combinatorial engine is needed from outside this directory.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
mkdir -p scratch
TMPDIR="$PWD/scratch" bash audit.sh 52438100 80792175
TMPDIR="$PWD/scratch" bash audit.sh 52442825 80788603
```

The [lower](lower.txt) and [upper](upper.txt) logs include a normalized full replay, independent local reconstruction and unrounded inward Python evaluation of the minimizing endpoint words. The primary verifier runs under undefined-behaviour sanitization. Nine changes to the input must fail the primary test. A final negative control raises the free end probability to .30 and permits it through the parameter check so that the inverse itself must fail. These are different computational methods run by the authoring agent. No human or independent third-party verification is claimed.

## Search and attribution

We started from the earlier fixed-rate weights and represented the new boundary averages and their transposes on the same contact words. The search adjusted two endpoint tables with a nonnegative least-squares active set, then adjusted the middle control against the worst interior Bernstein coefficient deficits. All checks in this directory start from rounded integer weights in the original coordinates and are independent of the floating-point optimization.

Andrew Adams Schoen directed the research and authorized automated submission. OpenAI Codex developed the comparison, found the weights, wrote the proof and ran the checks. A supplementary Codex investigation reviewed the conditional gluing argument. The work builds on Lluis Eriksson's signed interpolation, Theo Coleman's time-dependent cancellations, Jason Pantano's patch and transfer code, and the [earlier overlap](../overlap/PROOF.md) and [rectangle argument](../rectangles/PROOF.md). Gemini's earlier small-patch and symmetry discussions informed the initial investigation. The earlier proofs record source links and code attribution. See the [license](LICENSE.md) for this contribution.

# Kagome bond bounds from affine exterior join probabilities

For independent bonds on the infinite kagome lattice, the line graph of honeycomb, we obtain the computer-assisted bounds
$$
 0.52438225 < p_c(K) < 0.52442750 .
$$
The width is 0.00004525, down from 0.00004725 in the [previous comparison](../adaptive). The upper bound puts the threshold more than $2.21\cdot10^{-6}$ below the [prediction of Wu](../wu/PROOF.md#the-algebraic-prediction). The exact threshold is open. This work is unrefereed.

| Side | $p$ | $r$ | $\sigma$ | Smallest directed floor in units of $10^{-12}$ |
|---|---:|---:|---:|---:|
| Lower | 0.52438225 | 0.80792080 | +1 | 852 |
| Upper | 0.52442750 | 0.80788660 | −1 | 1222 |

The [proof](PROOF.md) keeps the 22-cell triangle and the 14-cell overlap. On each side it reads which ends are unmarked singletons and whether the middle contact is still separate from both ends. Each end is joined independently to its middle with probability .330 at the star end of the interpolation. At the triangle end the four possible rates are .288, .316, .316 and .347. Between the two endpoints the rates are linear. A sequential exposure of preliminary coins justifies using only the visible partition, including all identifications induced by the remote exterior. Two calculations cover the fifteen coefficients on each of 100 seven-terminal states and the twenty-five coefficients on each of 328,066 cofacial orbits, representing 1,961,256 live words.

## Reproduction

Use Python 3 with assertions enabled and a 64-bit C++17 compiler with signed 128-bit integers. The exterior law check and the orbit test are both required. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB outer.py 52438225.txt 52442750.txt
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG check.cpp -o check
./check 52438225.txt 52442750.txt
```

Require both strict residual signs, both parameter lines, directions LOWER and UPPER respectively, both COFACIAL PASS lines and zero exit statuses. The first two header integers have denominator $10^8$. The third integer must be 3300 for the common initial rate with denominator $10^4$. The other rates are fixed in the programs. The last two header integers are the common weight denominator and number of reflection pairs. Each subsequent row gives a hexadecimal word and three signed weight numerators. The tables suffice without the optimization code.

For additional tests run from a disposable copy with Bash and Clang. Only the pinned third-party combinatorial engine is needed from outside this directory.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
mkdir -p scratch
TMPDIR="$PWD/scratch" bash audit.sh 52438225 80792080
TMPDIR="$PWD/scratch" bash audit.sh 52442750 80788660
```

The [lower](lower.txt) and [upper](upper.txt) logs include a normalized full replay, independent local reconstruction and unrounded inward Python evaluation of the minimizing endpoint words. The primary verifier runs under undefined-behaviour sanitization. Nine changes to the input must fail the primary test. A final negative control raises the starting rate to .350 and must fail the local mass test. These are different computational methods run by the authoring agent. No human or independent third-party verification is claimed.

## Search and attribution

We started from the earlier partition-dependent weights and represented the new boundary averages and their transposes on the same contact words. The search adjusted two endpoint tables with a nonnegative least-squares active set, then adjusted the middle control against the worst interior Bernstein coefficient deficits. All checks in this directory start from rounded integer weights in the original coordinates and are independent of the floating-point optimization.

Andrew Adams Schoen directed the research and authorized automated submission. OpenAI Codex developed the comparison, found the weights, wrote the proof and ran the checks. A supplementary Codex investigation under the same direction developed the four rate bounds and the conditional exposure argument used here. The work builds on Lluis Eriksson's signed interpolation, Theo Coleman's time-dependent cancellations, Jason Pantano's patch and transfer code, and the [earlier overlap](../overlap/PROOF.md) and [rectangle argument](../rectangles/PROOF.md). Gemini's earlier small-patch and symmetry discussions informed the initial investigation. The earlier proofs record source links and code attribution. See the [license](LICENSE.md) for this contribution.

# A two-sided kagome bond comparison with six random joins

For independent bonds on the infinite line graph of the honeycomb lattice we obtain the computer-assisted interval
$$
 0.52438000 < p_c(K) < 0.52442900 .
$$
The width is 0.00004900, down from 0.00005970 in [the previous comparison](../wu). The new upper bound puts the threshold more than $7.1\cdot10^{-7}$ below the [bond value proposed by Wu](../wu/PROOF.md#the-algebraic-prediction). The exact threshold remains open. These calculations are unrefereed.

| Side | $p$ | $r$ | $\eta$ | $\sigma$ | Smallest directed floor in units of $10^{-12}$ |
|---|---:|---:|---:|---:|---:|
| Lower | 0.52438000 | 0.80792250 | 0.26 | +1 | 8091 |
| Upper | 0.52442900 | 0.80788547 | 0.26 | −1 | 5513 |

The [proof](PROOF.md) gives both the new seven-terminal disintegration and the passage to infinite volume. We keep the 22-cell triangular patch and 14-cell reflected overlap. Along each of the three sides a five-cell path yields two extra independent joins. These are applied before the twelve retentions. The new retention probabilities vary by cell type and interpolation time. Each table certifies all nineteen coefficients for every one of 328,066 required orbits, covering 1,961,256 cofacial exterior words.

## Reproduction

Use Python 3 and a 64-bit C++17 compiler with signed 128-bit integers. The exterior law test and the orbit test are both required. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB outer.py 52438000.txt 52442900.txt
c++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG check.cpp -o check
./check 52438000.txt 52442900.txt
```

Check the two strict residual signs, both parameter lines, directions LOWER and UPPER respectively, both COFACIAL PASS lines and zero exit statuses. In each input the first two integers have denominator $10^8$. The next integer is the join numerator with denominator $10^4$. The last two header integers are the common weight denominator and number of reflection pairs. The remaining columns are the hexadecimal word and three signed weight numerators. The checker prints the variable retention convention separately. The tables are sufficient without running an optimizer.

For an additional replay use Bash and Clang, retrieving only the pinned third-party combinatorial engine. Run from a disposable copy of this directory.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
mkdir -p scratch
TMPDIR="$PWD/scratch" bash audit.sh 52438000 80792250
TMPDIR="$PWD/scratch" bash audit.sh 52442900 80788547
```

The [lower](lower.txt) and [upper](upper.txt) logs include the independent normalized recurrence, the alternative seven-terminal enumeration, and inward unrounded Python evaluation of the minimizing endpoint words. The primary verifier runs with undefined-behaviour sanitization. Nine alterations to the parameter line or data are required to fail the primary test. The tenth increases the join probability to 0.30 and must fail the exterior test. These are independent computational methods run by the same authoring agent. No second-party or human validation is claimed.

## Search and attribution

The search began with the earlier lower overlap and upper Wu weights. It applied the extra joins and their transposes to matrix products and separating rows. It optimized two endpoint corrections first using the earlier inverse retention coordinates and a nonnegative least-squares active set. A new solve from the last large active set reduced the remaining violations. The middle control was then corrected at fixed endpoints using the lowest interior coefficient surpluses and an approximate midpoint sensitivity. The exact verification works on the rounded integer tables in the original coordinates, independently of all search decisions.

Andrew Adams Schoen directed the research and authorized automated submission. OpenAI Codex developed the new comparison, produced the weights, wrote the proof and ran the checks. The result builds on Lluis Eriksson's signed interpolation, Theo Coleman's time-dependent cancellations, Jason Pantano's patch and transfer code, and the [earlier overlap](../overlap/PROOF.md) and [rectangle argument](../rectangles/PROOF.md). Gemini's preliminary small-patch and symmetry discussions informed the earlier investigation. They supply no sign test here. The authorship and source links for the earlier code and data are recorded in those proofs. See the [license](LICENSE.md) for this contribution.

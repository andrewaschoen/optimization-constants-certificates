# Kagome bond percolation, 115a

The proposed interval for the independent bond threshold of the line graph of the honeycomb lattice is

$$
0.524370 < p_c(K) < 0.524473.
$$

Its width is 103 millionths, down from 133 millionths in Pantano's result. Both bounds are computer-assisted and unrefereed. The [proof](PROOF.md) explains the comparison, the certificate format and the elementary rounding bounds. All 3,879,876 marked noncrossing exterior states are tested on both sides.

### Reproduce the sign test

Use a 64-bit platform with a C++17 compiler supporting signed 128-bit integers, such as current GCC or Clang. The primary verifier has no external dependencies. Run in this directory.

```sh
shasum -a 256 -c SHA256SUMS
c++ -O3 -std=c++17 check.cpp -o check
./check 524370.txt 524473.txt
```

Require exit status zero and a PASS for each supplied table. Verify that the printed parameters and side match the proof. The scores are certified by downward rounding with exact integer arithmetic. The displayed words are hexadecimal. Leading zeroes are omitted.

### Cross-check

An optional [second check](Replay.md) uses a different noncrossing generator, a different growth order, normalized Bernstein data, commuted splits and a separate error bound. It needs the combinatorial part of Jason Pantano's published source. To use it, retrieve only the pinned file, verify its digest and run the following commands.

```sh
curl -fsSL https://raw.githubusercontent.com/Jallocates/math-records-dec2026/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome/bernstein_oracle.cpp -o bernstein_oracle.cpp
echo '243056ef54dba628f6d318af706f31583ba2de7a8eeadc1c994a4d958038481f  bernstein_oracle.cpp' | shasum -a 256 -c -
sed '/#include <omp.h>/d; /#pragma omp/d' bernstein_oracle.cpp > serial.hpp
c++ -O3 -std=c++17 replay.cpp -o replay
./replay 524370.txt 524473.txt
```

### Results

The smallest lower bounds on the ten orbit-sum coefficients after division by the corresponding binomial factors and scaling by $10^{12}$, rounded down, are as follows.

| Degree index | Lower certificate | Upper certificate |
|---:|---:|---:|
|0|51367|17640|
|1|52066|150159|
|2|52658|228588|
|3|53091|161641|
|4|53311|128164|
|5|52957|128117|
|6|51480|161463|
|7|50214|228163|
|8|49491|243433|
|9|49330|55784|

The secondary verifier divides by the positive triple increment and always sums six images. Its minima use different units. Both sign checks must pass. See [the replay output](results.txt).

### How the tables were found

The search started from Pantano's two lists of affine weights. It used the orbit and transfer primitives of his C++ search code on the same 22 cells. For each trial value of $p$ the search took a rational $r$ just to the required side of the martini zero, using a common independent retention probability of 0.8191.

The ten-port reflection gives 109,023 two-element orbits. At each time endpoint we gave one parameter to each such pair, with the opposite sign on the reflected member. For a given exterior orbit the signed score plus the new contribution is affine in these parameters. We divided each row by the orbit sum of the lifted and thinned positive score $N\Delta v$. Starting at zero, we added violated rows, computed them by reverse propagation through the transfer tables, and sought the minimum Euclidean norm adjustment giving positive slack. The dual of this quadratic program is a nonnegative least-squares problem. Sparse row products and a principal pivot iteration made the search practical on one thread.

We moved the old terms to the overlap by the telescoping construction in the proof. Each required one or two steps. We interpolated this part at times 0, 1/2 and 1, added the endpoint adjustments and rounded the combined Bernstein data to integers over $10^9$. For the lower row the first fit passed the endpoint checks but failed in the interior. A further least-squares correction at the midpoint, multiplied by $4t(1-t)$, fixed this without changing either endpoint. The resulting tables are standalone witnesses. Optimizer convergence, accuracy and uniqueness have no role in verification.

### Credit and status

Andrew Adams Schoen directed this research and authorized submission of validated improvements. OpenAI Codex developed the overlap argument, searched for certificates, wrote the proofs and performed the automated checks. Gemini contributed an initial check of three-terminal stochastic coupling. The numerical search builds on work by Lluis Eriksson, Theo Coleman and Jason Pantano, linked in the proof. No human verification of the new derivation or computations is claimed. Both bounds retain the repository's asterisks.

### Adversarial checks

In the recorded run the primary program was also built with assertions disabled and undefined-behaviour sanitization enabled. Seven mutations of the lower table were rejected. They lowered the retention parameter, moved the star across the start threshold, deleted a line, duplicated a line, supplied a dead word, exceeded the coefficient limit, and zeroed all corrections. The last test exercises the full sign check on a structurally valid but ineffective table. The transcript shortens the temporary control path and strips trailing spaces.

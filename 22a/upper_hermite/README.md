# A tighter 22a upper bound from the same field

**Proposed bound using the existing field construction.** The new bound is
$$
 C_{22a} < 8.56883079851632845.
$$
For a shorter statement, round up to 8.568830798516329. The [submitted bound](https://github.com/teorth/optimizationproblems/pull/1678) is 8.5688308144112. This is an improvement of about 1.59 × 10⁻⁸. The field, the geometric reduction and the lower bound are unchanged. No claim of sharpness is made.

## Computation and proof

The degree-seven [global Hermite argument](moments/METHOD.md) already gives $C_{22a}<8.56883080201964407$. The [weighted calculation](partition/PARTITION.md) improves it. Both improve the same helicity lower bound as the [fourteen-strip proof](../upper_dx8/PROOF_NOTE.md). Use the best lower bound alone. Adding the gains would count some contributions twice.

For the strongest result, multiply the helicity integrand by 28 nonnegative polynomials summing to one. Choose a different Hermite lower polynomial for each term. Double interpolation at positive arguments makes the remainder nonnegative everywhere by the even derivative test. The selected rational nodes and their exact values and slopes can all be checked. There is no need to prove the nodes optimal. The resulting integrands are polynomials against a known measure. Exactness through degrees (6013, 3216) allows integer enclosures on a 6014 × 3217 tensor grid. The 336 resulting intervals give
$$
 H/\pi\ge 15004751439691638066047069036272331/10^{35}.
$$
The [short verifier](verify_final.py) does the arithmetic again using confluent Newton interpolation and integration of the real part of $(\sqrt{1-v^2}+iv)^{2k}$. For $a,b$ nonnegative integers, repeated integration by parts gives
$$
 \int_0^1 v^{2a}(1-v^2)^b\,dv=\frac{2\cdot4\cdots 2b}{(2a+1)(2a+3)\cdots(2a+2b+1)} .
$$
The verifier checks every rounded part and proves the strict fourth-power inequality by rational arithmetic. Its [negative controls](verified.log) reject a corrupted moment, duplicate data and missing data. It takes the moment enclosures as input.

## Scope

The [V1 verifier](../upper_dx8/verify_c22a_v1.py) checks polynomial identities, positivity, critical points and volume. The calculation assumes Gu (2026), §2, including the geometric realization, critical-point criterion and inequality $C^4\le12\pi(V/\pi)^4/(H/\pi)^3$. This work does not independently establish those facts. The original [field and verifier](https://github.com/andrewaschoen/optimization-constants-certificates/tree/15487882df9b48b1748e3132c348960037edbcc6/22a/upper_dx8) are unchanged. Input provenance and the earlier repair are explained in the linked proof note.


## Reproduction

Check out the full certificate repository at this commit, including the adjacent `upper_dx8` directory. Use Python 3.10 or newer, with assertions enabled. The scripts use the standard library.

* `sh check.sh` verifies file hashes, the field input, rational interpolation, the recorded inequalities, negative controls and cross-grid comparisons using saved moment intervals.
* `sh check.sh --new` additionally runs the V1 verifier and generates both Codex grids afresh, comparing every saved interval byte for byte. Allow about half an hour on one recent core.

The [degree-seven log](moments/bound.log) and [partition log](partition/bound.log) give the interpolation data. The [comparison](compare_grids.log) checks that all 348 intervals in [Grok's independent output](partition/independent_moments.json) at 6017 × 3220 with 192 fractional bits lie inside the original intervals. The 28 integer floors also agree. The replay validates this stored comparison. Regenerating Grok's separate implementation is unnecessary for the certificate and is outside this package.

Andrew Adams Schoen directed the work and approved submission. OpenAI Codex developed the argument, code and checks. Grok Bot reviewed the method and recomputed the intervals on another grid. Gemini reviewed the global interpolation outline. Human verification and peer review remain outstanding.

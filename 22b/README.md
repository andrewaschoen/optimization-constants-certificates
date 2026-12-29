# Alternating crossings without a slab

**Andrew Adams Schoen · 29 December 2026 · AI-assisted research draft**

[New paper](22b-beyond-the-slab.pdf) · [Included revision 3](reference/22b-revision-3.pdf) · [Review record](22b-review-record.md)

The sharp value of problem 22b is unresolved here. With tube **radius** one, the new proposed interval is

$$
1.82106 \le b_* \le 7838459279528379/2^{50} < 6.961950375776.
$$

## Reading the paper

The three arguments can be checked separately.

1. **Sections 2–10.** For a random direction, count the largest subset of surviving crossings whose visits alternate cyclically, retaining both visits of each chosen crossing. The proposed lower bound for its mean is a positive absolute constant times $\alpha(K)^4/L^3$. If an alternating knot has $L\le Bc(K)$, at least half of directions retain a constant times $c(K)/B^3$ crossings. This has no slab hypothesis. Section 10 exhibits variation that the crossing statistic misses even on periodic competitors.
2. **Sections 11–13.2.** A new periodic construction uses a rational twist of $387/25$ and 42 coefficient changes. The closure costs a bounded extra length and gives $T(2,1548n+1)$ up to reflection. A distance witness excludes the fixed revision 3 shape at every admissible uniform scale. The same knot family could admit still shorter embeddings.
3. **Sections 14–14.3.** The geometric reduction and the weighted integral in [revision 3](https://github.com/andrewaschoen/alternating-ropelength-22b/tree/1040b829ad4c3ffb90f80dd906f83b4e5f72b52c) are required. Integrating the tangent from a height extremum allows wider grid cells. Integrating the wall position first gives triangular weights for the angular estimate. The proposed result is $L(K)\ge1.82106\,\alpha(K)$ for nontrivial knots. It implies $L(K)\ge1.82106(c(K)+2)$ for alternating knots.

[Project entry](https://github.com/teorth/optimizationproblems/blob/main/constants/22b.md) · [Earlier pull request](https://github.com/teorth/optimizationproblems/pull/1642). That merge recorded the revision 3 bounds with an unverified designation. The new results in this archive have not been submitted.

## Reproduce the arithmetic

Use Python 3.10 or later and a C++20 compiler supporting 64-bit `long long` and signed `__int128`. Run in an extracted working copy.

```sh
shasum -a 256 -c SHA256SUMS
cd checks
python3 -IB check_lower.py
python3 -IB get_data.py
python3 -IB run.py
```

The first Python program works offline and uses exact rational arithmetic. The second fetches only [Tiruviluamala's public coefficient data](https://github.com/theslyprofessor/opt-certs-2026-12/tree/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_22b_ub_v3) at the specified revision and checks the SHA-256 digest. For offline use, supply the same certificate.json in checks. The third verifies the digest again and compiles the local C++ source in a temporary directory. If necessary, set CXX to the compiler path, CXX_TIMEOUT and RUN_TIMEOUT to seconds. To rebuild the new paper run Tectonic or pdfLaTeX on source/note.tex.

**Expected checks**

- Lower estimate. The cost reciprocal is at least $10596187983641600/5818681994398379$. With 5,700 distance bins per endpoint, the two angular ratios are bounded above by 0.07311378 and 0.07919197. All tests use fractions and integer square roots.
- Upper estimate. The new mean length lies in $[7838459279514135,7838459279528379]/2^{50}$. The pair separation test for this model covers 295,200 boxes counting descendants, finest denominator 8,192. The revision 3 mean cost after admissible scaling is at least $7838478182198532/2^{50}$. The final negative control must reject a specific unsafe box on the older unscaled v3 input. That input differs from revision 3.

The C++ verifier encloses elementary operations in multiples of $2^{-50}$. It uses Machin's identity, alternating arctangent series and Taylor polynomials for sine and cosine reduced to $[-1,1]$, with one unit of rounding allowance for the remainder. For the analysis behind the interval operations see the included revision 3, Sections 7–8. The checks validate numerical inequalities only. They leave the geometric reductions, recursive drawing, knot identification and end repair to mathematical review.

Andrew Adams Schoen supplied the research direction and requested the work. AI systems developed the draft, computations and external reviews. No independent human verification is claimed.

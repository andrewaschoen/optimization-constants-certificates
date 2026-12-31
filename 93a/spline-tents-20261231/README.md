# A smaller upper bound for positive sign uncertainty in one dimension

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

For [problem 93a](https://teorth.github.io/optimizationproblems/constants/93a.html), construction B gives the proposed bound **C₉₃ < 0.303220276505573**. This is the product of the sign radii. The exact upper expression is

$$
\frac{190519}{200000\pi}\left(1-\frac{2135801}{10^{13}}\right)^2.
$$

[The proof](Certificate.md) adds translated triangular functions to Natsuki Yamaguchi’s spline. Autocorrelation weights keep the perturbation and its Fourier transform nonnegative everywhere. The small amount of negativity available at the origin pays for a shorter sign radius. The key new inequality on the added interval uses the left second derivative of the original function at a single knot.

[Boundary estimates](Boundary.md) give two methods to bound the value at zero, the value at the knot and its first two left derivatives. They also describe all rounding estimates. With Node.js supporting BigInt, run the following commands from this directory.

```sh
shasum -a 256 -c SHA256SUMS
node check.cjs
```

The driver calls both integer verifiers, compares the reported endpoints with the four stated intervals, checks the tent weights and tests a deliberately incorrect input. The strict inequalities are tested inside the verifiers. The scripts need no packages or network access.

## Scope and attribution

The sign for the entire original tail is imported from the second part of Natsuki Yamaguchi’s [spline theorem](https://github.com/copull-ai/proofs/blob/4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2/certificates/sign-uncertainty/proof/SignUncertaintySplineRecord.lean#L8133-L8140). The [four input lines](Yamaguchi.txt) are from [the same commit](https://github.com/copull-ai/proofs/blob/4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2/certificates/sign-uncertainty/proof/SignUncertaintySplineRecord.lean#L7609-L7612), reproduced under the [original MIT license](Yamaguchi-LICENSE.txt). See the proof for earlier uses of triangular perturbations by Nakul Tiruviluamala and Theo Coleman.

OpenAI Codex developed the perturbations, performed the analytic review and arithmetic checks, and prepared this contribution under Andrew Adams Schoen’s direction. No independent human verification or new formal proof is claimed. The result relies on the cited upstream sign theorem. Its Lean development was not rebuilt here.

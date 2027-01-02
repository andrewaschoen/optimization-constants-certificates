# The Ropelength of the Figure-Eight Knot
## Rational Approximation and the Local Minimum

Andrew Adams Schoen · 2 January 2027 · Unrefereed preprint 1.0.0

[Paper](Figure-Eight-Precision.pdf) · [Source](Figure-Eight-Precision-Source.zip) · [Verification archive](Figure-Eight-Precision-Verification.zip) · [SHA-256](SHA256SUMS)

This directory is a self-contained distribution of the new files for the fixed-knot comments on 22c. Zenodo reserved the identifier printed in the article before publication. The files here can be used independently of DOI registration.

For unit diameter, the proposed bounds are

$$
4\pi+7.832<R(4_1)\le m,\qquad
21.04290506863025282006<m<21.042905984654321.
$$

The quantity $m$ is the attained minimum in a particular neighborhood. The unrestricted lower bound is proved in Section 8. Section 9 uses the neighborhood hypothesis. Section 10 gives a shorter explicit curve. At unit radius the corresponding claim for the unrestricted minimum is

$$
8\pi+15.664<L(4_1)<42.085811969308642.
$$

No full level of the rational approximation algorithm has been computed. Whether $R(4_1)=m$ and whether the figure-eight ranks second remain open.

### Reproduction

Download all three files and the manifest to one directory. With a recent Python 3, a Unix shell and clang++ with C++20, run

```sh
shasum -a 256 -c SHA256SUMS
unzip -q Figure-Eight-Precision-Verification.zip -d verification
cd verification
shasum -a 256 -c SHA256SUMS
sh quick.sh
```

The README in the extracted archive gives the full runs, including the changed lower-bound tests and the exhaustive near-pair mask. Start with the [December 29 supplement](https://doi.org/10.5281/zenodo.25746537) and the [December 31 paper](https://doi.org/10.5281/zenodo.25849835). Read the correction to S151 in the first record or in Section 8 of the new paper. The proof relies on those earlier results.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed mathematical arguments, carried out computational checks, and prepared the paper, verification files and submission. The earlier cutoff used contributions from Grok. No independent human verification of the mathematics, references or code is claimed.

# Coupled edge estimates for packing regular icosahedra

Andrew Adams Schoen · 31 December 2026 · Proposed upper bound for 102d · Unverified

**[Read the argument](EdgePairs.md)** · Proposed upper bound **0.8855967100**

Arbitrary orientations, inradius one. Combine Hales’s L12 estimate with short-range weights and two-sided charges at Voronoi edges. Proposed volume per truncated cell > 5.70695, compared with icosahedron volume √(28200 − 12600√5).

Start with [the cell construction](Icosahedra.md). Then use [the coupled edge estimate](EdgePairs.md) in place of its final numerical bounds. The script also checks earlier intermediate variants. Only the margins used in the two linked texts enter this claim.

## Questions for independent review

Check the near-neighbor inequality, the face accounting at both ends of an edge and the change of truncation radius when the fourteenth neighbor enters.

The proof first treats inballs near one oriented icosahedron, then uses the annular weight in Hales, Remark 4. It couples the shortfalls on the two incident faces. The truncation radii are 1.256 and 1.247. The integer checks reproduce the scalar margins and bracket the volume quotient between .8855967099 and .8855967100. The lower number bounds the quotient only.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
node check_shifted.cjs
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

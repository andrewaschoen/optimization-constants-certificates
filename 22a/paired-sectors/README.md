# A paired-sector bound for the tight knot constant

Andrew Adams Schoen · 31 December 2026 · Proposed lower bound for 22a · Unverified

**[Read the argument](Further.md)** · Proposed lower bound **6.12025**

Unit tube radius, knots and finite links. On the corrected Fourier and mixture inputs of [Sch2026-22a-v2], opposite polar sectors at tangent separation above 2.24R share a tail budget. Seven comparisons give a normalized upper budget below 1.647281 against a requirement above 1.647286.

## Questions for independent review

Check the two-sector charge, the change of scale at 29 crossings and passage to both infima for finite links.

The paired estimate replaces the overlapping savings of the earlier proof. It bounds the product of the two sector masses by half the distant-pair probability. At 29 crossings the physical scale stays at 3.88 while derivative lower bounds and bare edge drops are interpolated separately. The included script reproduces seven value/derivative pairs and the final comparison. It does not verify the inherited Fourier estimates.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
python3 -B check.py
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

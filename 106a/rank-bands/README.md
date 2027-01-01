# Rank bands and a discrete tail bound for reset words

Andrew Adams Schoen · 31 December 2026 · Proposed upper bound for 106a · Unverified

**[Read the argument](Quarter.md)** · Proposed upper bound **0.10975**

Complete synchronizing automata over arbitrary finite alphabets. Combines the Wang–Dong rank setup with a truncated integral, a disjoint rank allocation and an extra quadratic term in the tail inequality. Proposed limsup below 439/4000.

Start with [Quarter.md](Quarter.md), using [Eleven.md](Eleven.md) for common definitions. [Tail2.md](Tail2.md) and [Pass2Audit.md](Pass2Audit.md) address the sharpened estimate. Earlier numerical targets are included only for their lemmas.

## Questions for independent review

Check the simultaneous limiting sequence, rank normalization, cutoff dependence and discrete diagonal terms in the tail estimate.

The pointwise improvement and the time truncation are combined by taking the larger saving on the overlap. Keeping forced singleton growth adds a quadratic term. On [.077,.084] the final lower estimate .01308 exceeds .01253. Both arithmetic scripts passed, including 249 transitions. The derivation from automata to the limiting inequalities still needs review. This does not prove the quadratic Černý conjecture.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
python3 -B -I -S check11.py
python3 -B -I -S checkQuarter.py
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

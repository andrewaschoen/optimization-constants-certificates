# Real offsets and two exit tests for ring loading

Andrew Adams Schoen · 31 December 2026 · Proposed upper bound for 95a · Unverified

**[Read the argument](PROOF.md)** · Proposed upper bound **189/152**

All finite lengths and real splits. A two-cut argument at Q = 38, N = 152, H = 76 and h = 37 uses two real offsets adding to 4, half-lists of 391 labels and two exit tests. Proposed improvement over 56/45 of 7/6840.

Read the chapters in the order linked in [the proof](PROOF.md). [Adversarial checks](AUDIT.md) explain why the restart and the two exits need separate estimates.

## Questions for independent review

Check the restart at zero offset, the 663-edge mark transfer and both terminal and close exits, especially ties and a seam wrap.

The argument rescales a shortest failure to maximum width 152. Moving the center with both endpoint deficits gives a common restart rule. The two lifted sheets have a forced count change on the chosen block. The terminal and close exits use separate arguments to contradict that change. The chapters and adversarial checks are analytic. No formalization or exhaustive search is claimed. The construction builds on Qian, Xu, Wei and Du.

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

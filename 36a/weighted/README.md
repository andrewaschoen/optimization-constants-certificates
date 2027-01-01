# A weighted kissing correction for four-dimensional sphere packing

Andrew Adams Schoen · 31 December 2026 · Proposed upper bound for 36a · Unverified

**[Read the argument](RESULT.md)** · Proposed upper bound **0.626277526998**

Uses four inequalities from the Kamieth–Du certificate [Kamieth2026-36a]. A weighted local estimate on every subset with inner squared scale 9 to 15.6816 permits a radial correction and a saving on the link diagonal. Arbitrary packings.

## Questions for independent review

Check ordered-pair multiplicities, the every-subset argument, and the four imported polynomial inequalities on their complete domains.

Both rational implementations passed, as did six negative controls. The five extracts matched the cited certificate, SHA-256 bfb7feffa0b716e9f1bb27bdd8c531b7c4f2b296b976f65cf1435d32cfeea264. This checks the data and new implications only. The upstream multivariate proofs are used as inputs. This argument claims no optimality for the D₄ lattice.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
python3 -B verify_O18.py
python3 -B replay_O18.py
python3 -B controls.py
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

The five data extracts are selected and repackaged from Felix Kamieth’s revision of G. Du’s work. They retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [source and data](RESULT.md#source-and-data) for attribution, the original commit and the changes.

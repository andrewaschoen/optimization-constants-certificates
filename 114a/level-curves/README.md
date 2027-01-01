# Angular fourth moments and the Pleijel constant of the square

Andrew Adams Schoen · 31 December 2026 · Proposed upper bound for 114a · Unverified

**[Read the argument](Angular.md)** · Proposed upper bound **0.688894**

For real Dirichlet modes at eigenvalue π²q, a level-curvature argument proposes a nodal count below (249/250)πq divided by the square of the first positive zero of J₀. Lattice counting then gives the upper bound.

The main argument is [Angular.md](Angular.md). [Curvature.md](Curvature.md) and [Audit.md](Audit.md) give the earlier estimate and regularity checks. The three scripts print successive refinements.

## Questions for independent review

Check the treatment of holes and critical levels, the angular moment estimate and the spectral test at multiple eigenvalues.

After scaling the eigenfunction to eigenvalue one, the argument bounds the turning of regular level curves from below and a scalar spectral test from above. In the contrary case the five upper contributions total less than .3882 against a lower estimate above .3910. Exact rational checks passed for the endpoint inequalities. They do not verify the analytic deductions.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
python3 -B angular.py
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

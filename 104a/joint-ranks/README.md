# Joint rank and prefix estimates for finite poset balance

Andrew Adams Schoen · 31 December 2026 · Proposed lower bound for 104a · Unverified

**[Read the argument](theorem/README.md)** · Proposed lower bound **0.3075**

For uniform linear extensions of a finite nonchain, the proposed smaller order probability for some pair exceeds 123/400. The infimum is bounded below weakly. Seven literature inputs, expected-rank displacement below .716 and a joint prefix argument.

## Questions for independent review

Check the seven inputs against the cited literature and the claimed prefix injections, overlap exclusions and rank bounds in the two-minima case.

Assuming every minority probability is at most .3075 forces two minima and reduces to the case of exactly two labels with strict predecessor set {1}. The proposed contradiction compares their joint rank and remaining available choices after prefix 123. Four exact scalar checks passed. They do not certify the counting implications. The 1/3–2/3 conjecture remains open.

## Reproduce the arithmetic

Run in this directory, with assertions enabled. The source files and input data are listed in [SHA256SUMS](SHA256SUMS).

```sh
cd theorem
python3 -B -I -S global_endpoints.py
python3 -B -I -S scalar_endpoints.py
python3 -B -I -S rank_endpoints.py
python3 -B -I -S audit_scalars.py
```

## Provenance

Andrew Adams Schoen directed the project and authorized submission. OpenAI Codex developed and wrote the argument, performed the reported checks and prepared this release. These are author-side automated checks. No human review of the proof, references or calculations and no independent certification are claimed. Sources and inherited assumptions are identified in the linked proof.

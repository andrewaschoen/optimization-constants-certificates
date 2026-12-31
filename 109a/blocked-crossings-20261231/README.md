# A lower bound for the planar Euclidean minimum spanning tree constant

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

The proposed lower bound for [109a](https://teorth.github.io/optimizationproblems/constants/109a.html) is **0.644852508451227537**. It uses the computer-assisted estimates of the Hazenix project and [Byungwoong Yoo, version 3](https://doi.org/10.5281/zenodo.25798925). It is conditional on those estimates. The underlying constant is the limit in mean of minimum spanning tree length divided by the square root of the sample size, for independent uniform points in the unit square.

The [proof](PROOF.md) counts additional paths crossing the axis between a pair of points. When the first search has an occupied starting region but lacks a link to the next region, a reverse search can still succeed. A separate gain comes from enlarging the possible targets after choosing a starting cell. The [six-box construction](BOXES.md) adds a disjoint contribution. [Definitions and inherited estimates](BASE.md) specify the quadrature rule, one-sided success bound and component estimates used.

## Checking the arithmetic

Run these commands in this directory with Python 3.11 or newer, assertions enabled. All three programs use the standard library.

```sh
python3 -IB full_check.py
python3 -IB audit.py
python3 -IB boxes.py
```

The first program gives the floor 0.644852508451227287 through Section 9. The second checks the scalar inequalities using positive exponential series. The third checks the extra geometric term and gives 0.644852508451227537. The final floor improves on Yoo’s 0.644851684142758830 by 0.000000824308468707.

These programs check the new arithmetic. The geometric and probabilistic implications require the written proof. The earlier large spatial tables, quadrature residual and component calculations remain cited inputs. No third-party source code is redistributed.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the comparison, wrote the proof and programs, reviewed the arguments in separate passes and ran the checks. No independent human review, upstream computational replay or formal verification is claimed.

# A lower bound for the figure-eight knot at the 7.84 cutoff

Andrew Adams Schoen · 2 January 2027 · Unrefereed amendment

At tube diameter one the proposed global bound is $R(4_1)>4\pi+7.84$. In the radius convention used for [22i](https://teorth.github.io/optimizationproblems/constants/22i.html) this gives $C_{22i}>8\pi+15.68$. Global optimality of the reference spline and the ranking among other knot types remain open.

Read the [proof](Proof.md), [geometric refinements](TiltAndTurn.md) and [details](Details.md) together with §8 of [version 1.1.0](https://doi.org/10.5281/zenodo.25885625) and the [original supplement](https://doi.org/10.5281/zenodo.25746537). Use the corrected S151 argument in §8. In the low branch the reflected estimate keeps the extra term $E(W')$. A right or obtuse angle forces $W'\ge\sqrt2$ and gives $\lambda\ge3.299+\sqrt3+11\pi/12>7.91$, impossible here. The [margin checks](saved/margins.log) include this correction. The earlier paper alone gives the cutoff 7.8324.

## Reproduction

Download this directory and keep its layout. Use Python 3.10 or later with assertions enabled. The last command also needs clang++ with C++20 and a fresh output directory. Adjust the worker count from 1 through 8.

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -IBS check.py
python3 -IBS replay.py --workers 8 --output fresh --compare
~~~

The short check verifies the scalar endpoint in item 3 and counts the two archived subdivisions. As a negative control it drops one inside leaf in a temporary copy and requires rejection. The full command rebuilds the programs with signed overflow trapping and reruns the tests, comparing all twelve outputs against [the saved logs](saved/). The [original run](run.log) used 83 inside leaves and 528 transverse tasks. The two transverse trees have 3,374,679 and 51,995 nodes after merging shared ancestors. These tests cover the computational steps. The geometry and the imported topological lemmas require separate review.

Andrew Adams Schoen directed the research and authorized release. OpenAI Codex assisted with the arguments, code, checks, and preparation of this amendment. The prior papers describe other assistance. No independent human review or formal verification is claimed.

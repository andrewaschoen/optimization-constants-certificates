# Lower bound 41/20

Private computer-assisted proof assembly, 29 December 2026 UTC. **Every smooth isometric embedding of a width-one flat Möbius strip with knotted boundary has \(L>41/20\)** under the geometric and arithmetic hypotheses below. Hence the infimum is at least \(41/20\). This covers every knot type.

## 1. Reduction

Use [COVER2045 §1](COVER2045.md) and [CHECK2045](CHECK2045.md), including all earlier geometry, predicates and arithmetic assumptions. Both receipts here use the same proof source as [the final sweep at 2.045](../results/75b569c0e316/mini-input/) with only the batch script changed. At equality, use the strict shortening of [NONATTAINMENT](NONATTAINMENT.md). A positive trim and rescaling bring a shorter competitor to exactly \(L=2.050\) with the boundary knot unchanged. At \(L^2=4.2025\), [STRETCH](STRETCH.md) gives
\[
 .7975/4.10\le t\le 3.2025/4.10,\qquad
 0\le H^2-1\le .300625,\qquad |\delta|\le(2.05-\sqrt3)/2 .
\]
The enclosing domain, contractions, positive denominators and proper diagonal crosscuts apply. Reflect the disjoint T to put the base maximum on \(BD\). Infeasible boxes are excluded by necessary inequalities. Every other successful predicate gives the unknottedness contradiction. In particular see [NULL-PREFIX](NULL-PREFIX.md), [its review](NULL-REVIEW.md) and [DOUBLEH-REVIEW](DOUBLEH-REVIEW.md) for the price and two-arm tests. There is no new predicate and no reliance on twist-count bounds.

## 2. Reproduction

Use the archived batch.sh compiler line in isolated scratch with assertions enabled, no contraction, no fast math and the strict binary64 assumptions of [COVER §5](COVER.md). The two proof invocations are

~~~
"$TMPDIR/test" 2050 tree 128 0 128 340000 29
"$TMPDIR/test" 2050 tree 128 33 34 1800000 216
~~~

Node and CPU limits may be raised. In the first log take the **last** Target 2050/1000 process. Omit every previous process and the entire partial tree for index 33, which met its 29-second limit and caused exit 3. The second run handles that interval with an increased budget.

| Retained indices | Count | Nodes | Leaves | Max depth | Archive |
|---|---:|---:|---:|---:|---|
| 0–32, 34–127 | 127 | 2,732,975 | 1,366,551 | 33 | [bc04be465f35 source](../results/bc04be465f35/mini-input/), [log](../results/bc04be465f35/run.log), [exit 3](../results/bc04be465f35/exit-code) |
| 33 | 1 | 266,105 | 133,053 | 26 | [8d1e072291bb source](../results/8d1e072291bb/mini-input/), [log](../results/8d1e072291bb/run.log), [exit 0](../results/8d1e072291bb/exit-code) |

The complete subdivision has **2,999,080 nodes and 1,499,604 leaves**. I checked every retained row for the exact closed dyadic endpoints \([i/128,(i+1)/128]\), CLEAR, zero failures, 22 counters, and \(2N_{\rm leaves}-N_{\rm nodes}=1\). The retained indices are exactly 0 through 127 without repetitions.

| Code | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Leaves | 4,415 | 32,020 | 4,583 | 4,462 | 505 | 59,239 | 531 | 0 | 7,969 |

| Code | 9–12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Leaves | 0 | 3,447 | 76 | 27 | 3,231 | 602,896 | 44,509 | 29,504 | 83,421 | 618,769 |

Diagnostics at 2.055, 2.060, 2.070 and 2.100 in the first log are separate sampling runs. They establish no global coverage at those lengths. No independent implementation, proof assistant or human review is asserted.

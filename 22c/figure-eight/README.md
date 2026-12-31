# Figure-eight ropelength, revised lower bound

For tube diameter one the proposed bound is $R(4_1)>4\pi+7.822$. The [original preprint and supplement](https://doi.org/10.5281/zenodo.25746537) give $4\pi+7.82$. In the unit-radius convention of [problem 22c](https://github.com/teorth/optimizationproblems/blob/main/constants/22c.md) the new lower bound is $8\pi+15.644$. It concerns the figure-eight alone. It leaves the infimum over all nontrivial knots unchanged.

The [proof of the changed cutoff](cutoff/Proof.tex) is a supplement to version 1.0.0. Use it with [the correction to Proposition S151](cutoff/Correction.md), the original geometric arguments and the earlier verification archive. The [technical notes](cutoff/README.md) explain why the initial unresolved diagnostic is included and which check supersedes it. The nine updated numerical tests passed. Their replay does not independently certify the unchanged arguments in the preprint.

Andrew Adams Schoen directed the project. OpenAI Codex developed the argument, prepared the programs, checked the changed calculations and wrote this note. The result is unrefereed.

## Review of the correction

In the archived supplement, S121, see general discussion in `sevenside.tex` lines 136–154. For the branch of S151 under review, the order is \(z',z\) on \(P\), with \(0\le w\le\pi/2\). The same gap and projection bound in S121 gives \(q+u\ge\pi+F(R')+\alpha'+E(W')\). That term is explicit in the text and does not require the stronger budgets. Here \(t,R'\ge1\), and \(F\) has minimum \(k=\sqrt3-\pi/3\) at 2. If \(\alpha'\ge\pi/2\), the cosine law gives \(W'\ge\sqrt2\). Keeping the nonnegative radial term gives
\[
 7.90\ \ge\lambda\ \ge 2.299+\pi+k+\pi/2+E(\sqrt2)
 =3.299+\sqrt3+11\pi/12>7.91 .
\]
This contradiction repairs the insufficient direct estimate in `u790.tex` lines 174–187. The margin over 7.91 exceeds 0.000844. The larger \(P_0\ge3\) branch still gives \(\alpha'<1.074\). For the smaller branch \(F(1.5)<4.90-\pi\), so the inverted lower endpoint may be capped at 1.50. Convexity of \(R_0(1-\cos x)-x\) on the acute interval reduces the next estimate to the endpoints at 0 and either \(\pi/2\) or 1.074. In passing to the bound on \(t\), \(\cos w\ge0\) follows specifically from the row restriction. The Lipschitz step then follows from \(0\le E'\le1\). The supplied [replacement](cutoff/Correction.md) and the published Notes should travel with the proof.

## Audit of the higher cutoff

* I compared the scripts to the `general/` directory of the archived verification. [Changes](compare/) cover the Python budget replacements, the separate location search and the C++ limit assertion. The C++ arithmetic header, both Python arithmetic libraries, the second-hit C++ code and transverse-cut code match the prior sources byte for byte. The replay supplies the higher budgets at compile time.
* The separate location run contains the old diagnostic box and the same original four-dimensional domain. In particular it checks the entire domain after the diagnostic. Its cap uses upward rounding of \((782200-100B)/100000\) for the table entry in thousandths. The extra bisections refine the endpoint bound. Both the original failed diagnostic and the replacement are included.
* [margins.py](margins.py) checks selected analytical inequalities independently in rational arithmetic, including the cosine endpoints, \(E(4.10)\), the branch cuts at .55, .65, .675 and .79, scan and tilt, and the upper clipping near \(2\pi/3\) at grid size \(2^{-31}\). It uses integer square roots, alternating-series enclosures and Machin's formula. The clipping loss is below \(2\cdot10^{-18}\), too small to change the upward-rounded maximum. See [results](margins.log).
* A serial replay returned exit code zero. [audit.py](audit.py) checked all nine outputs, including 3113, 82361, 357177 and 412089 first-hit boxes, 34635 inner boxes and 692031 and 32171 final boxes. The inner program prints the last subdivision stage at visit 20000. Its final test is the Boolean return of the full cover at line 504 of `inside782.cpp`. All eight directly comparable outputs matched the supplied evidence byte for byte. The ninth uses the separated replacement described above. See the [complete transcripts](results/) and [audit receipt](audit.log).

## To reproduce

Use Python 3.10 or later with assertions and a C++20 compiler named clang++. From the unpacked directory run

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB margins.py
(cd cutoff && sh replay.sh)
python3 -IB audit.py cutoff/replay-output
```

Read [Proof.tex](cutoff/Proof.tex) alongside the archived supplement and original verification package. The supplied code checks the budget-dependent part. Review of earlier global hypotheses and the proof-to-program translation remains appropriate before claiming independent certification of the entire theorem.

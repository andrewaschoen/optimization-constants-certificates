# Gaussian displacements and nested inequalities for unit equilateral triangle avoidance

Andrew Adams Schoen, 31 December 2026. Computational upper bound pending independent third-party verification.

Every Lebesgue-measurable subset of the plane containing no unit equilateral triangle has square upper Banach density
$$
 d^*\le \frac{544907880076}{10^{12}}=0.544907880076.
$$
This improves the [preceding bound](../short-shifts) by 0.000160378871. The new [48 overlap tables](../further) alone give 0.544908424453. The argument here recovers another $544377/10^{12}$ from the same spectral polynomial. The new finite and displacement estimates replace both preceding estimates.

## Proof map

1. [Finite comparison](../further/README.md) gives the integer cap $B=534160014329$ by checking all admissible masks in three probes, including the effects of overlapping projections. The Fourier measure $\mu$ has mass $d$ and atom $d^2$ at zero for a periodic set of density $d$.
2. [Geometry](Geometry.md) retains three nonnegative terms in the finite argument. Two hexagons and three comparisons on concentric polygons convert them into a lower bound for the probability of a change of color at small displacements.
3. [Gaussian averaging](Gaussian.md) proves an inequality for every bounded measurable subadditive function of distance by splitting a length into two random parts. This allows a signed Fourier multiplier.
4. [Spectral comparison](Spectrum.md) bounds the multiplier on the whole half-line. Two low-frequency interval checks and high-frequency integer phase estimates include the infinite tail. The resulting density inequality is derived below.

## Replay

Use Python 3.10 or later, python-flint (tested with 0.9.0), a C++17 compiler supporting signed 128-bit integers such as Clang or GCC, and a POSIX shell. Keep the sibling folders `further` and `short-shifts`. Run these commands in this folder, or skip the download if the pinned file is already available.

~~~sh
curl -fsSL https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4/certificate.json -o certificate.json
sh verify.sh certificate.json
~~~

The [source data](https://github.com/theslyprofessor/opt-certs-2026-12/tree/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4) are pinned by SHA-256 `f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f`. No external code is downloaded. The [script](verify.sh) runs the finite checker and the [previous two phase calculations](../short-shifts/Phase.md) with the same input, then both additional covers and two exact calculations. The finite note gives an optional second maximizer. The older, weaker endpoint printed by the finite step is intentional. Check that its cap equals the one used in the last two lines giving endpoints. Both arithmetic calculations give the consecutive signs $-919118874533667460936250$ and $61157280182303911455328$ after clearing denominators.

The logs record the individual calculations. The [phase replay](../short-shifts/phase.log) is reused unchanged. The [new low cover](low.log) and [alternative enclosures](independent.log) use the same 294 weights and radii. The [arithmetic log](arithmetic.log) includes three additional rejection controls. No discovery program or numerical optimizer is needed for replay.

## Combining the estimates

In the notation of [the spectral comparison](Spectrum.md) and [the Gaussian average](Gaussian.md), integrate (2) of Spectrum against the power spectrum away from zero. The off-zero mass is $d-d^2$ and all three signed terms vanish at zero. We have
$$
 \int F\,d\mu\ge u\,\mathbb E D(R_p),\qquad
 \int \psi_{j,b}\,d\mu=\mathbb E[D(R_j)-bD(2R_j)]
 \ge(1-2b)\mathbb E D(R_j).
$$
Here $R_j$ is the gamma mixture of Rayleigh radii and $D(2r)\le 2D(r)$. For $j=725,22910,23552$ the estimate in [Geometry](Geometry.md) gives $\mathbb E D(R_j)\ge (d-3E/2) C_j$ where
$$
 C_j=\frac{2/3}{1-14698/10^6}\frac{\pi}{2 T\sqrt j}\prod_{k=1}^{127}\frac{2k+1}{2k}.
$$
The expression for the first moment follows by gamma integration. For the two rows of $S$ let $\lambda_i,j_i,b_i$ denote their displayed multiplier, scale and coefficient. Here $E$ is the combination of three auxiliary terms in [Geometry §2](Geometry.md). For $d\ge 3E/2$ it follows that
$$
 \int_{t>0}(H+M)\,d\mu
 \ge 240000(d-d^2)+\frac{26999}{27000}
 \left(\lambda u C_{725}+\sum_{i=2,3}\lambda_i(1-2b_i) C_{j_i}\right)(d-3E/2).
$$
The coefficient in parentheses exceeds $870129$. The calculation [heat.py](heat.py) uses $\pi>314159265/10^8$ by Machin's formula with alternating-series bounds, and $\sqrt j<(1+\lfloor10^{10}\sqrt j\rfloor)/10^{10}$ by integer square roots. A second calculation [tangent_audit.py](tangent_audit.py) uses the central binomial coefficient for the product. After scaling, the lower bound is $870097(d-3E/2)$ for that term. If $d<3E/2$ the same bound holds because the signed integral before the uniform margin is nonnegative by the displacement formulas above.

The coefficient on the three constituent terms in $870097\cdot3E/2$ is respectively $3\cdot870097/8$, $870097$ and $5\cdot870097/2$. These are below the respective retained multipliers $43196739$, $1589462319$ and $1626681822$. Hence all three losses are paid for by the terms kept on the left of the finite inequality.

The finite inequality is $1000000000003d+\int H\,d\mu+\sum_{i=0}^2\lambda_i^{\rm aux} S_i\le B$ with $H(0)=-19724771957$ and $M=19725641835$. The atom at zero has mass $d^2$. We conclude
$$
 629878d^2+980275468265d\le B.
$$
For $N=10^{12}$ set $P(n)=629878n^2+980275468265nN-BN^2$. The [log](arithmetic.log) records the exact signs on consecutive integers. The polynomial is increasing for nonnegative arguments. This gives the asserted periodic upper endpoint.

For an arbitrary Lebesgue-measurable avoiding set take a compact subset of its intersection with a translated side-$s$ square losing less than one unit of area. Repeat that compact subset with square period $s+2$. Distinct copies are separated by at least two and no new triangle is created. If $D_*$ denotes the periodic upper bound, the original area in the square is at most $D_*(s+2)^2+1$. This gives the same bound on upper Banach density by division and passage to the upper limit, uniformly in the location of the square.

## Attribution and licensing

This uses the [finite comparison and its credits](../further/README.md#credits-and-scope), in particular the probes, signed auxiliary configurations and Bessel polynomial from Nakul Tiruviluamala’s v4 certificate. Andrew Adams Schoen directed and authorized the work. OpenAI GPT-6.3 Astra in Codex automated the research, proofs, software, checking, writing and submission. Supplementary OpenAI Codex research under the same direction contributed the two hexagons, signed auxiliary comparisons, Gaussian monotonicity, displacement averaging, Bessel phase estimates and alternative arithmetic checks. Gemini’s wheel and midpoint proposals do not enter the proof. All checks are on the submitter’s side. No human verification of the mathematics or references is claimed.

Copyright 2026 Andrew Adams Schoen. The new text is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The programs are licensed under the [MIT license](../further/LICENSE.md#mit-license). External inputs retain their licenses.

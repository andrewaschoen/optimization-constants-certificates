# Correction to the 64-mode alternating knot certificate

The upper bound $C_{22b}<6.961909317127$ and the [candidate from the original archive](https://github.com/andrewaschoen/optimization-constants-certificates/tree/622d3e8d2031b989969df9ec3af0cd113bc340f2/22b/upper_k64) are unchanged. The degree-400 argument used with the earlier 18-mode model does not justify a 16,384-point grid for 64 modes. This C++20 verifier uses 65,536 midpoint evaluations and checks the frequency condition at compile time.

## Length quadrature

This replaces the 18-harmonic arithmetic hypotheses in Section 7 of `22b/reference/22b-revision-3.pdf` and Section 12 of `22b/source/note.tex`. The separation, braid closure and end-repair arguments are unchanged.

In the rotating frame, each velocity component is a trigonometric polynomial of degree at most 64. Thus $x(u)=1-g(u)^2/C^2$ has degree at most 128. The verifier checks the following on every closed cell of both strands.
$C^2/10\le g^2\le C^2$, with $C=2$ outside and $C=1/2$ inside. Hence $0\le x\le 9/10$.

Write $\sqrt{1-x}=1-\sum_{n\ge1}b_n x^n$. All $b_n$ are nonnegative, and their sum is 1 because the partial sums at $x=1$ increase to 1. For the degree-$d$ truncation $P_d$, and $0\le x\le X<1$,
$$
0\le C P_d(x)-C\sqrt{1-x}\le C X^{d+1}.
$$
The composite $CP_d(x(u))$ has trigonometric degree at most $2\cdot64\cdot d$. The midpoint rule with $M$ points integrates every frequency $e^{iku}$ exactly unless $k$ is a nonzero multiple of $M$. Therefore the sufficient condition is
$$
2\cdot\mathrm{MAXK}\cdot d < M.
$$

**Corrected parameters.** $d=400$, $X=9/10$, $M=65536$. Then $51200<65536$, enforced at compile time by `static_assert`, and the error is at most $2(9/10)^{401}<2^{-50}$. This preserves the original speed range.

## Error budget

Both the continuous mean and the discrete midpoint mean lie between the common mean of $CP_d$ minus $2^{-50}$ and that common mean. Their difference therefore has absolute value less than $2^{-50}$.

Every computed midpoint velocity is enclosed by outward-rounded intervals, so its square root encloses the exact speed at that midpoint. The sums use exact signed 128-bit integers. With $M=65536$ and speeds below 3, each sum is below $65536\cdot3\cdot2^{50}<2^{68}$. Dividing by $M$ rounds the lower sum down and the upper sum up. Only after this averaging does the code subtract and add one grid unit for the quadrature error. Finally, multiplication by the enclosing interval for $2\pi$, and formation of the body cost, round outward separately. The verifier uses this error budget at 65,536 points.

## Result

The corrected replay gives
$$
\frac{[7838413051543696,\ 7838413051599324]}{2^{50}},
$$
which is inside the published interval and strictly below $6.961909317127$.

## Replay

Run `shasum -a 256 -c SHA256SUMS && sh replay.sh` in this directory with a C++20 compiler supporting signed `__int128` and Python 3. The [log](replay.log) records the 1,158,584 separation boxes, the maximum dyadic denominator of 32,768 and two negative controls. Reducing the radius by 1% or the pitch by 0.01% must specifically fail the separation check. The strict decimal comparison uses integers. The printed floating-point decimal is diagnostic only.

Andrew Adams Schoen directed the work and authorized submission. Grok Bot identified the quadrature issue and prepared the larger-grid verifier. OpenAI Codex checked the correction and reran the calculation and controls. The inherited geometric argument and the calculation await independent human review.

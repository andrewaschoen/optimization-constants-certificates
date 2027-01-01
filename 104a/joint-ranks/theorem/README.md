# A lower bound for the balance constant of finite posets

Proposed argument, 31 December 2026. This is a proposed proof, unrefereed. It uses the seven named literature results in [the source audit](../SOURCES.md). No job, large search, adaptive box computation, or reported pass of another verifier is an input.

## Theorem

For a finite nonchain P let f be a uniformly random linear extension. Then there are distinct incomparable x,y in P with

    123/400 < Pr(f(x)<f(y)) < 277/400.

In particular, for δ(P) the maximum smaller order probability over distinct pairs, and C₁₀₄ the infimum of δ(P) over finite nonchains,

    δ(P) > .3075 for every P,          C₁₀₄ ≥ .3075 > .30736.

The displayed improvement over .30736 is 7/50000. Strictness for each P by itself only gives the weak inequality at .3075 for the infimum. A two-element chain and an isolated point have balance 1/3, so the upper bound and the 1/3–2/3 conjecture are unaffected.

## How the proof fits together

Assume δ(P)≤q=.3075. Delete unique minima until at least two are left. Every such minimum would have to start every extension. The remaining poset is still a nonchain with unchanged comparison probabilities among its elements.

1. [Foundations](FOUNDATIONS.md) proves the direction of the expected rank order and a gap greater than .83 between every pair, by counting the two sides of an adjacent block and finding a third element that would violate the comparison bound. An injection of the integer difference values into ranks bounds the mean wait at either endpoint. Applied at Coleman's row 11 it gains more than 66167/1300000 even at this larger q.
2. [Incident gaps](GAPS.md) derives the auxiliary inequalities for arbitrary waiting times and inverse first-slot probabilities, using Gu's interpolation with the present constants.
3. [Global displacement](GLOBAL.md) proves |i−h_i|<.716 in height order. The two first contributions have a single affine majorant by an intersection parameter ≤1/k. A derivative bound absorbs the entire tail into the third contribution. The common tangent then leaves four quadratics. No step table or subdivision in three variables remains.
4. [Structure](STRUCTURE.md) shows that the minima are exactly 1 and 2. The set T of labels whose strict predecessor set is {1} has size at least two. For three or more labels the first three lead to a contradiction, including when the third is last. This portion follows Gu with the displayed new estimates.
5. For |T|=2, [prefix counts](PREFIX.md) force T={3,4} and establish the range of the conditional probabilities. [Joint ranks](RANKS.md) bounds the fourth height using a mixture of two hazard lower bounds, then compares min(f(4),f(5)+3) with f(5) under an extra singleton hypothesis. The [local proof](LOCAL.md) forces that hypothesis before using it, excludes the large outsider mass by the joint estimate, and in the remaining case proves that exactly 4,5,6 are available just after 123. Their conditional probabilities contradict an order bound.

These cases are exhaustive. At no point is the original comparison hypothesis applied to a conditional remainder. The fixed opposite-order bound applies to original events summed before conditioning. The seven literature inequalities apply to arbitrary finite posets.

## Dependence and checks

The main inherited ideas are the gap, deletion, order and stopping arguments of Bai–Chan and Gu, and the displacement approach of subsequent rational refinements, including Tiruviluamala and Coleman. See [SOURCES.md](../SOURCES.md) for the seven statements, source links and distinctions between hypotheses and earlier claims. The developments here include the concentrated-neighbor estimate, discrete ranking of the slots, the common tangent argument, the joint truncated rank and the last available-label count. This draft has not received independent mathematical review or formal verification.

The rational arithmetic is deliberately small. From this directory the following commands evaluate precisely the fixed substitutions. The scripts are readable companions to the calculations in the proof. They do not decide the validity of the counting arguments. Use ordinary Python 3 with assertions enabled.

    python3 -B -I -S global_endpoints.py
    python3 -B -I -S scalar_endpoints.py
    python3 -B -I -S rank_endpoints.py
    python3 -B -I -S audit_scalars.py

The first two print downward-rounded millionths. The rank script prints interval endpoints in thousandths and caps and heights in ten-thousandths, with g rounded up and final cap slack rounded down in units of 10⁻⁷. The last prints floors in units of 10⁻⁸. In its W test the first row uses only the first margin, the second row the second margin after the .0226 lower bound. Inputs written as terminating decimal literals are converted by their decimal strings to exact fractions before arithmetic. The checks cover fixed scalar substitutions only.

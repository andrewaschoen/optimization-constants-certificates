# Cross-checks and failed variants of the 439/4000 proof

These are hand checks of the proof in [Quarter.md](Quarter.md). They are independent of any optimization search. The optional exact endpoint checker is staged in [checkQuarter.py](checkQuarter.py) and was not launched in this pass. There has been no outside review.

## Checking the rank allocation directly

For a rank density s, let q(s)=.046(1+c)s(s−6c)₊/m on the domain of (30). Use t for the truncation height. On the portion selected for truncation the available saving over D is at least
$$
                  \max\{q(s),D(s)-t\}.
$$
This follows because the upper bound on the truncated integrand is min(D−q,t). The integral of any excess over t still has to be put back, exactly as in Low11.md. On all other ranks the saving is q. This gives a second way to check the two-sided cutoff rule without comparing two estimates for the full band as if they were additive. The cap case follows by taking t equal to the cap and omitting the excess altogether. The argument also checks the endpoints D=t and changes of sign of the improved slope.

The fixed choice b=.25 as a lower cutoff in normalized units fails for the short image B=.474. It overlaps the truncation for .237≤s/m≤.25. Moving it down to .237 while omitting all upper ranks gives only
$$
 .046(1+.015)/(.985)\int_{.09}^{.237(.985)}s(s-.09)\,ds
 <.000091
$$
at c=.015. This is below 1/4000. The proof instead derives c<.0103 for zero excess from the full rank integral and then reclaims ranks above .295 at the area stage. The positive-excess argument reserves only .0001 there and retains the time shift. With the earlier unshifted comparison its last-row numerical lower bound would be .001142+.0001, below 49/36000. The shifted bound is .001323+.0001, exceeding 49/36000 by more than .0000618.

## Exact cross-products at the tight endpoints

For c=u/1000 one may evaluate J directly as N(u)/D(u) with
$$
 N(u)=u(8000000-16000u+25u^2)-98000000,\qquad
 D(u)=24000000(1000-u).
$$
This independently follows by multiplying 3(A(c)−49/36000)/(1−c) by D(u). In particular:

* At u=20, N=55800000 and D=23520000000. The required J>5.93c² has numerator slack 55800000−55789440=10560. The two product bounds in the [.020,.025] comparison are 4(.323)(.4115)/3<.17722 and 8(.071)²(.907)³(5.93)>.17843.
* At u=70, N=392175000 and D=22320000000. The required J>.251c has numerator slack 392175000−392162400=12600. Increasing .251 to .25101 would fail at that endpoint.
* The early test for r>.09 on [.055,.070] has only about .00000699 of margin when the opposite endpoints of J and h−br are used. Splitting at .063 raises the two margins above .00016 and .00238 without changing any rank recurrence.
* Keeping the old cap boundary .083 with x=.025 and w=2k fails the new J test there. The difference J minus the maximized right side is below −.000021. At .084 it exceeds .00016. The extended last affine row must increase its endpoint from .096 to .097. At .084 the old value would give F₈=.192−10(.084)²=.12144<.123. The new value gives .12344. This is why both the interval boundary and its affine rank argument move.
* In the final product row the old necessary test with only Z would compare the certified lower bound .01171 to the upper bound .01253 and would not exclude the row. The corrected lower bound .01171+10(.01171)²=.013081241 is sufficient. The cross-term in [Tail2.md](Tail2.md) vanishes on a one-step tail, and the condition z≥7.5k is what permits the simplified coefficient 10.

## Dependency and scope

The endpoint proof is conditional only on the cited mathematical inputs in the ordinary sense of using published lemmas. It does not require the old .11 contradiction, a floating-point search, the execution of a verifier or independent public acceptance. The first-pass small automata and non-strongly-connected conventions in [Audit.md](Audit.md) are unchanged. The sharper constant is for the asymptotic cubic coefficient and supplies no explicit finite N.

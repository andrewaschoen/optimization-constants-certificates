# Notes on the geometric estimates

These details explain the [three geometric refinements](TiltAndTurn.md) and the [changed tests](src/) relative to §8 of [version 1.1.0](https://doi.org/10.5281/zenodo.25885625). The original section labels and TeX filenames refer to that source and the [earlier supplement](https://doi.org/10.5281/zenodo.25746537).

## 1. Common radius in the tilted test

The old tilted estimate is in f770.tex, under “A tilted cut in the order (ZF5)”, with f781.tex and post782.tex improving the direction estimate at the same cut. The new estimate uses the same event. The exact distance charge before the event is at least

$$
 (1+C)\cos a+S\sin a-H(\cos(\alpha-\eta)\cos a-\sin(\alpha-\eta)\sin a).
$$

Here $v_0$ is the transverse direction at $n$, so the transverse contribution is the full transverse radius times $\sin a$; the radius dominates its component along $v_z$. Minimizing the affine expression at one of the two endpoints of $1\le H\le H_{\ast}$ is valid. The gain formula follows for the exact intervals. The two tangent windows still fit because $Y_a$ bounds a displacement before the cut below, and the script retains the guard on the axial contribution.

In post782_7832.py, supportN is called only after the guards on $\eta,\alpha,\alpha+\eta$, and nonnegativity. The variables c and si bound $C,S$ below, and ca, sa bound the nonnegative cosine and sine below. The variable direction is an upper bound on the signed parenthesis, using the lower bound on $\alpha-\eta$. The expression $\max(D,H_{\ast}D)$ increases in $D$; the new mu call uses the upper radius on the nonnegative side, one otherwise. This includes intervals that straddle zero. The max with old Y is valid.

## 2. A forced turn near c

The relevant original sources are s75.tex, under “Looking from the center of a first essential arc”, and s770.tex for the strict $l<\pi+G(Y)$ extension. In knot order from $m\in Q$ to $x$ through $c$, the ordering is $m,c,w,x$ with $w$ from the first-hit construction. The arc $cw$ avoids $n_{\ast}$ in the inherited limit sense. The gap from $b$ to $c$ in either direction uses two whole starting arcs, so the unit-distance test at $|v|\le1$ is available. The adverse-sign quadratic gives

$$
 |T(0)\cdot e_0|\le\sqrt{(1+2s)(s^2-1)}/s.
$$

The proof and code safely discard division by $s\ge1$ in the subsequent angle loss.

For $0\le v\le .10$ the path away from $m$ via $c$ has increasing arclength. Its chord is nondecreasing while this arclength $q\le\pi/2$, since the half derivative of squared chord is at least $\int_0^q\cos(2t)\,dt\ge0$. The other arclength uses the whole initial arcs $P,A$. Thus $|c(v)-m|\ge1$ by $Y\ge1$ and thickness. The lower angular estimate follows from the margin .10 and the upper from the bound on $\cos\psi$. Direct calculation gives $e(0)\cdot e_0=H\sin\gamma/Y$. In spherical coordinates the two operator factors of the meridional direction field are $1,|\cot\theta|$, both less than 2 here. This proves the loss $4v$ in the angular lower bound by triangle inequality. Even if $e(v)\cdot T(v)<0$, the displayed upper bound on $-\theta'$ is valid since $\cos(D-4v)\ge0$. At $d$, the remaining arc is a subarc of $cw$ to the same $w$. The old $F_{\ast}$ applies as stated, since $\angle wmc(d)\ge\theta(d)-\eta\ge\pi/2$. No repeated radial cost is added.

In s782_7832.py, cgain is used only within the outer branch and strict end test. The variables y, b, p, q and Y are the upper bounds on $s,H$, lower and upper bounds on $\gamma$, and upper bound on the distance $Y$. The guard co(q)-b bounds $\cos\gamma-H$ below. In this range $s-H\cos\gamma>0$ and the lower estimate for $\psi$ by the existing atan expression has positive denominator. Its lower bound minus the upper $\eta$ is used for the angle test. The first arcsine argument uses $\sin p/Y_{\rm hi}$ rounded down, with $H\ge1$, and slope rounds the adverse tangent bound up. The strict comparison slope < v before the arcsines keeps both arguments in range. Integer division rounds $d$ down. The formula for the sine difference rounds up, so the new quantity is a lower bound. Because the update takes a maximum with the old wc, no overlapping part of the radial allowance is added twice.

## 3. The plane in (ZF6)

The order in f75.tex restricts $0\le\eta\le\pi/2$, and f770.tex gives the earlier plane test. In the new case $T\cos\eta>H$, the ratio is at most $\cot\eta-1/(3\sin\eta)$, decreasing for $\pi/4\le\eta\le\pi/2$ by the derivative $(-1+\cos\eta/3)/\sin^2\eta$. Its maximum is $1-\sqrt2/3<1/\sqrt3$. Both angular inequalities therefore hold. The arc $wy$ is in $A$ and the new test is only for $n\in Q$, so the intervening branch is absent. Also $T\sin\eta>1$, giving the unit-radius condition at $y$ in the new case.

In pre_strict.cpp the root interval has upper end rounded up from $\pi/2$. The branch enters only after the earlier bound $H-1+E(U)<k$, so $U<2$. The modified miss(5) guard keeps $g+\eta\ge\pi/2$ and only adds cases in which the lower endpoint of $\eta$ is at least $\pi/4$ and Tcap is at most 3. The Tcap sentinel $10N$ never triggers the new acceptance. The changed comparison does not relax the separate branch for intervening $n$.

## Budget and presentation

At the maximum budget requested by the generator,

$$
 7.84-3.65-\pi-k=4.19-2\pi/3-\sqrt3 < .365 < .374,\qquad
 7.84-3.65<4.20.
$$

Thus increasing .357 to .365 in the margin check respects the first-hit argument in v1.1.0 cut.tex and f781.tex. Use the definitions of $H,T,U$ at the relevant hit, since their meanings differ.

## Right endpoints and the two-obstacle bound

### The three right endpoints

The nonreflected (RT3) reads $p+v+w>B_1$ for $z'\in A,\ w=\beta'$. In these two uses of cap it is **the reflected form** $q+u+\beta>B_1$ for $z\in B$ that gives

$$
       p+v-\beta < 7.84-B_1,\qquad p+v-\beta\le3.92-\beta.
$$

Thus the three entries give upper bounds $3.140,\ 3.190,\ 3.240$, respectively, before taking the minimum with $3.92-\beta$. In locations_strict.py and pre_strict.cpp the test on the upper angle $b\le\lfloor Nw_0\rfloor$ and ceiling of the **difference** with $100B$ for $B=1000B_1$ have the proper directions and units. If the upper angle just exceeds a cutoff the later, weaker entry remains valid.

The right endpoints $(.650,4.700),(.700,4.650),(.750,4.600)$ are each tested from zero, so the intervening constants in both arrays are also covered. In particular the value 4.700 at .600, .620, .635 and .650 is justified by the **new .650 check**, and 4.650 at .660, .670, .680, .690 and .700 by the **new .700 check**. There is no interpolation of bounds from neighboring angles. The summands $J(w)-w$ and $t_\mu J(w)-w$ take their lower bounds from the lesser endpoint value on $[0,w_0]$ by the inherited concavity argument. All new endpoints lie below $\pi/4$. The other dependencies on $w$ in the two long checks use $w_0$ conservatively, including the available angular travel. One can retain the stronger preexisting entries at smaller angles by taking a maximum of valid costs, as the code does.

In rt782_7832.py each of the three new pairs calls the entire first() routine with its own endpoint and cost, including the short test, both long tests and the preliminary scalar margins. The two-far test uses no assumption of admissibility. The additional (RT6) test is only in the admissible branch with $2\le D\le2.40$ and $1\le\nu\le1.55$ rounded down, with strictly positive remaining polar budget. No extra tangent charge is used on that step. The long checks use the finite upper bound 10 safely. Under the contradiction hypothesis $p\le B_1\le4.70$, so $X\le\pi+p$ and $D\le X+s<\pi+4.70+1.65<10$. The restriction $s<1.65$, extension to $r\ge2$ and exclusion of the extra axial travel are all retested in the same routine.

As in approach780.tex and the first-hit section of cut.tex, the full budget in this table argument enters the preliminary $W<2.40$ estimates. Those last two inequalities of rt782_7832.py now use $784000/100000$ rounded up. Beyond that, the comparisons use the tested $B_1$, independent of the total length cap. The more conservative $7.85,3.925$ in preliminary angle exclusions use only the original weaker table costs for curves already under the actual cap. No new row is being asserted at $7.85$ via a replay run at $7.84$.

### The two-obstacle early return

In smark780.cpp, $w,o$ enclose $W$, $h,k$ enclose the signed axial component $\widehat h=-W\cos\beta$, and $r$ is a lower bound on the first line gap. The early return is inside the guard $h\ge0$, which includes the right angle case. Hence $0\le h\le\widehat h\le k$ and (C2) applies with no additional restriction on that gap, by the two cases at $\sec\phi_1$ already proved in cut.tex. In particular the temporary condition $r\cos\phi\le1$ in (C1) need not be checked at runtime.

The lower bound used is the downward-rounded form of

$$
 \frac\pi2+\arcsin\frac h o+E(w)
 +\frac{(w^2+h)\sqrt{w^2+2h}+\sqrt{\max(0,w^2-k^2)}}{1+o^2+2k}.
$$

The earlier guard $h\le o$ ensures a valid arcsine argument. Both numerator terms are nonnegative. The square of $k$ is rounded up in lowtau and the denominator uses the upper $o,k$. This gives a lower bound on **$p$** alone. The total tested is this amount plus $E(r)\le v$ from (FL1), with no use of the old $p_0$ or overlapping estimates. At $h\ge0$ the negative-$k$ table branch cannot fire, so cap is $\lceil\lceil 7.84N\rceil/2\rceil=\lceil3.92N\rceil$. Only strict excess returns success. This test precedes any split according to the transverse alternative and applies in both. The cap resets on each test() call.

The new line does not change cut coverage. An earlier stop may consume a shorter binary prefix, as allowed in replay.py. The proof continues to require a complete covering family in the two starting ranges and success of the remaining checks.

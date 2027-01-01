# A sharper estimate for distant arrivals and twelve witnesses

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

The [local comparison](PROOF.md) saves more than **0.000141674** per unit area at unit intensity in addition to Gupta’s realized gain. The [transfer](TRANSFER.md) and its [source assumptions](SOURCES.md) therefore give the following two conditional upper bounds for the random Euclidean Steiner tree constant.

| Assumption on Gupta’s saving | With Coleman’s estimate |
|---|---|
| 0.0072697, supported by both programs | 0.656894 − 0.0072697 − 0.000141674 = **0.649482626** |
| 0.0073627, from program 2 at mesh 1/64 | 0.656894 − 0.0073627 − 0.000141674 = **0.649389626** |

## The cost of distant arrivals

Use [TRIPLES §4](TRIPLES.md) with $q=6/5$ in every triple term, including the one-witness trade and the two-witness supplement of [ACUTE](ACUTE.md). The sector widths in [BRIDGE](BRIDGE.md) and [CENTER](CENTER.md) hold for $t\ge1$ and the far estimate [HALF](HALF.md) is used for $t\ge q$. Keep the same four-disc void. For its area $U$, the two unit discs at the endpoints of the exit have centers one unit apart. Hence $U\ge4\pi/3+\sqrt3/2$.

Set $b=7/2+n$, $T=\pi q^2+U/2$, $K=\pi k(q^2-1)/12+\pi w(q-1)/6$, $Y=U+K$. The subtracted far cost, after dividing out the scale factor $\Gamma(b)/2$, is bounded by

$$
 b\int_q^\infty \frac{\pi}{6}(kt+w)(\pi t^2+U/2)^{-b-1}\,dt.
$$

Put $s=T/(\pi t^2+U/2)$ and $\alpha=U/(2\pi q^2)$. Then $1/t=\sqrt{s}/(q\sqrt{1+\alpha(1-s)})$. The integral equals

$$
 T^{-b}\left[\frac{k}{12}+
 \frac{bw}{12q}\int_0^1 s^{b-1/2}(1+\alpha(1-s))^{-1/2}\,ds\right].
$$

Let $d=801/1000$ and $h=1-d^2$. The area bound gives $1+\alpha>d^{-2}$, using $\sqrt3>1.732$ and $\pi<3.14160$. Therefore the second factor of the integrand is at most $d(1-hs)^{-1/2}$. Its power series has positive coefficients summing to one. Set

$$
 a_j=d\binom{2j}{j}(h/4)^j\quad(0\le j<8),\qquad
 a_8=1-\sum_{j=0}^7a_j .
$$

For $0\le s\le1$ every power of degree at least eight is at most $s^8$. Replacing those terms by $a_8s^8$ gives an upper bound. We can thus use the following lower expression for the scale integral, with the same normalization.

$$
 F=Y^{-b}-c T^{-b},\qquad
 c=\frac{k}{12}+\frac{bw}{6q}\sum_{j=0}^8\frac{a_j}{2b+1+2j}.
$$

## A nonnegative lower bound before taking averages

At fixed normalized shape the actual expected saving charged to the owner is nonnegative. In a potential reciprocal case use the guaranteed half-credit of [TRIPLES §6](TRIPLES.md). Its sum over the two owners is covered by the larger gain. The acute supplement pays the other half only where no reciprocal is possible. The single-witness trade already deducts the possible loss at the far end. Thus after integrating out scale, and before applying sector floors or averaging over shapes, use $G=\max(0,F)$.

For fixed $k,w$ we have $K\le73\pi/300<2\pi q^2$ since $k\le3,w\le4$. Thus $Y/T$ increases with $U$ and stays below two. Where $F>0$ we have $c(Y/T)^b<1$. The signed derivatives $(-1)^j\partial_U^j F$ for $j=1,2$ have the sign of

$$
 1-c(Y/T)^b(Y/(2T))^j>0.
$$

As $U$ increases, the positive region is an initial interval, possibly empty or full. On reaching zero the slope of $G$ can only jump upward. This proves decrease in the weak sense and convexity in $U$. At fixed $U$ the function $G$ is jointly convex and nonincreasing in $k,w$, since $K$ and $c$ are affine increasing there.

The crossed-copy argument of [RESULT §6](RESULT.md) also needs the rectangle inequality in $U,w$ at fixed $k$. The raw mixed derivative is

$$
 F_{Uw}=b(b+1)K_wY^{-b-2}+(b/2)c_wT^{-b-1}\ge0 .
$$

Thus the sum at the low-low and high-high corners dominates the other two values. If both other values are positive, replacing $F$ by $G$ preserves the inequality. Otherwise the low-low corner of $G$ already dominates the only possibly positive off-diagonal value. This gives precisely the rectangle inequality after taking the positive part. We can now replace $U$ by the area majorant, perform angular Jensen and average the two internal lengths as in TRIPLES §4. The uniform choice of $d$ was made before these operations.

## Counting and verification

Use the [seven-witness argument](SEVEN.md) through twelve witnesses. The events require an exact count at each owner, use one unordered tuple with divisor $n!$, and are disjoint in $n$. With at least three witnesses no reciprocal owner is possible. The extra witnesses have no changed edges. Thus the same ownership, compatibility and finite-boundary proofs apply count by count. The respective multipliers are $1$, $25/18$ and $(4/3)^n$ for $n=1,2$ and $3\le n\le12$. Keep both endpoint regions distinct and use $7/18$ only for the acute two-witness supplement.

Run the following with assertions enabled and Python 3.11 or newer.

    python3 -IB check_twelve.py
    python3 -IB audit_twelve.py

The first calculation uses moment antiderivatives and binomial coefficients. The second uses polynomial interpolation, tighter root brackets and the recurrence $a_{j+1}/a_j=h(2j+1)/(2j+2)$ for the uncombined series terms. In terms of $p=2b$, its coefficient outside the sum in the $w$ term is $5p/72$. A draft check detected a factor-of-two discrepancy there. The audit now asserts agreement with the unmodified integral coefficient before applying the improvement. The two final lower expressions rounded down in units of $10^{-12}$ are 141674460 and 141679583, both strictly larger than 141674000.

These totals include the [mutual-pair](RESULT.md) and [path](PATH.md) floors 0.00000601 and 0.00000010 exactly once. They replace the entire earlier triple calculation. The checks use rational comparisons. Decimal diagnostics have no part in the inequalities.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the proof, checked the scale estimate and averaging argument in separate reviews, wrote and ran both arithmetic implementations and reviewed the final code. No human verification, formal verification or rerun of the upstream integrations is claimed.

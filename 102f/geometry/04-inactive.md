# 4. At least one inactive face

[Contents](README.md) · [Previous](03-area.md) · [Next](05-band.md)

Suppose $k\ge1$ faces are inactive. If at least three corners are vacant, then $W\le5U=40/27$, so suppose at most two are vacant. Distribute $D$ on every active face by Part 2 and use the area inequality (5) of Part 1 on every inactive face. All arrivals on an inactive face have footprint at most one. Include each $\lambda bc+Q_a$ at its corner. After allowing $U$ at each corner, the total amount available for excesses is

$$
 k(4\lambda-D)=14k/27 .\tag{1}
$$

Indeed, if $S$ is the sum of these corner costs including the products and active net charges, then $W-\sum g_f\le S-(6-k)D-4k\lambda$.

## 4.1. Bounds by number of incidences

At a positive corner incident to $t$ inactive faces the cost is at most $U+0.095t$. For $t=0,1$ this follows from Parts 2 and 3. Of two incidences without strong arrivals one has area plus loss at most $0.095$. In fact if either smaller projected length is at most $1/4$ then use Part 1, (8), and otherwise the two areas sum to at most one before weighting. Remove that incidence, charging $0.095$, and apply the estimate with one fewer and a zero nonmark in its place.

At most one incidence is strong. With a strong arrival along $a$ and just one other inactive incidence, use the strong bound $0.326$ in Part 3 with the second incidence omitted. The second costs at most $1/8$, by $a(b+c)\le3/4$ or the strip estimate. Thus $0.326+1/8<U+2(0.095)$. With three inactive incidences remove one of the two nonstrong incidences first.

At a vacancy each inactive incidence costs at most $\lambda$. With $t=3$ use $3\lambda<U+3(0.095)$, and with $t=2$ use $D+2\lambda<U+2(0.095)$. With $t=1$ and at most one mark use $D+0.07+\lambda<U+0.095$. With $t=0$ and at most one mark use Part 2. The only exceptions have the following bounds on their cost **above $U$**, before any allowance for $t$.

| Marks | Inactive incidences | Excess at most |
|---|---|---|
| Two | 0 | $0.07$ |
| Two | 1 | $\lambda$ |
| Three | 0 | $D-0.07$ |

The last line uses Part 2, (7). Thus each exception adds at most $0.079$ beyond its $0.095t$ allowance. If $k\ge2$ the total excess is bounded by $4k(0.095)+2(0.079)<14k/27$. The same estimate with one exception suffices for $k=1$.

## 4.2. One inactive face and two exceptions

There are five marks. Two exceptions are two doubles or one triple and one double. At most one mark is left on the positive corners in the first case, none in the second. At an unmarked positive corner on the inactive face we can use $0.386-U<0.09$ by Part 3.

Let $q$ count the vacant doubles on that face. For two doubles the entire excess is at most

$$
 q\lambda+0.095+(3-q)0.09+(2-q)0.07 .
$$

This increases to $1/3+0.185=14/27-1/5400$ at $q=2$. For a triple and a double the corresponding estimate is

$$
 q\lambda+(4-q)0.09+(1-q)0.07+(D-0.07).
$$

It increases to $1/6+0.27+D-0.07<14/27$ at $q=1$. This proves (1) suffices.

From now on all six faces are active. The only remaining difficulties involve at most two vacancies.

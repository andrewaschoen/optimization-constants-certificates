# Cuts, splices and reference paths

This section derives the starting data at our scale, following [Qian, §2](https://hexagonmath.org/pdf/2612.09229v1) and the sharper deficit split of [Du, Sec1_TwoRefs](https://github.com/math-optimization-problems/c95a-ring-loading/blob/8610db3c8c32a38a1ad00a22a95eb5c9f30aacd1/upper-bound-lean/C95/Sec1_TwoRefs.lean). The argument below allows real $Q\ge38$.

## Scale and shortest counterexample

Put $N=4Q,\ H=2Q,\ h=Q-1$. Multiply the input magnitudes by $N$. A row has width $d=u+v\le N$, midpoint $m=(u-v)/2$ and steps $-u,v=-m\pm d/2$, where the minus choice is down and the plus choice is up. For a word of steps with partial sums $S_j$, including $S_0=0$, its cost is

$$
             \max_{0\le j\le b}|2S_j-S_b|
$$

where $b$ is the number of rows. Equivalently, center its path so its first and last heights sum to zero and take twice the maximum absolute vertex height. We seek cost at most $N+h$.

If this fails, choose a counterexample of least positive length. Its maximum width is positive. Scale uniformly up to make the maximum width $N$, which preserves failure. Moving the first $j$ rows to the end, swapping their magnitudes and negating their chosen steps, changes the total to $S_b-2S_j$. The new discrepancies are the old ones on the unwrapped part and their negatives on the wrapped part. Reversal of rows and steps negates the reversed discrepancy list. These are word bijections preserving cost. Negating the entire path and swapping all magnitudes is also allowed.

Every cyclically adjacent pair of distinct rows has width sum strictly greater than $N$. Otherwise bring the pair together off the wrap and merge by addition in each coordinate. A word on the shorter instance lifts by taking the same sign on both rows. The intermediate prefix is between the neighboring prefixes, the total is unchanged, and convexity controls its absolute discrepancy. This contradicts minimality. The reduction is one-sided. In unscaled units the two rows $(1/10,4/10),(4/10,1/10)$ have optimum $1/5$ since the two-row cost is $|z_1|+|z_2|$, whereas the merged optimum is $1/2$.

## Splicing rule, including joins outside the strip

Write $I=[-H,H]$. Suppose a proposed word is drawn in consecutive pieces. At each join write the signed mismatch as the outgoing height of the left piece minus the incoming height of the right piece. Let $E$ be the sum of their absolute values. If the exterior heights sum to $B$, translations making the pieces continuous and the exterior heights opposite are, on each piece,

$$
   \tfrac12\left(-B+\sum_{\rm earlier}\mathrm{mismatch}
                      -\sum_{\rm later}\mathrm{mismatch}\right).
$$

This follows by subtracting translations on successive pieces and adding the first and last translations. It suffices that each vertex have **one** pretranslation representative in $I$, because the translated representatives agree. Thus cost is at most $N+|B|+E$. One exterior height may initially be outside $I$ if it is the last vertex and the first is in $I$, since after centering they are opposite. The same argument works in reverse. A translated test vertex outside the strip at a join is allowed only with an in-strip representative, or if it is an exterior vertex covered by this observation.

## Two references

There is a reordering of the above kind whose last row has midpoint $w$, half-width $R$ with $h<R<Q+1$, and whose remaining body of $n=b-1$ rows admits strip paths ending at

$$
         -H+A_0,\quad H-B_0,\qquad A_0+B_0<2f,\qquad
         f=Q+1-R,\quad r=R-h=2-f .
$$

Each such path starts within $f$ of $w$. In particular $n\ge1$ since the two final heights differ by more than $N-2f$.

To prove this, place a width-$N$ row first, then compare that cut with the cut obtained by moving it to the end and swapping it. For any other row, write the list as $L,a,D$, with $a=(u,v)$ the tested row. There are two presentations with this row last. With a bar denoting coordinate swaps throughout, these are

$$
    (D,\bar L,\bar a),\qquad
    (\operatorname{rev}\bar L,\operatorname{rev}D,a).
$$

They are identical at the two cuts for each common tested row, since the transferred first row is already swapped at the second cut. The second presentation follows from reversing the body of the first and swapping the last row, equivalently reversing the entire first presentation and moving its first row to the end.

Assume the desired pair is absent in all these presentations. For each presented final row with $2h<d<N-2h$, midpoint $m'$, and $f'=Q+1-d/2$, take its bias $\lambda'$ to be the minimum upper endpoint deficit over all body strip paths starting within $f'$ of $m'$, truncated above at $2f'$, minus $f'$. The minimum exists by compactness of closed start ranges and finiteness of the words, with the truncation value available even for an empty set. Thus $|\lambda'|\le f'$, and such paths have upper and lower deficits at least $f'+\lambda'$ and $f'-\lambda'$ respectively by absence of the pair. Use bias zero for all other rows.

Compare a forward strip path $F$ from $x\in I$ and a backward one $G$ ending at $-x$. At a row with midpoint $m$, choose forward up below $m+\lambda$ and down above, using the bias of the second presentation. In the backward construction choose a forward down step below $-m+\mu$ and up above, using the bias of the first presentation. Ties allow either. Both are legal since the forward overlap is $[u-H,H-v]$, the backward overlap its reflection, and $f'\le (N-d)/2$ on biased rows. At every vertex the gap has absolute value $>h$ by the splice rule on the two pieces with exterior sum zero.

For pre-height $p$ of $F$ and post-height $z$ of $G$, the first body has a strip path from $z$ to $-p$ by concatenating the suffix of $G$ and negated prefix of $F$. Reversing time and negating heights gives the second body a path from $p$ to $-z$. For $d>2h$ we have

$$
 p\le m+\lambda\ \Longrightarrow\ p-z-u\le h,\qquad
 p\ge m+\lambda\ \Longrightarrow\ p-z+v\ge-h.
$$

Indeed for $d\ge N-2h$ use $z\in I$ directly. Otherwise failure in the first gives $z+H<f'+p-m\le f'+\lambda$, forcing $|p-m|\le f'$ and violating the upper deficit bound at $-z$. Failure in the second gives $H-z<f'-(p-m)\le f'-\lambda$, violating the lower one in the same way. Apply the same two implications to $z,p$ and the swapped row.

The signed gaps before and after are $p-z+\mathrm{step}_G$ and $p-z+\mathrm{step}_F$. For $F$ up and $G$ down, the implications force a crossing from negative to positive on $d>2h$, and for opposite steps a reverse crossing. Equal steps preserve the gap. On $d\le2h$ no crossing is possible. Counting up steps on $d>2h$ by $K$, summing changes of $[F>G]$ gives

$$
     K(F)-[F_0+F_b>0]=K(G)+[G_0+G_b>0]-1.
$$

The left side is independent of the forward choices for each $x$ by fixing $G$. Each forward word is feasible on a closed subinterval, and its endpoint sum is affine and never zero there. The finite closed cover of connected $I$ thus makes the left side constant on the entire cut.

At the first cut take $x$ equal to the initial full row midpoint, choosing either up-bit $a=0,1$, reaching $Na-H$. Drop this row and append it swapped at the end. Its new up-bit is $1-[x+F_b>0]$. Since the new first height is an extreme and the new endpoint sum is nonzero, the new endpoint indicator is $a$. The second cut's constant therefore exceeds the first's by $1-2a$ for both $a$, impossible. This proves the reference assertion.

## Body price

For a body prefix starting at $w+t$ and a body suffix ending at $Y$, append the better last step $-w\pm R$. The smallest absolute exterior sum is $\big||Y+t|-R\big|$. The splice rule and failure give

$$
        E>\Phi(Y+t),\qquad
        \Phi(s)=\min\{|s|-r,H-f-|s|\}.
$$

This includes the case of zero mismatches, permits multiple joins with the stated vertex condition, and applies at either body end. It is the only cost test used after the reference reduction.

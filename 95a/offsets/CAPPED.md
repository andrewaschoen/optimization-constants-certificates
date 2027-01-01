# Capped tracks and changes of order

Let $Q\ge 38$, and assume the same hypotheses as in [ANCHOR.md](ANCHOR.md). Write $M=U=Q-5$. Rebuild the common history with its two original control levels capped above at $U$. Keep the two minimizing guides and the interval $[l,u]$. Choose the center $c$ and the four named tracks anew in this history. Keep every positive label $c+x$ with $u-c\le x\le Q-1$ and every negative label $c-y$ with $c-l\le y\le Q-1$ and the designated small tracks at $c$. Here positive and negative refer to types, not necessarily the actual sign of the label. If a type starts at zero offset, use the central track at that endpoint. In fact a switch with both outer branches cannot occur at either endpoint of the type gap. Use up below zero and down at or above zero on the free part of the rule, namely outside the downward closure of the forced ups and upward closure of the forced downs. Keep the original paths on the full label interval in reserve for the forcing argument, even if they have no assigned type. The proofs of existence and of a common center are unchanged. This is a separate history from the one proving [SHORT.md](SHORT.md).

## Endpoint estimates

For positive type $s=c+x$, set $k=s+A-f=x-(u-c)$, $E=(k-U)_+$. Use the fixed lower guide realizing $A$. Throughout the history,

$$
       k< |P_s-P_A|\le N-\min(k,U),\qquad
       |s+Y|<r\quad\text{or}\quad -f<s+Y-H\le f+E.
$$

These are exactly the calculations in the anchor lemma with the cap in the upper gap. In the central case no upper error is incurred. The prescribed small track of each type has error zero in this convention. Reflect to treat negative type with $k=y-(c-l)$. Always $0\le E\le4$. In the two-outer case, use the opposite small track as an additional reference. Its deficit is less than $f-c$ for the lower end, and less than $f+c$ for the upper end. The common rule then gives the *uncapped* endpoint accuracy for all typed labels. Indeed for a positive label, against the lower small track of deficit $\delta$, the value $k'=s+\delta-f$ is at most $Q-1$. If positive, it is the splice price and yields the full upper gap and hence full accuracy. If nonpositive, $s\le f-\delta\le f$ gives the same upper accuracy just by the strip.

On an opposite-type pair with separation $Q-1\le D=x+y\le Q+3$, the price in either direction using a tracked suffix with error $E$ is bounded below by

$$
        \min(D-4-E,H-D-2)\ge M-E.
$$

At least one error is zero. Hence the actual distance $g$ lies in $(M,N-M)$ at every vertex. The inward bridge has $|g-d|>M-4$, using the actual suffix at whichever of the two tracks takes an inward step. For a same-type exceptional pair $S_+,L_+$ or $L_-,S_-$, again $M<g<N-M$. In the central case use the small central suffix. In the two-outer case use the fully accurate large suffix. The bridge in the two-outer case is justified only when the large track takes its inward step.

## The odd cycles

Use a finite path of opposite-type edges from $L_+$ to $L_-$ as in the proof of SHORT, with all separations in $[Q-1,Q+3]$. Take intermediate offsets positive. Close it via $L_-\to S_+\to L_+$ for the positive cycle or via $L_-\to S_-\to L_+$ for the negative cycle. Each cycle has odd length $m_*$. The number of directed descents refers to the ordinary order of the track heights. Initially it is $(m_*-1)/2$ on both cycles. Indeed along the path each positive-to-negative edge descends and each negative-to-positive edge rises. Both extra edges rise initially.

**Proposition.** Across any row of width $d\ge H+10$, the number of descents cannot increase on either cycle. Across a row of width $d<Q+5$ it is unchanged. Consequently by SHORT the only rows on which either count can increase have

$$
                       H-10<d<H+10 .
$$

**Proof.** A small row has $d<Q+5<2M$, so no edge with distances greater than $M$ on both sides can reverse order. On the large row, write $b_i$ for the up-bit at vertex $i$ of the cycle. The change of the descent indicator on edge $i\to j$ is $b_i-b_j$ except when the steps differ and the old order is retained. In the latter case the change is zero. The sum of $b_i-b_j$ telescopes. Thus it suffices to rule out a retained descent with different steps.

Such an edge has lower input $p$ taking up and upper input $q$ taking down. Its pre-distance is $g=q-p>d+M$ since the new distance is $g-d>M$. But $g<N-M$ and $d\ge H+10=N-2M$, a contradiction. In fact the same argument rules out a retained rise with different steps, so the count is unchanged on the large row as well. ∎

At the final vertex the price and separation arguments alone do not force the higher count. For example two outer endpoints may lie on opposite ends of the strip. The proposition by itself is not an upper-bound proof.

## Wide rows and ordinary long descents

Take the positive-to-negative edges of the path at exactly $D=Q+3$, i.e. from $c+x$ to $c-(Q+3-x)$ for $x$ decreasing from $Q-1$ to 4 in steps of at most 4. Join each such edge to the next by a negative-to-positive edge. The condition $u-c,c-l<4$ ensures every label exists. These edges yield a finite odd cycle for any real $Q$, with arbitrarily small intermediate steps if desired.

**Lemma.** If $d\ge H+10$, there is no directed descent of pre-distance $g\ge d$ on this path or either of its two closing edges, with the possible exception of the same-type closing edge in the two-outer case.

Indeed on the path's positive-to-negative edges $D=Q+3$, so even with $E=4$ both prices exceed or equal $M$ by the first display for prices. There is an actual inward step. Hence $g>d+M$, impossible by the upper bound $g<N-M$.

Consider a descending edge from negative to positive. The positive track is below and the negative above. A price $\ge M$ on an actual inward step gives the same contradiction. Otherwise reflect if needed so the actual inward step is up on the positive track $p$ with excess $E>0$, control level $k=M+E$ and label $s=c+x$. This entails the central-anchor case, as the two-outer case has full accuracy. We have $g>d+M-E$. The lower reference realizing $A$ cannot be below $p$, since that would imply $N\ge g+(p-P_A)>d+2M$. Thus it is above $p$. Starting with the same up move one obtains full terminal control. Follow the reference when legal and move inward otherwise. At the first reversal of order a gap $G>k$ becomes at most $N-G<N-k$, and this upper bound persists. If there is no reversal, the terminal height remains below $-H+A$ and the gap is at most $A$. This includes a reversal at the prescribed step itself. Since $s>f$ by $k>M$, the wrong outer branch is impossible. Thus this particular up step admits a suffix with full price, again a contradiction.

For the closing edge from $L_-$ to the selected small track, or the small track to $L_+$, the only large-offset track is the high negative or the low positive on a descent. In the central case the actual inward move of the small track, if used, always gives the full price, and the preceding proof applies to the large move. For opposite types in the two-outer case both prices are full. This proves the lemma.

## Remaining closing edge for a bounded wide row

Suppose $H+10\le d\le H+T$, with $T\le Q-15$. In the two-outer case also, there is no long descent on either cycle. It suffices by reflection to rule out $q-p\ge d$ for $q=S_+, p=L_+$. Write $z=S_-$ and $v=L_-$. All four letters denote pre-heights.

The actual move of $p$ must be down, else its up move gives the full bridge price. Thus $q$ goes down too. If $z>p$, up from $p$ is legal since $q-p\ge d$, and is inward or equal with respect to $z$. It gives full accuracy as in SHORT, a contradiction. Likewise if $z<p$ goes up, equality of moves with $z$ suffices. Hence $z<p$ goes down. We have $p-z>M$, so $q-z>d+M$. For $q,v$ both prices are full, which yields $|q-v|<d-M$ by the bridge and upper bound. In particular $v>z$, so it also goes down by monotonicity. Its actual step is inward with respect to $z$ and has full price, giving $v-z<d-M$. Adding yields $d+M<2d-2M$, impossible since $d\le 3M$. ∎

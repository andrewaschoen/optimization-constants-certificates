# Two-sided separation without control

Use the two-reference normalization of [Qian, §2–3](https://hexagonmath.org/pdf/2612.09229v1). Only the existence of a distinguished last row is needed for this lemma. In scaled units put $N=4Q,H=2Q,h=Q-1$, strip $I=[-H,H]$. Write the two last steps as $-w\pm R$, with $h<R<Q+1$, and put $r=R-h, f=Q+1-R$, so $f+r=2$. A path from $w+t$ in the preceding body is labelled $t$. A counterexample has no centered word of cost at most $N+h$. All maxima include both end vertices.

At any fixed body vertex take two arbitrary strip prefixes with labels $a,-b$, with $a,b\ge f$ and $a+b\le H$. Let their heights be $p,q$. Then

$$
 |p-q|>M(a,b):=\min(a+b-2f,a+b-2r,H-a-b-2).
$$

In particular on exact antipodes the strict bound is at least $Q-4$. There is no common-rule or endpoint-accuracy assumption. This applies to prefixes built independently, even after projections or restarts that lose control against a reference.

**Proof.** A legal strip continuation from any $z\in I$ always exists since each width is at most $N$. For its endpoint $Y$, setting $g_p=|p-z|$ gives

$$
 g_p>\Phi(a+Y)=\min(|a+Y|-r,H-f-|a+Y|).
$$

Indeed the discrepancy of the word formed by taking both pieces and the better last step is at most $N+g_p+\big||a+Y|-R\big|$. Translate the two pieces to match and to center the two exterior ends. Each translation is bounded by half the sum of the absolute join gap and absolute exterior sum. The reflected assertion holds for $q$.

Suppose the distance is at most $M$. Because it is at most $(a-f)+(b-f)$, take $z$ between them with $g_p\le a-f, g_q\le b-f$. Thus $g_p+g_q=|p-q|$. For the first label, the endpoint is either central, $|Y+a|<r+g_p$, or satisfies $Y>H-f-a-g_p$. The other outer alternative would require $Y<-H$. For the second label it is central, $|Y-b|<r+g_q$, or satisfies $Y<-H+f+b+g_q$. Two central alternatives give $a+b<2r+g_p+g_q$. One central and one outer give $H-a-b<2+g_p+g_q$. Two outer alternatives give $2H-a-b<2f+g_p+g_q$, impossible as $a+b\le H$. This proves the bound.

The same proof permits accumulated previous absolute join costs $e_p\le a-f, e_q\le b-f$, by replacing $g_p,g_q$ by $e_p+|p-z|,e_q+|q-z|$. Then $e_p+e_q+|p-q|>M$. Each extra join contributes at most half its absolute size to each centering translation, by summing signed gaps. This version does require the individual caps, not just a cap on the sum.

## Consequences

* If two arbitrary opposite-sign prefixes have distance $g\ge d$ before a row of width $d$, the higher may move down and the lower up legally, since both resulting heights lie between the current extremes. Hence $g>d+M$, including the exclusion of equality for nonnegative $M$.
* If a test is at a tracked input $p_s$ of positive label $s$, and an arbitrary prefix at label $-b$ has height at least $p_s+d$, then $p_s+d<H-M(s,b)$. Thus the translated test lies *strictly inside* the strip with at least this much space above. The same holds by reflection. This directly limits loss from folding against the lower reference in just those comparisons where the translated test is crossed.
* For a family under any common nonincreasing rule, with initial gaps $\le H$, the same lower bound propagates the strict upper bound $N-M$. Inward moves change the distance from $g$ to $|d-g|$. No control against a reference is needed.

These conclusions do not yet treat two labels of the same sign, nor does a bound at an exit by itself justify transport via an arbitrary backward path.

## One unrestricted label using global guide minima

After selecting the minima of [ANCHOR](ANCHOR.md), a positive type $a\in[u,f)$, $a\ge0$, can also be used in the two-prefix argument, where $u=f-A$. Let $b\ge f$. With $D=a+b\le H$ the resulting lower bound is

$$
 |p-q|>\min\{b-f,D-2r,H-D-2\}.
$$

Indeed assume the opposite and use $z=p$. The first prefix acquires no join cost. On completing it inside the strip, a negative outer endpoint would have deficit less than $f-a\le A$, contradicting the minimum over **all** paths. For the second prefix the entire join is at most $b-f$. The three contradictions in the original proof now apply verbatim. The two-outer conflict uses $D\le H$, $g\le H-D-2$ and $H+2>2f$.

Since $a<f$, we have $b-f>D-2f$. We therefore recover the original separation bound. In particular this covers the first few restarted positive tracks of [GRID](GRID.md) when their labels are below $f$. Their negative partners have magnitude $b=Q-1-c$, with $b-f\ge Q-1-2f>Q-5$. No original control is needed for the restarted paths.

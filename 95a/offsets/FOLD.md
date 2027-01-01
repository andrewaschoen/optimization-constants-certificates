# Boundary tests and paired tests

Use the notation of [GRID](GRID.md) at a negative close exit. Here $Q=38,N=152,H=76$. Write $u,v$ for the two row magnitudes, $d=H+\tau$ with $|\tau|<10$. The guide endpoints from [ANCHOR](ANCHOR.md) are $-H+A,H-B$, where $A\le f-c,\ B\le f+c$. We may reflect all data in identifying a pair of targets, exchanging $A,B$ and replacing $c,w$ by their negatives.

A test at a point $y$ of the strip at the pre-row vertex for label $t$ has price at least $p$ if a suffix from it to $Y$, possibly broken at joins of total absolute cost $e'$, has $\Phi(t+Y)-e'\ge p$. All comparisons use the absolute-gap rule in [NORMALIZATION](NORMALIZATION.md). A shared test uses the same point $y$ for the two targets but may use different suffixes.

**Proposition.** For any two adjacent targets in GRID there is a shared test within 14 of a strip boundary or two shared tests a distance exactly $d$ apart in the strip. Each price is at least 23. At the small seam their sum is at least 50. In the two-test case the prices are the same at both points since the tests merge in one move. The three cases are

1. Ordinary neighbors in either half, reflected as needed so their type is positive.
2. The large seam $c+37,c-37$.
3. The small seam, reflected so the targets are $c-\alpha,c+\beta$ in local notation. Thus local $c\le0$, and $B-c+\alpha=f$ since the original $\alpha=f-A-c$.

## Choosing one auxiliary prefix

In case 1 take the partner of the **larger offset** in the list as the auxiliary label $s$. Let $t$ be the smaller target, writing $t'$ for the larger. Both $t-s,t'-s$ are in $[37,41]$. When offsets up to 4 vary, both partners have offset 37. In the sliding part the larger offset has sum 41 with its partner. At repeated extremes either matching partner works. Thus $s\ge c-37,\ t\ge c$. The auxiliary start fits automatically. These choices include an end offset equal to zero.

In case 2 use $s=c$ and orient each target positively in turn, keeping the very same prefix and geometry. Thus $t=c+37$ and $t-s=37$ in the local orientation. In case 3 put

$$
            t=c-\alpha,\qquad t'=c+\beta,\qquad s=c-37-\alpha.
$$

Then $t-s=37,\ t'-s=41$, and $s=-37-f+B$. The auxiliary start $w+s$ fits since $|w|\le39-f$ and $0\le B\le f+c$. We always have $|s|\le39$.

For all cases let $D=t-s$ and

$$
         K_1=t+A-f-23,\qquad K_2=23-t+f+B.
$$

Use these thresholds for the **smaller** target in cases 1 and 3. In case 2 $K_2<0$ in either orientation. In case 3 $K_1<0$. We have $K_1\le14,\ K_2<28$. For $D$ and for $D'=t'-s$ when applicable, the inequalities

$$
     D-2\max(f,r)-10\ge23,\qquad H-D-2-10\ge23                 \tag{1}
$$

hold.

Choose a prefix from $w+s$ to the pre-row height $p$ following the upper guide when legal, moving inward otherwise. In case 2 any strip prefix suffices. When $K_2>0$ we require pre-gap at most $N-K_2-10$ to the upper guide. This follows from the splice lower bound and the chosen moves. Indeed the price from the upper guide is $\min(H+s-B-r,B-s-f)$, and

$$
 \begin{aligned}
 B-s-f-K_2 &=D-23-2f\ge14-2f>10,\\
 H+s-B-r-K_2 &=51+s+t-2B\ge14-2f>10 .
 \end{aligned}
$$

The last inequality uses $s\ge c-37,\ t\ge c,\ B\le f+c$ in case 1 and the exact identity $B-c+\alpha=f$ in case 3. The initial gap is at most 41, well below $N-K_2-10$. A preassigned prefix satisfying this pre-gap works equally well.

### Test geometry

If $p+d\in I$, use both inputs $p,p+d$ merging into $z=p+v$ by opposite legal moves. If $p-d\in I$ the reflected construction is available with $z=p-u$. If neither belongs to the strip, then $\tau>0$ and $|p|<\tau$. For $p\le0$ take $z=H-u$ and the boundary input $H$, and compare with the auxiliary landing $p+v$ at error $e=\tau+p$. For $p>0$ take $z=-H+v$ from input $-H$, comparing with $p-u$ at error $e=\tau-p$. In the paired case $e=0$. Thus $e\le10$, and in every case

$$
                 -H+v\le z\le H-u .
$$

In the clamped case the auxiliary trajectory is allowed to land outside the strip at the join, with the adjustment to $z$ directed inward from that landing. In case 2 choose the geometry only once and reflect this same choice for the other target, including when $p=0$. Either boundary works in that tie. The boundary construction also works at $|p|=\tau>0$ with zero error.

## Two simultaneous gap constraints

From $z$ every strip continuation to $Y$ gives $\Phi(s+Y)<e$ using the auxiliary prefix. At any vertex along this continuation the upper-guide gap exceeds $K_2$ when $K_2>0$ by the preceding price inequalities minus $e$.

If ever the gap to the lower guide is at most $K_1\ge0$, join it. The price is at least 23 for both ordinary targets, or for the oriented target in case 2. Indeed $t+A\le37+f$ gives $\Phi(t-H+A)=t+A-f$ for this join, and the larger ordinary target has at least this price. Otherwise keep the gaps below or equal to $N-K_i$ for positive thresholds, with the following two qualifications. An excessive initial lower-guide gap is treated separately below. While the upper gap is $G>N-K_2$, use $G$ as its temporary upper bound for the next step.

Here is the simultaneous-rule argument for the single height. Each positive constraint permits a legal step by following the guide where legal, taking an inward move otherwise. A conflict would require two legal moves and physical guides below and above the height moving down and up respectively. For gaps $g_1,g_2$, thresholds $k_1,k_2$ and current width $d'$, we would have

$$
      g_1+g_2+d'\le N,\qquad g_i+d'>N-k_i,\qquad g_i>k_i.
$$

The first two imply $g_1<k_2,\ g_2<k_1$, impossible. The temporary threshold $N-G$ is at most $K_2$, so the same proof applies.

If the final upper gap is at most $N-K_2$, then

$$
             -H+K_2-B\le Y\le H+A-K_1.
$$

The strip suffices for a nonpositive threshold. The upper bound excludes $s+Y>H-f-e$, by $D-2f-e\ge23$. In the center $|s+Y|<r+e$, (1) gives $\Phi(t+Y)\ge23$ and the same for $t'$. In the lower branch $s+Y<-H+f+e$, we have $t+Y\le-23-r$ even for the larger target, and $t+Y\ge-H+23+f$ even for the smaller. These prove the prices.

## If the upper gap stays excessive

If the final upper gap exceeds $N-K_2$, all these gaps from $z$ onward stayed excessive and nonincreasing. A reversal would restore control, so the path remained below the upper guide, which is its terminal order. Since the pre-gap was at most $N-K_2-10$ and $e\le10$, the auxiliary move must have been down and the upper guide went up. Indeed equal steps change the gap by at most $e$ and an order reversal would give gap at most $d+e$. Write $h=R_{+,\rm pre}-p$ for the gap to that guide before the row. We have $0<h\le N-d+e\le96$, smaller than every subsequent gap. Translating the guide suffix by $-h$ therefore gives a strip continuation from $p$ to $Y_0=H-B-h$. It has

$$
    s+Y_0\ge s-B+\tau-e>-H+f,\qquad
    s+Y_0<s+K_2+\tau\le23-D+f+B+10<H-f.
$$

The upper bound uses $h+d>N-K_2$, as the clamped adjustment, if present, raises the down landing. The lower uses $s\ge-39,\ B<4$. Thus $|s+Y_0|<r$ by the unbroken prefix. Now $Y\ge Y_0-d$ by nonincrease of the gap. Hence

$$
                  t+Y>D-r-d\ge-H+23+f
$$

since $D\ge37>23+2+\tau$. This is the only lower bound missing in the preceding case. The conclusion follows for both targets.

## If the lower guide is too far away initially

Suppose $K_1>0$ and $|z-R_-|>N-K_1$ immediately after the marked row, where $R_-$ denotes the lower guide. When $z>R_-$, the bounds on $z$ give $u+H+R_-<K_1$. Thus the lower guide moved down, since $d>K_1$, and its pre-input $y=R_-+u$ is within $K_1$ of $-H$. Use the guide itself as the test. If $z<R_-$, then $v+H-R_-<K_1$ and the guide's pre-input is within $K_1$ of $H$. The identical price conclusion holds.

This gives both prices in case 1. Case 3 has no such fallback. For case 2 take the other step from $y$ for the other target. It reaches $R_-+d$ or $R_--d$ of modulus below $14+10=24$. In the reflected orientation the guide prefix has initial label of modulus below 2 and separation from the other target in $[33,41]$. The preceding argument with zero error and $K_2<0$ works at this point. Indeed (1) without the 10 is sufficient and the lower-guide gap is at most $76+24<N-14$. This gives the other price at that very same boundary test.

## Sum at the small seam

Here a common endpoint $Y$ works for both targets, since $K_1<0$. Both arguments of $\Phi$ are positive in the central case and negative in the lower case, by the above bounds. They differ by exactly $\alpha+\beta=4$. If on the same affine part of the tent their prices differ by 4. If straddling the peak their sum is $2(37)-4$. In either case the sum is at least $2(23)+4=50$. ∎

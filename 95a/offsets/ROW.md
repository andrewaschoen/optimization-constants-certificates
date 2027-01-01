# Close row exit and contradiction

Use GRID, FOLD and TRANSPORT. Let $i$ vary along the flat entrance run of length $n$ edges. In this note $u,v$ are the exit row magnitudes, $d=u+v, \tau=d-H, k=|\tau|<10, W=H+k$. Every $Z_i$ is the height of an actual body prefix at the pre-vertex. For each label use its partner's exit projection, denoted $x_i$, and define

$$
 \ell_i=x_i+u,\qquad L_i=V_{i+n}+u .
$$

Thus $\ell_i\in[P,P+W]$, where $P=p_0$ for $\tau\ge0$, and $P=-k$ otherwise, so $-k\le P\le\tau$. The lift satisfies $L_i\equiv \ell_i\pmod W$ and $L_{i+2n}=L_i-W$. The formal inputs of the test are $\ell_i,\ell_i-d$, both leading to $x_i$. Even when outside the strip they give strict distance inequalities against $Z$ by taking the corresponding bridging move from $Z$ and comparing directly to the post-row suffix. When inside the strip the same prices apply to transport.

## Formal prices

For the following comparisons orient the projected prefix so its label $s$ is of positive type. Write $K=s+A-f\in[0,37]$ with the local reflected guide if necessary, and $E=(K-33)_+$. A prescribed legal move at the projection admits a continuation ending centrally or at $H-s+\xi$, with

$$
                       -f<\xi\le \max(f+E,\tau+r).
$$

Use the legal move proof of [MARKS](MARKS.md) with bound $N-\min(K,33)$. In the excessive-gap case the translated end is at most $A+10$, and $s+A+10\le37+f+10<H-f$. A wrong outer end is excluded on **both** paths by global minimality if $s<f$, and by the strip otherwise. For a prescribed down step there is no excessive-gap case. The same improved error $f+E$ holds for either actual tracked move. When $K=0$ the upper gap is automatic.

Against a target $t\le s$ with $D=s-t$ in the ranges below, the price is therefore at least

$$
        \min\big(D-\max(4+E,\tau+2),\ H-D-2\big).              \tag{1}
$$

For a down step or a tracked step one may omit $\tau+2$. Every own partner has $37\le D\le41$, so the price is at least 25 and improves to 29 if $\tau\le0$. Ordinary neighbors have price at least 24.9 at the same point. Choose the partner of the larger offset for the common pair on an ordinary edge, as in FOLD.

At the **small seam**, take the positive extreme as the common projected prefix. Against the positive near label $D=37-\alpha$, and against the negative near label $D=37+\beta$. Prices are at least $25-\alpha,25+\beta$, respectively, so both exceed 23 and their sum is at least 50. For a tracked step or a prescribed down step the first price is at least 29, since the extreme's excess is exactly $4-\alpha$ in the cap estimate. This cancellation matters even for a close exit of width below $H$.

At the **large seam**, one of the two small projected prefixes supplies price at least 29 for both targets. For opposite types the strip gives the stronger price 33. In fact in the positive orientation the small label is $s=c+a$, $0\le a\le4$, and the opposite target is $c-37$. A central end gives the estimate by $37\le D\le41$, the wrong outer end is impossible, and the positive excess of $s+Y-H$ is at most $s$ by the strip. Thus $D-f-s=37-f-c>33$ suffices for the remaining bound.

For the same-type comparison take $t=c+37,\ K'=t+A-f-29\in(0,8]$. If the post-point is at most $N-K'$ **above** the lower guide, follow that guide when legal and move inward otherwise. Join it whenever the gap is at most $K'$, giving price at least 29. This one-sided upper bound persists, since any order reversal changes the unsigned gap from $g>K'$ to at most $N-g<N-K'$. Without a join the terminal bound $Y\le H+A-K'$ excludes the positive outer end, as $s+Y\le H-(37-a)+29+f\le H-f$. A central end gives price at least $37-a-2r\ge29$, and a negative outer end is impossible by the guide minimum or the strip. Thus failure on the positive side requires a projected point above $H-8$, and failure on the negative side one below $-H+8$. Both cannot occur in an interval of width $W<86$.

All these formal price sums cover the strict entrance steps $44,46,48$ in [GRID](GRID.md). For each in-strip common test the indicator change therefore equals $\Delta K=K_{i+1}-K_i$ by [TRANSPORT](TRANSPORT.md).

## Formal tests outside the strip

If one common test is strictly outside, the other is the actual input $p$ of the projected label $s$. Then $\tau>0,\ |p|\le\tau$. Indeed for $p+d>H$ we have $-\tau<p\le p_0\le\tau$, and the other case follows by reflection. We claim $\Delta K=0$. Otherwise [FOLD](FOLD.md) and TRANSPORT require

$$
                         |Z_{i+1}-Z_i|>d+46 .                \tag{2}
$$

For ordinary edges apply the boundary construction of FOLD with this very prefix $s$, in the orientation of case 1 there. It is the stipulated partner. Its pre-gap to either guide is at most $H+10<N-K_2-10$. Use the nearer boundary construction with error $e=\tau-|p|$, including a tie or zero error. The resulting shared test of prices at least 23 lies within 14 of a boundary, contradicting the required straddle.

For the two seams use the **other** boundary. If the outside point is $p+d$, take $-H$ leading to $z=-H+v$, against the auxiliary down step from $p$ with error $e=\tau-p\in[0,20)$. For $p-d$ outside take $H$ with error $e=\tau+p$ and reverse the final geometric inequalities. We will have a price of at least $22-e$ at this boundary for both targets unless a stronger test already excludes a count change. This price is used only for distance at the exit.

At the small seam reflect into the notation of case 3 of FOLD. Now $s=c-37$ is the actual large prefix, and the two targets are $c-\alpha,c+\beta$, giving $35\le D\le41$. In the argument of FOLD use required price $q=22-e$ in place of 23. **Omit the lower guide constraint** since $s<-f-e$ excludes the positive outer end directly. With $t=c-\alpha$ and $K_2=q-t+f+B$, the two upper-guide price margins before the error $e$ are

$$
        D-22-2f+e,\qquad 52+s+t-2B+e=15+\alpha-2f+e ,
$$

both above $e$. We have $K_2+e<28$, so the pre-gap bound is automatic. The center and lower-branch estimates use $D-2r-e\ge q,\ H-D-2-e\ge q$. In the persistent excessive-gap case $h\le N-d+e<96,\ s-B+\tau-e>-H+f$, and $s+K_2+\tau<H-f$. Thus the translated end is central as before. The last translated inequality $D-r-d\ge-H+q+f$ follows from $D\ge35>22+2+\tau$.

At the large seam orient each target positively and take the actual small prefix of signed offset $\pm\alpha$ or $\pm\beta$, so $33\le D\le41$. Use required price $q=29-e$ in FOLD. The upper threshold is negative. The two central and outer estimates follow from $D-4-e\ge q,\ H-D-2-e\ge q$. If the first lower-guide gap is too large, $K_1=t+A-f-q\le8+e<28$. The guide's own input lies within 28 of a boundary and has price at least 33. The other move from that input lands at modulus below $28+10=38$. For the other target the reflected test using the guide prefix with starting label of modulus below 2, zero error and required price 29 works there. Indeed $33\le D\le41$, the second threshold is negative, and the first gap is at most $H+38<N-8$. This shared test has prices at least 29 so cannot be straddled.

Finally in the upper-outside case the higher $Z$ is below $p+d-23$ by the common formal price. The lower $Z$ is above $-H+22-e$ by the opposite boundary trial. Their separation is less than

$$
          d+H+p-23-22+e=d+H+\tau-45<d+41 ,
$$

contradicting (2). The lower-outside case is reflected. This proves the claim. A test on the boundary is already usable directly.

## Changing representatives

Define

$$
        J_i=[Z_i>\ell_i]+[Z_i>\ell_i-d]+(\ell_i-L_i)/W .
$$

We prove $J_{i+1}-J_i=2(K_{i+1}-K_i)$ on the flat run. At the common formal pair both order indicators change by $\Delta K$, even for an outside point by the preceding result. For the endpoint whose own pair was not used we must change from the common to its own pair at fixed $Z$ without changing the corrected count.

Write $a\le b$ for the representatives $\ell$ of the two pairs in $[P,P+W]$, and $\delta$ for the modulus of their phase step. By GRID $\delta<28$. On a large seam the two prices at the fixed label exceed or equal 29 by the selected common comparison and the opposite comparison for its own partner. On an ordinary edge $\delta<20.1$ if both partners are on the original mesh. If one partner is an extended small offset below 4, the two actual targets are the same extreme, and both small partners have the opposite price 33 by the strip argument above. This includes the crossing to offset 4. Identical partners have identical phases. All other ordinary prices are at least 24.9.

If the representatives do not wrap, $b-a=\delta$. Neither sign can change since the sum of two test distances exceeds $\delta$. On a wrap $b-a=W-\delta$. The middle thresholds $a,b-d$ differ by at most $\max(2|\tau|,\delta)$, also below that sum. For the two outside thresholds we need $Z>a-d$ and $Z<b$. Since $a-d\le P+\delta-d\le-H+\delta$ and $b\ge P+W-\delta\ge H-\delta$, the strip and the price suffice except possibly at the small seam. The inequality $b\ge H-\delta$ uses $P\ge-|\tau|$.

### Exceptional wrap at the small seam

The fixed label is $c+\alpha$, and either extreme's projection might be the one at the offending threshold. Orient **that extreme** positively, reflecting if needed. Under reflection the representatives become $d-\ell$, swapping low and high. The oriented interval still has the stated bounds on $P$. Any failure requires $\delta>23$. In the positive extreme comparison the label separation is $37-\alpha$ and $E=4-\alpha$. For the reflected negative extreme comparison the separation is $37+\alpha$ and $E\le4$. In both cases $D\ge35$ and $D-4-E\ge29$. Hence by (1) failure requires $\tau>5$, and a prescribed down step or an actual tracked move would give price at least 29. Thus $W=d$, the projection used up and the actual step was down. Let $p$ denote its oriented pre-input. Its representative is $p+d$.

If this representative is $a$, then the post-point $a-u\le\tau+\delta<38$. It cannot be more than $N-33$ above the lower guide, since that would require a value above $H-33=43$. The prescribed move therefore gives the ordinary capped price of at least 29 after all. If the representative is $b$, the failure $Z>b$ implies $b<H-23$, hence $p<-\tau-23$.

The minor arc between the two large projections has length $\delta>23$. In the two-outer case the other arc exceeds $66$ by MARKS, impossible since $W<86$. In the central case let $q$ be the central track's pre-input. Its central suffix gives a price of at least $K_c=37-2r=33+2f$ against either extreme. Thus $g=|q-p|\in(K_c,N-K_c)$. If $q>p$ then $q$ goes down and is inward, so $|g-d|>K_c$ by this price. If $q<p$, we have $g\le H+p$, so $d-g\ge\tau-p>2\tau+23$. The projection lemma shows that the circular distance of these two projections exceeds $\min(K_c,2\tau+23)$. The central projection's distance from the other extreme exceeds $33-2f$ by the cap price $37-2f-4$ and the actual inward bridge. It lies on the complementary arc by MARKS. Hence

$$
        W>23+\min(66,56+2\tau-2f)>76+\tau=W ,
$$

where the second inequality uses $5<\tau<10,\ f<2$. This excludes both failures.

Thus on wrapping the ordinary indicator sum at $a$ exceeds the sum at $b$ by one, exactly canceled by the representative correction at $b$. This proves the asserted identity for $J$.

## Half-period contradiction

For the two ends $i,j=i+n$ put $C_i=J_iW+L_i=\ell_i+m_iW$, with $m_i\in\{0,1,2\}$ the ordinary indicator sum. Set $\delta=L_i-L_j>29$ by GRID, also $\delta<W$. At both ends the test distances exceed $g=25$, and we may use $g=29$ for $\tau\le0$. Write $\Delta=Z_j-Z_i$, with $|\Delta|>33$ by TRANSPORT.

If $\Delta<0$, then $C_i-C_j=2W+\delta$, so $m_i=2,m_j=0,\ \ell_i-\ell_j=\delta$. This implies $-\Delta>d+\delta+2g$, above $66+29+58=153$ when $\tau\le0$, and above $76+29+50=155$ otherwise. Both exceed 152.

If $\Delta>0$, then $C_i-C_j=\delta$, so $m_i\ge m_j$ and the difference cannot be two. A difference of one implies $\Delta<W-\delta-2g<7$ by the intervening thresholds. For equal counts 1 we get $\Delta<d-\delta-2g<7$. For equal counts 0 the bound is

$$
         \Delta<H+P+W-d-\delta-g\le H+10-\delta-g<32,
$$

and for equal counts 2 it is $\Delta<H-P-\delta-g\le H+10-\delta-g<32$. Every case contradicts separation above 33. ∎

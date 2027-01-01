# A real end offset and a half-period on one sheet

Use [MARKS](MARKS.md). Reflect all the tracks together if necessary to have $c\ge0$ *before* making the row projections. The arguments only used the free rule at strictly positive and strictly negative heights, which is unchanged by reflection. Use

$$
      Q=38,\quad L=37,\quad M=33,\quad B_{\rm sep}=29,\quad W\le106.
$$

Write $u_*=f-A,\ l=B-f$ for the type boundaries, with $A,B$ the two global deficits. Set

$$
       \alpha=u_*-c,\qquad \beta=4-\alpha.
$$

Thus $0\le\alpha<2,\ 2<\beta\le4,\ c-l<\beta$, since $u_*-l<4$. In particular $c+\alpha=f-A\ge0$, and $\beta-c=4-f+A>f$. At $\alpha=0$, $c=u_*$ and the common small track is central. Use it also at offset zero. Every occurrence of a repeated label uses the same path.

## A second list

Take $n=391$ and for $0\le i<n$, $a=i/10$, put

$$
   x_i=\max(\alpha,\min(L,a)),\qquad
   y_i=\max(\beta,\min(L,41-a)).
$$

Use first the labels $c+x_i$ in this order, then $c-y_i$ in this order, periodically. Each coordinate list contains the full mesh of tenths from 4 to 37 plus some smaller coordinates with spacing at most $1/10$. A fractional end offset need not be a tenth. The paired sums belong to $[37,41]$. Wherever $x_i<4$, $y_i=L$, and wherever $y_i<4$, $x_i=L$.

Write $X_j$ for the periodic projected heights on a row mark. In the notation of MARKS use real lifts $F(x)=F_x$ and $G(y)=G_{41-y}$ on the original mesh. Thus $G$ is a lift with a half-period subtracted. Take each additional $F(x)$ nearest $G(L)$, and each additional $G(y)$ nearest $F(L)$. With the sign $\sigma$ fixed by MARKS the phase is

$$
    V_i=F(x_i),\qquad V_{i+n}=G(y_i)+\sigma W/2,\qquad
    V_{j+2n}=V_j+\sigma W.
$$

The large seam is the edge $L\to-L$ in signed offsets, and the small seam is $-\beta\to\alpha$. Other edges are ordinary.

We prove the following strict step bounds, including all phases at the indicated marks.

| Edge | Positive entrance | Negative close exit |
|---|---:|---:|
| Ordinary | 44 | 28 |
| Large seam | 46 | 28 |
| Small seam | 48 | 28 |

At the positive entrance there are $n+1$ consecutive positions with constant $(V_j-X_j)/W$. The endpoints rise by more than 29. At the negative close exit every forward half-period drops by more than 29.

## Real cross estimates and spans

At two opposite offsets $x,y$, let $D=x+y$,

$$
        E=\max(0,x-33,y-33),\qquad m(x,y)=\min(D-4-E,74-D).
$$

By [CAPPED](CAPPED.md) this bounds both prices from below. For $m\ge0$ at least one actual move is inward, so the projection lemma gives

$$
         {\rm dist}\big(F(x)-G(y),W\mathbb Z\big)<W/2-m.
$$

In particular $m(x,L)=29+x$ for $0\le x\le4$, and $m(x,L)=37-x$ for $4\le x\le37$, with the reflected formulas for $m(L,y)$. This justifies the unique extensions. The original lifts already satisfy the same condition at 4.

On the old chain, steps in either half are below $W-66+.1\le40.1$. Below 4, comparison with the opposite extreme bounds the step by $W-58-x-x'$ or $W-58-y-y'$, including an edge to 4. For a nonconstant step the sum of the two offsets is at least .1, including at a clipped end. This gives the ordinary bound 44 when $W\le102$, and 47.9 for every mark. On a negative close exit $W<86$, giving the additional bound $20.1$ on the old mesh.

For the sharper entrance bound suppose $W=d>102$, and consider a step with both offsets at most 4, including a crossing to 4. If at least one circular separation from the opposite extreme exceeds 33, the step is below $W-33-29\le44$. Otherwise each pre-gap $g$ lies in $(33,119)$, yet $|g-d|\le33$. The bridge gives $|g-d|>29$ and $d+29>119$, so $29<d-g\le33$. Neither small input takes its inward move, since its suffix has price at least 33. By the common rule the opposite extreme must take an inward move toward **both**. Both small inputs therefore lie on the same side of it. Modulo $d$, their projections differ from its projection by the same sign times $d-g$. Their mutual circular distance is below 4, and the real step is below 47.9, less than half this period. Thus the real step too is below 4. This proves the uniform ordinary entrance bound.

**Real band.** We have $|F(x)-G(y)|<W/2-m(x,y)$ on

$$
                            22\le x+y\le56 .
$$

First use $28\le D\le50$, where $m\ge24$. The pairs are connected by steps in one coordinate. Indeed for each first coordinate the second lies in an interval, and successive such intervals share a mesh point in $[4,37]$. Each change is below 48, whereas changing the nearest translate requires more than 48. The defining pairs already have the desired translate.

For any tenth $a\in[8,33]$ compare with the opposite pivot $39-a$. Both lie in the uncapped range. The price is at least 35 and at the adjacent coordinate at least $34.9$, by the formula for $m$. Hence that step is below $W-70+.1\le36.1$. In the lower added strip increase the larger coordinate until reaching 28 in sum. In the upper added strip decrease the smaller coordinate until reaching 50 in sum. These moving coordinates stay in the stated interior range, moving by exact tenths even if the other offset is fractional. On the added strips the two adjacent prices sum to at least $18+18.1=36.1$. Changing translates is again impossible.

**Individual spans.** For coordinates $x<x'$ in either half with $D'=x'-x\le34$, the interval $[22-x,56-x']$ contains a tenth in $[4,37]$. In fact $x'$ is a tenth, since the only possible exceptional value is the least offset. The common opposite pivot and real band give span less than $W$.

For $D'>34$, write the proof for the positive half, reflecting all signs for the other one. Now $x<3,\ x'>34$. The chain

$$
           F(x),G(24),F(20),G(16),F(x')
$$

lies in the real band with successive prices at least $x+20,30,32,58-x'$, totaling $140-D'$. Thus the lift difference in modulus is less than $2W-140+D'\le W+D'-34$. But the circular separation exceeds $D'-34$. Indeed for the larger label $s=c+x'$,

$$
    34<D'\le k=s+A-f\le37,\quad s>f+3.
$$

Here the inequality $D'\le k$ uses $x\ge u_*-c$, or $y\ge c-l$ after reflection. Its tracked suffix gives pre-gap in $(D'-8,N-(D'-8))$. The legal and clamped inward-move proofs of MARKS apply with desired separation $D'-34\le3$, since $\lambda\le32$. In the translation subcase $s+A-\tau+e\le37+f+10+3<H-f$. This proves the circular separation, excluding a real span of $W$ or more.

## Large seam

Write $D_*=F(L)-G(L)$. By MARKS,

$$
      |D_*-\sigma W/2|<W-58,\qquad \sigma D_*>58-W/2\ge5.
$$

The absolute phase step at the large seam is the minor arc length $|D_*-\sigma W/2|$. This proves the close-exit bound and the entrance bound when $\tau\le28$.

Suppose $\tau>28$, so $W=d>104$. In the two-outer case the other arc exceeds 66. In the central case the small projection has circular distances above 29 to both extremes. If at least one exceeds 33 the minor arc is below $106-29-33=44$. Otherwise write $g$ for either pre-gap. We have $33<g<119$, hence $|g-d|\le33$ by the projection lemma, and $|g-d|>29$ by the actual bridge. Since $d+29>119$, both differences $d-g$ lie in $(29,33]$. An inward actual move by the central track would give price at least 33, which is impossible. Therefore both extremes are on the same side of the central input. Modulo $d$ both projections differ from its projection by the same sign times $d-g$. Their mutual circular distance is below 4.

## The stronger comparison at the small seam

For arbitrary near offsets $\alpha\le x\le4,\ \beta\le y\le4$ in the lists, at least one of the two same-type projected separations satisfies

$$
       {\rm dist}(F(L)-F(x),W\mathbb Z)>29-x,\qquad
       {\rm dist}(G(y)-G(L),W\mathbb Z)>29-y.                 \tag{1}
$$

Use $p,q,z,b$ for the pre-heights of the positive extreme, positive near, negative extreme and negative near, respectively. Use $m_+=29-x,\ m_-=29-y$. For the positive pair the actual pre-gap $g$ is in $(m_+,N-m_+)$ by the extreme suffix, since the label distance is $37-x$.

Suppose the first separation fails. Then $|g-d|\le m_+$. Prescribe the inward step at $p$, clamping an illegal landing to the adjacent boundary at cost $e\le d-g$ in that case. Follow the lower guide when legal and move inward otherwise. As in MARKS, with $K=37+c+A-f\ge33$, every subsequent gap exceeds $K-e$, and the bound $N-33+e$ once true persists. If true at the end, it gives upper error at most $f+4+e$. We have $s=37+c>f+e$, so no wrong outer end is possible. The splice price is at least $m_+-e$, while the other prefix reaches this suffix with mismatch $|g-d|-e$, a contradiction. Thus the first post-gap must exceed $N-33+e$, with the large continuation above the guide since this order persists to the end. This requires an up move from $p<q$, the lower guide moving down below $p$. The actual $p$ must go down by its control, and $q$ goes down too. We have $q-p\ge d-m_+$. Similarly failure on the negative side implies $b<z$, both going up, and $z-b\ge d-m_-$.

If both fail then $z\le p$ by the common rule. When $\tau>6$, $q-z\ge d-m_+$ and the actual inward down move of $q$ has price at least 33 against $z$. Hence $q-z>d+33$, giving $q-b>2d+33-m_->152$. When $\tau\le6$, a **legal** prescribed extreme move has upper error at most $f+4$ or $\tau+r$, by MARKS, so it gives price at least $37-x-\max(8,\tau+2)=m_+$, or $m_-$ after reflection. Both prescribed moves must therefore be illegal. This means $p>H-v_0,\ z<-H+u_0$, so $p-z>N-d$. Adding the near gaps gives $q-b>N+d-m_+-m_->N$ as $d>66$. This proves (1).

We will need more when the positive comparison fails. Then the projected cross separation between $q$ and $z$ exceeds 33. Their pre-gap lies in $(33,119)$. If $q>z$ use the actual down move at $q$, with full accuracy. If $z>q$, $z$ also goes down. If up at $q$ is legal, these two inward moves give a gap above 33 by [SEPARATION](SEPARATION.md) for arbitrary opposite prefixes, including its last lemma. Otherwise $q>H-v_0$. Failure would imply $z-q\ge d-33$, hence $z>H-33+u_0$. The upper guide of the negative extreme must lie **below** $z$, since its gap exceeds the full level $k\ge33$. The down move at $z$ then admits a fully accurate continuation. Indeed follow that guide when legal and move inward otherwise. The first reversal restores the bound $N-k$ since the old gap exceeds $k$, and without reversal the final gap is at most the guide deficit. Thus $|z-q-d|>33$, a contradiction.

For either controlled comparison in (1) the signed increment $F(L)-F(x)$ or $G(y)-G(L)$ has sign $\sigma$. After multiplication by $\sigma$ it exceeds

$$
        58-W/2-(W/2-29)\ge-19
$$

by the comparison with the opposite extreme. Its circular separation exceeds 25 and the individual span is below $W$. Consequently at positive entrance

$$
       F(x)-G(y)<-1,\qquad F(4)-G(4)<-5,
$$

using the opposite cross error at most $W/2-29\le24$ or $W/2-33\le20$ respectively.

At the small seam the phase step is $F(\alpha)-G(\beta)+\sigma W/2$. If the positive comparison is controlled, express this via $F(L)-F(\alpha)$ and $F(L)-G(\beta)$. Its modulus is below

$$
          W-(29-\alpha)-(29+\beta)\le W-58 .
$$

Indeed the signed first increment lies in $(29-\alpha,W-29+\alpha)$ after multiplying by $\sigma$, and the other error is below $W/2-29-\beta$. Otherwise use the negative controlled increment and the improved cross separation just proved, with real representatives already fixed in the band. This gives a bound $W-(29-\beta)-33\le W-58$. All announced step bounds follow.

## Sheet order at positive entrance

First prove $F(x)-G(y)<W/2$ whenever $D=x+y\le41.1$. Only $D<22$ remains by the real band.

* If $x,y\le19$, the comparisons with the two opposite extremes lie in the real band. Hence

$$
       F(x)-G(y)<W-m(x,L)-m(L,y)-D_* .
$$

The price sum is at least 47. In fact each small offset up to 4 gives at least 29, each larger one at least 18, and two larger offsets give $74-D>52$. When $D<5$ the sum exceeds 57. Otherwise the bound is $<W-52\le W/2+1$. A violation of the desired strict inequality would require a value above $W/2+1$ by the circular estimate with $m(x,y)=D-4\ge1$, impossible.
* If $y>19$, then $x<3$. Compare $G(4),G(y)$ via $F(30)$ at prices 30 and at least 22. Using $F(x)-G(4)<-1$ gives $F(x)-G(y)<W-53\le W/2$. For $x>19$, use $F(4)-G(y)<-1$ and compare via $G(30)$.

For $D\ge36.9$, we have $G(y)-F(x)<W/2$. Only $D>56$ needs proof. Both offsets exceed 19. The comparisons at the opposite offsets 4 are in the real band, with prices at least $\min(x,33),\min(y,33)$ totaling more than 52. Hence

$$
       G(y)-F(x)<W-52+F(4)-G(4)<W-57<W/2.
$$

The sheet $a_j=(V_j-X_j)/W$ is integral. We claim $a_j\ge a_i$ for $j-i\ge n-1$. For positions from opposite halves and no extra period, the first cross inequality applies when going forward from a positive label, since $x_i+y_{j-n}\le41.1$ on the base list. The second applies going forward from a negative label to the next positive half since the sum is then at least 36.9. These bounds follow by monotonicity of $x,y$ and their step bound .1. Thus the phase difference is positive and the projected heights lie in one interval of length $W$, as needed. An extra period compensates any reversed order, since the same-letter spans and a paired comparison give every cross difference in modulus below $3W/2$. For two positions within copies of the same half separated by at least one period in the phase formula, use the individual span bound.

The remaining cases are the first and last position of one half. A sheet decrease on the positive half would require $X_L-X_\alpha>W-19$, where subscripts here are offsets, by the lower bound on $F(L)-F(\alpha)$. This is impossible. If the extreme input is lower, projection can give it a rise of at most $d-m_+$, where $m_+=29-\alpha$. If it is higher, a failure of the full $m_+$ separation would require an up move from below, by the proof of (1). Thus any positive rise is below $W-m_+$. Negate and reverse to treat the negative half.

At an initial vertex entrance take $W=H$, $X_j=w+t_j$ on the base list with actual label $t_j$, periodic thereafter. Take $V_j=X_j$ on the positive half and $V_j=X_j+H$ on the negative half, extending by $V_{j+2n}=V_j+H$. The sheets are nondecreasing. The seam increments are $H-2L=2$ and $\alpha+\beta=4$. The paired rise is $D$ or $H-D$, both above 29.

Finally choose the first index $p$ with sheet at least 1, using $a_{j+2n}=a_j+1$. From $p+n-1$ onward all sheets are at least 1. The first sheet of at least 2 is at $p+2n$. Therefore the $n+1$ positions $p+n-1,\ldots,p+2n-1$ are on sheet 1. The paired real-band comparison at $37\le D\le41$ gives endpoint rise above 29. The same comparison on a negative close exit gives $V_i-V_{i+n}>29$ for every $i$. ∎

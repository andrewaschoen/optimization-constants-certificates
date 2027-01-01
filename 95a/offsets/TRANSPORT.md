# Transport across the block

The list of GRID has $2n$ positions (here $n=391$). By minimality the block is a concatenation of wide rows, each optionally followed by a single narrow row. Indeed a width below $Q+5=43$ requires both neighbors to have width above $3Q-5=109$, strictly above the marking range ending at 106. The artificial ends of the body are adjacent to the exceptional last row of width below 78, so a narrow row cannot meet them either. Thus both the first and last actual row of any nonempty block are wide. The empty block is allowed. Count the up-bit only on the leading wide row of each such piece.

Run ordinary forward greedy from each entrance projection $X_i$ through the block, ending at $Z_i$. Its initial body prefix is the original track through the entrance projection, or the empty prefix at the initial mark. These new paths need not preserve any reference control. Let $K_i$ count upward choices on wide block rows, i.e. those above $H+30$. Write $[a>b]$ for the strict order indicator. Ties in greedy walks can be resolved arbitrarily but consistently.

**Order identity.** Ordinary forward takes up below the row midpoint $m=(u-v)/2$, down above. Backward takes the original up move when its output exceeds $-m$, down below. Compare a forward path $X\to Z$ and a backward path $g\to y$. When their distances throughout exceed $h_*=Q-15=23$,

$$
             [Z>y]-[X>g]=K_F-K_G.
$$

On a small block row of width below $Q+5<2h_*$, no crossing can occur. On a wide row of width $d>N-2h_*$, if forward takes up and backward down, their signed differences before and after are $p-z-u,p-z+v$, where $p\le m,z\le-m$. The former is at most $(N-d)/2<h_*$ and the latter at least $-(N-d)/2>-h_*$, so order changes in the indicated direction. Negate for the other case. The same identity holds for two forward greedy paths if all gaps are also below $N-h_*$, since differing moves are inward and a failure to cross on a wide row would require initial gap greater than $d+h_*$.

For paired forward paths $i,i+n$ the gaps lie in $(M,N-M)$ throughout, with $M=Q-5$, by SEPARATION for arbitrary opposite prefixes. For a positive label below $f$ use its last lemma. Its offset is then below 2 and the opposite partner has offset 37, so the entire join can be charged on the negative side. The sums of the offsets lie in $[Q-1,Q+3]$. The upper bound starts strictly since $W\le106<N-M$, and propagates. Thus if $X_j>X_i$, $j=i+n$, we have

$$
              K_j-K_i=[Z_j>Z_i]-1 .
$$

For a shared test of prices $p,p'\ge h_*$, run backward greedy from its point $y$. All distances against the two respective forward paths exceed their indicated prices at every block vertex by splicing, even when the test uses different suffixes. Subtraction gives

$$
    [Z_j>y]-[Z_i>y]=K_j-K_i+[X_j>g]-[X_i>g].
$$

If $|X_j-X_i|\le p+p'$, the last difference vanishes. In particular on the single-sheet run of GRID, for adjacent positions, the paired or boundary tests of FOLD give this equality without the last difference. Indeed the entrance differences are below $44,46,48$ on ordinary, large-end and small-end edges respectively. These are covered by the price sums $46,46,50$. If the two counts differ, every such test point must be strictly between $Z_i,Z_j$. A boundary test is impossible since one endpoint would be too close. With the two tests separated by $d$, this gives

$$
               |Z_j-Z_i|>d+2Q-30 .
$$

Indeed use the two *outer* gaps from the endpoint on each side. This requires the joint price bound also for these two outer gaps. It holds because both tests merge at the very same point in FOLD, and hence the same price for each label applies at both inputs.

## Terminal exit

Define $C_i$ as 0, 1 or 2 according as $t_i+Z_i$ lies on the negative outer, central or positive outer branch, using $t_i$ for the actual label. Put

$$
   R_i=C_i+\pi_i-2K_i ,
$$

where $\pi$ increases by one only across the cut edge from $c+L$ to $c-L$, and by one per period. Thus $R_{i+2n}=R_i+1$. Use the entrance sheet $a_i$ of GRID.

On a noncut edge in any window of at most $\lceil n/2\rceil$ such consecutive edges, one has

$$
             R_{j+1}-R_j=-b(a_{j+1}-a_j)
$$

with the *same* $b\in\{1,2\}$ throughout that window. Here is the proof. The labels in it span at most 23.5. A window containing the small seam has at most 195 other edges, so the span is at most $19.5+\alpha+\beta=23.5$. All other such windows have span at most 19.6. Take the midrange $p$ of the labels and the common terminal tests $y=\pm R-p$, where $R=Q+1-f$ is the half-width of the distinguished last row. The tests lie in the strip since $|p|\le Q-1+f$. Their prices are at least

$$
                h-|t_i-p|\ge37-11.75=25.25
$$

by the reverse triangle inequality. At the terminal end the two order bits sum to $C_i$. Indeed both central and outer branches are separated from these tests, as $|t_i-p|\le11.75$, $r,f<2$ and $37<R<39$.

At the entrance, for either test its backward starting point is at distance greater than 25.25 from all the relevant heights. On same-sheet edges it cannot separate them. A sheet changes by at most one on an edge since the phase step is below 48 and the ordinary heights span at most $W$. A sheet increase has a downward physical jump and a sheet decrease has an upward jump. The low end lies in the bottom 48 units of the common projection interval and the high end in its top 48. All low ends give the same comparison bit against this particular backward start since $2(25.25)>48$. The same holds for all high ends. Thus for each of the two tests the coefficient is uniformly 0 or 1. If their sum vanishes and there is a jump we obtain the following contradictions.

For a jump within either sign, use a forward partner of the first label, which has opposite-type separation above $M-0.1$ from both by SEPARATION and the common forward rule. A positive label below $f$ again has opposite partner of offset 37 even after a one-step change. Its entrance point lies between the two heights because, on one side, both distances would have to belong to $(M-4.1,W-(M-4.1))$ by the cross projection estimates, an interval shorter than the physical jump. The zero coefficient implies that the two terminal bits separately change by $K_{j+1}-K_j$. One bit is fixed for that sign (including a positive label below $f$, by the minimum $A$), so $K$ is unchanged and the terminal branches coincide. The two final heights then differ by at most $Q+3$ since they are either both central or both on the same outer side. The partner cannot be between them at the end. This contradicts the forward order identity.

For a jump across the small seam, use the large forward path on the side of the good same-type comparison of GRID. If the two heights were on one side of the chosen large partner, the distances would belong to an interval of length $W-50\le56$, since the same-type comparison exceeds 25 and the cross comparison exceeds 29. The jump exceeds $W-48$ and also exceeds 58 by the sharper small-seam step $<W-58$ in GRID. Thus the large forward path again lies between the two entrance heights.

Zero coefficient requires either both small tracks central (count difference zero), or the negative track on the lower branch and the positive track on the upper branch (count difference one). In the central case both small suffixes have price at least $Q-5-4>h_*$ against the large label. The two central endpoints cannot straddle the large one. For the small positive label $t<f$, the exclusion of the wrong outer branch follows from $t\ge u$ and global minimality of $A$, also for this restarted track. In the outer case the large endpoint is separated from both extremes. If it has positive type, its distance from the lower outer small endpoint is less than $N-M$ by SEPARATION and propagation. If it has negative type use the upper outer one. Thus for the positive large endpoint $Y$, if outer, $Y<H-M+\beta-c+f$, and for the negative large endpoint if outer, $Y>-H+M-\alpha-c-f$. Such a large suffix against either small label has price at least $Q-9-2f>h_*$. Indeed adding either small target, the upper bound on the modulus is $H-M+\alpha+\beta+f=Q+9+f$. The lower bound $H-L-4-f$ follows from the large-label outer alternatives. Central large suffixes give the same conclusion. All these splice bounds propagate the forward upper bound from $W<N-h_*$. In the outer case the two terminal small points straddle the large one in increasing order. The forward identity then gives count difference 0 or 2, never 1. This finishes the nonzero-coefficient proof.

An initial vertex entrance has no noncut jumps and fits the same calculation.

On a same-sheet cut edge test at zero. The terminal price exceeds $Q-5$. The central and outer codes give $C_i=1+[Z_i>0]$ on the positive large end and $C_{i+1}=[Z_{i+1}>0]$ on the negative large end. Therefore $R_{i+1}-R_i\le1$.

Take the first high index $p$ from GRID. On the interval from $p-1$ to $p+n-1$ all sheets are 0 or 1 and the endpoint values are 0 and 1. Indeed the upper bound follows from the first occurrence of 2 and the lower bound from sheet monotonicity at distance $n-1$ applied to the preceding period (or the preceding flat run). The complementary interval of $n$ edges is flat on sheet 1. If the first interval avoids the cut, split it into windows of $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$ edges. In each the sheet has nonnegative net change, so the net change of $R$ across both is at most $-1$. Across the complementary interval it is at most 1. That contradicts the period gain of 1. Thus the complementary flat interval misses the cut and has $R$ constant.

Its endpoints $i,j=i+n$ are first a negative, then a positive label, since there is no cut. Therefore $C_j\ge C_i$. But $R_j=R_i$ gives $C_j-C_i=2([Z_j>Z_i]-1)$. Equality requires both central and $Z_j>Z_i$, impossible because their labels increase by at least $Q-1$. This excludes a terminal exit.

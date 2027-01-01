# A candidate upper bound of $189/152$ for ring loading

31 December 2026 · Proposed upper bound for review

**Proposed theorem.** For every finite list of real pairs $u_j,v_j\ge0$ satisfying $u_j+v_j\le1$, there are $z_j\in\{-u_j,v_j\}$ with

$$
      \max_{0\le k\le b}\left|2\sum_{j=1}^k z_j-\sum_{j=1}^b z_j\right|
          \le \frac{189}{152}.
$$

The exact gain over $56/45$ is $7/6840$. This is a self-audited analytic proof draft. No independent human or proof-assistant verification is claimed. Every decimal bound is exact.

The key choices are a moving center selected by endpoint deficits, a pair of real offsets adding to exactly 4, and a comparison of actual move directions when circular distances are small. The first choice permits arbitrary restarts of the positive paths even at offset zero. The second balances the simultaneous test inequalities at the other end of the block. The third controls the lifted steps without having to round either end offset.

## Proof and chapter map

The linked chapters here are parts of this proof. They do not depend on earlier drafts of the result.

### A strip and two endpoint guides

Use $Q=38,\ N=4Q=152,\ H=2Q=76,\ L=h=Q-1=37$. Assume failure. The empty word is immediate. [Normalization](NORMALIZATION.md) takes a shortest failure and scales its maximum width to $N$. It suffices to achieve cost $N+h$. Skew rotation preserves the complete discrepancy list up to signs and order. Any consecutive widths, including last and first, sum to more than $N$ by merging and then lifting equal signs.

The two-cut argument there supplies a presentation with last steps $-w\pm R$, $37<R<39$. Let $r=R-37,\ f=39-R$. A body path of label $t$ begins at $w+t$ and uses all rows preceding that last row. For a spliced trajectory in the strip $[-76,76]$ with body end $Y$, the total absolute mismatch must strictly exceed

$$
        \Phi(t+Y)=37-\big||t+Y|-R\big|
                 =\min(|t+Y|-r,76-f-|t+Y|).
$$

Such a lower bound, less any earlier mismatch costs, is called a price. At a join a single in-strip representative of the vertex suffices.

[The anchor](ANCHOR.md) chooses the two endpoint deficits $A,B$ separately over **all** strip paths with $|t|\le f$. They obey $A+B<2f$. A simultaneous history with up-bit nonincreasing in height admits a label $c\in[l,u_*]=[B-f,f-A]$ supporting one central path or two paths on opposite outer branches. [Short rows](SHORT.md) excludes $43\le d\le66$ by a connected chain of comparisons and substitutions of inward moves. Thus every width below 43 has both cyclic neighbors above 109 by the merge. The final width $2R<78$ cannot be such a neighbor.

### The marks and the block

[The capped history](CAPPED.md) rebuilds the paths at control cap $M=33$, with the same guides and a reselected center. Reflect first if necessary to take $c\ge0$. [Marks](MARKS.md) projects at widths $66<d\le106$ to an interval of length $W=76+|d-76|$. The two odd cycles of length 663 have common projected descent count 331 or 332, defining respectively a positive or negative mark. On entering a block from a positive mark, one actual count is at most 331. A negative mark with $d\ge86$ has both actual pre-counts at least 332. Both counts persist across all unmarked rows.

Add positive and negative marks at the initial and terminal vertices respectively. Choose a consecutive positive and negative mark. Thus we have a block, possibly empty, with positive entrance and either a terminal exit or a close exit $66<d<86$. Its actual rows are wide $d>106$ or isolated narrow $d<43$. A narrow row can only follow and precede a wide one.

### A clipped list of real offsets

Use

$$
       \alpha=f-A-c,\quad \beta=4-\alpha,\qquad
       x(a)=\max(\alpha,\min(37,a)),\quad
       y(a)=\max(\beta,\min(37,41-a)).
$$

Here $0\le\alpha<2,\ 2<\beta\le4,\ \beta>c-l$. Take $a=0,.1,\ldots,39$ in increasing order in each half. The labels are first $c+x(a)$, then $c-y(a)$. Repetitions are allowed, and $n=391$ is the half-length. Paired label distances lie in $[37,41]$. A positive path restarted at any such label $t$ still forbids the negative outer end. If $t<f$ this follows from $t\ge f-A$ and minimality of $A$, even for $t=0$. [Separation](SEPARATION.md) therefore gives paired distances above 33 at every vertex for arbitrary restarted prefixes.

[The lifted grid](GRID.md) compares the two halves on the real band $22\le x+y\le56$. Extreme same-half spans use four intermediate comparisons. For the two near-to-far comparisons at least one retains its full capped price. Simultaneous failure would put four actual inputs across a span greater than 152. At a positive entrance we obtain $n+1$ consecutive positions on one sheet with endpoint rise above 29. At a negative close exit the phase drops by more than 29 per half-period.

| Edge | Strict entrance step bound | Strict close-exit step bound | Minimum auxiliary price sum |
|---|---:|---:|---:|
| Within either half | 44 | 28 | 46 |
| Large seam from $37$ to $-37$ | 46 | 28 | 46 |
| Small seam from $-\beta$ to $\alpha$ | 48 | 28 | 50 |

### Tests and the two exits

[Auxiliary tests](FOLD.md) gives a shared test within 14 of a boundary or two shared tests exactly $d$ apart. Each price is at least 23. On an ordinary edge the larger offset's partner supplies the auxiliary label. At the small seam reflect to $c'=-c,\ B'=A$. Use $s=c'-37-\alpha=-37-f+B'$ with target separations 37 and 41. The two guide margins are at least $14-2f>10$. The same final suffix works for both labels and their two same-sign price arguments are 4 apart, proving the sum 50.

[Block transport](TRANSPORT.md) counts ups $K$ on wide rows with order threshold $h_*=23$, since $43<2h_*$ and $106=152-2h_*$. At the ends $i,j=i+n$ of the one-sheet run, with final heights $Z_i,Z_j$, one has

$$
           K_j-K_i=[Z_j>Z_i]-1,\qquad |Z_j-Z_i|>33.
$$

For the terminal exit, backward tests at $\pm R$ minus the label midrange on windows of at most 196 noncut edges have price at least 25.25. The corrected order count gains one per period. It forces constancy on a flat interval without the large seam, contradicting the paired identity.

[The close exit](ROW.md) tests against the two formal preimages of each partner's projection. An outside test forces zero count change by the auxiliary tests. For the small-seam wrap either extreme can be the offending projection. After orienting that extreme positively, the actual down move and the central price $33+2f$ exclude a sufficiently long complementary arc. The indicator sum corrected by the lift therefore changes by twice the up-count change.

A paired height decrease would require distance above 153 on the short side or above 155 on the long side. Both exceed 152. An increase would have to be below 32, contradicting separation above 33. Thus neither exit is possible.

There is no counterexample. Returning to unit maximum width gives $(152+37)/152=189/152$. Both exterior cuts appear as opposite centered heights, and the argument made no rationality, strict positivity or length assumption. ∎

## Provenance and status

The starting point is the [catalogue definition](https://github.com/teorth/optimizationproblems/blob/main/constants/95a.md). The two-reference method is due to [Jing Qian](https://hexagonmath.org/pdf/2612.09229v1), with the sharper deficit split from [G. Du's development](https://github.com/math-optimization-problems/c95a-ring-loading/tree/8610db3c8c32a38a1ad00a22a95eb5c9f30aacd1/upper-bound-lean). The winding and comparison argument builds on [Jiarui Xu](https://github.com/kryptonite309/ring-loading-249-200/tree/1afd7f6fb730e2bd20ca6e2954052c04d800def7), [Zichao Wei](https://github.com/exusiaiwei/ring-loading-lean/blob/ceac24b8befd28dd2019a4fe4f9f429fb7fc150b/notes/proof.md) and Du. The merging argument is included in the normalization chapter. The changes to the anchors, restart separation, mark transfer, grid and exit tests require independent review.

# A kagome bond comparison with time-dependent exterior joins

This proof uses the [reflected overlap](../overlap/PROOF.md), the [rectangle transport proof](../rectangles/PROOF.md) and the [eight-place input conventions for the Wu comparison](../wu/PROOF.md). We specify the change in the exterior law and the complete sign calculation here. We use the five-cell paths from [the fixed-rate comparison](../joins/PROOF.md) on the same 22-cell triangle. The new step factors out six simultaneous joins whose probabilities depend on the visible partition and the interpolation time. It retains all possible wirings beyond those paths. The paths are integrated after taking the derivative.

## 1. Direction of comparison

Use the parameters from the [table](README.md). Write $p=P/10^8$, $r=R/10^8$, $u=p+p^2-p^3$, $v=3p^2-2p^3$. For any symmetric three-port law write $U$ for a specified pair connection probability, $V$ for full connection. The empty, three pair-only and full masses are respectively $1-3U+2V$, $U-V$ for each pair, and $V$. We keep law $(u,v)$ on B and independently on A use
$$
 (U,V)=(1-t)(r^2,r^3)+t(u,v),\quad 0\le t\le1.
$$
The $t=0$ law is a star with three independent arms. Combining three incoming arms with each B triangle gives independent triangular hyperlattice generators of full-minus-empty probability $3r^2u-r^3v-1$. By the [labelled generator theorem](https://arxiv.org/pdf/1001.4674#page=15) as applied in the overlap proof, a positive sign gives percolation and a negative sign gives exponential decay. Put $\sigma=-1$ for an upper bound and $+1$ for a lower bound. The checker requires $\sigma(3r^2u-r^3v-1)<0$.

For a live singleton word let $j$ count the opposite-mark pairs. The derivative is $L=j(u-r^2)-\mathbf1_{j=2}(v-r^3)$ and is zero on dead states. The inner score is exactly that of the Wu comparison,
$$
 -\sigma L_{\{g\},S}L + L_{T,S}((v-r^3)c_t).
$$
Here $S$ is the 22-cell triangle, $g=(4,-2)$, $T=S\cap(S+(3,0))$ its 14-cell overlap, and $L_{V,S}$ integrates the ordinary independent cells in $S\setminus V$. The data are antisymmetric on reflection pairs on $T$, zero on fixed words. Each row gives three coefficients of the quadratic in Bernstein form with denominator $10^9$. We prove that after the exterior operations below the sum of the six images is positive on every required live word. The header's third column records the initial join numerator $3300$ for denominator $10000$.

## 2. Independent retention on one leg

An independent retention of probability $q$ at one specified port splits that port off as a singleton on failure. The required law before this operation has masses
$$
 1-U-2(U-V)/q,\quad U-V/q,\quad (U-V)/q,\quad (U-V)/q,\quad V/q,
$$
where the first pair-only mass is for the pair opposite the specified port. This follows by applying the retention to the five partitions. We take $q=V/U$ on A and $v/u$ on B at the twelve contacts of $S$. The opposite pair-only mass vanishes. For the four additional legs per side described below take $Q=82/100$. Both choices are valid. In fact $V\ge U^{3/2}$ by convexity and the endpoint inequalities $v^2>u^3$ and $r^3=(r^2)^{3/2}$. Hence $V(1+U)\ge2U^2$, as required for the first mass. The ratio $V/U$ is a weighted average of $r$ and $v/u$, both less than $Q$. Increasing the retention preserves feasibility. For these checks one can use $.52435\le p\le .52449$, $.8078\le r\le .8080$, $.655<u<.6555$, $.8185<v/u<.8193$, or substitute the rational inputs. The B law is the $t=1$ endpoint.

## 3. Three disjoint paths

In cyclic order with the starting point and orientation of the primary checker the twelve exterior sites are
```
(-4,2) (-2,4) (1,4) (4,4) (8,2) (10,-2) (10,-5) (10,-8)
(8,-10) (4,-8) (1,-5) (-2,-2)
```
The three isolated B sites are at 0,4,8. Between them there are three groups of consecutive A neighbours. Each group forms a five-cell path with two additional B sites. For example, in reverse order for positions 11,10,9 the path is
```
(-2,-2)  (-1,-4)  (1,-5)  (2,-7)  (4,-8).
```
The first, third and fifth cells touch the patch at ports called $a,c,b$. The remaining four outgoing legs, at the first, second, fourth and fifth cells, meet respectively
```
(-4,-1)  (-2,-5)  (1,-8)  (5,-10).
```
Call these legs $x,z,w,y$. Apply the extra retention $Q$ at the far end of each of these legs, adjoining the independent coin to the path. Rotation $(i,j)\mapsto(6-i-j,i-6)$ gives the other two groups. Directly from the lists, the 27 sites in these three groups (including the far ends) and the three isolated B neighbours give 30 distinct sites, all exterior to $S$. Use the construction only when this fixed neighbourhood fits in the rectangle.

After the three incoming retentions have been removed, the A cells on the path have just four states. Encode each by two bits for connection from its patch port to the two other legs. The bit array is
$$
 M=\frac1V\begin{pmatrix}
 V-2U^2+UV & (U-V)U\\
 (U-V)U   & UV
 \end{pmatrix}.
$$
The two B bridges have their ordinary independent law. Include all four $Q$ coins in computing the resulting partition of $a,c,b,x,z,w,y$.

## 4. Simultaneous joins with affine probabilities

Call an unmarked singleton *free*. On each side $(a,c,b)$ an end $j=a,b$ has index $i=0$ if free and $i=1$ otherwise. The side flag $e$ is one if $c$ is nonfree and touches neither $a$ nor $b$, zero otherwise. From the same initial exterior word compute all six indices $i+2e$. For each of the six ends join it to its middle independently with probability
$$
 p_{i+2e}(t) = \frac{330(1-t)+b_{i+2e}t}{1000},
 \qquad (b_0,b_1,b_2,b_3)=(288,316,316,347).
$$
Use the initial flags even if earlier joins have changed the partition. Apply the twelve retentions last. We show that the actual law is obtainable by these operations from a distribution of residual exteriors.

### The local law on seven terminals

Work first on the tree in Section 3, without marks, so a free contact means a singleton among all seven terminals. Use homogeneous variables $X=1-t$, $Y=t$ and put
$$
 d=1000(X+Y),\quad n_i=330X+b_iY,\quad N=\prod_{i=0}^3(d-n_i)^2.
$$
In the local array $M$ use the linear forms $U=r^2X+uY$, $V=r^3X+vY$ and replace the first $V$ in its top left numerator by $(X+Y)V$. Its denominator is $(X+Y)V$. Clearing the three such denominators gives masses $m_w$ of degree six on the 100 possible partitions $w$. All other denominators are positive constants and may also be cleared.

For each input partition $z$ write $A_{wz}$ for the sum of the four two-coin outcome weights leading to $w$, using $n_i$ on success and $d-n_i$ on failure, with the indices of $z$. This includes outcomes with redundant joins. We require masses $g_z$ of degree fourteen satisfying
$$
 \sum_z A_{wz}g_z=d^2 N m_w.
$$
Each column sums to $d^2$. Its diagonal is positive for $X,Y\ge0$, $X+Y>0$. A nonidentity transition strictly decreases the number of blocks. Consequently a solution is unique and sums to $N\sum_w m_w$. Dividing by this sum gives the desired probability law if the entries are nonnegative. Two separate integer computations check this.

* [direct.py](direct.py) builds the partitions literally by enumerating the $4^3 5^2$ cell choices and four outer coins. It processes them in decreasing block count, subtracts earlier contributions, divides by the diagonal by exact polynomial long division and requires zero remainder. It checks strict positivity of all fifteen coefficients of each $g_z$ and conservation of mass.
* [branch.py](branch.py) instead records two bits for the attachments of $x,y$ and the five possible partitions on each of $(a,c,z)$ and $(b,c,w)$. These two triples share only $c$. A label $0,1,2,3,4$ means respectively empty, the end with $c$, the end with the outer leg, $c$ with that leg, or full. The two attachment bits and labels determine the partition. The branch sums condition on the central two indicators in $M$.

Here are details of the second inversion in [ramp.py](ramp.py), called by [outer.py](outer.py). The simultaneous rule can be realized by two independent supplementary chances on an initially flagged side, followed by an ordinary chance $n_i/d$ at each end using only its own index $i=0,1$. The supplementary probability is $(n_{i+2}-n_i)/(d-n_i)$. The union has the desired probability. No join at the opposite end changes whether this end is a singleton unless it is already nonfree, in which case it stays nonfree. A join at the end itself makes the ordinary chance redundant.

To undo one ordinary chance, add $n_i/(d-n_i)$ times each source mass with distinct end and middle to itself and subtract that amount at its image. Every nonidentity image is fixed by this join. Undo both ordinary chances in reverse order. To undo both supplements on a flagged source of current mass $m$, let $l,r$ be their odds, each of the form $(n_{i+2}-n_i)/(d-n_{i+2})$. Set the source mass to $(1+l)(1+r)m$ and subtract $lm,rm,lrm$ at the corresponding left, right and double images. Those images are unflagged. This identity is valid also when some images coincide.

Starting with $N m_w$, the inverses thus leave integer homogeneous polynomials of degree fourteen. There are at most two denominator factors from the first two indices and at most two from the last two. At $(X,Y)=(j,1)$ for $j=0,\ldots,15$, the program uses exact division and checks the forward equation by enumeration of both coins with the original simultaneous flags. It recovers the coefficients by Newton differences, verifies a zero fifteenth difference and tests all fifteen coefficients for strict positivity. Homogeneity and the degree bound justify this interpolation.

### Exposing part of the local coins before conditioning

Draw the three residual path partitions independently. Glue to the rest of the exterior, including the far ends modified in Section 3, and project onto the twelve contacts and marks. The resulting flags need not equal the local flags. A local singleton among the three contacts remains an unmarked singleton after projection, since only the four other legs can attach to the rest. Two locally joined contacts stay joined. Consequently the initial visible rates never exceed the original local rates. The four numerators are nondecreasing in the two flags individually.

For an outstanding nonredundant pair, the visible rate can only decrease as we merge pairs. An end already nonfree stays so, and a free end cannot participate in any other pair. If a middle is already joined to an end, it stays joined. If free, it cannot cease being free except by joining one of its own ends. Hence a zero side flag cannot become one. A pair whose vertices have become equal remains redundant.

Start with the six original independent local chances conditional on the sampled partitions. At any round discard redundant pairs. If the outstanding chances $P$ equal the current visible rates $Q$ on every remaining pair, stop. Otherwise split each outstanding chance into the union of an independent preliminary coin with probability
$$
 (P-Q)/(1-Q)
$$
and a deferred coin of probability $Q$. Reveal just the preliminary coins, apply their joins, and update the outstanding rates to the deferred values. They dominate the new visible rates by the preceding monotonicity. Every round after which another split is needed has merged at least two blocks. Thus this procedure terminates. At termination the deferred coins are conditionally independent given the history, with precisely the rates prescribed by the final visible word. One can restore fresh redundant coins too. Merging the union of the successful pairs in any order gives the same partition. By conditioning at each split, this is exactly the original local law after gluing. The twelve independent retentions can now be applied.

Each join is between consecutive contacts. Marks already connected, or lost by projection, give zero contribution, since future operations cannot restore a live marked state. The residual word is planar and still noncrossing on merging the marks by the common outer face of the rectangle. This proof requires no independence of the projected sides or restriction on distant connections.

## 5. All exterior words over the interpolation

The operators on scores are applied in reverse sampling order. For detaching a contact $i$ write $D_i$ for evaluation on the detached word, assigning zero to dead states. For A use
$$
 \tfrac32\big(V I+(U-V)D_i\big).
$$
For B replace $U,V$ by $u,v$. This rescales the sign test by the positive scalar $(3U/2)^9(3u/2)^3$. Each operation has mass at most one. The inner score already has homogeneous degree nine. The nine variable retentions raise this to eighteen. The joins raise it to twenty-four.

[check.cpp](check.cpp) uses directed integer arithmetic at scale $2^{45}$ as in the [previous comparison](../adaptive/PROOF.md). It generates all live noncrossing partitions with the marks unordered. Up through the twelve detachments the score and its arithmetic are unchanged. All mass coefficients are nonnegative. When multiplying a lower score by an enclosed mass one uses the lower mass endpoint for nonnegative scores and the upper one for negative scores. After summation one rounds down. Rows fixed by detachment are processed last, in descending degree like the other rows.

For each cofacial word first sum the scores over all six images **with multiplicity**. The join law commutes with this sum, since the group permutes sides and optionally interchanges ends, leaving the flags equivariant. Therefore the summed table can be indexed by orbit. On a representative enumerate the 64 subsets of the six joins. For each subset form the product of the six linear success or failure numerators using the original word, and add its convolution with the summed row on the merged word. If the marks have joined use zero. Every other output must have a cofacial table entry. As a check the weights including the killed subsets sum to $1000^6(X+Y)^6$. Divide by $1000^6$ and by the stabilizer size of the **input** word, rounding down. This gives a lower bound for the sum over distinct images. The program reports each minimum also after division by $2^{45}\binom{24}{j}$ and multiplication by $10^{12}$, rounded down.

The original gluing and detachment bounds still apply. Each summed entry is checked to have magnitude below $2^{60}$. For a fixed output coefficient, even the sum of absolute values of all terms of the convolution is bounded by $2^{60}\,64\,1000^6<2^{127}$, by evaluating the total nonnegative weight at $(1,1)$. This also leaves room for the division adjustment. All weight products and score sums use signed 128-bit arithmetic. The strict signs are required for all twenty-five coefficients on each of 328,066 orbits, representing 1,961,256 live words. This check and the local law check are both necessary.

[replay.cpp](replay.cpp) uses the different enumeration and normalized recurrence of the [overlap replay](../overlap/Replay.md) at scale $R_0=10^{13}$. It interleaves the detachments when each port first becomes permanent. It sums the six images without dividing out stabilizers and uses six separately generated merge maps. For each representative it recurses through the maps in reverse order, keeping all flags fixed on that input. Each linear factor raising degree to $d$ mixes the two endpoint operations on indices $j,j-1$ with respective weights $(d-j)/d,j/d$. This is normalized Bernstein multiplication. Each single image score divided by $v-r^3$ has magnitude at most two as in the previous replay. Two truncated masses multiplied by $3/2$ and final truncation cost at most $7/R_0$ per detachment on such a score. Each join after summing the six images loses at most $1/R_0$ since its two endpoint probabilities are exact and the mixture is a contraction. The error allowance follows from
$$
 [6(2+15\cdot71+12\cdot7)+6]/R_0 <20000/R_0.
$$
The join numerator has magnitude at most $24\cdot1000\cdot12 R_0<2^{62}$, within signed 64 bits. Finally [spots.py](spots.py) tests the two endpoint minimizing orbits by propagating unrounded integer masses inwards, with all 64 outcomes on each initial word.

## 6. Infinite-volume conclusion

Take $s=t$ for a lower certificate and $s=1-t$ for an upper one. In either case the first term of the score is the negative of a derivative contribution in the direction of increasing $s$. At fixed time the disintegration restores the law after integrating the extra coins. It is applied to the already differentiated expectation. In particular neither $V/U$ nor the correction weights are differentiated.

For each interior placement the six images use the same residual exterior. Integrate the sign inequalities and sum over placements as in the rectangle proof. The correction terms then cancel in pairs related by reflection, in the original law, without requiring a symmetric distribution of the exterior. Enlarge the fixed boundary strip to accommodate all the extra sites in Section 3. This leaves only $O(n)$ uncancelled terms in a rectangle of scale $n$. The exceptional supports are still individual cells or the original connected overlaps. Both the fully joined and discrete prescriptions there have probabilities bounded below in the original law uniformly over time. Thus the nested-rectangle comparison, with $P^+,P^-$ the easier and harder crossing probabilities, gives
$$
 dP/ds\le C n(P^+-P^-).
$$
The [exponential weighting and iteration](../rectangles/PROOF.md) transports exponential decay over the entire unit time interval. Nothing in the boundary estimate uses positivity of every individual mass of a modified law.

For a lower bound start with exponential decay at the star and conclude exponential decay on kagome. For an upper bound, if the kagome parameter were subcritical then [sharpness](https://arxiv.org/abs/1502.03050) would give exponential decay there and hence at the percolating star, a contradiction. The conclusions are strict since the generator signs, the nonzero probability inequalities, the fifteen coefficient inequalities on the paths and all twenty-five orbit coefficient inequalities persist under a small change of $p$ toward the inside of the claimed interval. The zero opposite-pair mass is identically zero by the choice $q=V/U$. The continuity argument uses the exact expressions behind the directed checks.

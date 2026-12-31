# A kagome bond comparison with joins conditioned on the visible partition

This proof uses the [reflected overlap](../overlap/PROOF.md), the [rectangle transport proof](../rectangles/PROOF.md) and the [eight-place input conventions for the Wu comparison](../wu/PROOF.md). We specify the change in the exterior law and the complete sign calculation here. We use the five-cell paths from [the fixed-rate comparison](../joins/PROOF.md) on the same 22-cell triangle. The new step factors out two successive layers of joins whose probabilities depend on the visible partition. It retains all possible wirings beyond those paths. The paths are integrated after taking the derivative.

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
Here $S$ is the 22-cell triangle, $g=(4,-2)$, $T=S\cap(S+(3,0))$ its 14-cell overlap, and $L_{V,S}$ integrates the ordinary independent cells in $S\setminus V$. The data are antisymmetric on reflection pairs on $T$, zero on fixed words. Each row gives three coefficients of the quadratic in Bernstein form with denominator $10^9$. We prove that after the exterior operations below the sum of the six images is positive on every required live word. The header's third column is now the numerator of the **free end probability** $2875/10000$.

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

## 4. A rule for joins that depends on the exterior partition

For any live residual word call a contact *free* if it is an unmarked singleton. For the three contacts $(a,c,b)$ on each side, call the side *eligible* if $c$ is not free and it touches neither $a$ nor $b$. The following operations act on the residual exterior before applying the twelve retentions.

1. Record eligibility on all three sides. On each eligible side independently join $a$ to $c$ and $b$ to $c$, each with probability $t_0=11/400$. Use the flags recorded before **any** of these joins, even when the three sides are wired together.
2. For every end $a$ or $b$ join it to its middle $c$ with probability $2875/10000$ if that end is free and $3160/10000$ otherwise. The rate depends only on the end. The six coins are independent conditional on the current partition.
3. Apply the twelve independent retentions of Section 2.

We prove that, on an appropriate distribution of residual exteriors, these operations recover the original law on the contacts. In particular the probabilities in this rule do not depend on the interpolation time except in step 3.

### Local inversion

Use the same rules on the seven-terminal tree, with no marks, so free means a singleton among all seven terminals. Each end in step 2 appears in just its own pair. No other join can make a singleton end nontrivial, and an end that is already nontrivial remains so. Thus the step 2 operations commute. Their triangular inverses act as follows. For an unjoined state of mass $m$ and rate $D$ leave mass $m/(1-D)$ at that state and subtract $Dm/(1-D)$ at its joined image. Add these contributions linearly, retaining all initial masses at states already joined. Applying the random join recovers the input, since its images are fixed.

After undoing step 2 write $z(w)$ for the resulting masses. For each eligible $w$ replace $z(w)$ by $z(w)/(1-t_0)^2$. Subtract $t_0 z(w)/(1-t_0)$ from each of the two single-join images and $t_0^2 z(w)/(1-t_0)^2$ from the double-join image. Keep the old masses at ineligible states before adding the subtractions. All images are ineligible. Multiplication by the probabilities of the four outcomes now recovers $z$ exactly. Both inversions preserve total mass.

The local distribution before step 1 is nonnegative by two finite integer tests. Make $U,V$ linear homogeneous forms in $X=1-t,Y=t$ and replace the first $V$ in the upper left numerator of $M$ by $(X+Y)V$. The common denominator is $(X+Y)V$. Clearing it on all three A sites gives homogeneous degree six. The remaining denominators are positive constants. The tests require strictly positive coefficients at all seven indices in every one of the 100 states, both after the end inversion and after the extra inversion.

* [branch.py](branch.py) and [outer.py](outer.py) record the $x,y$ attachments and two partitions on $(a,c,z)$ and $(b,c,w)$. A branch state is empty, the pair of the end with $c$, the pair of the end with the outside leg, the pair of $c$ with that leg, or full, labelled $0,1,2,3,4$ respectively. Gluing at the single vertex $c$ recovers the partition, and restriction recovers the branch states. The outer $x,y$ legs cannot connect anywhere without first attaching to their respective ends. The $2^2 5^2=100$ combinations are therefore distinct and exhaustive, and they are planar. Conditional on the two central bits, sum the two sides separately and then average over the central pair jointly. Seven exact samples at $(k,1)$ for $0\le k\le6$ suffice for the power coefficients by integer finite differences. For an unmerged end the higher rate applies exactly when its outside attachment bit is set or the branch has label 2. A side is eligible precisely when neither label is 1 or 4 and at least one is 3.
* [direct.py](direct.py) instead enumerates the $4^3 5^2$ local cell tuples and the four independent outer coins and combines equal labelled partitions by polynomial convolution. It inverts on the actual partitions, then reconstructs the original distribution, testing equality coefficient by coefficient after clearing denominators.

### Gluing and revealing the coins

Independently sample the three resulting residual paths and the rest of the exterior, with the far ends modified as in Section 3. Keep all identifications and terminal tokens, even before projecting to the twelve contacts. We must justify using the **visible** tests of steps 1 and 2 instead of the three local tests. A locally attached leg can disappear from view at projection. Also a merge elsewhere may make a middle touch an end.

For every end let $D,d$ be its local and visible step 2 rates on the initial partitions. A locally singleton end is still an unmarked singleton on projection, because all attachments to the outside use $x,z,w,y$. Thus $d\le D$. Before revealing any step 1 coins, independently perform a preliminary join on each end with probability
$$
 (D-d)/(1-d).
$$
Together with a fresh coin of probability $d$ its union has probability $D$. This splitting can be done before the step 1 coins. Indeed under either the local or the visible test, the status of an end cannot change except by joining this same end to its middle. In that case the later end coin is redundant. Consequently using the initial local rate instead of an updated local rate, and using the updated visible rate instead of the initial visible rate for the fresh coin, have no effect on the final partition. This argument couples coins with independent uniform variables.

Reserve the two step 1 coins for each side eligible on its **initial local** partition. A locally ineligible side cannot become visibly eligible. A middle already attached to an end stays attached. A locally singleton middle remains free unless one of its own joins makes it touch an end. Now choose any pending side that is currently visibly ineligible, reveal both its reserved coins, make the indicated joins and remove it from the pending set. Repeat until no such side remains. Every processed side stays ineligible by the same argument. In particular a free middle is disjoint from all operations on other sides. The process takes at most three reveals. It handles the possibility that a reveal changes eligibility on another side.

At this point the pending sides are exactly the visibly eligible ones. Conditional on the full history their reserved coins and all fresh step 2 uniforms are still independent with their original laws. Perform steps 1, 2 and 3 as stated above on this new residual exterior. To see equality of laws, keep the initial local rates throughout the coupling whenever a join has already become redundant. The union of the two end coins then realizes each original local end coin, and all initially reserved middle coins are eventually used. Merging a fixed collection of pairs is independent of order. This gives the same final partition as applying the three local forward maps and gluing. No preliminary join remains to be inserted between the two visible stages.

All merges are between consecutive contacts, preserving planarity. A detachment keeps the other members of its old block connected. Coincidence of the marks or loss of the last occurrence of a mark is absorbing for the score. A live residual word must be noncrossing even on merging its two marks, since the rectangle ends can be joined in the outer face. We impose no other restrictions on external wirings.

## 5. Certifying all words for the entire interpolation

The score operators act in the reverse of the sampling order. First detach, then average over the end joins, then the extra middle joins. Write $D_i$ for evaluation with contact $i$ detached, and $J_i^*$ for evaluation with $i,i+1$ joined. In either case give dead words score zero. Instead of the normalized retention operation on an A exterior contact we apply
$$
 \tfrac32\big(V I+(U-V)D_i\big).
$$
For B use $u,v$ in place of $U,V$. This multiplies the entire test by the strictly positive scalar $(3U/2)^9(3u/2)^3$. Each operation has mass at most one. The end joins apply $(1-d)I+dJ_i^*$ with $d$ read from each source word. The preceding middle stage in sampling order is applied last to scores. On each input word take the simultaneous product mixture over the joins at all eligible sides. It is essential to use the same input word to determine all the eligibility flags. The families of operations are invariant under the patch symmetries. The inner score has homogeneous degree nine, since only the A fillings vary, and the nine new variable factors raise the degree to eighteen.

[check.cpp](check.cpp) uses the directed integer arithmetic of the overlap proof at scale $2^{45}$. It enumerates all live noncrossing words with the two marks unordered. Before the joins the coefficients for retaining and splitting are enclosed between consecutive integer multiples of the scale unit, using the exact mass denominator $10^{24}$. For each output coefficient take the sum of products of the lower scores with the lower mass endpoint for a nonnegative score and the upper endpoint for a negative score, rounding down. This is valid because all exact masses are nonnegative. Rows mapping to themselves by a detachment must be scaled too. Update those rows last so that every other row still reads their previous values. Update each row in descending degree. The end joins use exact denominator $10^4$, with floor after summing. For a nonfixed row the source row is fixed under that same join, so in-place evaluation is exact up to this directed rounding.

For the middle stage order words by decreasing block count, including both marks. The maximum canonical label is one less than this count. For each word enumerate all subsets of the $m\le6$ eligible edges, with integer weights $11^j389^{m-j}$ for subsets of size $j$. Divide the weighted sum by $400^m$, rounding down. A surviving output is either the input word itself or a word with strictly fewer blocks, so all contributing rows are still unmodified. The total magnitude before division is bounded by $400^6\cdot 2^{60}<2^{112}$.

The original gluing arithmetic is unchanged. Each of the new coefficient sums has at most four products of a stored score of magnitude below $2^{60}$ with a mass of magnitude at most $2^{45}+1$. The conversion numerator $3V\cdot 2^{45}$ in integer mass units is less than $3\cdot10^{24}\cdot 2^{45}<2^{127}$. The joins, sums of up to six images, and printing of normalized floors use signed 128-bit arithmetic with the same score checks. The normalized floor at index $k$ divides the orbit sum by $2^{45}\binom{18}{k}$ before scaling by $10^{12}$ and flooring. All nineteen lower bounds are strictly positive for the listed inputs, on all 328,066 required orbits. Using each distinct image once only divides out a common stabilizer multiplicity. The [exterior check](outer.py) and this check are both necessary.

[replay.cpp](replay.cpp) uses a different enumeration and the normalized recurrence of the [overlap replay](../overlap/Replay.md), at scale $R_0=10^{13}$. It interleaves detachments when a port first becomes permanent, hence before any further interior gluing away from that port. A split on such a leaf commutes with all those gluings. It applies the end joins in reverse index order using separate buffers. For the simultaneous stage it builds six labelled merge maps and expands the selected maps in reverse order into a fresh output table with integer weights. It tests all six images with multiplicity. At a variable detachment raising degree to $d$, mix the two endpoint operations on indices $k,k-1$ with weights $(d-k)/d,k/d$. This is normalized Bernstein multiplication by a linear form. The absolute score divided by $v-r^3$ stays at most two as in the overlap replay. Two truncated mass entries multiplied by $3/2$ introduce at most $6/R_0$ error per step on this score. The final truncation gives another $1/R_0$. Each of the six end updates and the single simultaneous update loses at most $1/R_0$. Consequently the six-image error is at most
$$
 6(2+15\cdot71+12\cdot7+7)/R_0 <20000/R_0.
$$
The replay requires more than this. The degree factors are at most 18 and each transfer numerator fits in a signed 128-bit integer. The two-term join numerator has magnitude at most $2\cdot10^4 R_0$, within signed 64 bits. The simultaneous weights sum to at most $400^6$ after killing, and $2 R_0\cdot400^6<2^{97}$. Finally [spots.py](spots.py) propagates unrounded integer masses **inwards** from the two endpoint minimizing orbits, for a third check with a different recurrence.

## 6. Infinite-volume conclusion

Take $s=t$ for a lower certificate and $s=1-t$ for an upper one. In either case the first term of the score is the negative of a derivative contribution in the direction of increasing $s$. At fixed time the disintegration restores the law after integrating the extra coins. It is applied to the already differentiated expectation. In particular neither $V/U$ nor the correction weights are differentiated.

For each interior placement the six images use the same residual exterior. Integrate the sign inequalities and sum over placements as in the rectangle proof. The correction terms then cancel in pairs related by reflection, in the original law, without requiring a symmetric distribution of the exterior. Enlarge the fixed boundary strip to accommodate all the extra sites in Section 3. This leaves only $O(n)$ uncancelled terms in a rectangle of scale $n$. The exceptional supports are still individual cells or the original connected overlaps. Both the fully joined and discrete prescriptions there have probabilities bounded below in the original law uniformly over time. Thus the nested-rectangle comparison, with $P^+,P^-$ the easier and harder crossing probabilities, gives
$$
 dP/ds\le C n(P^+-P^-).
$$
The [exponential weighting and iteration](../rectangles/PROOF.md) transports exponential decay over the entire unit time interval. Nothing in the boundary estimate uses positivity of every individual mass of a modified law.

For a lower bound start with exponential decay at the star and conclude exponential decay on kagome. For an upper bound, if the kagome parameter were subcritical then [sharpness](https://arxiv.org/abs/1502.03050) would give exponential decay there and hence at the percolating star, a contradiction. The conclusions are strict since the generator signs, the nonzero probability inequalities, the seven coefficient inequalities on the paths and all nineteen orbit coefficient inequalities persist under a small change of $p$ toward the inside of the claimed interval. The zero opposite-pair mass is identically zero by the choice $q=V/U$. The continuity argument uses the exact expressions behind the directed checks.

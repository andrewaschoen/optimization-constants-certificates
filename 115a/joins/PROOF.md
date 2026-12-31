# A comparison using six random joins on the kagome patch boundary

This proof uses the [reflected overlap](../overlap/PROOF.md), the [rectangle transport proof](../rectangles/PROOF.md) and the [eight-place input conventions for the Wu comparison](../wu/PROOF.md). We specify the change in the exterior law and the complete sign calculation here. The new step uses a five-cell path along each side of the same 22-cell triangle. It retains all possible wirings beyond those paths. The paths are integrated after taking the derivative.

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
Here $S$ is the 22-cell triangle, $g=(4,-2)$, $T=S\cap(S+(3,0))$ its 14-cell overlap, and $L_{V,S}$ integrates the ordinary independent cells in $S\setminus V$. The data are antisymmetric on reflection pairs on $T$, zero on fixed words. Each row gives three coefficients of the quadratic in Bernstein form with denominator $10^9$. We prove that after the exterior operations below the sum of the six images is positive on every required live word. The header's third column is now the numerator of the **join probability** $\eta=2600/10000$.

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

## 4. Extracting two joins from this seven-port law

Let $J_1$ merge $a,c$ and $J_2$ merge $c,b$, acting on distributions. They commute and are idempotent. For the path distribution $\mu$ just computed, form
$$
 \nu=\frac{(I-\eta J_1)(I-\eta J_2)\mu}{(1-\eta)^2}.
$$
This has total mass one. Nonnegativity of each entry is the only further condition to make it a distribution. Applying two independent joins with probability $\eta$ to $\nu$ then returns $\mu$ exactly.

Here is the finite polynomial test for nonnegativity. Make $U,V$ linear homogeneous forms in $X=1-t,Y=t$ and replace the first $V$ in the upper left entry of the numerator of $M$ by $(X+Y)V$. The common denominator is $(X+Y)V$. In the law of the path, clearing the three such denominators leaves homogeneous polynomials of degree six. All other probability denominators are fixed positive integers. The test requires strict positivity of all seven coefficients of the inverse on each of 100 possible states. There is no test at finitely many times in place of a polynomial sign.

* [direct.py](direct.py) enumerates the $4^3 5^2=1600$ cell tuples, applies the four coins and combines identical partitions. It computes both joins and their composition on these labelled partitions and checks the displayed inverse by polynomial convolution. It also locates a larger feasible join probability on the grid. Feasibility at a larger value implies feasibility at a smaller value by adding an independent join to the residual. The exact choice in the header is checked directly by the other implementation.
* [branch.py](branch.py) with [outer.py](outer.py) records the $x$ and $y$ attachment bits and the five possible partitions of each of $(a,c,z)$ and $(b,c,w)$. Gluing those partitions at the single common port $c$ and appending the two bits is injective, since restriction recovers the two partitions and each outside bit. It is exhaustive because $x$ cannot reach any further port without being joined to $a$, and likewise for $y,b$. Conditional on the two central bits the two sides are independent. The code sums over the two end bits of each side before averaging over the central pair **jointly**. It obtains the coefficients by integer finite differences at $(X,Y)=(k,1)$ for $0\le k\le6$, converting the Newton basis to powers. On each branch the inverse of a random join divides the three nonfixed masses by $1-\eta$ and subtracts $\eta/(1-\eta)$ times the incoming nonfixed masses from the two fixed masses. This is the displayed operator. All 100 states are planar, by the same two-branch construction.

Thus one may sample a residual exterior with three independent path laws $\nu$ and the modified far ends, activate the six independent joins at positions $(j,j+1)$ for $j=1,2,5,6,9,10$, then apply the twelve retentions at the patch. This restores the original exterior distribution on the patch contacts. Joining adjacent contacts is planar. In applying a split to an exterior word the rest of its old block stays connected, exactly as it would when detaching a terminal leaf. Loss of the last contact of a mark or a join of the marks is absorbing for the score. A residual exterior already dead cannot contribute. Any live residual word must remain noncrossing on merging its two marks because the rectangle ends can be joined in the outer face. No other external wiring restrictions are used.

## 5. Certifying all words for the entire interpolation

The score operators act in the reverse of the sampling order. First detach, then average over the joins. Write $D_i$ for evaluation with contact $i$ detached, and $J_i^*$ for evaluation with $i,i+1$ joined. In either case give dead words score zero. Instead of the normalized retention operation on an A exterior contact we apply
$$
 \tfrac32\big(V I+(U-V)D_i\big).
$$
For B use $u,v$ in place of $U,V$. This multiplies the entire test by the strictly positive scalar $(3U/2)^9(3u/2)^3$. Each operation has mass at most one. The additional join steps apply $(1-\eta)I+\eta J_i^*$ for the six indicated positions. The families of operations are invariant under the patch symmetries. The inner score has homogeneous degree nine, since only the A fillings vary, and the nine new variable factors raise the degree to eighteen.

[check.cpp](check.cpp) uses the directed integer arithmetic of the overlap proof at scale $2^{45}$. It enumerates all live noncrossing words with the two marks unordered. Before the joins the coefficients for retaining and splitting are enclosed between consecutive integer multiples of the scale unit, using the exact mass denominator $10^{24}$. For each output coefficient take the sum of products of the lower scores with the lower mass endpoint for a nonnegative score and the upper endpoint for a negative score, rounding down. This is valid because all exact masses are nonnegative. Rows mapping to themselves by a detachment must be scaled too. Update those rows last so that every other row still reads their previous values. Update each row in descending degree. The joins use exact denominator $10^4$, with floor after summing. For a nonfixed row the source row is fixed under that same join, so in-place evaluation is exact up to this directed rounding.

The original gluing arithmetic is unchanged. Each of the new coefficient sums has at most four products of a stored score of magnitude below $2^{60}$ with a mass of magnitude at most $2^{45}+1$. The conversion numerator $3V\cdot 2^{45}$ in integer mass units is less than $3\cdot10^{24}\cdot 2^{45}<2^{127}$. The joins, sums of up to six images, and printing of normalized floors use signed 128-bit arithmetic with the same score checks. The normalized floor at index $k$ divides the orbit sum by $2^{45}\binom{18}{k}$ before scaling by $10^{12}$ and flooring. All nineteen lower bounds are strictly positive for the listed inputs, on all 328,066 required orbits. Using each distinct image once only divides out a common stabilizer multiplicity. The [exterior check](outer.py) and this check are both necessary.

[replay.cpp](replay.cpp) uses a different enumeration and the normalized recurrence of the [overlap replay](../overlap/Replay.md), at scale $R_0=10^{13}$. It interleaves detachments when a port first becomes permanent, hence before any further interior gluing away from that port. A split on such a leaf commutes with all those gluings. It applies the joins in reverse index order using separate buffers and tests all six images with multiplicity. At a variable detachment raising degree to $d$, mix the two endpoint operations on indices $k,k-1$ with weights $(d-k)/d,k/d$. This is normalized Bernstein multiplication by a linear form. The absolute score divided by $v-r^3$ stays at most two as in the overlap replay. Two truncated mass entries multiplied by $3/2$ introduce at most $6/R_0$ error per step on this score. The final truncation gives another $1/R_0$. The join update loses at most $1/R_0$. Consequently the six-image error is at most
$$
 6(2+15\cdot71+12\cdot7+6)/R_0 <20000/R_0.
$$
The replay requires more than this. The degree factors are at most 18 and each transfer numerator fits in a signed 128-bit integer. The two-term join numerator has magnitude at most $2\cdot10^4 R_0$, within signed 64 bits. Finally [spots.py](spots.py) propagates unrounded integer masses **inwards** from the two endpoint minimizing orbits, for a third check with a different recurrence.

## 6. Infinite-volume conclusion

Take $s=t$ for a lower certificate and $s=1-t$ for an upper one. In either case the first term of the score is the negative of a derivative contribution in the direction of increasing $s$. At fixed time the disintegration restores the law after integrating the extra coins. It is applied to the already differentiated expectation. In particular neither $V/U$ nor the correction weights are differentiated.

For each interior placement the six images use the same residual exterior. Integrate the sign inequalities and sum over placements as in the rectangle proof. The correction terms then cancel in pairs related by reflection, in the original law, without requiring a symmetric distribution of the exterior. Enlarge the fixed boundary strip to accommodate all the extra sites in Section 3. This leaves only $O(n)$ uncancelled terms in a rectangle of scale $n$. The exceptional supports are still individual cells or the original connected overlaps. Both the fully joined and discrete prescriptions there have probabilities bounded below in the original law uniformly over time. Thus the nested-rectangle comparison, with $P^+,P^-$ the easier and harder crossing probabilities, gives
$$
 dP/ds\le C n(P^+-P^-).
$$
The [exponential weighting and iteration](../rectangles/PROOF.md) transports exponential decay over the entire unit time interval. Nothing in the boundary estimate uses positivity of every individual mass of a modified law.

For a lower bound start with exponential decay at the star and conclude exponential decay on kagome. For an upper bound, if the kagome parameter were subcritical then [sharpness](https://arxiv.org/abs/1502.03050) would give exponential decay there and hence at the percolating star, a contradiction. The conclusions are strict since the generator signs, the nonzero probability inequalities, the seven coefficient inequalities on the paths and all nineteen orbit coefficient inequalities persist under a small change of $p$ toward the inside of the claimed interval. The zero opposite-pair mass is identically zero by the choice $q=V/U$. The continuity argument uses the exact expressions behind the directed checks.

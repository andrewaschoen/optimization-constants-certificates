# A reflected-overlap bound for kagome bond percolation

## Claim and method

Let $K$ be the line graph of the infinite honeycomb lattice. Open its edges independently with probability $p$. Write $p_c$ for the infimum of the parameters where a fixed vertex has positive probability of belonging to an infinite open component. Our claim is

$$
0.524370 < p_c < 0.524473.
$$

We use [Eriksson's signed comparison](https://airr.science/papers/ARR-2026-0QS23ADTP2983VQ5/ARR-2026-0QS23ADTP2983VQ5-v1.pdf), the time-dependent weight idea of [Coleman](https://github.com/c1theo/c115-kagome-percolation-certificate/tree/5010198cf204e0d33b319c459d13adbe359f24ea), and [Pantano's 22-cell domain](https://github.com/Jallocates/math-records-dec2026/tree/eb83c720883c5aa49ab004cde17e7e6d3aced46e/c115a_kagome). The new ingredient is an antisymmetric function on the overlap of the domain and a nearest translate. A single reflection there gives 109,023 free pairs of states. The proof uses one quadratic table for each bound. Neither the old tables nor a numerical optimizer are inputs to the check.

The comparison controls the derivative of susceptibility up to a multiple of susceptibility. It does not require stochastic ordering of all increasing events.

## 1. The product model

Take axes at 60 degrees and put $A=(1,1)+3\mathbb Z^2$, $B=(2,2)+3\mathbb Z^2$. A cell is a honeycomb vertex. Its neighbours in cyclic order have displacements

$$
s(1,1),\quad s(-2,1),\quad s(1,-2)
$$

with $s=1$ on $A$ and $s=-1$ on $B$. A port is a honeycomb edge. Each cell independently supplies a partition joining some of its three ports. Write $u$ for the probability of connecting a specified pair within a cell and $v$ for that of connecting all three. The symmetric law assigns masses $1-3u+2v,u-v,u-v,u-v,v$ to the discrete partition, the three pair partitions and the full one.

For each of the two rows below take

$$
u_0=r^2,\quad v_0=r^3,\qquad
u_1=p+p^2(1-p),\quad v_1=p^2(3-2p).
$$

| Side | $\sigma$ | $p$ | $r$ | $q$ |
|---|---:|---:|---:|---:|
| Lower | +1 | 0.524370 | 0.80793007 | 0.8191 |
| Upper | −1 | 0.524473 | 0.80785221 | 0.8191 |

Use law 1 at all $B$ cells. At $A$ cells use the mixture of laws 0 and 1 with weights $X=1-t,Y=t$ for $0\le t\le1$. Law 1 is the connection partition of a triangle of independent bonds, so at $t=1$ this is exactly the required kagome model. Law 0 comes from a star with three independent arms of probability $r$.

Fix a triple $I$ of ports incident with one $A$ cell. Define

$$
\chi(t)=\sum_{x\in I}\sum_y \mathbb P_t(x\leftrightarrow y).
$$

The second sum runs over all ports. At $t=0$ group each $B$ triangle with its incident star arms, using the star centres as terminals. The resulting independent generators occupy the triangles of one orientation of the triangular lattice on $A$. The pair and full probabilities are $u_0u_1$ and $v_0v_1$, so the full probability minus the discrete probability is

$$
G=3u_0u_1-v_0v_1-1.
$$

This is the self-dual labelled triangular hyperlattice of [Bollobás and Riordan, Figure 2.5 and Corollary 2.3](https://arxiv.org/pdf/1001.4674). The three terminals can be labelled consistently by direction and their law is permutation invariant. Thus $G<0$ gives exponential decay and $G>0$ gives percolation. Passing between terminals and ports preserves these consequences. Removing all terminals leaves components of bounded size, and any long port path gives a terminal connection with endpoints a bounded distance from its ends. Conversely an infinite terminal cluster uses infinitely many ports. Our checker verifies $\sigma G<0$. In particular $\chi(0)$ is finite on the lower row and infinite on the upper row.

## 2. A derivative expressed in exterior states

Here are details of the infinite-volume argument, following Eriksson's Lemmas 2 and 5. Assign each port the integer coordinates of the translate of $I$ containing it. A step changes the sup norm distance by at most one. Let $h_n$ be the maximum over starting types of the probability of reaching distance $n$. The sum of the $h_n$ is bounded by $\chi$, by summing the shell connection probabilities. For any $L,n\ge1$,

$$
h_{L+2+n}\le 24(L+2)h_L h_n.
$$

Indeed, use the first hit at radius $L$ and the last visit to radius $L+2$ before reaching the target. The first part can be witnessed using cells incident to ports of radius at most $L$. The last part uses cells incident to ports at radius at least $L+2$. These families are disjoint. There are $24(L+2)$ choices of last visit, and the remaining path reaches distance at least $n$ from that visit. With finite susceptibility some $L$ satisfies $24(L+2)h_L<1$ by divergence of the harmonic series. This finite-event criterion persists in a neighbourhood and iterates to give uniform exponential decay there. In particular finiteness is open, with uniform exponential bounds on compact subsets. Susceptibility is lower semicontinuous as a supremum of continuous finite sums with paths restricted to finite boxes.

For a region $V$ of finitely many cells remove its cells but keep all port vertices. Record the partition of its cut ports (one endpoint in $V$) induced by the exterior, distinguishing the two blocks reached from the ordered ports $x,y$. Forget the order of these marks. If a mark is absent or the two are already connected, use a dead state, where all functions are zero. Write $W_V(x,y)$ for this variable and write

$$
[V,h]=\sum_{x,y}\mathbb E_t h(W_V(x,y)).
$$

Both sums now run over all ports. For bounded $h$ these sums converge absolutely whenever $\chi$ is finite. A live state requires both reaches, so the smaller of the two exponential reach bounds suffices.

Put $g=(4,-2)$, $\Delta u=u_1-u_0$ and $\Delta v=v_1-v_0$. When only $g$ is removed, let $N$ count pairs of cut ports bearing opposite marks. For $N=1$ the connection needs a specified pair. For $N=2$ it needs at least one of two pair connections whose intersection is the triple connection. Hence

$$
L=N\Delta u-\mathbf1_{N=2}\Delta v,\qquad
\chi'(t)=[\{g\},L].
$$

For the derivative, first differentiate the product in finite boxes, obtaining one signed change per $A$ cell $z$. For each $x\in I$ the summands are bounded in absolute value by $C\exp(-c\max(d(x,z),d(y,z)))$, using the two reaches, uniformly on compact subintervals of finiteness. The bound is summable in $y,z$. For fixed indices the finite connectivity tests converge uniformly there, since disagreement requires reaching the edge of the box. Thus one may pass to the limit in the integrated derivative. Translating by $g-z$ takes the pairs $(x,z)$ bijectively to first ports because $I$ contains one port of each translation type. The second port is unrestricted. This gives the formula, with one-sided derivatives at the endpoints.

## 3. One reflection on the overlap

Take $S$ to contain the following rows of cells. Entries in the second column are the permitted second coordinates.

| First coordinate | Second coordinates |
|---:|---|
| −2 | 1 |
| −1 | −1, 2 |
| 1 | −2, 1 |
| 2 | −4, −1, 2 |
| 4 | −5, −2, 1 |
| 5 | −7, −4, −1, 2 |
| 7 | −8, −5, −2, 1 |
| 8 | −7, −4, −1 |

Let $T=S\cap(S+(3,0))$. It has 14 cells, including $g$, and ten cut ports. The involution

$$
\rho(i,j)=(9-i-j,j)
$$

preserves $T$, colours and the lattice. The distribution of exterior partitions, **after summation over both endpoints**, is invariant under this reflection by reindexing $x,y$. Thus for any bounded family $c_t(w)$ on the live states of $T$ satisfying $c_t(\rho w)=-c_t(w)$,

$$
[T,\Delta v\,c_t]=0.
$$

This is pointwise in time. No derivative of a correction is taken. We use only the score $-\sigma L$ at $g$ and this one correction on $T$.

**Why this overlap works.** The following spanning observation explains the search but is not needed to trust the numerical data. At fixed $t$, lift scores to $S$ by filling missing cells and average over the six colour-preserving rotations and reflections of $S$. Any difference of matched marked-state indicators on congruent subpatches related by a colour-preserving lattice isometry is expressible under this operation by a single antisymmetric function on $T$.

To see this, the six linear parts of the isometries are generated in coordinates centred at $g$ by $(i,j)\mapsto(-i-j,i)$ and $(i,j)\mapsto(j,i)$. They preserve $S$. After a symmetry of $S$ the match is a translation. For any shape $V$, placements $V+3(a,b)\subseteq S$ satisfy just integer interval constraints on $a,b,a+b$. Indeed the $A$ sites in $S$ satisfy $i\le7,j\le1,i+j\ge-1$, and the $B$ sites satisfy $-1\le i\le8,-7\le j\le2,-2\le i+j\le7$. Any two feasible placements are joined by steps along the coordinate axes or $(1,-1)$ and their negatives. First move coordinates of opposite residual signs together, then use axial steps. Each of the three constrained quantities stays between its endpoint values.

Telescope along this path. For a single step, use a symmetry of $S$ to make the displacement $(-3,0)$. The first placement lies in $T$. Following the translation by the symmetry $(i,j)\mapsto(6-i-j,j)$ of $S$ gives exactly $\rho$. Lifting the first score to $T$ and subtracting its reflection therefore realizes that step after averaging on $S$, by independence and composition of conditional expectations. Summing the antisymmetric functions proves the observation.

## 4. All exterior wirings and the sign test

Cutting along the boundary of $S$ leaves an exterior disk on the sphere. The connected cell graph thickened and filled across its bounded faces has one boundary carrying all cut ports. One can check this by the boundary walk below, which visits every cut. In a cell one draws a pair by an arc or a triple by a three-arm star. Alternating contacts of two distinct exterior components are impossible by planar separation. This argument also works with unbounded components because a connection between any two specified contacts uses a finite path. Thus all live states are noncrossing partitions with two distinct marked blocks. We include **every** choice of the marks, even when another block separates them.

Each of the twelve cut ports meets a different cell outside $S$. At such a cell generate a modified law with masses

$$
1-u-2(u-v)/q,\quad u-v/q,\quad (u-v)/q,\quad (u-v)/q,\quad v/q
$$

where the first pair is the one opposite the cut port. Then independently detach the cut port with probability $1-q$, preserving the relation between the two others. The opposite pair is connected with probability $u$ throughout. The final full and incident pair-only masses are $v$ and $u-v$, so this generates exactly the original law. The checker tests $qu>v$ and $q(1-u)>2(u-v)$ at both endpoint laws. The inequalities are affine along the path. Distinct exterior cells give independent detachment coins.

Exclude temporarily pairs $x,y$ with either port incident to $S$ or to any of these twelve exterior cells. For the remaining pairs, conditional on the modified exterior, a detachment simply makes that letter a new unmarked singleton. The original contact acts as a leaf as seen from the exterior, so no other connection changes. If a mark vanishes the state dies. An already connected pair remains connected and a missing mark cannot return. None of these conclusions assumes that the endpoints lie in the same exterior face.

For $V\subseteq S$ let $L_{V,S}h$ on exterior states be the mean score after independently filling $S\setminus V$ and reading the result at $V$. Treat dead states as zero. In particular a mark lost in a partial filling cannot reappear since there is then no path to the remaining cut. Let $E_q$ average the detachments. The finite test is on

$$
F=E_q\left(L_{\{g\},S}(-\sigma L)+L_{T,S}(\Delta v\,c_t)\right).
$$

The six isometries fixing $g$ preserve $S$, the modified exterior law, and the exclusion of endpoints. Averaging the expectation over all allowed ordered pairs therefore permits replacing $F(w)$ by its orbit average. The checker tests strict positivity of the **sum** on each orbit, which has the same sign as the average. Absolute convergence justifies this step. For instance the absolute modified-exterior sum is bounded by $q^{-12}$ times a constant times the original two-reach sum, by conditioning on all coins retaining their contacts.

For excluded pairs and any fixed score on $V$, fix the exceptional port and sum over the other endpoint. For a live state that endpoint must reach a cut port of $V$. Reinserting the missing cells can only add connections. A union bound over the cut bounds this sum by $|\partial V|\chi(t)$ times the uniform score bound. There are only finitely many possible exceptional ports and two endpoint orders. The cancellation identity now gives

$$
-\sigma\chi'(t)\ge -C\chi(t)
$$

with $C$ independent of $t$ throughout the set of finite susceptibility.

For the lower row, Grönwall's inequality bounds $\chi$ uniformly on the component of finiteness starting at zero. Lower semicontinuity gives finiteness at its right endpoint and openness extends this to $1$. Openness also permits a small increase in $p$ at $t=1$, giving the strict lower bound. For the upper row, finiteness at $1$ would propagate backwards by the same argument and contradict $\chi(0)=\infty$. The strict start, detachment, and finite coefficient inequalities persist if $p$ is decreased slightly with $r,q$ and the table fixed. Thus some smaller $p'$ has infinite susceptibility on kagome. By [sharpness for transitive Bernoulli percolation](https://arxiv.org/abs/1502.03050), $p_c\le p'<p$. This last use of sharpness is only for the independent homogeneous kagome bonds.

## 5. Certificate convention and recurrence

In a region $V$, start at the lexicographically smallest cell with a cut, at the first outside neighbour in the order in Section 1. On an outward directed edge record it if it is a cut, otherwise cross the edge and reverse direction. In either case turn to the previous neighbour in cyclic order at the current cell. Stop at the initial directed cut. The checker tests connectivity and equality of the walked cuts with the full list. The reflection of $T$ reads positions $3,2,1,0,9,8,7,6,5,4$ in this order, indexing from zero.

Give the marked blocks labels 0 and 1 in order of first appearance and the unmarked blocks labels 2 onward, also in order of first appearance. A word $w$ encodes the labels as $\sum_i w_i16^i$. Thus the rightmost hex digit is port zero. Only distinct marked blocks are used. The input header gives $10^6p,10^8r,10^4q,M$ and the number of pairs. A line with hex word $w$ and signed integers $a,b,c$ specifies

$$
c_t(w)=(aX^2+2bXY+cY^2)/M,\qquad c_t(\rho w)=-c_t(w).
$$

Fixed words have value zero. The checker enforces one line per nontrivial pair. The number of words for a cut of size $n$ is the sum over $k$ of $\binom{k}{2}\binom nk\binom n{k-1}/n$ by the Narayana numbers. The checker independently generates them using restricted growth strings, forbidding a block after a return to a block that began earlier than it. This is precisely the prohibition of an alternating quadruple. Each assignment of the two marks is enumerated and duplicate encodings are rejected.

A table holds coefficients of $X^{d-j}Y^j$ for a homogeneous score of degree $d$. Start with $-\sigma L$ of degree zero. Grow the patch from $g$ to $T$, then from $T$ to $S$, always adding one cell or an adjacent pair. For a step from $V$ to $V'$ do the following for each state at $V'$.

1. Form the five partitions of each added cell and glue the common leg if two cells were added. Group equal partitions on the free legs and sum the products of their probabilities. A $B$ cell contributes a constant and an $A$ cell contributes its linear form in $X,Y$.
2. Join each such free-leg partition to the input state. Give internal legs fresh labels and identify the labels in a common block. Restrict to the cut of $V$. Coincident or missing marks give zero, otherwise renumber and read the table at $V$.
3. Multiply that score by the group's homogeneous probability and sum. This is exactly averaging over the added cells. The degree increases by the number of added $A$ cells.

There are six $A$ cells in $T$, one of which is $g$. At $T$ add the correction multiplied by $(X+Y)^3$ to match degree five. The four further $A$ cells give degree nine on $S$. Each detachment updates the score in place by $h(w)\gets qh(w)+(1-q)h(w^{\rm split})$. The split is idempotent and the split entry is unchanged on this pass. Finally sum by the six isometries. There are 3,879,876 live words, with 4,520 orbits of size three and 644,386 of size six. These orbits and their disjointness are checked directly. If all ten coefficient sums are positive for every orbit, $F$ has positive orbit sums for all $t$ including both endpoints.

## 6. Rigorous arithmetic

The C++ checker uses integer intervals with unit $B=2^{45}$. A stored score $a$ certifies a lower bound $a/B$. A probability $p_0$ with denominator $D=10^{24}$ is covered by $[\lfloor Bp_0\rfloor,\lfloor Bp_0\rfloor+1]/B$. Nonnegative intervals are multiplied with outward rounding, and their endpoints are added when grouping. To multiply a probability interval by a lower score, use the lower probability endpoint for a nonnegative stored score and the upper endpoint for a negative one. This is valid because the true probability is nonnegative. Divide the resulting sum by $B$, rounding toward minus infinity. The same rule applies at the correction with the signed table integer and divisor $M$. Detachments use the exact integer weights and division by 10,000 rounded down. The initial score, start sign and law tests use the integer numerators directly or outward endpoint bounds. No numerical tolerance is used for acceptance.

Here are bounds for machine arithmetic on these inputs. The two laws have denominator $D$ and $0<u,v<1$, with both differences positive. For the initial signed derivative the absolute numerator is at most $2D$. Even $2DB<2^{126}$. Interval endpoints for one probability are at most $B+1$, and a product after upward division is at most $B+3$. There are at most 25 choices in a group and at most 25 groups. Each stored score has magnitude below $2^{60}$, checked before narrowing. The inner products thus fit signed 128 bits even with a factor of two for the time degree and a factor of $25^2$ for grouping and summing. The correction integers have magnitude at most $10^9$, with multiplier at most six. Orbit sums of six scores fit signed 64 bits. The displayed minimum for degree $j$ divides the least integer orbit sum by $B\binom9j$ with a scale of $10^{12}$ and rounds down. The check itself uses strict positivity of the integer sums.

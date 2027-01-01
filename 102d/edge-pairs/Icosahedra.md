# Upper density of congruent regular icosahedra

**Theorem.** Every packing of regular icosahedra in three dimensions, allowing arbitrary independent rotations and translations, has upper density less than **0.885819**. This argument uses one external packing inequality, [Hales (L12), Remark 4](https://arxiv.org/pdf/1110.0402#page=5). It requires no saturation or auxiliary packing. All terminating decimals in inequalities stand for rational numbers. The scalar tests in [check_shifted.cjs](check_shifted.cjs) use integer arithmetic.

The proof compares two weighted local counts. Section 5 gives a sharp short-range weight when neighboring solids are relaxed to their inballs. Sections 6–7 combine this with (L12). Sections 8–10 bound the volume of a truncated center Voronoi cell by charging the error of each supporting line in approximating a circular cap. Section 11 chooses between two truncation radii.

## 1. The short-range inequality

Let a regular icosahedron of inradius one be centered at 0. Let $v_i$ be centers of unit balls with disjoint interiors whose open balls miss the icosahedron. Write $e_i=|v_i|-2$. Set

$$
 \varphi=(1+\sqrt5)/2,\quad a=1/(\sqrt3\varphi),\quad b=\varphi/\sqrt3,\quad
 d=(2-a)/b,\quad e_0=\sqrt{1+d^2}-2,\quad h=3e_0 .
$$

Then

$$
 \boxed{\quad\sum_i (1-e_i/h)_+\le8,\qquad h=.07006336048\ldots\quad} \tag{1}
$$

and **no larger cutoff works in this model**. Every congruent icosahedron packing satisfies the bound since each neighboring solid contains its unit ball. The sharpness example uses balls, and makes no assertion of sharpness for neighboring solids.

The face normals of the central icosahedron form the dodecahedral graph on 20 points. Use the eight cube vertices $(\pm1,\pm1,\pm1)/\sqrt3$ and the cyclic permutations of $(0,\pm a,\pm b)$. The adjacent dot product is $c=\sqrt5/3$, and $2(1-c)<.5093$. The three neighbors of $n$ are $n'_j=cn+(2/3)t_j$, with unit tangent vectors $t_j$ at angles 120 degrees. The apothem of a triangular face, obtained by intersecting two adjacent face planes, is

$$
 a_I=\sqrt{(1-c)/(1+c)}=(3-\sqrt5)/2>b_{\rm disk}=.38196 .
$$

A face has side $2\sqrt3 a_I$, circumradius $2a_I$, and area $3\sqrt3 a_I^2$. The solid has circumradius $\sqrt{1+4a_I^2}=\sqrt{15-6\sqrt5}$ and volume $20\sqrt3 a_I^2=10\sqrt3(7-3\sqrt5)<5.054057$.

### The extremal configuration

Use the twelve centers obtained by cyclic permutations of $(0,\pm1,\pm d)$. The corresponding face normals are cyclic permutations of $(0,\pm a,\pm b)$ with the same signs. Each center has dot product $a+bd=2$ with its normal, so its open ball misses the solid. Among centers with the same zero coordinate the minimum separation is 2. For different zero coordinates the squared separation is at least $1+d^2+(d-1)^2>4$. The twelve excesses all equal $e_0$, proving the optimality assertion once (1) is established.

The following rational intervals suffice throughout:

$$
 .356822089<a<.356822090,\quad .934172358<b<.934172359,\quad
 1.75896652<d<1.75896654,\quad .0233544<e_0<.0233546 .
$$

They follow by squaring from $6a^2=3-\sqrt5,\ 6b^2=3+\sqrt5$. In particular $.07006<h<.070064$.

### Labeling near centers

Given $R=|v|=2+e,\ e<h$, write $v=yn+w,\ w\perp n,\ x=|w|$ where $n$ is the face normal closest to the direction $v/R$. The point on the central radial boundary in this direction has norm $R/y$, so the neighboring open ball gives $R/y\le1+e$. Thus $y>1.93,\ x/y\le\sqrt{1.070064^2-1}<b_{\rm disk}$. The angle is less than half the minimum angle of two distinct normals, so the label $n$ is unique.

The disk of radius $b_{\rm disk}$ centered at $n$ in its face requires $(y-1)^2+(x-b_{\rm disk})_+^2\ge1$. Put

$$
 z(X)=\sqrt{1-(X-b_{\rm disk})_+^2}-1,\qquad
 R_*(X)=\sqrt{X^2+(2+z(X))^2}.
$$

Then $R\ge R_*(x)$. From $x/y<b_{\rm disk}$ one obtains $x<b_{\rm disk}R/\sqrt{1+b_{\rm disk}^2}<b_{\rm disk}+b_{\rm disk}/\sqrt{1+b_{\rm disk}^2}$. On this last interval $R_*$ is strictly increasing. Above the disk seam the derivative of its square is $2b_{\rm disk}-2(X-b_{\rm disk})/\sqrt{1-(X-b_{\rm disk})^2}$. Also $R_*^2=4+2b_{\rm disk}X-b_{\rm disk}^2+2z(X)$ is concave there, so $R_*$ is concave there as well.

Consequently we may choose $R_*(X)=R,\ x\le X<.702,\ y\ge2+z(X)>1.94740$. Indeed $z(.702)>-.05260$ and $.702^2+1.94740^2>2.070064^2$. Two centers with the same label would have separation below $.141+2(.702)<2$. At $e<.0469$ use $X<.445$ by $z(.445)>-.00199$ and $.445^2+1.99801^2>2.0469^2$. At $e<.069$ use $X<.668$ by $z(.668)>-.0418$ and $.668^2+1.9582^2>2.069^2$.

## 2. A sharp price for a single occupied edge

For adjacent labels the two excesses sum to at least $2e_0$. If either is at least .0469 this is immediate. By symmetry take $n=(0,a,b),n'=(0,-a,b)$. Use the common reference point $P=(0,0,d)$. Its axial coordinate relative to either label is $2-a$ and the tangent length is $s=ad<.628$. Consequently

$$
 |v-P|^2\le (a+z(X))^2+(X+s)^2=:H(X).
$$

At fixed $R$ this is maximized on the allowed circle by increasing $x$ and decreasing $y$. Let $x_0=b-ad$ and $p=x_0/((2+e_0)b)<.163$. We claim

$$
 R_*(X)-2+\frac p2(1-H(X))\ge e_0\qquad(0\le X\le.445). \tag{2}
$$

On $[0,b_{\rm disk}]$ the second derivative is $4/(4+X^2)^{3/2}-p>.47-p$. At $x_0\in(0,b_{\rm disk})$, $H=1$ and the derivative vanishes, since $x_0+s=b$. Also $R_*(x_0)=2+e_0$ by resolving the extremal center $(0,1,d)$ along $n$ and its tangent. Above $b_{\rm disk}$, $H$ is convex because after expanding the squares its nonlinear term is $(2a-2)z(X)$, and $R_*$ is concave. Check the endpoints of the concave expression. The seam was just proved and at .445 it exceeds

$$
 .0469-\frac{.163}{2}\bigl(.357^2+(.445+.628)^2-1\bigr)>.0241.
$$

This proves (2). Since $M=|v-P|\le(1+H)/2$, each endpoint satisfies $e+p(1-M)\ge e_0$. The two $M$'s sum to at least 2 by the separation of the centers. This proves the sharp edge bound.

## 3. Two prices for ordinary edges

Induce the dodecahedral graph on any finite set of $m$ labels with excess below $h$. We prove by induction that **the sum of excesses over its positive-degree vertices alone** is at least $h(m-8)$. The case $m\le8$ is immediate. Call a vertex exceptional if it has degree two, exactly one leaf neighbor and $e\ge.069$. If an exceptional vertex and its leaf have combined excess at least $h$, delete only the exceptional vertex. Its leaf is now isolated and contributes nothing to the induction bound $h(m-9)$ for the remaining $m-1$ labels. Restoring their two excesses proves the result. A leaf is a vertex of degree one. Thus we may assume every exceptional vertex has a leaf of excess below $.001064$. No center is moved.

Treat isolated edges by §2. On the other edges give weight .094 to each edge meeting a leaf and .082 to each remaining edge. At a vertex of degree $k$ write $l$ for its number of incident edges of price .094. In particular $l=1$ at a leaf. For each ordinary edge use $P_j=r(n+n'_j)$ with $r=.94$, $M_j=|v-P_j|$. A vertex allowance is a lower bound on

$$
                 e+\sum_j p_j(1-M_j). \tag{3}
$$

On an exceptional vertex and its leaf omit their common edge from (3) at **both** ends. This pair is handled in §4. All other prices match at both ends, so the sum of the expressions (3) is at most the sum of the participating excesses.

For nonexceptional vertices set $W=\sum p_j,\ F=|\sum p_j t_j|$, where $t_j$ are the three unit tangents at angles 120 degrees. Put $D=.5093,\ H_0=D+(4-D)(1-r)^2,\ H_1=D+(4-D)(1-r)$. Using $M_j\le(q+M_j^2/q)/2$, we obtain a lower bound on (3). Indeed

$$
 \sum p_j M_j^2\le W(R^2+2r^2(1+c)-2r(1+c)y)+(4/3)rFx .
$$

Increase $x$ to $X$ and decrease $y$ to $2+z(X)$. Replacing $2(1-c)$ by $D$ is valid since its coefficient after factoring out $W$ is $r(2-r+z)>0$. Thus (3) is at least

$$
 e+W(1-q/2)-\frac{W(H_0+H_1z+X^2+z^2)+(4/3)r F X}{2q}. \tag{4}
$$

Here $F^2=\sum p_j^2-\sum_{i<j}p_i p_j$. For $k=2,l=1$ this square root is rounded up in the table. For degrees $k=1,2,3$ respectively use $(q_{\rm in},q_{\rm out})=(.87,1.32),(.84,1.1655),(.74,.97)$, switching at $X=b_{\rm disk}$.

| $k$ | $l$ | $F$ at most | $X$ at most | Allowance |
|---:|---:|---:|---:|---:|
| 1 | 1 | .094 | .702 | .01899 |
| 2 | 0 | .082 | .702 | .0379 |
| 2 | 1 | .08862 | .668 | .0396 |
| 2 | 2 | .094 | .702 | .034 |
| 3 | 0 or 3 | 0 | .702 | .067 |
| 3 | 1 or 2 | .012 | .702 | .067 |

For reproducibility, inside the seam use $e=X^2/(2+\sqrt{4+X^2})\ge X^2/4.037$ and set $z=0$ in (4). The resulting quadratic $A X^2-B X+C$ satisfies $A>0,\ 4A(C-\text{allowance})>B^2$ for every row. Outside, substitute $X^2+z^2=2b_{\rm disk} X-b_{\rm disk}^2-2z$. The expression is concave in $X$. At the seam take $e>.03614,z=0$. At .702 take $e>.070064,z>-.05260$, and at .668 take $e>.069,z>-.0418$ by §1. The coefficient of $z$ in (4) after substitution is positive. These comparisons are all rational.

## 4. The exceptional vertex

At an exceptional vertex let $n_1$ be its leaf's normal and $n_2$ its other occupied neighbor's normal. Write $c=\sqrt5/3$ and $n_j=cn+(2/3)t_j$. The leaf center differs from $2n_1$ by less than $\sqrt{4.001064(.001064)}<.066$ since its axial coordinate is at least 2. Hence $|v-2n_1|>1.934$, giving

$$
 n_1\cdot v\le (2.070064^2+4-1.934^2)/4<1.13621,\qquad
 -w\cdot t_1>\tfrac32(.74535\cdot1.9474-1.13621)>.472.
$$

Because $t_1\cdot t_2=-1/2$ and $x<.702$,

$$
 -w\cdot t_2\le-.472/2+\sqrt{(3/4)(.702^2-.472^2)}<.215 .
$$

It follows that

$$
 M_2^2\le2.070064^2+2r^2(1.74536)-2r(1.74535\cdot1.9474-2(.215)/3)<1.118^2.
$$

Thus $e+.082(1-M_2)\ge.069-.082(.118)>2.5e_0$ even without any allowance from the leaf.

## 5. Finish the count

Let $E$ count occupied edges. In each pentagon let $j,l,z_f$ count occupied vertices, occupied edges and occupied vertices with both cyclic neighbors occupied. Put $D_f=l-j+2$. For $j\le2$ one has $D_f\ge0,z_f=0$. For $j=3$ the possible $(D_f,z_f)$ are $(0,0),(1,1)$. For $j=4,5$ they are $(1,2),(2,5)$. Hence $\sum_f D_f=2E-3m+24$. When $z_f>0$, credit $D_f/z_f$ to each of the $z_f$ middle vertices. Every incident pair of occupied edges occurs once in a pentagon, and every such credit is at least .4.

A vertex of degree 2 has one such pair. If it has one leaf neighbor (degree 1), that pentagon cannot be full and its credit is at least .5. If it has two leaf neighbors, the other two vertices of that pentagon are unoccupied and its credit is 1. A degree-3 vertex receives at least 1.2 in total.

A degree-two vertex with $l=0,1,2$ leaves needs allowance $e_0(2+l-\text{credit})$ together with its leaves. These requirements are at most $1.6e_0,2.5e_0,3e_0$. The ordinary rows give respectively .0379, $.0396+.01899$ and $.034+2(.01899)$, all sufficient. Section 4 proves the other case. For degree three one has $.067+.01899l>e_0(3+l-1.2)$ for $0\le l\le3$. Single edges were handled in §2.

Writing $E$ for the number of induced edges, total credit is at most $\sum_f D_f=2E-3m+24$, including all isolated labels when computing $m$. Therefore the sum over **positive-degree vertices** alone is at least $e_0(2E-\sum D_f)=3e_0(m-8)$, completing the induction. Only finitely many centers have $e<h$. Applying this to that set proves (1).


## 6. Eight small excesses force a tight frame

Suppose the ninth center has radius $R\le2.071$. Sort by radius and suppose for contradiction that the first eight excesses sum to $S<.019$. For each such vertex $X<b_{\rm disk}$ since $R_*(b_{\rm disk})>2.03614$. Hence $y\ge2$ and $|v_i-2n_i|^2\le4e_i+e_i^2$. Two adjacent assigned normals would give

$$
 |v_i-v_j|\le2\sqrt{.5093}+\sqrt{2(4.019)(.019)}<2.
$$

Therefore the eight normals form an independent subset $A$. Each pentagon contains exactly two, by counting the 24 vertex-face incidences. Each vertex outside $A$ has at least two neighbors in $A$, since two absent neighbors with it would leave just two adjacent positions in their common pentagon. There are 24 edges from $A$ to its twelve outside vertices, so each has exactly two.

Sum the neighbor vectors at every $n\in A$, using $\sum_{n'\sim n}n'=3cn$ and $\sum_{n'\sim n} n'n'^T=nn^T+(2/3)I_3$ from the tangent triples. The full 20 normals have sum 0 and second moment $(20/3)I_3$ by symmetry. The double count thus gives

$$
 \sum_{n\in A}n=0,\qquad \sum_{n\in A} nn^T=(8/3)I_3 .
$$

For a fixed $n\in A$, dot products with the others belong to $\{-1,-\sqrt5/3,-1/3,1/3\}$. Their sum is $-1$, so irrationality removes $-\sqrt5/3$. The sum of their squares is $5/3$, forcing exactly one antipode. This is the cube configuration, with four unit lines forming a tight frame.

Let $u$ be the ninth direction and choose from each antipodal pair the normal with $t_i=u\cdot n_i\ge0$, breaking ties arbitrarily. These four $t_i$ satisfy $\sum t_i^2=4/3$, $\sum t_i\le4/\sqrt3$, $\sum t_i^2(1-t_i^2)\le8/9$. Since $|v_i-Ru|\ge2$, $y_i\ge2$ and $x_i\le\sqrt{4e_i+e_i^2}$, we have

$$
 t_i\le R/4+\frac{(4+e_i)e_i}{4R}
     +\frac{\sqrt{4e_i+e_i^2}}{2}\sqrt{1-t_i^2}
 \le R/4+.503e_i+\sqrt{1.005e_i}\sqrt{1-t_i^2}.
$$

In particular $t_i<.67$, by inserting $e_i<.019$. Multiply by $t_i$ and sum, using Cauchy–Schwarz. This gives the contradiction

$$
 \frac43\le\frac{2.071}{\sqrt3}+.503(.67)(.019)+
  \sqrt{1.005(.019)(8/9)}<1.333<\frac43 .
$$

Thus the eight smallest excesses sum to at least .019.

## 7. Majorizing the weights

The named external result (L12) says that any finite set of points in the closed annulus $2\le |v|\le2.52$ with mutual separation at least 2 satisfies

$$
                  \sum_i L_i\le12,\qquad L_i=(1-e_i/.52)_+ .
$$

Indeed the Hales weight at $|v_i|/2$ is $(1.26-|v_i|/2)/.26$. Only finitely many centers have positive weight. For every nonnegative nondecreasing convex function $G$ with $G(0)=0$, it suffices to majorize the descending prefixes of the weights to majorize the sum of $G$. This holds because the sum of $(L_i-s)_+$ is the maximum of a prefix sum minus its length times $s$, including the empty prefix. Piecewise-linear interpolation on the finite set of arguments gives the assertion. In particular model lists of 13 sorted excesses totaling .52 give total weight 12. It suffices to compare their first twelve prefix sums of excesses to the actual ones, with the model sums smaller.

Write the sorted excesses as $e_1\le e_2\le\cdots$, truncated and padded at .52. Let $S_j=\sum_{i=1}^j e_i$. By (L12), $S_{13}\ge.52$. Through the first twelve ranks the following cases give improved lower bounds on all prefixes. As before, the displayed models have total excess .52, and weakly majorize the actual weights $L_i=(1-e_i/.52)_+$.

**A.** Suppose $e_9<.069$ and the graph of the first nine labels has no two disjoint edges. Because the graph is triangle-free, all edges share a vertex, unless there are no edges. Removing this vertex leaves eight independent labels, which form a cube by §6. The edgeless case is impossible by the pentagon count. For any prefix of size $9\le j\le12$ with $e_j<.069$, keep just edges from those eight fixed cube labels to the other $j-8$ labels. Each of the latter has degree two, as proved by counting in §6. Use (4) on this subgraph, now at the common weight .088 with $X<.668$. For $k=1,2,3$ take $W=.088k$ and $F=.088,.088,0$ respectively. The same quadratic and two-endpoint tests as in §3 give lower bounds per incident edge of .0182, .0199 and .0244 respectively. Thus we obtain .0398 per noncube vertex and at least .0182 per incident edge on the cube side, after summing with the common edge price .088. Therefore

$$
 S_j\ge(.0398+2\cdot.0182)(j-8)=.0762(j-8).
$$

Further excesses are at least .069 once the cutoff is reached. Also $S_8\ge.019$ by the frame estimate. This proves the prefix bounds for model A below, even if the first eight are not the independent set chosen in the proof.

**B.** Suppose $e_9<.069$ and the graph of the first nine labels has two disjoint edges. At least one complete edge is present in the first eight. By §2, $S_8\ge2e_0>.0467,\ S_9\ge4e_0>.0934$. For $j=10,11,12$, (1) gives $S_j\ge3e_0(j-8)>.07006(j-8)$. This proves the prefixes for model B.

**C.** Suppose $.069\le e_9\le.074$. Then $S_8\ge.015$. Indeed insert $R\le2.074,\ S_8<.015$ into the frame proof in §6. The bound $t_i<.67$ still holds and the final right side is below $1.198+.503(.67)(.015)+.116<4/3$. Sorting gives the remaining prefixes of C.

**D.** If $e_9>.074$, sorting suffices.

The last two columns will be used in §11 at $T=663/550,\ S=T^2-1,\ r_i=1+e_i/2,\ x_i=(T^2-r_i^2)/S$. The first quantity is $4\pi T^3/3-\sum_i\pi(T-r_i)^2(2T+r_i)/3$. All entries are active.

| Model | Excess list | Ball minus caps exceeds | $\sum x_i^{2/5}$ exceeds |
|---|---|---:|---:|
| A | $0^{\times7},.019,.0572,.069^{\times3},.2368$ | 5.6874137 | 12.45857 |
| B | $0^{\times7},.0467^{\times3},.07006^{\times2},.23978$ | 5.6874785 | 12.45786 |
| C | $0^{\times7},.015,.069^{\times4},.229$ | 5.6893526 | 12.46274 |
| D | $0^{\times8},.074^{\times4},.224$ | 5.6891230 | 12.46357 |

## 8. Planes and azimuths of a Voronoi cell

The center Voronoi cell is the intersection of half-spaces $y\cdot u_i\le r_i$ for all other centers $v_i=2r_i u_i$, with unit vectors $u_i$. We will use either of the following choices:

$$
 (T,U)=(663/550,1.247)
 \quad\text{or}\quad(1.208,1.256).
$$

In both cases $1<T<U<1.26$. Truncate the ordinary center Voronoi cell at radius **U**. Retain only neighbors $v_i=2r_i u_i$, $|u_i|=1$, with $1\le r_i<U$. The others cut off no positive volume. Denote their number by $N$. For $N\le3$ the crude ball-minus-three-caps bound even at radius $T$ gives volume greater than 6. Suppose $N\ge4$.

Form the convex hull of the $u_i/r_i$. Each is uniquely exposed by direction $u_i$. Indeed, for two distinct centers, $|r_i u_i-r_j u_j|\ge1$ gives

$$
 u_i\cdot u_j\le\frac{r_i^2+r_j^2-1}{2r_i r_j}
 \le 1-\frac1{2U^2}<1/U .
$$

The expression increases with each radius in this box since $1+r_i^2-r_j^2>0$. Each $u_i/r_i$ is therefore a vertex. Its angular region consists of directions $w$ maximizing $w\cdot u_i/r_i$ over the vertices, with this maximum positive. Ties have measure zero. In that region a ray meets plane $i$ first, at distance $r_i/(w\cdot u_i)$, before capping this distance at $U$.

Write $k_i$ for the number of adjacent hull vertices. This is a simple planar graph, including the planar-polygon case if the hull is two-dimensional. Collinearity is impossible here since all $N\ge4$ points are vertices. Thus $\sum k_i\le6N-12$. The angular region at a vertex is cut out by inequalities for just its adjacent vertices and positivity of the dot product. Indeed the tangent cone of the hull there is generated by its incident edge rays. Equivalently a linear functional not maximized at a given vertex increases along an incident edge.

### An exact cost per azimuth

Fix $r=r_i<T$. Parameterize directions around $u_i$ by polar angle $\theta\in[0,\pi/2)$ and azimuth $\phi$. In the plane $i$, at polar distance $x=r\tan\theta$ from its foot, the angular inequalities become ordinary half-plane constraints containing the foot in their interiors. This is just the point $ru_i+x a(\phi)$, with $a(\phi)$ the unit azimuth direction, tested against all the neighboring planes. Up to the circular cutoff $x=\sqrt{U^2-r^2}$, each azimuth runs from 0 to a boundary $x(\phi)$. The boundary is either that circular cutoff or

$$
                x(\phi)=d/\cos(\phi-\phi_0)
$$

for the supporting line of one of at most $k_i$ sides, with $d>0$ and positive cosine. Redundant parallel inequalities may be ignored.

Subtract the volume of the radius-$T$ ball from the cell volume. In each direction the integrand is the difference of cubed radii divided by 3. Regions with $r_i\ge T$, uncovered directions and portions beyond the radius-$U$ cutoff have nonnegative difference. In region $i$, integrate along a fixed azimuth up to $D=\sqrt{r^2+x(\phi)^2}$. With $z=r/\cos\theta$ one has $\sin\theta\,d\theta=r\,dz/z^2$, so the integral is

$$
  \frac r3\int_r^D(z-T^3/z^2)\,dz .
$$

Stopping instead at $T$ would give, upon integration over all azimuths, exactly the negative cap volume $-C(r)=-\pi(T-r)^2(2T+r)/3$. The actual integral exceeds that reference by

$$
 \frac r6(D-T)^2\frac{D+2T}{D}
 =\frac r6(D^2-3T^2+2T^3/D). \tag{5}
$$

This holds on either side of $D=T$. Thus each plane pays a nonnegative penalty even if its angular region ends before the model cap circle.

## 9. Exact maximization of the angular deficit from one line

Write $f(D)=(D^2-3T^2+2T^3/D)/6$, so (5) is exactly $r f(D)$. Fix an active face $1\le r<T$. For a target $\ell>0$ define

$$
 J_r(\ell)=\sup_{a>0}\int_{-\pi/2}^{\pi/2}
  [\ell-f(\sqrt{r^2+a\sec^2\theta})]_+\,d\theta .
$$

Here $a$ is the squared distance from the foot to the supporting line. Write $P>T$ for the unique solution of $f(P)=\ell$, and $M<T$ for the other positive solution. The function $f(\sqrt y)$ has derivative $(1-T^3/y^{3/2})/6$, which is strictly increasing and changes sign at $y=T^2$.

**Optimizing the distance.** Put $W=r^2+a$. The maximum occurs at

$$
                  W=\max(r^2,T^3/P), \tag{6}
$$

with $a\downarrow0$ in the boundary case. To verify this, put $v=\tan\theta$. The integrand is positive for $M^2<W+a v^2<P^2$. On the positive half-axis with nonempty interval $(L,H)$ the derivative of the entire integral with respect to $a$ is

$$
 \frac13\int_L^H\left(\frac{T^3}{(W+a v^2)^{3/2}}-1\right)\,dv.
$$

The moving endpoints contribute zero. If $L>0$, change variable to $y=W+a v^2$. The expression in parentheses is decreasing in $y$ and has zero integral from $M^2$ to $P^2$ because the endpoint values of $f$ agree. Weighting it by a positive strictly decreasing multiple of $(y-W)^{-1/2}$ makes its integral positive, by subtracting the weight at its single zero. If $L=0$, integrating explicitly gives $H(T^3/(WP)-1)/3$. The stationary point belongs to this branch since $M^2<T^3/P<P^2$. Indeed the equality $f(M)=f(P)$ gives $2T^3=MP(M+P)$. These signs, continuity at the seam and vanishing for $W\ge P^2$ prove (6).

**Derivative in target height.** Define

$$
 q_r(\ell)=\frac{2(P^3-T^3)}{3P(T^2-r^2+2\ell)},\qquad
 \alpha(q)=\begin{cases}
 \arctan\sqrt{3q/(2-q)}, &0\le q<2,\\
 \pi/2,&q\ge2 .
 \end{cases}
$$

Then $J_r(0)=0$ and $J_r'(\ell)=2\alpha(q_r(\ell))$. At the interior maximum the derivative in $a$ vanishes. Differentiating in $\ell$ therefore gives the angular width of the positive interval, whose half-width has squared tangent $(P^2-W)/(W-r^2)=(P^3-T^3)/(T^3-Pr^2)$. This is $3q_r/(2-q_r)$ by the formula for $f(P)$. If $T^3/P\le r^2$, then $q_r\ge2$ and the supremum is $\pi(\ell-f(r))$ by taking $a\downarrow0$. Both derivatives agree at the transition.

### A uniform price over all face radii

Set $S=T^2-1,\ x=(T^2-r^2)/S,\ k=(rx^2)^{1/5},\ b=(x/r^2)^{1/5}$, so $k=r b^2$. We claim

$$
                 r J_r(b^2 f(U))\le J_1(f(U)). \tag{7}
$$

Here $k,b\le1$, and $b^2\ge x$ because $r^4x^3\le1$. The latter follows by differentiating in $r$, since $4T^2-10r^2<0$. Similarly $rx^2$ decreases from 1.

For $0<\ell\le f(U)$, write $P=T(1+\delta)$ for target $\ell$ and $P'=T(1+\delta')$ for target $b^2\ell$. Since

$$
            6f(P)=T^2\delta^2\frac{3+\delta}{1+\delta},
$$

we have $\delta'\le b\delta$. Also $(P^3-T^3)/P=T^2\delta(3+\delta^2/(1+\delta))$, so this factor at $P'$ is at most $b$ times its value at $P$. The remaining denominator obeys $T^2-r^2+2b^2\ell\ge x(S+2\ell)$. Thus

$$
            q_r(b^2\ell)\le (b/x)q_1(\ell)=q_1(\ell)/k^2 .
$$

We use the fact that for $0<p\le.2575$ and $q\ge p$,

$$
                         \alpha(q)/\sqrt q\le \alpha(p)/\sqrt p .
$$

For $0<q<2$, with $z=\sqrt{3q/(2-q)}$, the derivative of $\alpha(q)/\sqrt q$ has sign opposite to that of

$$
 D(z)=\arctan z-\frac{z(3+z^2)}{3(1+z^2)},\qquad
 D'(z)=\frac{z^2(3-z^2)}{3(1+z^2)^2}.
$$

Thus the quotient decreases through $q=1$, has no interior maximum on $[1,2]$ and decreases beyond 2. Its values at 1 and 2 are $\pi/3,\pi/(2\sqrt2)$, both below the value at .2575, which exceeds $.587/.508$ by the alternating arctangent series. This proves the fact.

The quantity $q_1(\ell)$ increases on this range by the half-width formula, since $P\le U<T^3$. Both parameter choices have $q_1(f(U))<.2575$. It follows that $k\,\alpha(q_r(b^2\ell))\le\alpha(q_1(\ell))$, using monotonicity of $\alpha$ if $q_r(b^2\ell)\le q_1(\ell)$ and the quotient comparison otherwise. Integrate the derivative formula, using $r b^2=k$, to get (7).

## 10. From one line to a convex cap charge

At each active face use the target $r b^2 f(U)=k f(U)$ per azimuth. At the circular cutoff (5) is $r f(U)$, which pays this target. Elsewhere the shortfall is bounded by a sum over the supporting lines, taking the positive part for each and extending each to its whole forward half-circle. By (7) one line costs at most $J_1(f(U))$.

This last integral has a convenient exact form. Put $W=T^3/U,\ z=\sqrt{(U^2-W)/(W-1)},\ s=(U^2-W)/(U^2-1),\ y=\sqrt{s/(W-s)}$. By (6) the maximizing line has $a=W-1>0$ and its active angular half-width is $\arctan z$. Direct integration gives

$$
 J_1(f(U))=2\left[\left(f(U)+\frac{3T^2-1}{6}\right)\arctan z
               -\frac{(W-1)z}{6}-\frac{T^3}{3}\arctan y\right].
$$

Indeed the primitive of $1/\sqrt{1+(W-1)\sec^2\theta}$ is $\arcsin(\sin\theta/\sqrt W)$ on this interval. At the endpoint this is $\arctan y$.

| $T,\ U$ | $z$ between | $y$ between | $a_*<2\pi f(U)$ | $b_*>J_1(f(U))$ |
|---|---|---|---:|---:|
| $663/550,\ 1.247$ | .6094105839 and .6094105840 | .4887013504 and .4887013505 | .00526 | .00075 |
| $1.208,\ 1.256$ | .6567574552 and .6567574553 | .5228960631 and .5228960632 | .0070538 | .00105843 |

Use the alternating arctangent upper sum through degree 45 at the upper $z$, the lower sum through degree 35 at the lower $y$, and the lower $z$ in the subtracted linear term. The last block of [check_shifted.cjs](check_shifted.cjs) includes these tests.

To simplify the smaller-radius table we may weaken $k$ there to $x^{2/5}$. Set $\varepsilon=0$ for the smaller-radius pair and $\varepsilon=1$ for the larger. Now define $r=1.26-.26L,\ C(r)=\pi(T-r)_+^2(2T+r)/3$ and

$$
 G(L)=\max\{0,C(r)-a_*r^{\varepsilon/5}((T^2-r^2)_+/S)^{2/5}\}.
$$

On $1\le r<T$ the quantity subtracted from the cap is concave. Indeed it is a positive multiple of the weighted geometric mean of $r,x,1$ with weights $\varepsilon/5,2/5,(3-\varepsilon)/5$, a concave function increasing in its arguments, and $x$ is concave. The cap is convex, and the maximum with zero vanishes in a neighborhood of $r=T$ because the power term dominates the quadratic vanishing of the cap. Hence $G$ is increasing convex in $L$ on $[0,1]$ and $G(0)=0$.

Each face contributes at least $-G(L_i)-b_* k_i$ relative to the ball. Indeed the preceding estimate gives $-C(r_i)+a_*(r_i^\varepsilon x_i^2)^{1/5}-b_* k_i$ when $r_i<T$. Replacing a negative effective cap by zero only weakens this lower bound, and contributions for $r_i\ge T$ are nonnegative. By planarity the volume of the ordinary center cell truncated at $U$, for $N\ge4$, satisfies

$$
       V\ge 4\pi T^3/3-\sum_{i=1}^N G(L_i)-b_*(6N-12). \tag{8}
$$

This estimate does not charge any omitted plane. Their Hales weights can still restrict the retained weights.

## 11. Choosing the truncation separately at each center

### At most thirteen neighbors of radius below 2.512

Use $\varepsilon=1,\ U=1.256,\ T=1.208$. The sum over retained planes is bounded by the model sum by §7. For the four lists all thirteen effective caps are positive. The following strict lower bounds use rational cap volumes after bounding $\pi$ and fifth powers for the last column in [check_shifted.cjs](check_shifted.cjs).

| Model | Radius-$T$ volume minus caps | $\sum (r_i x_i^2)^{1/5}$ |
|---|---:|---:|
| A | 5.6871434 | 12.50989 |
| B | 5.6872083 | 12.50920 |
| C | 5.6890823 | 12.51429 |
| D | 5.6888527 | 12.51509 |

For four to thirteen retained planes the sum of side counts is at most 66. Thus every such radius-$U$ truncated cell has volume greater than

$$
        5.6871434+.0070538(12.50920)-66(.00105843)>5.70552 .
$$

For at most three planes the ball-minus-three-caps bound of §8 at the smaller $T$ already exceeds 6.

### At least fourteen neighbors of radius below 2.512

Return to $T=663/550,\ U=1.247$ and use $\varepsilon=0$. Write $N$ for the number of neighbors at distance less than $2U=2.494$. As before the retained weights satisfy $L>.05$. For $N\ge14$, set $m=\min(3,N-13)$ and use the modified models with final excess increased by $\Delta=.026m$ and $m$ entries .494 appended. The first twelve prefixes are unchanged. At ranks $13\le j\le13+m$, the model prefix is $12-.05(13+m-j)$, an upper bound since at least $13+m-j$ further retained weights exceed .05 and the total is at most 12. Later prefixes are bounded by 12.

For $N\le13$ use $m=0,\ \Delta=.008$, with no appended entries. For the retained set the prefix through rank 13, and every later prefix, is at most $12-.008/.52$. Indeed at least one omitted center has distance below 2.512, spending more than $.008/.52$ of the (L12) budget. The first twelve prefixes still satisfy the original comparisons. This handles even an arbitrarily small face at the larger cutoff. If $N<4$ use the crude volume comparison directly.

In this paragraph write the cap as a function of the excess, $C(e)=\pi(T-1-e/2)_+^2(2T+1+e/2)/3$, $\psi(e)=((T^2-(1+e/2)^2)/S)^{2/5}$ on the active interval. For each model the original excess $p$ at rank 13 is at most .23978. The gain in uncapped volume $C(p)-C(p+\Delta)$ is minimized at $p=.23978$ by convexity. The loss $\psi(p)-\psi(p+\Delta)$ is maximized there by concavity. Thus one table suffices.

| $m$ | $\Delta$ | Volume gain exceeds | Loss of $\psi$ below |
|---:|---:|---:|---:|
| 0 | .008 | .00244 | .014 |
| 1 | .026 | .00752 | .045 |
| 2 | .052 | .01385 | .095 |
| 3 | .078 | .01896 | unused |

In the first three rows all original thirteen effective caps remain positive and any appended ones are zero. Use the common lower bounds 5.6874137 and 12.45786 from §7 and subtract $.00075(66+6m)$ for the lines. In each case

$$
 5.6874137+\text{gain}+.00526(12.45786-\text{loss})-.00075(66+6m)>5.70552.
$$

For $m=3$ use just the cap-only volume $>5.6874137+.01896$, without any line charge.

## 12. Density

Truncations chosen independently at different centers still have disjoint interiors because they are subsets of the ordinary center Voronoi cells. Their radii never exceed 1.256. Every body meeting $B(0,R)$ has center in $B(0,R+\gamma)$, $\gamma=\sqrt{15-6\sqrt5}$. All their truncated cells therefore lie in $B(0,R+\gamma+1.256)$. Dividing its volume by 5.70552 bounds the number of these bodies. Multiply by the volume of one body, divide by the volume of $B(0,R)$ and take the upper limit. This gives

$$
 C_{102d}\le 10\sqrt3(7-3\sqrt5)/5.70552
 <5.054057/5.70552<.885819 .
$$

No lower volume bound for a general sphere-packing Voronoi cell is assumed. The bound holds with arbitrary independent rotations, including packings in which every center uses a different local frame.

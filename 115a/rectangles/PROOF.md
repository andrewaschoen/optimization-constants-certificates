# A rectangle comparison for the kagome bond threshold

We prove $p_c(K)<0.524435$ for independent bond percolation on the line graph of the honeycomb lattice. The lower bound $p_c(K)>0.524370$ is proved separately in the [overlap proof](../overlap/PROOF.md). The new upper bound uses the same patch, but transports **exponential decay of rectangle crossings**. This permits a smaller family of exterior states and needs a boundary estimate because the correction sum no longer cancels exactly.

## Data and sign convention

Use the product model, coordinates, overlap $T$, domain $S$, involution $\rho$, and lifting convention of [the overlap proof](../overlap/PROOF.md), Sections 1, 3–6. We give the changes here. The parameter row for the new certificate is

$$
\sigma=-1,\qquad p=0.524435,\qquad r=0.80788094,\qquad q=0.8191.
$$

In particular $B$ cells use the triangle law and $A$ cells interpolate linearly from the star to the triangle as $t$ increases. The strictly positive start quantity $3r^2u_1-r^3v_1-1$ gives percolation at $t=0$ by the same labelled triangular hyperlattice argument. All three-terminal laws have positive full and discrete masses. Both inequalities for the exterior coin construction hold strictly. These facts are checked with integer bounds.

A live state on a cut is a noncrossing partition with two distinct marked blocks, viewed without ordering the two marks. Here they come from a pair of wired terminal sets. Declare a state dead if the terminals are already connected or either is absent from the cut. The single-cell derivative in $t$, conditional on all other cells, is $L=N\Delta u-\mathbf1_{N=2}\Delta v$, as in Section 2 of the overlap proof. It is zero on dead states. For the new quadratic antisymmetric table $c_t$, the score, using the notation in Section 4, is

$$
 F=E_q\left(L_{\{g\},S} L + L_{T,S}(\Delta v\,c_t)\right).
$$

Here $L_{V,S}$ means fill $S\setminus V$ independently, and $E_q$ acts by independently splitting contacts with probability $1-q$. The twelve exterior cells have the modified law of Section 4. Once the exterior with that law is fixed, the coins recover the stated formula because the end terminals will be outside the entire collar. This construction preserves all connections among the remaining contacts and both terminals. On a dead exterior no filling can change the event, and all scores vanish.

Call a live state **cofacial** if merging its two marked blocks would leave a noncrossing partition. The sign hypothesis here is that the sum of $F$ on each cofacial orbit is nonnegative throughout $0\le t\le1$. The [integer checker](check.cpp) proves strict positivity of all ten degree-nine homogeneous coefficient sums on these orbits, with the arithmetic of Sections 5–6 of the overlap proof. The new test replaces the unrestricted final sign check only. In particular this is not an assertion that arbitrary two-point exterior states are cofacial. Our proof of sufficiency follows.

## Crossing observable

Rescale the plane if necessary so honeycomb edges have length at most one. Given a rectangle $R$, keep the cells with centres inside it, cutting edges at the boundary. Wire together all cut ends on each of the two end sides, giving two terminals, and leave the other two sides free. Take $P(R)$ to be the probability that the terminals connect. Use generic sides passing through no centre and corners on no edge. We can avoid all the finitely many exceptional incidences for any family used at once. In geometric terms a crossing is a path through cells with successive incident legs joined by the cell partitions, clipped at the end sides. A terminal-to-terminal path can be chosen with no intermediate terminal visits. An edge with both centres outside can meet the rectangle near a corner, but cannot by itself cross between the ends of any of our rectangles and is immaterial.

A crossing remains a crossing after shortening the rectangle at its ends and widening at its free sides, by cutting out a subpath between the new end sides. In applying this argument draw a cell traversal as two half-edges meeting at the cell centre. Take a simple path in the graph with a separate junction for each nontrivial block of a cell. At most one block per cell can be nontrivial, so there are no fictitious connections at a centre. A segment between consecutive end hits on the shortened crossing stays inside the new rectangle and traverses at least one centre, since the end separation exceeds one. All its internal cell traversals use exactly the same joins. This applies in the common whole-plane realization of the cells. In the following, $R^+$ moves each end inward by a fixed $b$ and each free side outward by $b$, and $R^-$ does the reverse. Thus $P(R^-)\le P(R)\le P(R^+)$. Length and width will be between fixed positive multiples of $n$, which tends to infinity.

## Cancellation in the interior

Differentiate the finite product in the $A$ cells. The derivative term at $z$ is the expected score $L$ for the marked state with the single cell $z$ removed and the two end terminals used as marks. If the two ends are already connected, or one does not reach the cut, the term is zero.

Choose a constant $a$ large enough that whenever $z$ lies more than $a$ from the boundary, every image of $S$ taking $g$ to $z$ and preserving colour has its entire exterior collar inside the rectangle. At each such $z$ use all six such isometries $h$, averaging with weight $1/6$. Their domains $hS$ coincide. For each image add the score $\Delta v\,c_t$ on $hT$, transporting the labels by $h$. In the modified exterior of $hS$ the marked blocks can be joined without crossings, by connecting the two end terminals through the complement of the rectangle. The two wired sides are disjoint and the connecting arc stays outside the domain. This proves both noncrossing tests **before** the detachment coins are tossed. This uses a single fixed exterior, whose law need have no symmetries. More explicitly, with exterior state $w$ in one labelling, the six conditional expectations of the derivative plus correction are $F(kw)$ for $k$ running through that group. Each orbit element has the same multiplicity. The local sum is therefore nonnegative in expectation. The derivative with respect to $s$ carries the opposite sign.

The two placements $h$ and $h\rho$ have the same correction support and opposite scores on every realization with those cells removed. Here the marks are the same two terminals for both placements, and the labellings of the common support differ by $\rho$. Composition with $\rho$ is an involution without a fixed placement, and $h\rho(g)$ is at fixed distance from $h(g)$. To be precise, first integrate over the modified collar, its coins and the interior fillings. Each expected correction is then its expectation in the original product law. The pairing is made in that common law, with no condition on the auxiliary exterior. When both centres are in the interior selection the corrections cancel. Unpaired corrections have support in a fixed-width boundary strip. The omitted single-cell derivatives also have support there. Each such support lies entirely within a fixed distance $b-2$ of **one** side, on choosing $b$ sufficiently large. Indeed, a missing partner has its centre within distance $a$ of the boundary or just beyond it. Both its displacement and the diameter of the support are bounded. The entire unpaired support lies inside the rectangle, since the selected placement was interior, and within a fixed distance of the side closest to the missing centre. There are at most $C_0 n$ exceptional terms by the lattice point count in these four strips.

## A uniform bound for boundary errors

Fix such a support $V$, either a single cell or an image of $T$, and freeze all other cells. A live marked state after removal implies that setting $V$ fully connected gives a crossing of $R$, while setting $V$ fully discrete gives none. For the first assertion use connectedness of $V$ and for the second note that putting back discrete cells adds no connections. This is valid for a cell touching an end as well, since its cut legs retain the terminal wirings. For a boundary cell include each clipped leg as a cut port with the prescribed wiring or as a free leaf. A discrete cell supplies three separate points, so the criterion for a live state is unchanged. Each prescription costs a conditional probability at least $m>0$, uniformly in $t,R$ and the choice of term. For instance one may take the 14th power of the smallest discrete or full mass of either endpoint law. Freeze the configuration on the union of all three rectangles off $V$, so that all crossing tests are coupled.

* For a support near a free side, $R^-$ avoids the support. The discrete prescription precludes a crossing of $R^-$, so it is precluded also with the full prescription. The full prescription gives a crossing of $R^+$.
* For a support near an end, $R^+$ avoids the support. The full prescription gives its crossing, which persists under the discrete prescription. The latter precludes a crossing of $R^-$.

At corners either applicable argument works. Thus a live exterior gives conditional probability at least $m$ to the difference of the two nested events. A score is bounded and vanishes unless the state is live. Averaging the conditional estimate shows that the absolute expected error per term is bounded by a constant times $P(R^+)-P(R^-)$. Combining with the interior inequality, in time $s$ increasing along the direction of comparison ($t=1-s$), gives

$$
\frac{d}{ds}P(R)\le C n\,[P(R^+)-P(R^-)].
$$

This use of both the full and discrete prescriptions avoids a bare perimeter error.

## Iterating with an exponential weight

Start with rectangles of length $n$ and width $4n$, with any generic centre and either of two fixed orthogonal directions as length direction. Take these as the Cartesian axes for the square below. Write $P_k$ for the crossing probability after $k$ successive changes to the easier rectangle. Use $-1\le k\le N+1$ with $N=\lfloor n/(8b)\rfloor$. The side lengths stay in a fixed range of multiples of $n$ for large $n$. The same $C$ works for all these shapes. For $0<\alpha\le1$ put $H=\sum_{k=0}^N e^{-\alpha k}P_k$. With $w=e^{-\alpha}$ we have the exact identity

$$
\sum_{k=0}^N w^k(P_{k+1}-P_{k-1})=(w^{-1}-w)H+w^N P_{N+1}+w^{N+1}P_N-w^{-1}P_0-P_{-1}.
$$

Bounding each of the two positive end probabilities by one gives

$$
H'\le C n\left[(e^\alpha-e^{-\alpha})H+2e^{-\alpha N}\right]
\le C n(3\alpha H+2e^{-\alpha N}).
$$

At a starting time with exponential decay of the two-point function, a union bound over possible crossing endpoints gives $P_k\le C_1e^{-c n}$, uniformly in these rectangles. Choose $0<\alpha\le1$ so $\alpha/(8b)\le c$. For a time increment $h$ we then have

$$
P_0(s+h)\le H(s+h)\le e^{3C\alpha nh}\left[(N+1)C_1e^{-cn}+2Cnh\,e^{-\alpha N}\right].
$$

For example $h\le1/(48b(C+1))$ preserves exponential decay in $n$, with a new positive exponent. This increment is independent of the incoming decay exponent.

To recover the two-point bound, start at any port and follow a path to its first exit from a square of radius $\tfrac32 n$ in sup norm, centred on that port. In the exit direction the path crosses the slab between offsets $n/4$ and $5n/4$ while staying within transverse distance $3n/2$. It therefore crosses one of four rectangles of length $n$ and width $4n$. One may perturb their centres by less than one to meet all genericity conditions. Taking a simple path through the successive cells, with no extra joins inside a cell, gives the same conclusion for paths in the port model. Thus every long connection has exponentially small probability uniformly in its starting point. Iterating the fixed increment finitely many times therefore transports exponential decay over the whole time interval.

## Strict upper bound

Suppose that $p<p_c(K)$. By [sharpness for transitive Bernoulli percolation](https://arxiv.org/abs/1502.03050) the kagome model has exponential decay at this parameter. Its graph distance bounds Euclidean distance up to a fixed factor because steps have bounded length. Propagation from $t=1$ to $t=0$ would then contradict percolation at the martini start. This proves $p_c(K)\le p$. The strict martini sign, strict probability inequalities and strict signs of finitely many coefficients all persist under a small decrease in $p$, with $r,q$ and the correction table fixed. Thus $p_c(K)<p$.

Only the martini and independent kagome endpoints need external phase-transition theorems. The comparison makes no independence assumption about individual bonds within an interpolated cell.

## Counting and testing the exteriors

For the primary check, consider each chord between occurrences of the same unmarked label. Reject the state from the required list if such a chord has marked contacts on both sides. Indeed a new alternation after merging must use the merged block and such a chord, and conversely these contacts give an alternation. The second program instead checks whether each unmarked label occurs within a single cyclic gap between consecutive marked contacts. The tests are applied only at the last stage, to the modified exterior **before** the independent detachments. The algorithms retain the full tables at every intermediate stage.

Both programs generate all 3,879,876 original states with 648,906 orbits and test the signs on 328,066 orbits. There are 1,961,256 required states before symmetries. Here is a count independent of the enumeration.

Merge the marked blocks. The result is a noncrossing partition with a distinguished block of size $j$ split into two nonempty cyclic intervals of that block. Conversely every such split preserves noncrossing and marks two blocks. There are $\binom j2$ choices. Let $C(z)=1+zC(z)^2$ be the ordinary generating series for noncrossing partitions. The series $D(z)$ counting these split choices satisfies, by conditioning on the first block and its consecutive gaps,

$$
D=\sum_{j\ge1}\binom j2 (zC)^j+
D\sum_{j\ge1}j z^j C^{j-1}
=z^2C^5\,+\,zC^2D.
$$

Thus $D=z^2 C^4/\sqrt{1-4z}$. In particular $[z^n]D=\binom{2n}{n-2}$ for $n\ge 2$, which at $n=12$ gives the stated count. To see this write $D=z^2(C^3)'/3$, using $C'=C^2/\sqrt{1-4z}$ and apply the elementary Catalan power formula $[z^k]C^3=3\binom{2k+3}{k}/(2k+3)$.

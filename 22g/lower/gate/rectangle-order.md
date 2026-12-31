# Alternating runs of actual creases in the long rectangle

Work with a width-one Möbius strip in the [strict model](model.md) and nontrivial core. Take **one good cut in each of two perpendicular directions**. They are generic lines with two projected boundary crossings each, both side depths below one, and with all events at distinct stations off actual creases. The short sides refer to the shorter boundary intervals in the continuous matching of the rulings, as in [moving cuts, §§1–2](../slab/moving-cuts.md). Reflect and translate so that the two long sides meet the picture in the rectangle
\[
                  [0,w]\times[0,h],\qquad w,h<1,
\]
with the cuts at zero. That is, the intersection of the two long half-planes with the picture is in this rectangle. Suppose
\[
                    d=\sqrt{1-w^2}>h/2.                          \tag{1}
\]
Then the following strengthening of the moving-cut test holds:
\[
                \boxed{\qquad w>3\sqrt{1-h^2} .\qquad}           \tag{2}
\]
In fact, in their left-to-right order on the middle horizontal line, the actual creases in the two episodes must have **at least three alternating runs**. The result with exchanged axes follows by symmetry. Section 4 also gives the packing estimate for more runs. Replacing the two single cuts by simultaneous collections needs an additional argument.

## 1. Episode input and slopes

By [moving cuts, §§1–2](../slab/moving-cuts.md), the two closed short base arcs are disjoint. In one of them one endpoint is in the left neighbor, the opposite in the rectangle. In the other one endpoint is in the lower neighbor, the opposite in the rectangle. The two complementary closed intervals are the episodes. All their rulings remain in the rectangle. Both contain actual creases in their interiors. One episode has strictly positive slopes, the other strictly negative. Label the four events as follows, where letters for the coordinates are used also as subscripts:
\[
    \text{positive: }(0,X),(\eta,0),\qquad
    \text{negative: }(u,0),(0,V).
\]
The left terminal of the positive episode is a lower endpoint, that of the negative an upper endpoint. Both bottom events are lower endpoints. This follows from the sign of the slope and the requirement that the other endpoint lie strictly inside the long half-planes.

Every ruling in either episode has vertical span at least d. Thus every one crosses \(y=m=h/2\) in its relative interior, and \(X<m<V\). Each pair of opposite-slope actual creases belongs to the vertical class of [rotating cuts, §1](../slab/rotating-cuts.md), as the other class would require \(w^2+h^2/4\ge1\). In notation with angles from the **vertical**, this says the two acute angles sum to less than \(\pi/2\).

For any such pair write their upward vectors as \(P=(a,c), N=(-b,f)\), where all four components are strictly positive. The following strict inequality uses their **full lengths**:
\[
                            af+bc<1 .                            \tag{3}
\]
Indeed one segment lies to a single side of the supporting line of the other. Otherwise each line crosses the relative interior of the other segment, giving an actual transverse intersection. The doubled midpoint differences have absolute coordinates bounded by \(2w-a-b,\ 2h-c-f\). If N lies on one side of P's line,
\[
              af+bc\le a(2h-c-f)+c(2w-a-b).
\]
Hence \(af+bc\le ah+cw-ac<a+c-ac\le1\). The exchanged supporting line gives \(af+bc\le bh+fw-bf<1\) by the same computation.

## 2. The two bottom legs

Use the last actual positive crease toward the bottom event \((\eta,0)\) and the first actual negative crease from \((u,0)\), in the indicated traversal of the episodes. Write P and N for these creases, as in (3). In the panel between P and its bottom event, the rim tangent from the event into the episode is directed to the upper left. It goes upward because the lower P endpoint is strictly above the bottom wall. It cannot also go right, since two vectors in the first quadrant, one unit and the other with both components strictly below one, have absolute determinant strictly below one. The panel transverse spacing requires determinant of magnitude one. For N the corresponding direction is to the upper right. Thus the two lower vertices of the actual creases are
\[
             (\eta-k y,y),\qquad (u+j z,z),\qquad k,j>0 .
\]
The panel spacing and (3) imply
\[
                            k>b/f,\qquad j>a/c .                \tag{4}
\]
For the first inequality put \(\alpha=\arctan(a/c)\), \(\beta=\arctan(b/f)\), and \(\psi=\arctan(1/k)\). Then
\[
 |P|\cos(\psi-\alpha)=1,\qquad
 |P|\sin(\alpha+\beta)=(af+bc)/|N|<1 .
\]
Since \(\alpha+\beta<\pi/2\), we obtain \(|\psi-\alpha|<\pi/2-\alpha-\beta\), so \(\psi<\pi/2-\beta\). This gives the first assertion, and the other follows by reflection.

In particular the two bottom legs preserve order in the following sense. Write \(x_P,x_N\) for the x coordinates of the two actual creases where they cross \(y=m\). Then
\[
                        \eta<u\quad\Longrightarrow\quad x_P<x_N .   \tag{5}
\]
Indeed at height \(\max(y,z)\) the P point is strictly to the left of the N point. For \(y\ge z\) compare \(\eta-ky\) with \(u+jz-(b/f)(y-z)\), and for \(z\ge y\) compare \(\eta-ky+(a/c)(z-y)\) with \(u+jz\), using (4). Up to height m the order cannot change by disjointness. No assertion is needed in the other order of the bottom events.

## 3. Separated horizontal pieces would give an unknot

Choose the intersection with \(y=m\) on every actual crease in the two episodes. Join successive marks in each episode by straight segments in the intervening panels. Join the first and last marks of each episode to their corresponding wall events by straight segments in the terminal panels. Use the two short rim arcs outside the rectangle to complete the circuit. This is a core. In material coordinates each panel piece is a segment between ordered cuts, and can be isotoped by a disk in its panel to a section. A rim portion during an excursion is allowed. In particular the terminal **legs** are not required to follow the terminal rulings.

In each exterior neighbor the short rim arc can be replaced by an arc with simple projection in that open neighbor except for its prescribed ends. Indeed sweeping along rulings to the wall gives a disk with the other edge on the wall and the sweeping intervals shrinking to points at its ends. The exterior arcs and their isotopies have interiors disjoint from the other parts of the circuit. The chosen projections can stay strictly in the indicated neighbors since the four wall events are away from the corner.

Suppose the marks of the two episodes on \(y=m\) have disjoint x hulls. Each episode's arc between its first and last marks lies in this vertical plane and in its own x interval. There are no competitors in the plane within two disjoint slightly enlarged open x intervals in \(0<x<w\). The incident terminal legs meet the plane only at their attachments. Thus each arc can be straightened in its own open planar strip relative to its endpoints. A compact simple PL arc in an open planar strip with ends in its interior is isotopic to its straight chord fixing both ends, by planar arc isotopy in a disk containing both. The two disjoint motions, with other pieces fixed, give a knot isotopy. Marks on distinct actual creases have distinct abscissae by disjointness. If an episode has only one actual crease its middle arc is a point and no straightening is necessary.

The leg to \((0,V)\) lies above the middle line in its interior, with no crossings. The only possible crossings are among the three straight legs in \(0<y<m\), going from
\[
               (0,X),\quad(\eta,0),\quad(u,0)
\]
to the middle line. Make arbitrarily small generic changes of their endpoints on the indicated lines preserving the strict orders and slightly adjusting the simple exterior arcs. This preserves the knot type of the embedded polygon. In a singleton episode the shared mark stays a single vertex. In particular if the positive episode is a singleton its two lower legs cannot cross in their interiors after such a perturbation, so at most two crossings remain.

A nontrivial knot requires all three pairs to cross, since every diagram with at most two crossings is trivial. The three lower legs are chords of a rectangle, so their order along the lower chain of its boundary from left to right must reverse at the middle line. The leftmost start is \((0,X)\), a positive-episode leg. Its top is therefore rightmost, and by the disjoint-interval assumption the negative episode must be left of **both** positive legs. Consequently the negative leg starts rightmost, giving \(\eta<u\). But (5) puts its top to the right of the positive bottom leg, a contradiction. The strict order in (5) persists under all sufficiently small perturbations just used.

## 4. Packing the runs

By §3 the two mark sets on the middle line must interleave, in the sense that the sorted list contains a subsequence of type \(+,-,+\) or \(-,+,-\). Take any strictly alternating subsequence of length k. Shorten each segment, if necessary, to length one around its midpoint. The shortened segments still meet the middle line in their relative interiors by (1). Since they are subsets of the originals, the meeting points and their order remain unchanged.

Write \(a_i>0,c_i>0\) for the absolute horizontal and vertical components of these unit segments, \(g=\sqrt{1-h^2}\). Then
\[
     a_i-g\ \ge\ (h-c_i)c_i/a_i,\qquad
     a_{i+1}/c_{i+1}<c_i/a_i,\quad a_i/c_i<c_{i+1}/a_{i+1}.     \tag{6}
\]
The first is the tangent inequality for the concave function \(\sqrt{1-x^2}\), the last two are the vertical class. Write \(l_i,r_i\) for the left and right ends of each segment's x projection.

For a positive followed by a negative segment, the quantities \(r_i,l_{i+1}\) occur at their respective tops. At the **lower** of the top heights the segments remain in strict left-to-right order. Thus \(r_i-l_{i+1}\) is strictly smaller than the difference of their two top heights times the absolute x slope per unit y of the segment extending higher. This is at most the top margin of the segment ending lower times its own \(c/a\), by (6). For equal top heights simply use \(r_i-l_{i+1}<0\). For a negative followed by a positive use the **higher** of the two bottom heights and charge the bottom margin of the segment starting higher. The two margins of a segment are used at most once apiece, since the pairs alternate.

Consequently for \(k\ge2\)
\[
     w\ge r_k-l_1=\sum_i a_i-\sum_{i<k}(r_i-l_{i+1})
        >\sum_i \big(a_i-(h-c_i)c_i/a_i\big)\ge kg .
\]
Since at least three alternating runs were necessary, this proves (2). This argument does not require a positive quantitative gap between different creases, so the weak version passes to limits of the strict model.

## 5. Consecutive panels actually exclude every interleaving

Here the stronger planar width condition from a **single common panel** is decisive. It gives
\[
      \boxed{\quad w^2+h^2/4\ge1,\qquad h^2+w^2/4\ge1.\quad}      \tag{7}
\]
Thus the hypothesis (1) of the earlier test cannot in fact occur for a knotted core.

Suppose the two mark sets have intersecting x hulls, as §3 requires. Some mark of one episode is strictly between two of the other episode in x. Reflect x in the midline of the rectangle if necessary to make the isolated mark negative. This reflection is used only within the following planar calculation. In the positive episode choose two **consecutive in material order** whose marks are on opposite sides of the isolated one. They exist since the list takes values on both sides. Name the left and right creases \(P_1,P_2\) by mark order and the negative one \(N=(-b,f)\) by its upward vector. Do not shorten them here.

Let \(B_1\) be the top of \(P_1\), \(A_2\) the bottom of \(P_2\). The connecting panel has two parallel rim lines at distance one, with upper normal n having both components positive. Indeed a unit tangent with components of the same sign has absolute determinant below one with either positive crease, as do the axis directions. Thus the tangent has opposite signs. Choose the normal's sign by its positive dot product with an upward crease vector. The upper and lower ends belong to the respective lines because the vertical component of the ruling cannot vanish in this panel. Consequently
\[
         (x,y)=B_1-A_2,\qquad n\cdot(x,y)=1,
         \qquad x>0,\quad y>0,\quad x^2+y^2\ge1 .
\]
The positivity follows since the individual coordinate spans are below one. In particular \(d\le y\le h\).

At the lower of the tops of \(P_1,N\) the former is strictly left of N, since both meet the middle line and the segments are disjoint. Thus \(B_{1,x}-N_{\rm top,x}\) is strictly less than the difference of top heights times the absolute horizontal slope per unit y of whichever segment continues higher. If \(B_1\) is lower, charge at most its upper margin times \(b/f\). Otherwise use the upper margin of N times \(f/b\), since the slope of \(P_1\) is smaller than \(f/b\) by the vertical class. At the higher of the bottoms of \(N,P_2\), likewise bound \(N_{\rm bottom,x}-A_{2,x}\) by the bottom margin of \(A_2\) times \(b/f\) or that of N times \(f/b\). Adding and including all four nonnegative margins gives
\[
                  x+b < (h-y)b/f+(h-f)f/b.                     \tag{8}
\]
The second term is smaller than b, because \(hf<1\le b^2+f^2\). The first term is smaller than x. This is immediate at \(y=h\), and otherwise
\[
 \frac{x}{h-y}\ge\frac{\sqrt{1-y^2}}{h-y}
           \ge \frac{w}{h-d}>\frac wd\ge\frac bf .
\]
The middle function increases with y since \(1-hy>0\), and \(h<2d\) by hypothesis. This contradicts (8). The argument applies to either sign of the isolated mark and allows arbitrarily many intervening folds elsewhere. This proves the first half of (7), and interchanging axes proves the second.

The proof of (7) uses §§1–3 directly, without the numerical packing bound of §4. For both orientations of the short side on a single axis, (7) applies separately to each individual pair. Its direct use with the smaller width of an intersection of long sides would require an extra argument.

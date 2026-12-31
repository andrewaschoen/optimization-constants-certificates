# Two oblique cuts in a strict folded Möbius strip

Consider the finite [strict model](model.md) of width one with nontrivial core. For two nonparallel lines let \(\sigma\) be the absolute sine of their angle. Call them generic as in the [moving-cuts argument](../slab/moving-cuts.md), so the rim events are transverse, off vertices, all four station labels distinct, and the intersection of the lines away from the actual creases and rim.

**Proposed theorem.** The two lines cannot each have exactly two projected material rim crossings and both physical side depths at most \(\sigma\). Consequently for the half-variation \(t(\theta)\) of the rim in direction \(\theta\),
\[
       \boxed{\quad
       \max\{t(\theta),t(\theta')\}\ge 2|\sin(\theta-\theta')|
                           \quad\text{for all directions.}\quad}       \tag{1}
\]

The proof extends [rectangle-tilt.md](rectangle-tilt.md). Coordinates below are coefficients in a unit oblique basis. Lengths, unit vectors and normal dot products always use the original Euclidean plane.

## 1. The two episodes in oblique coordinates

Let the intersection be zero and write every point as \(xe_1+ye_2\) with unit vectors along the cuts. Choose their signs to put the long sides in \(x\ge0,\ y\ge0\), using the boundary parameter circle of period two with opposite labels at one station. The physical distance to the first or second line is respectively \(\sigma|y|\) or \(\sigma|x|\), so the entire picture has \(|x|,|y|\le1\). Let \(0<\phi<\pi\) be the angle between the resulting \(e_1,e_2\), \(\cos\phi=\kappa,\ \sin\phi=\sigma\), reflecting the physical plane if desired to orient the basis positively. For any physical unit tangent \(t=t_x e_1+t_y e_2\) and displacement \((u,v)\),
\[
   \sigma |t_x|\le1,\qquad \sigma |t_y|\le1,\qquad
          |\det(t,ue_1+ve_2)|=\sigma|t_xv-t_yu| .                \tag{2}
\]
The two inequalities are projections on unit normals to the basis vectors.

The two-episode conclusion of [moving cuts, §§1–2](../slab/moving-cuts.md) holds in these coordinates. Here are the details of its metric dependencies. The topological operations on prism cells and proper arcs are unchanged under the linear coordinate map, extended by the identity on spatial height.

* The two crossing events at a cut are not at opposite ends of the same ruling by genericity. Equivalently the short interval of boundary labels has length strictly less than one. Thus no ruling has both ends in a closed short half-plane. Whole rulings in a quadrant can occur only in the common long quadrant H. The two short intervals of labels give two closed arcs in the base, with the episodes exactly the closures of the complementary components of their union.
* With no episode the four-event obstruction of [squares](../slab/squares.md), using [the two-arc prism test](../slab/honeycomb.md), applies unchanged. There is no full ruling in any of the four convex cells and each has at most two rim arcs. Use remote outer faces beyond the whole picture. The clipped ruling intervals and the planar tangle reduction there use only convexity, the absence of a full ruling and the embedded lift. Equivalently in the coordinate plane include just the two central grid lines in a grid of arbitrarily large spacing. The resulting rim has bridge number at most two, impossible for the degree-two boundary satellite of a knotted core.
* On any whole ruling of H neither coordinate difference can vanish. Otherwise the other must have magnitude exactly one, so one end is on the cut and the other at a coordinate extremum. At that cut event both ends move in the same panel with nonzero velocities of the same direction, transverse to the cut. An extremum at the other end is impossible. The same test applies in a row or column of a short excursion for the coordinate with range in \([0,1]\). In particular all diagonal tests using the sum of the **absolute** coordinate differences greater than one are strict by the triangle inequality for nonparallel basis vectors. Reflecting one coordinate for an individual cell calculation merely changes \(\phi\) to its supplement and does not change (2).
* For the single-episode case, the interval order, sphere closures, diagonal-plane straightening and three-segment crossing order of [one-episode.md](../slab/one-episode.md) now use the diagonal \(x+y=1\) in the appropriate reflected unit cell. Auxiliary outer faces can stay beyond the picture. The strict diagonal comparisons make every middle intersection interior. The actual crease c joining left and bottom neighbors still lies strictly below \(x+y=1\), because each of its ends has one coordinate negative and the other at most one. The adjacent-side switch requires an actual crease: otherwise its two opposite-rim events in one flat panel would have separation \(\sigma|t_xv-t_yu|<1\). The two products before subtraction have the same sign, each scaled magnitude is at most one by (2) and \(|u|,|v|\le1\), and both are nonzero by the distinct events and transversality. This is the adjacent-side argument of [enlarged squares](../slab/enlarged-squares.md) with (2).
* For the last incompatible-width step of the same single-episode proof write \(X=(0,\xi)\) and \(W=(x,y)\) for its terminal event and proposed crossing of the two terminal connectors. The rim tangent entering H from X is proportional to \((1,-k)\) with \(k>0\). A nonnegative second component would give determinant below one with the positive ruling at X by (2). Indeed both ruling components are strictly below one, as the opposite end cannot be at the x extremum and \(\xi>0\). The argument there comparing the first crease with the line of c gives \(\xi>kx\) in affine coordinates. With terminal ruling \((d,nd)\), \(0<d<1\), the physical spacing is now
\[
             d(n+k)\sigma=\sqrt{1+k^2-2k\kappa}
                            =\sqrt{\sigma^2+(k-\kappa)^2}.
\]
Thus \(n+k>1\) still holds. It gives \(y=\xi+nx>x\), while the exchanged test gives \(x>y\). This excludes a sole episode. Terminal mate adjustments for general position are inside the open flat edges, and at a transverse event neither the crossing coordinate of the mate nor a varying transverse coordinate of that mate can be at its extremum.
* Consequently the two closed short base arcs are disjoint, and the two complementary episodes have opposite slopes by the same sign-reversal argument as in moving cuts. The negative episode needs a crease by the adjacent-side determinant test (2). If the positive episode has none, use its one straight rim edge and the negative episode section in \(x=y\) as in moving cuts, §2. The strict diagonal tests and independent prism straightenings just verified apply, giving the same unknot contradiction.

We have therefore obtained two nonempty lists of actual creases in the common long rectangle \(R=[0,w]\times[0,h]\), \(w,h\le1\). The wall events are \((0,X),(\eta,0)\) at the positive episode and \((u,0),(0,V)\) at the negative one, with V the upper end. All actual creases in the open episodes have both coordinates positive at both ends. Their absolute component differences are strictly below one even in the case \(w=1\) or \(h=1\).

## 2. Angle transmission in the physical metric

Take upward vectors of two opposite actual creases
\[
             P=(a_i,c_i),\qquad N=(-b_j,f_j)
\]
in the oblique basis. All four magnitudes are in \((0,1)\). Write \(r_i=|P|,\ R_j=|N|\) for their physical lengths, both at least one. Put \(\alpha_i\) for the angle from \(e_2\) toward \(e_1\) to P and \(\beta_j\) for the angle from \(e_2\) toward \(-e_1\) to N. Both are acute. For example the physical perpendicular component from P to the \(e_2\) line has size \(\sigma a_i\), and the unit-ray parameter lies between zero and \(\phi\). Since \(a_i/r_i<1\), \(\sin\alpha_i<\sin\phi\) with \(0<\alpha_i<\phi\), forcing \(\alpha_i<\min(\phi,\pi-\phi)\). The negative case is the same with supplementary angle. Explicitly,
\[
 \frac{(a_i,c_i)}{r_i}=
 \frac{(\sin\alpha_i,\sin(\phi-\alpha_i))}{\sigma},\qquad
 \frac{(b_j,f_j)}{R_j}=
 \frac{(\sin\beta_j,\sin(\phi+\beta_j))}{\sigma}.               \tag{3}
\]

Nonintersection gives \(D=a_i f_j+b_jc_i<1\) by the coordinate midpoint argument of [rectangle order, §1](rectangle-order.md). This uses only affine incidence, and \(a_i+c_i-a_i c_i<1\), with the analogous bound for N. Thus
\[
                r_iR_j\sin(\alpha_i+\beta_j)=\sigma D<\sigma .
\]
An upward physical unit normal n to the two rim lines in a positive panel has \(n_1=n\cdot e_1>0,\ n_2=n\cdot e_2>0\), since \(n_1a_i+n_2c_i=1\), both coefficients are at most one and the spans are below one. Similarly a negative panel has \(n_1<0,n_2>0\). These are dot products, not the expansion coefficients of n in the oblique basis.

Let \(\lambda\in(-\pi/2,\pi/2)\) be the signed angle of the positive panel normal from \(e_2\) toward \(e_1\), so \(n_1=\cos(\phi-\lambda),\ n_2=\cos\lambda\). Then
\[
            \cos(\lambda-\alpha_i)=1/r_i>\sin(\alpha_i+\beta_j),
      \qquad |\lambda-\alpha_i|<|\pi/2-\alpha_i-\beta_j| .
\]
Here \(\lambda\) can be negative. The cosine identity makes \(|\lambda-\alpha_i|<\pi/2\) since the initial difference has magnitude below \(\pi\). The same argument applies to the signed angle \(\psi\) of a negative-panel normal toward \(-e_1\), with \(n_1=\cos(\phi+\psi)<0,\ n_2=\cos\psi>0\). As in the perpendicular proof, each actual list transmits a fixed strict class against every member of the other list. Swapping the two axes replaces \(\alpha_i,\beta_j\) by \(\phi-\alpha_i,\ \pi-\phi-\beta_j\), respectively, and therefore replaces the sum by its supplement. After this possible swap,
\[
        A=\max_i\alpha_i,\quad B=\max_j\beta_j,\qquad
        A+B<\min(\phi,\pi-\phi).
                                                               \tag{4}
\]
The last bound uses the sine comparison above as well as the class. Every incident positive panel has \(\lambda+B<\pi/2\), hence \(n\cdot N>0\) for any negative actual crease. Similarly every negative panel has \(\psi+A<\pi/2\), hence \(n\cdot P>0\) for every positive crease. Both statements include the terminal panels.

## 3. A common transversal

Define the positive numbers \(a,C,b,S\) by
\[
          (a,C)=\frac{(\sin A,\sin(\phi-A))}{\sigma},
      \qquad (b,S)=\frac{(\sin B,\sin(\phi+B))}{\sigma}.
\]
Thus \((a,C),(-b,S)\) are physical unit vectors expressed in the basis. All four numbers are strictly below one by (3) at the extreme tilts. In particular
\[
   0<\phi-A<\pi/2,\qquad 0<\pi-\phi-B<\pi/2.
\]
For the first inequality use \(\phi-A<\phi\) and \(\sin(\phi-A)<\sin\phi\). The other follows in the supplementary angle. The sum of these acute angles is \(\pi-A-B>\pi/2\). Thus \(C^2+S^2>1\). Also
\[
                  C>(1-S^2)/b,\qquad S>(1-C^2)/a .             \tag{5}
\]
Indeed \((1-S^2)/b=-\sin(2\phi+B)/\sigma\). The angle \(2\phi+B-\pi\) is positive since \(\sin(\phi+B)<\sin\phi\) and \(0<\phi<\phi+B<\pi\). It is smaller than \(\phi-A<\pi/2\) by (4). This proves the first comparison. Replacing \(\phi\) by \(\pi-\phi\) and exchanging A with B gives the second.

The height V on the left wall satisfies
\[
                              V>(1-C)/a.                       \tag{6}
\]
Take the upward unit normal n of its incident negative panel. The lower mate \((x,y)\) gives \(-n_1 x+n_2(V-y)=1\), whence \(V\ge(1+n_1)/n_2\) since \(x\le1,\ n_1<0,\ y\ge0\). Now
\[
 a(1+n_1)-(1-C)n_2
           =a-\cos\psi+\cos(\psi+A)>0.
\]
For the identity, \(a n_1+C n_2=\cos(\psi+A)\) by the positive unit direction in (3). For the strict comparison,
\[
 \cos\psi-\cos(\psi+A)
      =2\sin(A/2)\sin(\psi+A/2)<\sin A\le a,
\]
since \(-\pi/2<\psi<\pi/2-A\). This proves (6) without requiring a sign assumption on the physical tilt \(\psi\).

Set \(M=\max(C,S),\ m=\min(C,S)\) and take
\[
  H=y+\rho x,\qquad
  \rho=\begin{cases}
       -(C-S)/b,& C\ge S,\\
        (S-C)/a,& S\ge C .
       \end{cases}
\]
The two choices agree at equality. Write \(z=b\) when \(C\ge S\), and \(z=a\) otherwise. Then
\[
         |\rho|=(M-m)/z<(1-m)/z<M/(1+m)\le2M-1.               \tag{7}
\]
The second strict inequality is (5). For the last, one needs \(M\ge(1+m)/(1+2m)\). If \(m\ge1/\sqrt2\) use \(M\ge m\). Otherwise use \(M>\sqrt{1-m^2}\) and
\[
        (1-m^2)(1+2m)^2-(1+m)^2=2m(1+m)(1-2m^2)\ge0.
\]

For each actual crease **either the vertical increase or the H increase** from lower to upper end is at least M. For the list attaining M use its vertical increase. Its normalized values are \(\sin(\phi-\alpha)/\sigma\) for the positive list or \(\sin(\phi+\beta)/\sigma\) for the negative list, with endpoint values 1 and M in the chosen case. For the other list use its H increase. If \(S\ge C\) the normalized positive H increase is
\((\sin(\phi-\alpha)+\rho\sin\alpha)/\sigma\), with endpoint values 1 and \(C+\rho a=M\) at \(0,A\). If \(C\ge S\) the normalized negative H increase has the same description with \(\sin(\phi+\beta)-\rho\sin\beta\) in the numerator, taking 1 and \(S-\rho b=M\) at \(0,B\). Each selected expression is a sine-cosine combination positive between these endpoints, since the angular interval has length less than \(\pi\) and both endpoint values are positive. Its second derivative is its negative, giving the lower bound M throughout. The full physical lengths are at least one.

It follows that every lower end is at H at most \(T=1+\max(0,\rho)-M\). Every upper end is at H at least \(M+\min(0,\rho)>T\) by (7). Indeed, for the list with vertical increase at least M, the lower y coordinate is at most \(1-M\) and the upper one at least M, and \(\min(0,\rho)\le\rho x\le\max(0,\rho)\). For the other list apply its H increase directly within \([\min(0,\rho),1+\max(0,\rho)]\). The entire bottom wall segment in R lies strictly below this threshold, since \(M<1\). Furthermore \(T\le(1-C)/a\). For \(C\ge S\) this follows from \(a<1\), and otherwise
\[
          aT=a(1-S)+S-C\le1-C.
\]
By (6) the upper wall event V is above T as well. Choose a level \(T'\) slightly above T meeting all the indicated strict comparisons and different from X.

## 4. Horizontal comparisons, bottom order and interleaving

The normalized vertical spans are at least C and S by the same endpoint concavity argument with \(\rho=0\). Hence \(c_i+f_j\ge C+S>1\) for any opposite pair. Their open y intervals overlap, and their x order on \(H=T'\) agrees with their x order at every height in the overlap. Interpolate the cutting affine forms as in [rectangle tilt, §4](rectangle-tilt.md). All marks stay in the relative interiors of their own segments, and each line stays a graph over x.

For the two actual creases adjacent to the bottom events, put \(P=(a_i,c_i)\), \(N=(-b_j,f_j)\). Their respective lower ends are \((\eta-k y,y),(u+j_0 v,v)\) with \(y,v>0\). The positive-panel normal gives \(k=n_2/n_1>b_j/f_j\) by \(n\cdot N>0\). The negative-panel normal gives \(j_0=-n_2/n_1>a_i/c_i\) by \(n\cdot P>0\). Thus at \(\max(y,v)\), P is strictly to the left of N whenever \(\eta\le u\). For example at \(y\ge v\) the x difference N minus P is
\[
        (u-\eta)+(k-b_j/f_j)y+(j_0+b_j/f_j)v>0,
\]
and the corresponding formula at \(v\ge y\) is obtained by using the slope \(a_i/c_i\). Hence the bottom order implication also holds on the tilted line.

The positive and negative lists have disjoint x hulls on \(H=T'\). Otherwise consider two material neighbors \(P_1,P_2\), named by left-to-right order on the line, bracketing a negative crease \(N=(-b_j,f_j)\). If the other sign is bracketed, reflect the coordinate \(x\mapsto w-x\) just for this calculation, simultaneously changing \(e_1\) to \(-e_1\) and \(\phi\) to \(\pi-\phi\). This is the same physical geometry with the lists exchanged, preserving (4) and all pairwise horizontal comparisons. Both P ends of the connecting panel are full actual creases.

Let \((x,y)\) be the top of \(P_1\) minus the bottom of \(P_2\). The top and bottom are on opposite rim lines of their common panel, so its physical unit normal satisfies \(n_1x+n_2y=1,\ n_1,n_2>0\). Consequently
\[
                 x-(h-y)b_j/f_j
                  \ \ge\ x-(h-y)n_2/n_1
                  =(1-hn_2)/n_1\ge0 .                         \tag{8}
\]
Here \(n_2/n_1>b_j/f_j\) follows from \(n\cdot N>0\).

The charge for a vertical margin of N needs a small change from the perpendicular proof. Put \(\tau=\max_{i=1,2}a_i/c_i\) for the two positive creases. For each such i,
\[
    a_i f_j+b_jc_i=
       r_iR_j\sin(\alpha_i+\beta_j)/\sigma
       >r_i\sin\alpha_i/\sigma=a_i
\]
by (4). Hence \((h-f_j)\tau<b_j\). Compare the top pair \(P_1,N\) at the lower of their tops and the bottom pair \(N,P_2\) at the higher of their bottoms. Their left-to-right orders persist to those heights by disjointness. The unused margins of the two positive ends cost at most \(b_j/f_j\) times their combined length \(h-y\). Those of N cost at most \(\tau\) times their combined length \(h-f_j\). Adding gives
\[
                  x+b_j<(h-y)b_j/f_j+(h-f_j)\tau\le x+b_j ,
\]
using (8). This contradiction excludes the interleaving.

## 5. The topological conclusion

On the two lists choose the marks on \(H=T'\), join consecutive ones by straight projected segments, and use the four straight terminal legs and short exterior rim closures of [rectangle-tilt, §5](rectangle-tilt.md). The two middle arcs lie in disjoint open x strips of the vertical plane over the line within the open long rectangle, so they straighten independently. Singletons are retained as one vertex. When X is above the line there are two legs in each open half and at most two crossings. Otherwise three are below and one above. The full bottom edge is below, so the three lower legs can all cross only if the order from left wall to bottom wall reverses on the tilted line. By disjointness of the two mark hulls that requires the negative bottom mark leftmost and its bottom start rightmost, contrary to the bottom order of §4. The strict comparison at \(\eta=u\) allows small generic tie resolutions. These are incidence and isotopy arguments preserved by the invertible affine change of planar coordinates. Thus the core would be trivial.

For (1), suppose the two half-variations were strictly below \(2\sigma\). For each of the two Euclidean normal directions let W denote the width of the picture. Then \(1\le W\le t<2\sigma\), using Möbius reversal for the first inequality. The interval of cuts having both physical depths strictly below \(\sigma\) has length \(2\sigma-W\). The material rim count is at least two almost everywhere in the range, and at least four in that interval except on the set of two-crossing levels of measure g. Coarea gives \(2t\ge2W+2(2\sigma-W-g)\), so \(g\ge2\sigma-t>0\). Choose a generic pair from these two sets, contradicting the theorem. As in [rotating cuts, §3](../slab/rotating-cuts.md), equal station labels at one cut would force a planar section through all actual creases and an unknot. Across cuts the finite forbidden coincidences are avoidable by independent choices. Parallel directions give the trivial instance of (1).

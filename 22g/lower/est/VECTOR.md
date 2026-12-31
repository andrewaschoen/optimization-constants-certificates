# The two rim extensions and the returning crease

We work in the strict disjoint-fold Möbius model of the [proof guide](../README.md), with a nontrivial core and
\(3.34999<L<3.350\). A width restriction in the guide justifies the short interval. No lower bound on the spacing between folds is used. The eleven numerical applications are in [the angular argument](FEEDBACK.md). The [height argument](HEIGHT.md) supplements the piece and clearance tests below whenever necessary. The [integer verifier](../height_integer.py) checks the inequalities below.

## 1. The chord and its complementary diagonal

Take diameter endpoints on the rim, with coordinates \(O=(0,0)\), \(E=(D,0)\), and write \(P\) for the shorter rim arc, from O to E. The entire projection is in \(0\le x\le D\) by the definition of diameter. Use the developed chord comparison in [Möbius diameter §1](../gate/mobius-diameter.md). Write
\[
 D_L=(L+1/L)/2,\quad z=D_L-D,\quad S=\operatorname{len} P,\quad
 g=L-S,\quad R=\sqrt{1+g^2},\quad e=S-D,\quad t=R-D.
\]
The two deficits e and t are nonnegative. We aim to exclude \(0\le z\le .073\). Set
\[
 g_0=L-D,\quad R_0=\sqrt{1+g_0^2},\qquad
 t_0=R_0-D=\frac{2Lz}{R_0+D},\qquad
 t=\lambda t_0,\quad
 e=(1-\lambda)t_0\frac{R_0+R}{g_0+g}.
\]
These follow by factoring differences of squares. They cover all possibilities with \(0\le\lambda\le1\), including zero deficits. The verifier checks \(D>g>s=L-2\). The [gate bound §3](../gate/mobius-gate.md) gives \(|p|\le s\) for the signed longitudinal shear of a ruling.

Use A for the rim tracing P, with station interval \([a_0,b_0]\) and longitude zero at O. At station \(i\) on the complementary interval \([b_0-L,a_0]\) write \(A_i,B_i\) for the two rim points, \(Q_i=B_i-A_i\), \(p_i\) for the developed B longitude minus the A longitude and \(r_i=|Q_i|=\sqrt{1+p_i^2}\). The opposite lift gives a material diagonal of length R from O to E, with longitude \(-g\tau\) at transverse fraction \(\tau\). The station span of P is below L, since the physical A advance over a station period from its start is at least \(L-s>S\). Its complementary diagonal projects to C, passing through \(C_i=A_i+\tau_i Q_i\) in decreasing station order by [the complementary chord argument](../gate/short-lap.md), since \(g>|p_i|\). From the longitudes, the extensions of P from O back to \(A_i\) and from E forward to \(B_i\) have lengths
\[
 \ell_i=\tau_i(g+p_i),\qquad n_i=(1-\tau_i)(g+p_i).
\]
In particular \(A_i,O,E,B_i\) occur in that cyclic order, with equality at the ends permitted. Also
\(\tau R-t\le C_x(\tau)\le\min(\tau R,D)\).

The two projected extensions together give the vector estimate
\[
 |E-Q_i|=|A_i+(E-B_i)|\le\ell_i+n_i=g+p_i.
\]
Squaring cancels \(p_i^2\). With \(a=g/D\), \(b=(D^2+1-g^2)/(2D)\), we obtain
\[
 Q_{i,x}\ge b-a p_i .                                                   \tag{1}
\]
This simultaneously constrains the size and inclination of each returning crease. The verifier checks \(0<a<1,\ b>.42,\ B=.50\), where B without a subscript is a scalar threshold.

## 2. How an angular bound restricts a crease

For a unit direction n let \(t(n)\) be half the total variation of the rim in direction n, distinguished from the diagonal deficit t by its argument. Suppose the projection of the unit-disk center set in each direction has length at least v and generic levels in that projection have at least six hits. Put
\(\mathcal S(n)=t(n)+t(n^\perp)\). We will use a number c with
\(\max\mathcal S-3v\le c\) only **after** establishing those hypotheses in an earlier step.

Interpolate the four rim marks \(A_i,O,E,B_i\) linearly in cyclic order. Half its scalar variation is at least \(|n\cdot(E-Q_i)|\), by taking alternating signs on the four increments. Its generic level count is at most four. The rim contributes at least that many because every interpolated crossing forces a crossing on the corresponding actual subarc. It contributes at least two extra hits over the projection of the center set. In the orthogonal direction, the full width costs two hits and there are at least four extra over the corresponding projection. Thus
\[
 t(n)\ge |n\cdot(E-Q_i)|+v,\qquad
 t(n^\perp)\ge |n^\perp\cdot E|+2v.
\]
Maximizing the sum of the two absolute projections amounts to taking the larger of \(|E-Q_i\pm J E|\), with J a quarter-turn. Consequently
\[
             (D-Q_{i,x})^2+(D+|Q_{i,y}|)^2\le c^2 .                    \tag{2}
\]
The two payments use the actual same ribbon in the two directions. They require no uniform bound on the number of folds.

For \(h=-Q_{i,x}\ge -.42\), (1) implies \(p_i\ge(h+b)/a>0\) and
\[
 |Q_{i,y}|^2\ge Y(h)=1+(h+b)^2/a^2-h^2.
\]
Initially use \(q=(as-b)_+\) as an upper bound on h. When (2) is available, lower q to any nonnegative trial value H for which
\[
         (D+H)^2+(D+\sqrt{Y(H)})^2>c^2 .
\]
Indeed the left side is increasing for \(H\ge0\). Nine bisection steps in the program merely select trial values. A failed trial never lowers the upper endpoint. For any negative horizontal component we then have
\[
 \frac{|Q_{i,x}|}{r_i}\le\kappa=\frac{q}{\sqrt{1+((q+b)/a)^2}}<1,
\]
by monotonicity of the last ratio in q. Write
\[
 x_0=\kappa^2,\quad r=\sqrt{1+8x_0},\quad \rho=\frac{r}{3-r},
 \qquad V=\rho e+10^{-6},\qquad m=(D-V)/2 .
\]
The verifier checks \(m>0\). The interval of central levels \((m,D-m)\) has length V.

## 3. Two clearance tests

Fix a regular level \(\xi\in(m,D-m)\) crossing P just once. All points before it are strictly to the left and all points after it strictly to the right. Each piece has horizontal span at most \(D-m\). For two points u, v in order on one piece, put \(d=|v-u|\). The two outside parts of P have lengths summing to at most \(S-d\), so
\(S-d\ge |E+u-v|\).
On squaring,
\[
                d\le (S^2+DV)/(2S)<1.                                \tag{3}
\]
The strict test is numerical. In the small-range case of [the height split](HEIGHT.md) the proof instead uses the bound \((D-m)^2+Y^2<1\) on squared distance. Either test also bounds each piece's convex hull diameter. In the large-range case both V and m for the return and clearance arguments are replaced by the corresponding window and margin specified there.

Write
\[
 A=(S+D)e/4,\qquad
 W=\min\left(\sqrt{(S+R)(e+t)/2},\ \sqrt A+\sqrt{(R+D)t/4}\right).
\]
The ordinate range of P together with C is at most W. Each arc has horizontal variation at least D. The triangle inequality applied to the two absolute velocity components bounds its vertical variation by the square root of length squared minus \(D^2\). The ordinate range of each arc is at most half its vertical variation because the endpoints have equal ordinates. Both ranges include zero. Add them and apply Cauchy–Schwarz for the first bound on W. In particular \(|P_y|\le\sqrt A\).

**Localization.** Suppose \(A_i\) belongs to the convex hull of P or to a segment between a point of P and \(C(\tau')\) with \(\tau'\ge\tau_i\). Then \(A_{i,x}<m\).

For \(Q_{i,x}\le .42\), set \(h=-Q_{i,x}\). Since \(A_{i,x}\le\tau_i(R+h)\), it suffices to check
\[
        m^2\big[a^2+(h+b)^2-a^2 h^2\big]-W^2 a^2(R+h)^2>0
                   \quad(-.42\le h\le q).                              \tag{4}
\]
Indeed \(\tau_i |Q_{i,y}|\le W\) and \(|Q_{i,y}|^2\ge Y(h)>0\). The quadratic is tested at both endpoints and, when convex with a possible interior minimum, by its negative discriminant. For \(.42\le Q_{i,x}\le B\), use the concave quadratic of [the height note](HEIGHT.md) for the same conclusion. The program also checks
\[
                   \kappa W < m\sqrt{1-\kappa^2}.                      \tag{5}
\]

For \(Q_{i,x}>B\), assume instead \(A_{i,x}\ge m\). Put \(\tau=\tau_i\). Using **both** \(C_{i,x}\le\tau R\) and \(B_{i,x}\le D\) gives
\[
 \tau\ge m/(R-B),\qquad
 0<C_{i,x}-A_{i,x}\le X=\min\{\tau R-m,\ \tau(D-m)\}.
\]
Let \(l=(1-\tau)R,\ f=\min(l,t)\). For a later diagonal point the squared ordinate change from \(C_i\) is at most \(H=f(2l-f)\). In fact the intervening diagonal length is some \(l'\le l\) and its forward deficit \(e'\) lies in \([0,t]\), so the square is at most \(2l'e'-(e')^2\).

We have \(|C_{i,y}|\le Z=l\). If \(|2\tau-1|R^2\le D^2\), decrease Z to the minimum of l and
\[
     \sqrt{\frac{(R+D)t}{4D^2}\left(D^2-(2\tau-1)^2 R^2\right)} .
\]
This is the disk-intersection bound. The two disks about O and E with radii \(\tau R\) and l bound the squared ordinate at each abscissa in \([0,D]\) by a decreasing and an increasing quadratic. The equality abscissa \((D^2+(2\tau-1)R^2)/(2D)\) is then in this interval. Evaluate there.

By convexity of absolute ordinate difference, \(|C_{i,y}-A_{i,y}|\le\max(\sqrt A+Z,\sqrt H)\). The two numerical tests
\[
             X^2+H<\tau^2,\qquad X^2+(\sqrt A+Z)^2<\tau^2                \tag{6}
\]
contradict \(|C_i-A_i|=\tau r_i\ge\tau\). This proves localization. No abscissa restriction on the constituents of a convex combination is used. In particular (6) uses the full A, with no ellipse reduction.

## 4. Applying the order obstruction

Use [Möbius order](../gate/mobius-order.md), or [the signed version](../gate/signed-mobius-order.md), at the unique crossing station u of P. It gives \(i<u<j<i+L\) in the continued A label, with \(A_i=A_j\) or an actual crease \(j<k<i+L\) directed from \(A_k\) to \(B_k\) containing \(A_i,A_j\) in that order. This is the translated order at the seam u. We recall the cases of [diameter lines §§3–4](../gate/diameter-lines.md) to specify exactly where the improved constants enter.

* If \(i<a_0,\ j>b_0\), put \(d=j-L<i\). Both d and i are on the omitted interval. In the crease case put \(v=k-L\), otherwise take any v between d and i. The lengths from \(B_d\) to \(B_v\) and \(A_v\) to \(A_i\) sum to \(g+p_v-\ell_i-n_d\) by longitudes. Their sum is at least \(r_v+|B_d-A_i|\) by directed order on the crease from \(B_v\) to \(A_v\), or the triangle inequality for coincidence. Hence \(D\le\ell_i+|B_d-A_i|+n_d\le g+p_v-r_v<g\), impossible.
* Let \(i<a_0,\ j\le b_0\). If \(i+L\le b_0\), the point \(A_i=B_{i+L}\) is in the suffix hull, being \(A_j\) or between \(A_k\) and \(A_j\). Its mate \(A_{i+L}\) is in the suffix too, contrary to (3). Otherwise i is on the omitted interval. Coincidence or \(k\le b_0\) puts \(A_i\) in the suffix hull to the right of \(\xi\), contrary to localization.
* The remaining case on this side has \(d=k-L<i\) on the omitted interval, and
\[
            A_i=A_d+\beta Q_d,\qquad A_j=A_d+\beta' Q_d,
                 \qquad 0\le\beta'<\beta\le1 .
\]
We treat it just below. The opposite side follows by reversing P and reflecting the abscissa. In the reversed actual crease order the closing station is shifted by one period, exchanging its labels as well as the order of the marks. The omitted fraction becomes \(1-\tau\), with the same shear convention after reversal and exchange.

### Mixed return

The length from \(A_d\) to \(A_i\) gives \(\ell_i+\beta r_d\le\ell_d\). Also
\(m<A_{j,x}\le\ell_i+(\beta-\beta')r_d\), so \(\tau_d>\alpha=m/(g+s)\).
The program checks, with \(\gamma=R-g\),
\[
 \alpha(\gamma+1/(\sqrt{1+s^2}+s))>t,\qquad t/\alpha<B,\qquad \alpha R>t .
\]
If \(\beta\ge\tau_d\), then
\[
 \tau_d R-t\le |C_d|\le\ell_i+(\beta-\tau_d)r_d
 \le\tau_d(g+p_d-r_d),
\]
contradicting the first test since \(r_d-p_d\ge1/(\sqrt{1+s^2}+s)\).
Hence \(A_i\) lies between \(C_d\) and \(A_j\). We have \(\tau_i<\tau_d\), so localization gives
\[
 C_{d,x}\le A_{i,x}<m<A_{j,x},\quad Q_{d,x}<0,\quad
 Q_{i,x}\le R-(\tau_d R-t)/\tau_i\le t/\tau_d<B.
\]
Here \(\tau_i>0\) since \(i<a_0\).

Set \(h=(-Q_{i,x})_+\), \(J=t(R+q)/(\alpha R-t)\).
From \(\tau_i(R+q)\ge A_{i,x}\ge\tau_d R-t\) we get \(t/\tau_i\le J\).
If the ordinate of \(A_i\) were not strictly between those of \(C_i,A_j\), the change of ordinate from \(C_i\) to \(C_d\) would be at least \(\tau_i|Q_{i,y}|\), since \(A_i\) is strictly between \(C_d,A_j\) on a nonhorizontal segment. The intervening diagonal length is
\[
 R(\tau_d-\tau_i)\le A_{i,x}+t-\tau_i R\le\tau_i h+t .
\]
Its forward deficit is at most t. The same squared-displacement argument as in (6) gives
\(|Q_{i,y}|^2\le 2hJ+J^2\).
For nonnegative \(Q_{i,x}\) this contradicts \(J^2<1-B^2\). For negative \(Q_{i,x}\) use \(Y(h)\) and the check
\[
       a^2(1-J^2)+b^2-2(a^2J-b)_+q>0 ,
\]
discarding \((1-a^2)h^2\ge0\) in the expansion.

With this ordinate order, (4) or its concave-quadratic extension bounds \(W A_{i,x}\) by \(m|C_{i,y}-A_{i,y}|\) and (5) bounds \(W(A_{j,x}-A_{i,x})\) by \(m|A_{j,y}-A_{i,y}|\), strictly for the second comparison. Adding gives \(W A_{j,x}<mW\), impossible. Here W is positive because \(\tau_i|Q_{i,y}|>0\).

Both marks therefore lie on P. Coincidence is impossible by strict separation. If \(k\le b_0\), \(A_i\) lies between two points to the right of the level. If \(k\ge a_0+L\), \(A_j\) lies between two points to its left. Thus \(b_0<k<a_0+L\). The closing crease, read on the omitted interval, has negative horizontal component. For its two marks on P,
\[
                  \Delta x\le \frac{\kappa}{\sqrt{1-\kappa^2}}|\Delta y| .  \tag{7}
\]

## 5. Counting overlapping returns with their signs

We give the full argument because the use of **signed** displacement at multiplicity two changes the bound. Parametrize P by arclength. Cover the preimages of a compact subset of the regular singleton levels in \((m,D-m)\) by the open return intervals of (7). Take an inclusion-minimal finite subcover. Denote its union by U, considered here solely on the parameter interval of P. Each chosen interval has a private singleton preimage, a point belonging to no other chosen interval. No interval contains another. In order of increasing left endpoints their right endpoints increase strictly. There is no triple overlap, since the middle interval in a triple would be redundant.

For a component \((l,r')\) of U call \((x(l),x(r'))\) its net range. Every singleton preimage in the component has level strictly inside this range, since it is a unique transverse forward crossing on P. Moreover **every point in the overlap of two chosen intervals has level strictly inside a net range**. Indeed the overlap lies strictly between their two private singleton preimages in parameter order. Between these two crossings all abscissae lie strictly between their levels by uniqueness. This argument allows a private point to be an endpoint of another open interval.

The union of the net ranges has measure at most \(\int_U x'\). Except for omitted singleton levels, every regular central level outside these ranges has a backward crossing because the path goes from 0 to D. No such backward crossing lies in a double overlap. Thus, up to the measure of the omitted singleton levels,
\[
 V\le \int_{w=2} x' + \int_{w=1}(x')_+
                 +\tfrac12\int_{w=0}(1-x'),
\]
where w denotes covering multiplicity. This uses \((-x')_+\le(1-x')/2\) and the one-dimensional crossing count on the finitely many linear pieces. Endpoints of intervals affect at most finitely many levels.

For each chosen interval choose its sign \(\sigma_i=\pm1\) in (7) so its integral of \(x'-c_0\sigma_i y'\) is nonpositive, where \(c_0=\kappa/\sqrt{1-\kappa^2}\). Let G be the sum of the covering signs. Put \(\mu=2(1+\rho)(1-x_0)/3\). For \(w=1,2\) the integrand above is bounded by
\[
                 \rho(1-x')+\mu(w x'-c_0G y').
\]
Indeed \(|G|\le w\) and the unit tangent test requires
\((d'+\rho-\mu w)^2+\mu^2w^2 c_0^2\le\rho^2\).
For \(d'=1\) and either w the left side equals
\((1+\rho)^2(1+8x_0)/9=\rho^2\).
For \(d'=0\) **only \(w=1\) is needed**. This comparison reduces to \(\mu\le2\rho(1-x_0)\), true since \(\rho\ge1/2\). The integrand off U is covered by the same bound there. Integrate, sum the nonpositive interval contributions and exhaust the regular singleton levels by compact subsets. This yields
\[
                         V\le\rho(S-D)=\rho e,
\]
contrary to the chosen V. This completes the exclusion on each verified box.

# Fourth cut and the second angle

**Verdict.** I found no counterexample or missing inequality in the second-angle argument, conditional on a successful run of the exact checker reviewed below. The two failure patterns exhaust the possibilities for an aligned hexagon. The second alignment needs no balanced-angle condition. The old lower-left condition \(E^0>0\) and the old averaged contact bound must be discarded.

**Scope.** I read the local Gu proof, the fixed upper dual in the checker alongside the discussion in `notes/research-1.md`, and `notes/second-turn.md` with the substitutions from `notes/fourth-local.md`. I reviewed `batches/fourth/mini-input/check.py` statically, including the offset cells, support tests, normal order, differentiated curve and area enclosure. I did not execute the file, independently evaluate the numerical margins or check any external source. The conclusion concerns this particular construction and checker.

## Exhaustion and signs

Take *any* width-one body aligned in the hexagon. All six supports are \(1/2\), and the origin is interior since the opposing support is at most \(1/\sqrt3\). Thus a radial exit lies strictly inside the body, at distance strictly less than one from every point of it. This is stronger than merely meeting a chord. The three or more nonpositive plus deviations include a pair in one alternating triple, which a rotation takes to \(C^+,E^+\). All the automatic supports of Gu §4.1 survive. In particular the shortened arc from \(M(-a)\) starts with normal \(-u\) and ends with \(B_*-Z\), both having nonpositive second coordinate.

The lower segment still forces \(E^->0,\ d<-s_0,\ C^-<0\). Its two ends strictly exceed the \(E^-\) threshold. At \(T_e\) the projection of \(B_*-T_e\) on \(T_e-Z_s\) is positive, putting the whole segment outside the open disk. Both endpoints are below \(-s_0\). For every witness at \(F^+\) the \(Jf\) component relative to \(R_0\) is strictly negative, by the projection on \(R_0-Z_s\) in Gu §4.3. This last assertion applies also when the witness is exactly on the line.

* For \(A^-\le0\), reflection in \(f\) gives slants \(C^-,A^-\), and the new \(C^-\) equals the old \(C^+\le0\). An old witness at \(F^+\) becomes a strict witness with positive \(Jf\) component, forbidding another lower exit.
* For \(A^->0,\ A^+\le0\), rotation by \(+120^\circ\) gives slants \(E^+,A^+\), new \(C^-=E^->0\) and new \(A^-=C^-<0\). These exclude the lower and top exits respectively.
* For \(A^->0,\ A^+>0\), reflection \(W\) gives slants \(-A^-,-E^-\) and new \(C^-=-A^+<0\). Only a lower exit can remain. The inference \(E^0>0\) is unavailable since \(e\cdot B_*<1/2\), and was only needed in Gu to close this last branch directly.

A top exit requires both \(A^-,C^->0\). Reflection \(S\) gives slants \(-C^-,-A^-\) and new \(C^-=-C^+\ge0\), excluding a lower exit. For two top exits, Gu's strict bounds \(\beta(x)+\beta(y)<0,\ \chi(y)<D(\chi(x))\) and their reversals force both exits onto the open chord. The endpoints are covered by the closed outer pieces in that proof. In particular \(c,d>c_0>a\). This argument has yet to invoke \(g\).

For the balanced initial placement, the checker uses a *fixed* cone on \(-w,L(c_0)-M(d_0)\). Projection at \(U\) bounds \(-b\) and \(d\) from below with positive denominators. In the resulting lower bound on \(g_K(\delta)\) their coefficients are \(\sin\delta\) and \(-\mu(L(c_0)-M(d_0))_2\), both positive. The bound is affine in \(y\), so checking \(R,U\) suffices. Applying it to \(SK\) gives positivity at the opposite angle. There is no need to certify the varying optimal cone suggested in the research note.

## Lower pair and second zero

\(W\) takes \(N(b)\) to \(O(b)\), interchanges the \(b,d\) offsets and negates \(c\). Thus \(z,Wz',O(d)\in K\), while \(z',O(b)\in WK\). Applying \(C^+\le0\) to each body gives \(d,b\ge-a\). With \(D=T_e-B_*\), the root \(t_0\) in the code is the rationalized positive quadratic root. The projections on \(G_0,A,B_*-Z\), after subtracting the respective equality cases, give

\[
(t-t_0)G_0\cdot D-t'G_0\cdot WD\le0,\qquad
(t-t_0)A\cdot D+A_2(d_m-d)\le0,\qquad
t'(B_*-Z)\cdot D-(B_*-Z)_2(b+a)\le0.
\]

The last two vertical components are negative. Division gives exactly the three inequalities in the fourth note, and reversal gives both \(b,d\le d_m<-11/100\). The new proof never needs \(b+a\le d_m-d\).

Since \(Wu=-v,\ Wv=-u,\ Ww=w\), constant width gives \(g_{WK}(t)=g_K(-t)\). Hence one may relabel the reflected pair to get \(g_K(\delta)\le0\). The point \(P_0=Z-p\) is on the witness line, and an actual witness \(P=P_0-t_PJp\) exists by convexity and the interior origin. No sign for \(t_P\) is needed. The larger root \(t_m\) gives \(m\cdot Jp<0\). Projection gives
\[
(t_m-t_P)m\cdot Jp+(d_m-d)m_2\le0.
\]
In the cone \(-n_0=\lambda A+\mu G_0\), the support bound changes from its value at \(E\) by \(-\lambda A_2(d_m-d)+\mu(G_0\cdot WD)t'\). The lower bound for \(g\) uses its negative and the contributions \(-\sin\Delta\,(b+a)\) and \(+(n_2\cdot Jp)(t_m-t_P)\). This gives the coded intercept, coefficient and slope with their stated signs. Positivity at \(\Delta\) suffices even if the first zero occurs at \(\delta\).

## Realignment and certification

\(We=-e\) gives \(h_K(e)\le1-e\cdot z'\le1-e\cdot B_*\). Also \(Wp=-n_A^-\), so \(h_K(Wp)\le1/2\) by the reflected slant. These normals are the positive rotates of \(-u,-v\) by \(\pi/6,\psi\), respectively. For either original axis \(l=u,v\), the contact is \(-h_i R_\tau l+s_i R_\tau Jl\). The old and tilted support inequalities read
\[
h_i\cos\tau+s_i\sin\tau\le1/2,\quad
h_i\cos(\alpha_i-\tau)-s_i\sin(\alpha_i-\tau)\le H_i.
\]
They give the stated bounds on \(s_i\). Interpolating the normals gives \(h_i\le \cos\tau/2+(H_i-\cos\alpha_i/2)\sin\tau/\sin\alpha_i\). For \(i=1\) the sine coefficient equals \(\tan(\psi/2)/2=a\). The lower bounds follow from \(z\) and \(N(b)\), using \(b\le d_m\). Rotation by \(-\tau\) and translation by \((x,y)\) as given make the two negative supports \(1/2\). The third follows from the zero of \(g\). The tangential shifts are \(y,-rx+y/2\). Two absolute offsets below \(11/100\) rule out both failure patterns, since hexagon symmetries permute the three absolute offsets and opposite contacts differ by the unit normal.

The signed reciprocal rounds outward even for a negative denominator. The minimum used for the first support's lower endpoint negates the two *upper* endpoints before taking their minimum. The 256 closed cells cover the half-angle parameter from the new \(\tan(\delta/2)\) to \(\tan(\Delta/2)\) without gaps. The positive sine, cosine and difference-angle checks justify all divisions. The older angle and constants in Gu or the superseded note should not be quoted as the inputs to this check.

The tangencies at \(T,V\) follow analytically from the formula for \(T\) and \(\chi'(T)=0\) along \(RT\), respectively. The dot tests choose the forward tangents. The normal-order routine checks an open semicircle about the first normal and positive successive determinants, enough for the asserted sector order. The differentiated circle equations use the correct inverse and the negative squared relative velocities for the second derivative. The southwest tangent and positive curvature keep each curve subarc inside its endpoint tangent triangle. Its doubled area is \(\det(a,h)\det(h,b)/\det(a,b)\) for endpoint derivatives \(a,b\) and chord \(h\). The arc expansion ends at degree 37 with a geometric tail beginning at 39. I found no rounding or factor-of-two error in these checks.

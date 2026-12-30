# A sharp product of two deficits

Use the T labels of [PAIRED](PAIRED.md). This strengthens the variance comparison by removing the squared ruling length. The argument also works on every subinterval of an arbitrary strip, without reference to a T. We always take the trim guaranteeing disjoint labels at both edges.

In the development let the upper arc \(P(u)\) run from \(A=P(0)\) to \(C=P(p)\) in arclength \(u\). Let \(E\) be any point of the other boundary line at longitudinal coordinate \(\tau\) relative to \(A\) (on \(BD\), \(\tau=t+s\)). Put
\[
 D_1=1+\tau^2-|E-A|^2,\quad D_2=1+(p-\tau)^2-|E-C|^2,\qquad F=p^2-|C-A|^2.
\]
Then \(F,D_1,D_2\ge0\) by the paths in the development. If \(E\) is on a full straight ruling with opposite endpoint on the upper arc, and \(F\le4\), then
\[
                         D_1 D_2\le F.                         \tag{1}
\]
One can reverse the roles of the upper and lower arcs, or use different endpoints of the given upper arc that still bracket the mate.

## 1. Proof

Translate \(A\) to zero and let \(c=C-A,\ z=E-A\). The closed set
\[
  \mathcal D=\{(U,u): |U|\le u,\ |U-c|\le p-u\}
\]
contains the mate at its correct time. Thus the maximum over \(\mathcal D\) of \(h=|U-z|^2-(u-\tau)^2-1\) is nonnegative. At the two vertices the values are \(-D_1,-D_2\). If either is zero we are done. If \(F=0\) the set is a single null segment, with \(h\) affine. Otherwise the maximum is on the boundary by convexity in \(U\) at fixed \(u\). On either cone face follow a generator from its vertex out to the first intersection with the other face. The intersection exists and is unique since \(p>|c|\). Along this segment \(h\) is again affine because the generator has unit spatial speed. It follows that there is a nonnegative value where both inequalities are equalities.

On that rim \(2pu=F+2c\cdot U\). The spatial locus is the ellipsoid with foci \(0,c\) and focal sum \(p\). Its center is \(c/2\) and its squared semiaxis matrix is \((F I+cc^{\mathsf T})/4\). Put \(Z=z-\tau c/p\). The maximum of \(h=-D_1+2\tau u-2z\cdot U\) there is
\[
 \frac{F-D_1-D_2}{2}+\sqrt{F|Z|^2+(c\cdot Z)^2}.
\]
Indeed \(2c\cdot z=2p\tau-F-D_1+D_2\). The radicand is \(F(1-D_1)+(F+D_1-D_2)^2/4\), so its difference from \((D_1+D_2-F)^2/4\) is \(F-D_1D_2\). This proves (1) if \(D_1+D_2\ge F\). Otherwise \(D_1D_2\le F^2/4\le F\).

## 2. Additional order information

For the two entire arcs in common longitudinal coordinates write
\[
 K(u,\tau)=1+(u-\tau)^2-|P(u)-E(\tau)|^2\ge0 .
\]
Then \(K_{u\tau}=-|P'(u)-E'(\tau)|^2\le0\). Both first derivatives vanish on each matched pair, using the complete boundary lifts. Thus for each fixed \(u\), the function of \(\tau\) is nonincreasing up to the matching time and nondecreasing afterward. In fact, denoting the increasing matching function by \(m\), for \(\tau\ge m(u)\),
\[
 K(u,\tau)=\int_{m(u)}^\tau\int_u^{m^{-1}(r)}|P'(w)-E'(r)|^2\,dw\,dr .
\]
For \(\tau\le m(u)\) reverse both integration directions. This verifies monotonicity directly even at flat patches. In particular \(D_1(s)\) increases weakly along \(BD\) and \(D_2(s)\) decreases weakly. The paired tangents agree, so the integrand is zero on the graph of \(m\). Also \(F=\int_0^p\int_0^u |P'(w)-P'(u)|^2\,dw\,du\).

## 3. The equal-height cut, with the full mixed term

Suppose a fixed unit spatial direction \(n\) assigns heights \(d,0\) to \(A,C\), and the paired points \(E,P\) have equal height \(w\in[0,d]\). For \(F\le4\) one has
\[
 \boxed{\qquad (wD_1+(d-w)D_2)^2+F D_1D_2
                \le F^2+4w(d-w)F .\qquad}                         \tag{2}
\]
In particular for \(w>0\),
\[
 D_1/2\le\sqrt{(d-w)F/w+F^2/(4w^2)}.
\]
This removes the full ruling-length factor from PAIRED (2), including the improvement of CENTRAL §7. It uses no inequality between \(D_i\) and 2.

**Proof.** Replace \(E\) by \(E+\epsilon n\) at the same time, and the squared width by \(1+\epsilon^2\). The matched pair still attains that squared width plus its squared time displacement since \(n\cdot(P-E)=0\). The two deficits become \(D_1+2(d-w)\epsilon,\ D_2-2w\epsilon\). If these are both nonnegative, the argument of §1 after rescaling all lengths by \(1/\sqrt{1+\epsilon^2}\) gives
\[
 (D_1+2(d-w)\epsilon)(D_2-2w\epsilon)\le(1+\epsilon^2)F.
\]
If either is negative, their product is nonpositive since the linear coefficients have opposite weak signs, so the same inequality holds. Thus this quadratic inequality holds on the whole real line. The discriminant test gives
\[
 (wD_1-(d-w)D_2)^2\le (F+4w(d-w))(F-D_1D_2),
\]
equivalent to (2). The case \(F+4w(d-w)=0\) follows by the same argument since the remaining linear coefficient must vanish.

# A forbidden convex region under the upper arc

29 December 2026 UTC. Original private derivation from [LORENTZ §1](LORENTZ.md) and [STEP §3](STEP.md). This replaces the support and radius test by a quadratic on the actual disk. Only clearance of the actual upper arc is claimed. Coordinates follow [STRETCH](STRETCH.md).

## 1. Eliminate the upper time without a chosen support

Let \(P=(X,Y,Z)\) run on \(AC\) at arc length \(j\). Define the two squared distance deficits
\[
  h_A=j^2-|P-A|^2,\qquad h_C=(p-j)^2-|P-C|^2,\qquad
  j_0=\frac{F+2x(X+x)+2HY}{2p}.
\]
Then \(h_A,h_C\ge0,\ 2p(j-j_0)=h_A-h_C\). In the opposite edge product of LORENTZ the factors are
\[
 \begin{split}
  K_B&=1+(j-t)^2-|P-B|^2
      =2a(X+x)-2t j_0+(1-t/p)h_A+(t/p)h_C ,\\
  K_D&=1+(p+\beta-j)^2-|P-D|^2
       =2K(H-Y)+2\beta(p-j)+h_C .
 \end{split}                                                        \tag{1}
\]
Assume \(0\le t\le p,\ -p\le\beta\) and \(E=l^2-y^2-v^2\le4\). Write \(\beta_+=\max(0,\beta),\ \beta_-=\min(0,\beta)\). In particular \(\beta_-\) is **nonpositive**. Let
\[
  U=2a(X+x)-2t j_0,\qquad
  V=2(K+\beta_+)(H-Y)+2\beta_-(p-j_0).
\]
Then \(K_B\ge U,\ K_D\ge V\). The latter uses \(p-j\ge H-Y\) if \(\beta\ge0\) and the nonnegative coefficients \(-\beta/p,1+\beta/p\) of the two deficits if \(\beta<0\). Thus
\[
             \boxed{\quad U>0,\ V>0,\ UV>E\quad}                 \tag{2}
\]
defines a forbidden open convex region for the projected **actual** arc. Convexity follows from concavity of the sum of logarithms for \(E>0\), and from the two linear conditions if \(E=0\). No condition on the unknown out-of-plane coordinate, tangent direction or opposite arclength is needed. A polygon lies entirely in this region if all its vertices do.

Write \(P_0=\nabla U,\ Q_0=\nabla V\) in the projection plane, so
\[
 P_0=2(a-tx/p,-tH/p),\qquad
 Q_0=2(-\beta_- x/p,-K-\beta_+-\beta_- H/p).
\]
Suppose both first coordinates are nonnegative and the second ones nonpositive. This holds if \(K+\beta_++\beta_- H/p\ge0\) under the T conditions above. Thus the forbidden region contains the entire quadrant to the right and below any of its points. The arc \(AC\) cannot wind around such a point \(O=(-u,z)\) by the long way, since the rightward ray is avoided. For \(u,z\ge0,\ u/x+z/H<1\), this fixes the intended smaller angular increment from \(A\) to \(C\), including \(z=0\).

## 2. A disk and all its right and downward translates

At \(O=(-w,z)\) set \(b=U(O), c=V(O)\). For a positive radius \(d\), the following are sufficient for the whole closed disk to lie in (2):
\[
 \begin{split}
 b&>|P_0|d,\qquad c>|Q_0|d,\\
 bc-d|bQ_0+cP_0|+
       \frac{d^2}{2}(P_0\cdot Q_0-|P_0||Q_0|)&>E .                 \tag{3}
 \end{split}
\]
Expand the product at displacement \(h\) of norm at most \(d\). The least eigenvalue of the symmetric product of the two gradients is the coefficient shown, by taking their normalized difference and sum as eigenvectors. The coefficient is nonpositive. This yields (3) also for parallel gradients or if either vanishes. The linear and quadratic minima need not occur at the same displacement, so this is a sufficient test.

Under the gradient signs, every \(O'=(-u,z')\) with \(u\le w,\ z'\le z\) has the same disk clearance. Compactness or (3) with strict inequalities allows a small upward perturbation as well. Hence (3) can replace the left actual support (2) of [SLOPING-ANNULAR](SLOPING-ANNULAR.md) and the proof of the intended angular lift. Its clearance holds directly for all points on the arc and all these origins. All hypotheses about the base, opposite arc and opposite **cut** still apply. The independent reflected trial is valid.

## 3. Roofs and connecting paths

The convex hull of the lower-right quadrants of any vertices satisfying (2) is disjoint from \(AC\). This gives a direct check for [DOUBLE-TRIOD §1](DOUBLE-TRIOD.md) on any proposed roof by testing just its vertices. Use both (2) and its reflection at each vertex. Any two origins strictly avoiding both arcs by those tests can be connected by a straight line free of upper arc contacts. The base must still be checked separately. A sloped ray turning horizontal at a remote cap can similarly be tested on the finite part between certified vertices. Horizontal rightward continuation is free by the gradient signs.

A second test is to compare \(U>J\) at a vertex. Monotonicity in [LORENTZ §2](LORENTZ.md) gives \(K_B\le J\). This also excludes its quadrant. To combine this linear test with (2) one may use separate pieces, or clip the polygon to \(U\le J\) first. The union of the two excluded regions is not assumed convex.

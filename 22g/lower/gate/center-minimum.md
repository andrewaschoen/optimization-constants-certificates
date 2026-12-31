# Minimum width of unit-disk centers

## 1. A geometric inequality

Suppose a finite planar point set K has diameter at most D and lies in the disk of center O and radius R, with \(1<D<2,\ R<1\). Let U be the intersection of the closed unit disks about its points, and v its minimum width. For \(t=1-v>0\) with \(R-t<\sqrt{1-R^2}\) one has
\[
                  R\ \ge\ \frac{tD^2}{D^2+t^2-1}.                    \tag{1}
\]
In the application we have \(D>\sqrt2\), so the right side is increasing in t for \(0<t<1\).

Take a minimizing direction n. The two supporting points \(X_+,X_-\) in directions \(n,-n\) are unique by strict convexity. In fact \(X_+-X_-=v n\). For a proof let n rotate by an angle h. Each support function has derivative given by the dot product of the support point with the rotating direction's derivative. This follows by sandwiching the change using the old and new support points, with convergence by compactness and uniqueness. The derivative of width vanishes.

At one of the support points a defining disk must have its outward normal exactly the support direction. Indeed the support direction at either point lies in the closed positive cone of the outward normals of its active disks. To see this, if outside the cone, separate strictly on the support direction and weakly on the normals, perturbing the separating vector slightly toward O from the support point to make all inequalities strict, then move along that vector. Finiteness and the strict interior point O make the move feasible, contradicting support. If neither direction is one of its active normals then each is strictly inside the corresponding cone. Both support points would stay fixed under small rotations in either sense. The width would then be \(v\cos h<v\), impossible.

Reverse n if necessary, and write \(X_+=P+n\) for \(P\in K\). Thus \(X_-=P+tn\). At the opposite support point take a convex combination of active centers \(Q_i\) with mean \(X_-+\xi n\) for some \(\xi>0\), by the cone assertion. Since \(|Q_i-X_-|=1,\ |Q_i-P|\le D\), averaging squares gives
\[
          1+t^2+2t\xi\le D^2 .
\]
Put \(a=n\cdot(O-X_-)\). The constraint on P gives \(a\le R-t\), and averaging \(|Q_i-O|^2\le R^2\) gives
\[
             1+a^2-2a\xi\le R^2,\qquad a>0 .
\]
By the arithmetic-geometric mean inequality \(\xi\ge\sqrt{1-R^2}\). Hence \(R-t<\xi\), so the last quadratic decreases up to \(R-t\). Substitute \(R-t\) for a and \((D^2-1-t^2)/(2t)\) for \(\xi\). The resulting inequality simplifies to (1).

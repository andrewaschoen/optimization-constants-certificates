# Independent review of the chain transfer

I read [the derivation](../lower/cascade.md) and the [source area identity and neighboring-normal proof](../refs/cut.tex). This is a mathematical desk review without a numerical test or any review of an eventual implementation. I found no defect in the original transfer, the price bound or the stated recurrence. Below are two strengthenings, including the optimal single-gap transfer under the specified scalar inputs.

## Checks on the draft

* For \(n(t)=(1-t)n_j+tn_i\), \(|d\theta/dt|=D/|n(t)|^2\). Homogeneity and the jump \(D\ell/|n(t)|\) for a \(K\)-edge of length \(\ell\) give the two factors of \(D\) in the stated identity. At \(B=0\), \(U^2/B\) extends by zero and is Lipschitz on the cone \(0\le U\le B\). On intervals with \(B=0\), both functions vanish, with both derivatives zero almost everywhere.
* Replacing \(U\) by its greatest admissible convex majorant \(G\) below \(B\) reduces the overall energy by \(\int(G-U)\,d(U'+G')\). Endpoint terms cancel. On a subinterval of length \(h\), the affine comparison subtracts \(B(a)B(c)(G(a)/B(a)-G(c)/B(c))^2/h\). No additional factor of \(h\) should multiply the remainder integral. It is nonnegative since the affine chord of the endpoint values of \(G^2/B\) lies below affine \(G\).
* In the affine case the two one-sided squares have opposite signs before taking positive parts. Thus both directions can use their own part of the same square. If an endpoint has \(s=0\) its \(u\) and \(\tau\) vanish and both sides of the cross-difference square vanish. In the other case the two outer intervals have disjoint interiors, even if \(G\) has just one interior corner. The original \(U(t)\) bounds \(B(t)\) below by \((1-t)L_{ji}\) and by \(tL_{ij}\). Only a positive requested charge requires division by an endpoint value. Interior atoms left out of these estimates have nonnegative cost.
* The pricing inequality follows for \(s>\bar u\) by applying AM–GM to \((f-w)s+f\bar u^2/s\). At \(f=w\) take the supremum and at \(s=0\) define the quotient as zero. The recurrence uses half the middle unit at odd gap length, and a whole unit on either side of the midpoint at even positive length. Moving the receiving end one step in and discarding its counterpart at the far end preserves the middle, explaining \(g-2\). A single active edge receives the two ends of one such chain. At \(g\ge2\) the first transfer into a receiver uses at least one unit. Both branches of the minimum exceed the old half-unit value whenever \(b_i L_{ji}>0\) and \(m_j\ge L_{ji}\). For the non-strict comparison at all \(g\) ensure \(m_j\ge L_{ji}\), e.g. by first raising \(m_j\) as suggested.
* The two-point formula uses a convex combination making the certified \(i\)-projection zero. To substantiate the unbounded factor claim, take projection pairs \((1,\epsilon),(-1,2)\) in addition to the shared vertex. The best eligible individual value is \(\epsilon\), and the midpoint gives \(1+\epsilon/2\). These are realizable by adjoining the two indicated points in the independent normal coordinates.

## Sharper one-way transfer with simultaneous validity

Use \(b=b_i,\ d=\min(b,\bar u_i),\ a=(b-d)^2/(4b)\), setting \(a=0\) if \(b=0\). For \(q=Dz>0\) set
\[
 \lambda_i(q)=\frac{2q}{q+d+\sqrt{(q+d)^2+4qa}},
 \qquad
 C^*_{ji}(z)=\frac1D\min\{m_j\lambda_i(q),L_{ji}\}.
\]
Set \(C^*_{ji}(0)=0\). Equivalently \(\lambda_i\) is the largest number in \([0,1]\) satisfying
\[
 \lambda d+\lambda^2 a\le q(1-\lambda).                 \tag{A}
\]
Thus a rational candidate only needs an integer comparison after clearing denominators. If \(b=0\), the receiver has \(\tau_i=0\) and no effective outgoing transfer. One may simply set all transfers into that receiver equal to zero. The displayed formula also works, giving \(\lambda_i=1\) for \(q>0\).

**Proof.** The key cancellation is
\[
 \sqrt{s_k}=\sqrt{u_k+\tau_k/4}+\sqrt{\tau_k}/2.
\]
Consequently the affine-case difference equals \(M-N\), with
\[
 M=\sqrt{(u_j+\tau_j/4)\tau_i},\qquad
 N=\sqrt{(u_i+\tau_i/4)\tau_j}.
\]
For \(0\le\lambda<1\), apply weighted Cauchy to \(M\le(M-N)_++N\), giving
\[
 \lambda M^2\le (M-N)_+^2+\frac{\lambda}{1-\lambda}N^2 .
\]
The coefficient of \(\tau_j\) after moving the cross term in \(\lambda M^2\) across is
\[
 \frac{\lambda u_i+\lambda^2\tau_i/4}{1-\lambda}
 \le\frac{\lambda d+\lambda^2a}{1-\lambda}\le q .
\]
Indeed \(u+\lambda(s-u)^2/(4s)\) increases in each of \(s,u\) on \(0\le u\le s\), with zero value at the origin. This gives \((M-N)_+^2+q\tau_j\ge\lambda m_j\tau_i\). Its reverse uses the opposite part of the same square. The nonaffine argument of the draft remains unchanged. This proves the stronger transfer, including simultaneous use of both directions. If an independent bound \(\tau_i\le R\) is known, (A) can also use \(\min(a,R/4)\) in place of \(a\), by separately applying the bounds \(u_i\le d,\ \tau_i/4\le R/4\).

For \(b>0\), \(\lambda_i(q)\) is the inverse of the increasing convex function \((d\lambda+a\lambda^2)/(1-\lambda)\) on \([0,1)\). It is increasing and concave. The minimum with the constant cap preserves these properties. Choosing \(q/(q+d+a)\) already satisfies (A), and \(d+a=(b+d)^2/(4b)\le b\). Hence the new transfer dominates the draft's rule. For \(q>0,\ d<b\) the affine branch improves strictly when \(m_j>0\).

### Scalar sharpness for one adjacency

With only \(b_i,\bar u_i,m_j,L_{ji}\) supplied, assume \(m=m_j\ge L=L_{ji}\), \(b>0\) and \(q>0\). The coefficient above is the best uniform lower bound on \((E_{ij}+z\tau_j)/\tau_i\) when \(\tau_i>0\). This concerns one open gap only. Additional data at other normals can improve it.

Work in linear coordinates \((n_i\cdot(y-p),n_j\cdot(y-p))\). The polygon \(P\) is in the nonpositive quadrant and contains \((0,0)\). Any \(D>0\) is possible, e.g. with perpendicular edges of lengths \(1,D\).

For \(d<b\), use \(s_i=b,u_i=d,\tau_i=4a,\ u_j=m\). With \(\lambda=\lambda_i(q)\), choose
\[
 \tau_j=\frac{4a m(1-\lambda)^2}{d+a-a(1-\lambda)^2},\qquad
 s_j=\left(\sqrt{m+\tau_j/4}+\sqrt{\tau_j}/2\right)^2 .
\]
Adjoin \((d,m)\) to \(P\) to form \(F\) by convex hull and \((b,s_j)\) to \(F\) to form \(K\). Both supports relative to \(p\) are affine on the gap. Here \(N=(1-\lambda)M\), giving equality in the positive-part Cauchy argument and \(E_{ij}+z\tau_j=m\lambda\tau_i/D\). The joint projection is \(m\), so any required lower bound \(L\le m\) holds. If \(d=b\), use \(u_i=b-\epsilon\) in the construction and let \(\epsilon\) decrease to zero. 

For the cap branch, fix \(r>0\). Adjoin
\[
 (-(m-L)/r,m),\qquad(0,L)
\]
to \(P\) to form \(F\), then adjoin \((b,L-br)\) to form \(K\). Here \(s_i=b,u_i=0,s_j=u_j=m\). Before \(t_*=r/(1+r)\) the two support functions coincide. At \(t_*\) they take the common value \((1-t_*)L\), and on the final interval both are affine. The atom at the transition has zero cost. Thus \(DE_{ij}=L\tau_i\), including \(L=0\) by direct substitution on the outer interval. The joint projection equals \(L\). These constructions show sharpness of the minimum under the stated one-sided data. They make no claim about simultaneous equality on a closed polygon, fixed additional upper bounds at \(j\), or an additional lower bound \(m_i>0\).

## Optimizing an entire inactive chain

The following reduction applies to the original transfer as well as \(C^*\). Number the two receiving ends \(0,g+1\) with interior inactive indices \(1,\ldots,g\), and no outgoing transfer from the ends. Every feasible transfer system with nonnegative inactive coefficients is weakly dominated at both ends by a single split of one index's unit, followed by full outward relays. The two ends can represent the same active index.

To see this, let \(A=C_{ji}\) and \(B=C_{ij}\) on one adjacency. For \(d_i>0\), \(A(x)\le m_j x/d_i\) by (A), and similarly in reverse. Since \(m_k\le d_k\), this gives \(A(B(y))\le y\) and \(B(A(x))\le x\). If a \(d_k\) vanishes the outgoing transfer there is identically zero, so the same conclusion holds. Concavity and value zero at zero imply subadditivity. Suppose the opposing expenditures are \(x\) and \(y\). If \(x\ge B(y)\), replace them by \(x-B(y)\) and zero. The coefficient at \(j\) is unchanged, and
\[
 A(x-B(y))\ge A(x)-A(B(y))\ge A(x)-y .
\]
Thus \(i\) does no worse. Otherwise \(A(x)\le y\) and one uses the reverse replacement. This eliminates all opposed transfers without harming any coefficient.

Remove transfers ending at an interior sink with no outflow. Its new coefficient is one and the sources have gained budget. Repeat until every used arrow reaches an active end. The remaining arrows form a leftward prefix and a rightward suffix, possibly with unused intervening adjacencies. Select an interior source index \(k\) at the common start or in the unused part. Allocate its unit as \(x,1-x\) so as to dominate its old expenditures. Send every subsequent available unit toward the corresponding end, including each inactive node's own unit plus its incoming charge. Monotonicity ensures both terminal coefficients weakly improve.

For \(g>0\) it therefore suffices to consider \(g\) choices of source \(k\), with a single scalar parameter \(x\in[0,1]\) for each. Both terminal gains are concave in \(x\) by composition of increasing concave functions with affine inputs. Maximizing their weighted sum is a one-dimensional concave maximization for each \(k\). The draft's middle split is one feasible choice. A numerical proposal can be certified just by rounded-down relay values. No proof of numerical optimality is needed to use that assignment in the area inequality.

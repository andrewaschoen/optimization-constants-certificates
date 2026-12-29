# Charging the excess area along chains of normals

We give a refinement of the neighboring-normal argument of [Cutler, 2612.06216v1](https://hexagonmath.org/2612.06216v1), in the sections on the exact cost and on fitting another path. In an application \(F\) is the hull of already placed paths, \(P\) a fixed polygon inside every such \(F\), and \(K\) the eventual hull. Neither the initial placements nor the placements of any later paths have to be symmetric.

Let \(P\subset F\subset K\) be convex polygons with \(P\) of positive area. Take the cyclic outward normals \(n_i\) of \(P\) with lengths the corresponding edge lengths. Set
\[
 s_i=(h_K-h_P)(n_i),\qquad u_i=(h_F-h_P)(n_i),\qquad
 \tau_i=(s_i-u_i)^2/s_i
\]
with value zero when \(s_i=0\). Suppose there are verified bounds
\(0\le m_i\le u_i\le\bar u_i,\ s_i\le b_i\).
For consecutive edges \(i,j\) sharing vertex \(p\) write \(D_{ij}=|\det(n_i,n_j)|>0\). A lower bound \(L_{ji}\ge0\) on
\[
 \max\{n_j\cdot(y-p): y\in F,\ n_i\cdot(y-p)\ge0\}
\]
can always be taken zero. Raise \(m_j\) to at least \(L_{ji}\) when convenient.

**Transfer theorem.** Give every directed adjacency \(j\to i\) an arbitrary number \(z_{ji}\ge0\). Define
\[
 C_{ji}(z)=\min\left\{\frac{m_j z}{D_{ij}z+b_i},\
                      \frac{L_{ji}}{D_{ij}}\right\},\quad C_{ji}(0)=0,\qquad
 B_i=1+\sum_{j\sim i}C_{ji}(z_{ji})-\sum_{j\sim i}z_{ij}.
\]
Then
\[
                   \sum_i B_i\tau_i\ \le\ 2(|K|-|F|).             \tag{1}
\]
All transfers may be made simultaneously. In particular, one may use both orientations of the same adjacency. Each \(C\) is nondecreasing and concave. When \(m_j\ge L_{ji}\), the lower charge from Cutler's lemma, \(L_{ji}z/(D_{ij}z+b_i)\), is also valid and never larger.

**Proof.** Cutler's area identity gives
\[
  2(|K|-|F|)\ge\sum_i\tau_i+\sum_{\{i,j\}} E_{ij}.
\]
Here \(E_{ij}\) is the cost on the open angular interval between consecutive normals. The omitted atoms are nonnegative. We give the details of the dichotomy in that proof since we use its stronger conclusion. On the segment from \(n_j\) to \(n_i\), parameterized by \(t\in[0,1]\), put \(B=h_K-h_P,\ U=h_F-h_P\). Both functions are piecewise affine and convex there. We have \(0\le U\le B\). With \(D=D_{ij}\), the cost is
\[
 D E_{ij}=\int_{(0,1)} (B-U^2/B)\,dB'
      +\int_0^1(U'-UB'/B)^2\,dt
  =\int_{(0,1)}B\,dB'+\int_0^1U'^2\,dt-[U^2B'/B]_{0+}^{1-}.
\]
For the first equality use angular speed \(D/|n(t)|^2\) in the area identity and jumps of \(B'\) equal to \(D/|n(t)|\) times exposed edge length. The second follows by parts, extending \(U^2/B\) by zero at zeros of \(B\). The squared integrand is zero almost everywhere on any zero interval.

Let \(G\) be the greatest convex minorant of \(B\) with the endpoint values of \(U\). It is the lower convex envelope of the two prescribed points and the intermediate corners of \(B\). Replacing \(U\) by \(G\) decreases the displayed expression by \(\int(G-U)\,d(U'+G')\ge0\). On any subinterval where \(G\) is affine and \(B\) is positive at both ends \(a,c\), its contribution to \(DE_{ij}\) is at least
\[
 \frac{B(a) B(c)}{c-a}\left(\frac{G(a)}{B(a)}-\frac{G(c)}{B(c)}\right)^2 .
\]
Indeed the difference is \(\int_{(a,c)}(B-H)\,dB'\ge0\) where \(H\) interpolates the endpoint values of \(G^2/B\), so \(H\le G\le B\) there.

If \(G\) is affine throughout, we obtain
\[
 DE_{ij}\ge(\sqrt{s_j\tau_i}-\sqrt{s_i\tau_j})^2 .
\]
This is also true if an endpoint value of \(B\) vanishes. The right hand side dominates the **sum** of
\((\sqrt{m_j\tau_i}-\sqrt{b_i\tau_j})_+^2\) and its reverse, because each is bounded by its corresponding one-sided part of the displayed square. For \(z>0\), minimizing over the square root of \(\tau_j\) gives
\[
 \frac{(\sqrt{m_j\tau_i}-\sqrt{b_i\tau_j})_+^2}{D}+z\tau_j
 \ge \frac{m_j z}{Dz+b_i}\,\tau_i .
\]

Otherwise the first and last interior corners of \(G\) are points of contact with \(B\). Their two outer intervals have disjoint interiors. On the interval from the last corner \(t_*\) to 1, we have \(B(t_*)\ge U(t_*)\ge(1-t_*)L_{ji}\). If \(L_{ji}\tau_i>0\), the subinterval bound therefore gives at least \(L_{ji}\tau_i\) toward \(DE_{ij}\). The reverse interval gives \(L_{ij}\tau_j\), with a zero desired term requiring no proof. Thus in both cases
\[
 E_{ij}\ge C_{ji}(z_{ji})\tau_i-z_{ji}\tau_j+
           C_{ij}(z_{ij})\tau_j-z_{ij}\tau_i .
\]
Summing proves (1). \(\square\)

**Use on sparse price vectors.** Suppose \(2(|K|-|F|)\le R\) and we want an upper bound for \(\sum w_i s_i\), \(w_i\ge0\). Call an index active if \(w_i>0\). When all \(B_i\ge0\), (1) gives for arbitrary \(\lambda\ge0,\ w_i\le f_i\le\lambda B_i\)
\[
 \sum_i w_i s_i\le
 \lambda R+2\sum_i\bar u_i\left(f_i-\sqrt{f_i(f_i-w_i)}\right).    \tag{2}
\]
Indeed \(\tau_i\ge(s_i-\bar u_i)_+^2/s_i\). Subtract \(f_i\) times this lower bound from \(w_i s_i\) and maximize in \(s_i\), using the arithmetic-geometric mean inequality for \(s_i>\bar u_i\). The estimate works for arbitrary prices, including balanced triples that eliminate two translation coordinates and pairs eliminating just one.

For a fast choice of transfers, in each intervening chain of \(g\) inactive edges, send costs from the middle toward the two active ends. For odd \(g\) split the middle unit in halves. For even \(g>0\) the two middle units travel in opposite directions. Each subsequent inactive edge relays its own unit plus its incoming charge. Thus all inactive coefficients are nonnegative, even if some of the charges are rounded down before being relayed. Precompute for each index \(i\), direction \(d=\pm1\), and gap length \(0\le g<n\), with \(j=i+d\) cyclically,
\[
 b(i,d,0)=0,\qquad b(i,d,g)=
 \begin{cases}
 C_{ji}(1/2)&g=1,\\
 C_{ji}\bigl(1+b(j,d,g-2)\bigr)&g\ge2.
 \end{cases}
\]
Use \(1+b(i,-1,g_-)+b(i,1,g_+)\) at an active edge. For only one active edge both gaps have size \(n-1\) and describe opposite ends of the same chain. For every gap this dominates the half-unit rule. For a gap of size at least two, it strictly improves the old coefficient at a receiving end whenever \(L_{ji}b_i>0\) and \(m_j\ge L_{ji}\), prior to rounding.

**Obtaining lower projections.** If simultaneous lower projections of the points in \(F\) on the two normals relative to \(p\) are \((a_k,c_k)\), so are the corresponding convex combinations. Use \(m_j=\max(0,\max c_k)\). For \(L_{ji}\) use zero, any \(c_k\) with \(a_k\ge0\), and the quantity
\[
               (a_k c_l-a_l c_k)/(a_k-a_l)
\]
for \(a_k>0>a_l\), taking the maximum of the available candidates. This is a two-point certificate with no assumption on which point supports the unknown \(F\). One may restrict the pair search to especially promising indices. In particular a pair can improve over every individual point by an arbitrarily large factor.

**Scope.** This is an analytic strengthening of a rejection test. It does not by itself show that any prescribed box is rejected. Complete coverage, interval arithmetic and the verification of the other reductions are separate obligations.

## A stronger closed formula

The following refinement arose during [independent review](../review/cascade.md). In the affine case the cross terms in
\[
 \sqrt{s_j\tau_i}-\sqrt{s_i\tau_j}
   =\underbrace{\sqrt{(u_j+\tau_j/4)\tau_i}}_{M}
     -\underbrace{\sqrt{(u_i+\tau_i/4)\tau_j}}_{N}
\]
cancel, since \(\sqrt{s_k}=\sqrt{u_k+\tau_k/4}+\sqrt{\tau_k}/2\). Assume an upper bound \(R_i\ge\tau_i\), for example \(R\), and put
\[
 d=\min\{b_i,\bar u_i\},\quad a=\min\{R_i/4,(b_i-d)^2/(4b_i)\},
 \quad q=D_{ij} z
\]
taking \(a=0\) for \(b_i=0\). For \(z>0\) let
\[
 \lambda=\frac{2q}{q+d+\sqrt{(q+d)^2+4qa}}.
\]
In (1) we may use
\[
 C_{ji}(z)=D_{ij}^{-1}\min\{m_j\lambda,L_{ji}\}.                     \tag{3}
\]
This also works with any smaller nonnegative \(\lambda\). Equivalently check
\[
       d\lambda+a\lambda^2\le q(1-\lambda),\qquad 0\le\lambda\le1 .
\]
In particular \(q/(q+d+a)\) always works and \(d+a\le b_i\).

To prove it, first take \(0\le\lambda<1\). Then
\[
 (M-N)_+^2\ge\lambda M^2-\frac{\lambda}{1-\lambda}N^2
 =\lambda u_j\tau_i-
   \frac{\lambda u_i+\lambda^2\tau_i/4}{1-\lambda}\tau_j.
\]
The first inequality follows by minimizing the left side plus the quadratic penalty on \(N\). For \(0\le u\le s\) the expression \(\lambda u+\lambda^2(s-u)^2/(4s)\) is nondecreasing in each variable, so the numerator of the last coefficient is bounded by \(\lambda d+\lambda^2 a\). Here the alternative upper bound using \(R_i/4\) is immediate. This proves the affine branch of (3), including the limiting value one by continuity. The nonaffine branch and simultaneous summation are unchanged. As a function of \(q\), the positive solution is the inverse of the increasing convex function \((d\lambda+a\lambda^2)/(1-\lambda)\), or is one for \(q>0\) if \(d=a=0\).

## Integer implementation

[This implementation](continue/head.h) is inserted by [prepare.py](continue/prepare.py) into the checker. Scale every charge by \(2^{20}\), round downward, and cap the charge at 32. The quadratic inequality tests a suggested \(\lambda\) on a denominator of \(2^{24}\) using upward rounding of \(a\) to the support grid. Use the recurrence first for one nonzero price at a time. This gives \(\tau_i\le R/B_i\) with the singleton coefficient \(B_i\). Repeat the quadratic ceiling for \(s_i\) from Cutler's Step 2 with \(R/B_i\) rounded upward, then recompute the charges for the final pricing pass. Each pass is an implication conditional on the given box, so there is no fixed point assumption.

The mixed-area budget \(S=2q_0-2|P|\) for target area \(q_0\) gives \(\sum s_i\le S\). Subtract \(\sum m_i\) to get \(S'\), which may be replaced by \(\max(0,S')\). Then \(b_i\) may be capped at \(S'+m_i\), and another upper bound for the price is \(S'\max w_i+\sum w_i m_i\). The new code uses these improvements only when the original area test found a residual strictly below a positive mixed-area budget. Denominators used in transfers are positive because the normals are consecutive and each used transfer is positive. In the fixed grid the original budget cutoff is \(6\cdot10^{10}\), so its product with \(2^{20}\) fits in 64 signed bits. For \(z\) and \(B_i\) the scaled ceilings are \(33\cdot2^{20}\) and \(65\cdot2^{20}\) respectively. Mixed products for the charge and pair interpolation are calculated in signed 128-bit arithmetic. Acceptance requires a clean undefined-behavior sanitizer run as in the baseline checker.

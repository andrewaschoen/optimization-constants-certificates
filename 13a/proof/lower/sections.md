# An area relaxation by parallel sections

A lower-bound search must fit independently rotated paths in one convex body. Here is an alternative to enumerating the boundary order of their combined hull. It replaces the area objective by a linear cost on a family of support lines at prescribed abscissas. The bound has a uniform two-sided guarantee for every family of tests. Each path and its reflection can be included as two different tests. No relation on their two rotations is imposed.

## Sharp quadrature on an interval

Take \(0=x_0<x_1<\cdots<x_m=1\), \(m\ge2\). Set \(\alpha_i=\arcsin\sqrt{x_i}\), \(g=\max_i(\alpha_{i+1}-\alpha_i)\), and use
\[
 Q(f)=\sum_{i=1}^{m-1}\tfrac12(x_{i+1}-x_{i-1})f(x_i).
\]
This is trapezoidal quadrature with both endpoint heights counted as zero. For any nonnegative concave function on the interval
\[
 \cos^2(g)\int_0^1 f \ \le\ Q(f)\ \le\ \int_0^1 f .                \tag{1}
\]
The constant is best possible for each grid, and the optimal grid at a fixed count is \(x_i=\sin^2(i\pi/(2m))\). This last optimality holds even among arbitrary lower estimators depending only on the values at locations fixed in advance, on the class with endpoint heights zero.

To prove this, reduce to tents \(T_u\) of height one, apex \(u\in(0,1)\), with endpoints zero. Indeed the nonnegative concave piecewise linear functions with endpoints zero are positive combinations of tents, since each downward slope jump \(c\) at \(u\) contributes \(cu(1-u)T_u\). Approximate from below by finer interpolants, keeping the endpoints at zero, even for a function with nonzero one-sided limits there. The interpolants converge on the interior, and bounded convergence suffices. Nonnegative concave functions are bounded here by twice the midpoint value in the interior.

For \(x_i=a\le u\le b=x_{i+1}\) the only lost area of a tent is in \([a,b]\), a fraction
\[
 \frac{(u-a)(b-u)}{u(1-u)}
 =1-\frac{ab}{u}-\frac{(1-a)(1-b)}{1-u}
 \le 1-\big(\sqrt{ab}+\sqrt{(1-a)(1-b)}\big)^2 .
\]
The inequality is Cauchy–Schwarz with equality for \(u/(1-u)=\sqrt{ab/((1-a)(1-b))}\), or in the limit at the first or last interval. Its right side is \(\sin^2(\alpha_{i+1}-\alpha_i)\). This proves (1) and sharpness. The maximum gap is minimized uniquely by equal spacing in the \(\alpha\) coordinate. Finally any estimator that never overstates the integral must give at most \(Q(f)\) on the piecewise linear interpolant with the same data and zero endpoints. Such interpolants and tents are also realizable as section lengths of convex bodies.

## Reducing covering area to support-line cost

Let \(A(\mathcal F)\) be the infimum area for a family of bounded test paths \(\mathcal F\) admitting a bounded common convex cover. Use a free span \(D>0\), the slab \(0\le x\le D\), and one upper and one lower bounding line for every interior mesh index. Thus the candidate polygon is
\[
 P=\{(x,y):0\le x\le D,\quad
  \epsilon y\le H_i^\epsilon+p_i^\epsilon(x-Dx_i),\
  1\le i<m,\quad \epsilon=\pm1\}.
\]
Require \(P\) to meet both sides of the slab and to contain a direct placement of every test. Denote by \(B_m\) the infimum of the cost
\[
 D\sum_{i=1}^{m-1}\tfrac12(x_{i+1}-x_{i-1})(H_i^++H_i^-).
\]
Then for the optimal grid
\[
 B_m\le A(\mathcal F)\le B_m \sec^2(\pi/(2m)).                     \tag{2}
\]
For a general grid replace \(\pi/(2m)\) by \(g\). In fact every feasible cost \(B\) gives a cover of area at most \(B\sec^2(g)\), using the same polygon. For degenerate covers use arbitrarily small convex neighborhoods, and take closures without changing area. In the forward direction take any covering body, translate its horizontal range to \([0,D]\), and at each interior node choose supports of its upper and lower boundaries. These have finite slopes at interior nodes by concavity. On the section length, the right inequality of (1) gives cost at most the body's area. Conversely a polygon feasible for the linear cost has a nonempty section at every node by the slab condition and convexity. Its section length does not exceed the sum of the two specified heights there. The left inequality of (1) gives the desired area bound. No simplicity of the path or of the contact pattern is needed. For lower bounds on families containing the unit segment, one may additionally normalize the endpoints \((0,0),(D,0)\) of a diameter to be in the polygon and take \(D\ge1\), since the initial covering body admits that normalization. A given test family may also be used in the convention allowing reflections if that same convention is used on both sides of (2).

For finite polygonal tests the formulation has elementary polynomial constraints, one rotation vector and one translation per test. If \(D\) and the slopes are fixed, the placement inequalities are linear in the heights and the motion coordinates except for the unit circle constraint on each rotation vector. A lower relaxation on an angular arc can replace that arc by its convex hull. It must use the *same* rotation vector and translation for all points of a given test. Reflection of the endpoints alone would invalidate a direct lower certificate.

## A linear lower bound when contacts are confined

Normalize a diameter of length \(D\) to \([0,1]\times\{0\}\) by scaling the plane by \(1/D\). Denote by \(f_+\) and \(f_-\) the nonnegative upper and reflected lower boundary heights on \([0,1]\). Each is concave and has endpoints zero. For either sign put
\[
 H(p)=\max_{0\le x\le1}(f(x)-px),\qquad r(p)=-H'(p)
\]
at differentiability points. The contact abscissa \(r\in[0,1]\) is nonincreasing. We have
\[
 2\int_0^1 f(x)\,dx=\int_{\mathbb R}r(p)(1-r(p))\,dp.              \tag{3}
\]
Indeed \(r(p)\) is the length of \(\{x:f'(x)>p\}\) up to the exceptional countable set of levels of positive measure. Tonelli identifies the right side with the integral of \(f'(x)-f'(y)\) over \(0<x<y<1\). It equals \(\int_0^1(1-2x)f'(x)\,dx=2\int f\). The concave functions are continuous at the endpoints by the diameter disks, have finite total variation and are absolutely continuous, by integrating the derivative on interior subintervals and taking limits.

Suppose \(m_i\le r(p)\le M_i\) on each interval \([p_i,p_{i+1}]\) for \(1\le i<n\) up to null sets, with both bound sequences nonincreasing in \([0,1]\). Use the bounds \([m_0,1]\) to the left of \(p_1\), \([0,M_n]\) to the right of \(p_n\), consistent with this monotonicity. Then
\[
 \begin{split}
 2\int f\ \ge\ 
 &m_0(H(p_1)+p_1)+(1-M_n)H(p_n)\\
 &+\sum_{i=1}^{n-1}
 \big((1-m_i-M_i)(H(p_i)-H(p_{i+1}))+m_iM_i(p_{i+1}-p_i)\big).
 \end{split}                                                        \tag{4}
\]
This follows by dropping the nonnegative product \((r-m_i)(M_i-r)\) on each interval, including the tails. We use \(H(p)\to0\) at positive infinity and \(H(p)+p\to0\) at negative infinity, by the endpoint conditions. The finite-interval error is bounded by \((p_{i+1}-p_i)(M_i-m_i)^2/4\) on each interval. The collected coefficients of the support samples are all nonnegative since \(1-m_i-M_i\) is nondecreasing. Thus for fixed brackets, normalized scale and linear outer relaxations of the rotations one obtains a linear program. Its infimum over all admissible placement and support variables supplies a lower bound. A single feasible placement supplies no such conclusion. Summing the two signs bounds \(2|K|/D^2\).

For example, brackets can be proven with a contained polygon \(P_0\) and an outer body \(P_1\). At a specified slope, any possible contact point lies in \(P_1\cap\{(x,y):\pm y-px\ge h_{P_0}((-p,\pm1))\}\). Bound its abscissa by the extremes of this cut, and propagate by monotonicity to the neighboring intervals. One can also branch on a contact crossing a fixed abscissa. The gain and limitation of (4) are both explicit. It uses all the support samples at once with a separable error, but needs confinement or branching for good brackets. No numerical lower bound is claimed from this relaxation alone.

# The stationary two-packet band

Private computer-assisted proof. The [upper construction](RAMP-CERT.md) can be sharpened to
\[
         \boxed{\ell_{\rm knot}<2.78372114242498257877}.
\]
It uses a trefoil boundary up to reflection and an approximation by finitely many folds followed by smoothing. There is also a **conditional strict local minimum** of the untrimmed relaxed two-packet cost, allowing both packets and their exit and entry to vary. Neither the two-packet hypothesis nor the local restriction on the geometry has been proved for general near-minimizing bands.

## 1. Statement and dependencies

Use [RAMP-VARIATION §§1–5](RAMP-VARIATION.md). There \(X=(A,B,c,z)\), \(x=(A,B,c)\), \(s=\sqrt{1-c^2}\), \(j=\sqrt{1-z^2}\). Set
\[
 Y=(X,\rho,\sigma,\eta),\qquad
 \mathscr H(Y)=\frac{A+B}{e}+M+T+2Aj+\Phi+\eta G,\qquad
 G=w(z)-2Az .
\]
Here \(e=(1+c)/s,\ q=(A-cB)/s\), and \(\Phi\) is (4) in the cited note. The scalar \(\sigma\) is a dual variable, not the entry slack. Take the seven integers
\[
 (6166334723453524253984037,\ 3182113361897806131085985,\
 -2724809073953050564559550,\ 1787692096257825350349881,\
 2786840257750222532610818,\ 4932324202069109293066209,\
 2620053443213413765447967)
\]
times \(10^{-25}\) as center \(Y_c\). In the closed sup norm box of radius \(10^{-18}\) about this center, \(\nabla\mathscr H=0\) has a unique solution \(Y_*\). It satisfies
\[
    2.7837211424249825787688937\le \mathscr H(Y_*)
                    \le 2.7837211424249825787688938 .                  \tag{1}
\]
At that solution, both exterior displacement equations, the matching equation for the inner fan and the stationarity equations for geometry hold. The reduced Hessian of the matched cost in \(x\) is strictly greater than \(I_3\).

**Upper conclusion.** It suffices to use \(G=0\), the two matching moments from RAMP-VARIATION (5), the nonsingular dual block and the open geometric conditions. In particular this conclusion does not rely on the comparisons for arbitrary competing packets in [RAMP-INNER](RAMP-INNER.md) or [OUTER-LOWER](OUTER-LOWER.md). The signs in check.py put \(A,B,c,s,z,\Phi\) strictly inside [RAMP-CERT (3)](RAMP-CERT.md) apart from the separate slack test. They put \(e,b,D\) in the strict [OUTER-GEOMETRY (1)](OUTER-GEOMETRY.md) ranges and \(r,b,p\) in the order \(b<r<p<e\). They ensure \(1-eD>0\), hence valid denominators, and \(0<z<B/(2A)\). At the solution the exact slack is zero by the definition of \(D\). Do **not** apply a strict wall clearance assertion at zero slack.

Instead first move to a sufficiently small positive slack at fixed \(x\), solving the two moment equations in \(\rho,\sigma\) by the implicit function theorem. The strict bounds persist. Use the two step approximation and shooting arguments of RAMP-VARIATION §5. The scalar fan solution decreases on the whole interval by \(A+c>0\). At its matched endpoint the exit derivative of \(G\) is negative, and all regularity bounds of RAMP-CERT §3 apply at this root and in a sufficiently small neighborhood. For example \(A/(1-w)\) stays between its endpoint values and \(r=(A/(1-w)+y)/\sqrt{1-y^2}\) stays positive on the final piece. With positive slack held fixed, the limiting final determinant at \(QT\) is strictly positive. Therefore [OUTER-GEOMETRY §§4–5](OUTER-GEOMETRY.md) applies on sufficiently fine closed approximations. Their costs converge to the corresponding positive-slack value. Sending slack to zero last, then using arbitrarily small changes for trim, perturbation and [ordered smoothing](SMOOTHING.md) on each fixed finite polygon, gives a sequence of smooth embedded trefoil examples tending in cost to (1). The displayed strict upper threshold is a rational strictly above the right endpoint in (1).

**Comparison conclusion.** Under exactly the finite packet, end configuration and wall assumptions of RAMP-VARIATION §1, in some open neighborhood of \(x_*\), every competitor with admissible exit \(z\) and slack \(\varepsilon\) satisfies
\[
 \mathcal L>\mathscr H(Y_*)+\tfrac12\|x-x_*\|_2^2+
       .005|z-z_0(x)|+.0016\min(\varepsilon,.01).                     \tag{2}
\]
Indeed use the matched multiplier field and (12) of that note. The reduced Hessian remains greater than \(I_3\) on a small ball by continuity. Integrate along line segments and use its (3). This extra conclusion depends on the lower comparisons for arbitrary packets, with their own hypotheses. No numerical radius for this neighborhood is asserted here.

## 2. Arithmetic check

Use [the archived source](../results/5c95fb4bbeaf/mini-input/) and [the receipt](../results/5c95fb4bbeaf/run.log), exit zero. Replay by running Python 3.10 or later in isolated mode with bytecode disabled and assertions enabled, using the trusted input directory on the mini. The entry point is

~~~sh
/opt/homebrew/bin/python3 -IB check.py
~~~

Require ROOT PASS and SECOND VARIATION PASS. Endpoint pairs are multiplied by the indicated power of ten and rounded out to integers. The program uses only Python integers and rational arithmetic for proof tests. Clocks, and floating point representations in diagnostic error messages, have no proof role.

In arith.py closed intervals have integer endpoints divided by \(2^{160}\). Division rounds out using floor and minus floor of the negative. Reciprocals require zero exclusion. Square roots use integer square root and the next integer. Products take all four corners. For the arctangent use the two adjacent sums described in RAMP-VARIATION §7, ending with powers 70 and 71, after verifying \(0<a<1/4\). Differentiation uses the two exact identities there. Sparse polynomials of degree at most two in seven perturbations represent the value and Taylor coefficients, with the repeated-index second coefficients half the corresponding derivatives. Truncation after degree two is exact for these coefficients. A missing coefficient denotes an exact zero. The program evaluates coefficient intervals on the whole parameter box with independently initialized unit first derivatives, not a quadratic approximation to the box range.

## 3. Certified integration including derivatives

All time series below have coefficients in the preceding truncated polynomial algebra. Equivalently apply the ordinary Taylor theorem separately to each of the parameter derivatives including its factorial divisor. All data are analytic away from the checked denominator zeros.

For any positive scalar polynomial \(D=\sum D_i h^i\), write \(E=D^{-1/2}\). The rule invroot in flow.py starts from \(D_0^{-1/2}\) and uses \(2DE'+D'E=0\), giving
\[
 E_i=-\frac{\sum_{j=1}^i(2i-j)D_jE_{i-j}}{2i D_0}.
\]
For the middle quadrature set \(d=1-B-A,\ t=A+d\tau\), \(0\le\tau\le1\). The integrand in \(\tau\) is
\[
 sd t(1-t)\left(A^2(1-t)^2+B^2t^2+2cABt(1-t)-s^2t^2(1-t)^2\right)^{-1/2}.
\]
Divide \([0,1]\) into eight equal intervals. Integrate the degree-23 Taylor polynomial at each midpoint exactly over the symmetric interval. Bound the remainder by the integral of the nonnegative 24th power times a degree-24 coefficient enclosure computed with center varying over the entire cell. Positivity of the radicand is checked even on these full cell ranges.

For the fan use \(d=z-c,\ y=c+d\tau,\ D=1-y^2\) and \(P=w-w^2/2,\ U=w-w^2=2P-w\). The differential equations for \(w,T\) become
\[
 DP'=-d(Aw+yU),\qquad T'=dwD^{-1/2}
\]
in normalized time. Use fourteen equal steps. At a series center with abscissa \(y_0\), \(D_1=-2dy_0,\ D_2=-d^2\). With negative indices taken as zero, compute the next coefficients by
\[
\begin{aligned}
 (i+1)D_0P_{i+1}
 &=-d(Aw_i+y_0 U_i)-d^2U_{i-1}-iD_1P_i-(i-1)D_2P_{i-1},\\
 (1-w_0)w_{i+1}&=P_{i+1}+\tfrac12\sum_{j=1}^i w_jw_{i+1-j},\\
 (i+1)T_{i+1}&=d\sum_{j=0}^i w_j E_{i-j}.
\end{aligned}
\]
For the remainders first validate a tube for the augmented \(w\) system. If the current coefficient vector lies in \(W_0\), take \(h=1/14\), \(Y=y_0+d[0,h]\) and require a product of intervals \(W\) satisfying
\[
        W_0-[0,h]dW\big(A/(1-W)+Y\big)/(1-Y^2)
                        \ \subset\ \operatorname{int}W.
\]
The expression is evaluated with parameter derivatives, including those of \(Y\). The interval check uses \(0<w<1/2\). Inclusion implies containment throughout the step by the first-exit argument and ordinary continuation on a compact regular domain. The absent coordinates for the three variables not entering the flow vanish identically. At an absent coordinate retained as exactly zero on both sides, the vector field is identically zero in that coordinate on this subspace, so uniqueness suffices. The widening procedure is only a search for an enclosure. A failing test stops the calculation. Use the recurrence through degree 23 at the initial time, and bound the degree-24 remainder by the same recurrence with \(w_0\) in \(W\), \(y_0\) in \(Y\). Evaluate by Horner's rule. The integral \(T\) is additive and its prior value does not enter the recurrence.

## 4. Contraction, curvature and cost

One rational midpoint Newton correction rounded to a denominator of \(10^{25}\) chooses the center. Its accuracy is unnecessary once the following tests succeed. At that center let \(C_0\) be the exact rational inverse of the midpoint of the interval Hessian. Enclose the map \(Y\mapsto Y-C_0\nabla\mathscr H(Y)\) on the specified box by its center image plus its interval derivative times the centered box. In the receipt every absolute row sum of the derivative is at most \(7\cdot10^{-15}\). The image lies within \(10^{-25}\) of \(Y_c\) in each coordinate. Thus the contraction theorem gives the stated unique root. All matrix operations after choosing \(C_0\) use outward intervals.

The leading principal minors of the negative dual Hessian exceed \(5.07,1.02\). For the reduced Hessian use the tangent matrix \(S=(I_3;-G_x^T/G_z)\) and the exact Schur complement in RAMP-VARIATION (12), with the inverse of a two by two matrix evaluated by its adjugate. After subtracting the identity the three leading principal minors exceed \(52,753,3584\). These tests prove the asserted positivity. Finally apply Taylor's theorem from the stationary point to the center. The correction to the center value is at most \(\tfrac12 10^{-36}\) times the sum of the absolute upper bounds for the 49 Hessian entries on the box. This gives (1). A previous floating point estimate \(2.783721142419\) was too low and is superseded by these bounds.

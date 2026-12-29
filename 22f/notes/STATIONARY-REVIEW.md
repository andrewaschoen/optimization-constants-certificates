# Independent static review of the stationary packet certificate

29 December 2026 UTC. I reviewed the four files in [the archived input](../results/5c95fb4bbeaf/mini-input/), the [receipt](../results/5c95fb4bbeaf/run.log) and the zero exit code, [STATIONARY](STATIONARY.md), and the analytic and approximation arguments in [RAMP-VARIATION](RAMP-VARIATION.md). I compared the geometry with [RAMP-CERT](RAMP-CERT.md), [OUTER-GEOMETRY](OUTER-GEOMETRY.md) and [TWO-PHASE](TWO-PHASE.md), and checked the lower-bound interface with [RAMP-INNER](RAMP-INNER.md) and [OUTER-LOWER](OUTER-LOWER.md). I did not rerun the programs.

**Verdict.** I find the reported arithmetic sufficient for the strict smooth upper bound \(2.78372114242498257877\) and for the conditional local estimate in STATIONARY (2). The receipt encloses the limiting stationary cost in
\[
 [2.7837211424249825787688937,\ 2.7837211424249825787688938].
\]
The margin to the displayed upper bound is at least \(1.1062\cdot10^{-21}\). The construction uses convergence with no prescribed number of creases. The lower estimate concerns finite, untrimmed packets subject to the specified planar end and wall data. It does not establish a lower bound for arbitrary smooth bands.

One wording issue at review time was that RAMP-VARIATION §1 restated the \(FG\) hypothesis more strongly than RAMP-INNER §9 now needs. The latter excludes intersection of the relative interior of \(FG\) with open plate interiors but permits coincidence at folds. The stronger version is valid too, and the approximants satisfy it. I reported this distinction to the lead.

## 1. Analytic problem actually computed

The independent variables, in order, are \(A,B,c,z,\rho,\sigma,\eta\). All seven are varied in the root test. In particular the last three variables are independent multipliers. The gradient and Hessian come from a single scalar
\[
 \mathscr H=(A+B)/e+M+T+2Aj+\Phi+\eta(w(z)-2Az).
\]
The test is for the gradient of this scalar, with the linear dependence on \(\eta\) retained. The Hessian of the objective in seven variables is indefinite, as it should be.

At fixed geometry and \(t\), substitute \(u=d/(1-td)\). The function minimized for \(\sigma I\) becomes
\[
 \sigma+2(\sigma t-\rho)u+\kappa(t)u^2,
 \qquad \kappa(t)=1-\sigma-2\rho t+\sigma t^2>0.
\]
The unrestricted minimizer is \((p-t)/(k+(p-t)^2)\), with \(p=\rho/\sigma,\ k=(\sigma(1-\sigma)-\rho^2)/\sigma^2\). Clipping to the fixed interval gives the plateau, decreasing ramp and zero piece of the actual \(d\). At the left interface \(r=p-kD/(1-pD)\), \(1-rD=H/(1-pD)\), using the scalar \(H=(1-pD)^2+kD^2\) of RAMP-VARIATION. Hence the plateau integral is \((1-pD)(r-b)/(1-bD)\), the ramp integral is \(\sqrt{k}\arctan(\sqrt{k}D/(1-pD))\), and the zero interval contributes \(e-p\). This gives (4), including both factors of two. The source evaluates its last term as
\[
 2\delta D\,U(\delta D^2/v^2)/v,\qquad
 v=\sigma-\rho D,\quad \delta=\sigma(1-\sigma)-\rho^2 .
\]
All square roots use the positive branch, \(v>0\) and the arctangent argument has the intended sign.

The two moment identities follow by differentiating the minimized functional in \(\rho,\sigma\). Derivatives of the optimizer drop out in the ramp and it is fixed on the clipped pieces. The moment densities have the same limiting values on both sides of each interface. Thus another differentiation gives the Gram matrix (6), with factor four. For example the derivative of \(2u(1+tu)\) is \(2(1+2tu)u_\lambda\), giving the claimed negative sign for \(\mathscr J_{\rho\rho}\). The ratio in (6) has derivative \((1+p^2+k)(k+(t-p)^2)/(p^2+k-t^2)^2\). This proves strict definiteness when the ramp is nonempty, independently of the printed signs. The determinant estimate uses \(\tfrac12\int_r^p\int_r^p(t-t')^2dt\,dt'=(p-r)^4/12\). The saturated set is convex in the dual variables since \(\sigma N=\rho(1+bD)+(D-b)\sigma-D\) and the other restrictions are the disk and linear cuts stated there.

I also obtain \(I_b=-H/(1-bD)^2\) and \(I_D=-N^2/((1-bD)^2 H)\). Differentiating these recovers (7)–(9). The sign of \(D_z\) follows by differentiating \(\arctan D=\arctan((A-z)/j)-\arctan b\). The exit derivative of the inner cost \(R\) is exactly \(G/j\). Thus at a matched exit \(\eta=-\mathscr J_z/G_z>0\). The moving-initial-point identities (15)–(16) follow from \(w_c=-f_0w_B\) and \(T_c=-B/s-f_0T_B\). The program differentiates the rescaled equation directly instead of relying on these alternate formulas.

The reduction uses \(S=(I_3;-G_x^T/G_z)\). For an infinitesimal variation in \(x\), the matching multipliers satisfy \(\lambda'=\mathcal D^{-1}\mathcal C^T\). Twice differentiating the constraint gives the term \(+\eta S^TG_{XX}S\) in the reduced cost and the dual elimination gives \(+\mathcal C\mathcal D^{-1}\mathcal C^T\). Both signs agree with the code. In particular a test of \(S^T\mathscr J_{XX}S\) alone would not suffice. The affine alternative (13) is the completed square for the same quadratic form.

## 2. Fixed-point arithmetic and differentiation

The batch script enables failure propagation and invokes Python with isolated mode and disabled bytecode. The arithmetic module checks that assertions are enabled. It uses integer endpoints divided by \(S_0=2^{160}\). I checked all elementary operations, including the order of the endpoints in reciprocal on a negative interval. Python floor and minus the floor of the negative give the two directed roundings. The four endpoint products suffice even when both intervals straddle zero. The integer square root and the next integer enclose the positive square root. Absolute values at a sign change use lower endpoint zero. Decimal strings and the trial Newton step use rational arithmetic. The printed interval pairs use integer rounding at the indicated decimal scale. Floating point appears in diagnostic rendering and timing only.

The sparse polynomial keys represent ordinary Taylor monomials through degree two. Sorting the two singleton indices is the only nontrivial ordering required by multiplication. Only exact zero intervals are removed. The Hessian extractor doubles repeated indices only. Composition uses the first derivative and half the second derivative on the nonconstant part, with \(2/x^3\) for reciprocal and \(-1/(4x^{3/2})\) for square root. This evaluates enclosures of derivatives at every parameter in the prescribed box. No truncation in the *width* of that box is used.

For \(U(a)=\arctan(\sqrt a)/\sqrt a\), the assertion gives \(0<a<1/4\). The partial sums ending in powers 70 and 71 enclose the value. The loop leaves the next term with denominator 143 and the correct negative sign. The derivative code uses
\[
 2aU'=(1+a)^{-1}-U,\qquad 2aU''=-(1+a)^{-2}-3U',
\]
so no separate tail estimates on differentiated series are needed.

## 3. The two validated integrations

For \(E=D^{-1/2}\), equating coefficients in \(2DE'+D'E=0\) gives the factor \(2i-j\) in the recurrence for \(E_i\). This works in the parameter Taylor algebra as well. In the middle integral, changing \(t=A+(1-B-A)\tau\) gives the numerator \(s(1-B-A)t(1-t)\) and radicand
\[
 A^2(1-t)^2+B^2t^2+2cABt(1-t)-s^2t^2(1-t)^2.
\]
The polynomial convolutions in the source implement exactly these expressions, also differentiating \(t\) and the change of scale. Eight cells of half-width \(1/16\) are used. In each, a degree-23 polynomial at the midpoint is integrated by its even terms. The degree-24 coefficient evaluated with center varying over the entire cell, multiplied by \(2(1/16)^{25}/25\), encloses the integrated remainder because the 24th power is nonnegative. Odd cancellation is used only for the polynomial. The radicand check is repeated at the variable centers.

For the fan, \(d=z-c,\ y=c+d\tau,\ D=1-y^2,\ P=w-w^2/2,\ U_1=w-w^2=2P-w\) give \(DP'=-d(Aw+yU_1)\). At coefficient \(i\) the terms besides \((i+1)D_0P_{i+1}\) are \(iD_1P_i+(i-1)D_2P_{i-1}\) on the left, and \(-d(Aw_i+y_0U_{1,i})-d^2U_{1,i-1}\) on the right. Recovering \(w_{i+1}\) requires just the interior products of the coefficients of \(w\) and division by \(1-w_0\). The integral coefficients use \(T'=dwE\), so setting the constant of the local integral to zero and adding increments is correct.

For each of the fourteen steps the tube uses the entire range \([0,1/14]\) for both elapsed time and the shifted abscissa. The interval map encloses the integral Picard map for the augmented state consisting of \(w\) and all its parameter Taylor coefficients. Its strict containment proves the tube by continuation, since the fields are regular on the checked range. One detail worth spelling out is the sparse test. If a coordinate is absent from both the candidate and image, both intervals there are exactly zero. The initial enclosure in that coordinate is zero, by the inclusion of elapsed time zero, and the derivative enclosure is zero since the slab has positive length. Thus this coordinate stays zero on the invariant subspace used in the test. Equivalently the Picard map preserves the closed product including all singleton coordinates, and is contractive there in a sufficiently strongly exponentially weighted sup norm by bounded derivatives. No assumption of strict interior in a singleton coordinate is needed.

The two evaluations of the time recurrence give the point-centered coefficients through degree 23 and a slab enclosure of the degree-24 coefficient. Horner evaluation starts with the latter and then processes all 24 ordinary coefficients in reverse, giving the right remainder power. This is valid componentwise by the ordinary Taylor theorem for each parameter derivative, including the dependence on the end parameter \(z\) via the rescaling. The intermediate times in the separate remainder bounds need not coincide.

## 4. Root, Hessian and cost receipt

The preliminary rational Newton correction and rounding merely choose the center. Its seven printed integers coincide in order and sign with STATIONARY §1. The exact rational center and the exact sup cube of radius \(10^{-18}\) are contained in the two outward enclosures passed to the tests. The rational inverse of the midpoint Hessian defines a fixed matrix \(C_0\), with its entries enclosed before matrix products. On the cube the receipt implies
\[
 \|I-C_0\mathscr H''\|_\infty\le 70\cdot10^{-16},
 \qquad
 \|(Y-C_0\nabla\mathscr H(Y))-Y_c\|_\infty\le10^{-25}.
\]
The second estimate already includes the center residual and the derivative contribution. Hence the map is contractive into the exact cube. The norm estimate also implies nonsingularity of \(C_0\), proving existence and uniqueness of the stationary root in that cube. No larger uniqueness domain is implied.

The dual block's two leading principal minors exceed \(5.07\) and \(1.02\). The printed shifted geometry test specifically succeeded at shift **one**. Its leading principal minors exceed \(52,753,3584\), respectively. The implementation would also accept a smaller shift, so a future replay asserting the same theorem should check the printed shift as well as the two PASS lines. The root test includes \(G_z<-1.23\). Thus the two implicit eliminations are justified. The shifted Hessian stays positive in some open neighborhood by continuity.

The cost is bounded by Taylor expansion **from the stationary point to the center**, where the first derivative at the former vanishes. Half the squared cube radius times the sum of the 49 absolute Hessian bounds is a valid correction in either direction. The report at scale \(10^{25}\) yields the enclosure at the start of this note. The final explicit source assertion uses the slightly wider pair ending in 76 and 78 at scale \(10^{20}\). It is the finer printed enclosure that certifies the threshold ending in 77. A future replay should check this printed enclosure too.

## 5. Closure and the zero-slack issue

The root tests establish all required open bounds in RAMP-CERT (3) other than its old positive slack. They also place \(e,b,D\) strictly inside OUTER-GEOMETRY (1) and certify all three nonempty zones. At the matched root the positive denominator and branch conditions for the middle and final fan follow directly from these parameters. For example the middle estimate in OUTER-GEOMETRY gives \(r>.50\), and in the final phase \(A/(1-w)\) decreases from \(A/(1-B)\) to \(A/(1-2Az)\), with both endpoint values between .788 and .906. This also gives \(r>.51\). The decreasing solution has an ordinary regular extension at both ends of the final phase. These checks require no error estimate for the old witness polynomial at new data.

The stationary value belongs to the **zero-slack limit**. For fixed \(x\), first set \(\nu=(A-z)/j-\varepsilon\), with \(\varepsilon>0\) small. The invertible dual block solves the true moment equations in \((\rho,\sigma)\) continuously and analytically for these new data, varying \(z\) nearby too. The ramp height is strictly decreasing with derivative \(-k/(k+p(p-t))^2\). Replacing the ramp by steps sampled at the midpoints of equal intervals in \(v=(t-r)/(p-r)\) gives strict drops, including the two joins. The profile, its parameter derivatives at fixed \(v\), and the moment denominators have uniform bounds on a fixed compact neighborhood. Keeping the integration variable in the moment kernels exact, one gets \(C^1\) convergence of the two integrated moments in the parameters. A contraction using the inverse of the limiting moment Jacobian then solves the two **actual step** equations for every sufficiently large step count and for all nearby \(z\). The multipliers obtained this way need not be stationary for a stepwise minimization.

The inner fan shooting in \(z\) is independent because \(x\) stays fixed. The mismatch in the \(y\) coordinate is \(y_H-z\) with \(w(y_H)=2Az\), so its derivative is \(2A/w'(y_H)-1<-1\). The uniform estimates for \(m^2\) middle and \(m\) last steps in TWO-PHASE give exact finite zeros tending to \(z_0\). The transition offset has the correct sign since the final-phase first displacement is order \(m^{-1}\) and the previous bias order \(m^{-2}\). The exterior moment solutions remain available at these actual zeros.

In particular \(T-F=\varepsilon d_9\) on the closed polygons. At the matched limiting fan endpoint the determinant against \(T-Q\) is \(\varepsilon/(1-2Az_0)>0\). The ratio \(f/m\) increases through both phases while \(\Re(T-Q)<0\), so this is the tight sign after normalizing by the positive real component of the fan vector. Fixing positive slack before refinement is necessary. Once fixed it ensures strict separation for all sufficiently fine approximations. At \(EP,FG\) the supporting half-plane tests and the strictly positive mate at each tested crease give separation after symmetric trim. They also imply the stronger crosscut exclusions for the inner comparison before trimming. For the final plate at \(FG\), its preceding crease has a positive mate, and every interpolated open crosscut before the terminal one retains it. The odd supporting lines pass through \(Q\), excluding it from every open fan plate. The exterior first path lies above or on the horizontal wall.

The other geometric tests apply uniformly for sufficiently close data. The exterior path has strictly decreasing ordinate apart from its single horizontal first-edge motion and its intermediate heights are below .587, while the fan increases in height to above .739. The final intermediate fan midpoint is below .485, below \(M_9\). This gives the stated high-over-low descending diagram after generic perturbation. The signed crossing test runs from positive to negative difference, giving projected writhe \(+1\). The exterior signs sum to \(-1\), the fan to \(+1\), and the join into piece 9 adds \(+1\). The linking magnitude is three. The ordered smoothing and core arguments therefore yield the trefoil boundary up to reflection.

Lengths converge at each fixed positive slack by the fan sums and step integrals. Sending slack to zero gives the stationary cost by continuity. Trim, perturbation and smoothing errors can be arbitrarily small for each fixed finite polygon. No uniform rates over all the polygons or lower bounds for their shrinking separations are required.

## 6. Local comparison with freely varying exit and entry

The exterior potential argument is valid for arbitrary fixed admissible multipliers. The two wrap thresholds exceed 1 while \(q+\Phi<1\), using the trial height zero and \(0<2\sigma<1\). Thus no competing exit needs to satisfy the displacement equations for its own pointwise minimizer. The joint endpoint cost is exactly \(X+W\cdot Q+2Aj\) plus the inner variable cost, since the entry offset cancels. The inner strict bound is RAMP-INNER (6) with the maximum of the two final times.

For \(z\ge z_0\) one has the matched final time as a lower bound and \(j(X_*+2Aj)' >.330-.320=.010\). For smaller \(z\), the time gain exceeds \(.498(z_0-z)\) by integrating the lower bound \(w(y)\ge w(z_0)(1-y)/(1-z_0)\) up to the target, while the exterior loss is below \(.45(z_0-z)\). The term \(2Aj\) only increases on this side. The stated price .01 is therefore conservative on both sides. The strict inequality at a matched exit comes from the middle part of the finite inner comparison.

On \(.17\le z\le.19\), lowering the allowed \(\nu\) by at most .01 retains the hypotheses of the exterior potential. The estimate \(D>.38\) for the original cap follows on this entire interval by the corner \(A=.615,-c=.275,z=.19\), independent of which side of \(z_0\) it is on. The lowered cap has \(.36<D<.45\) since \(D_\nu<1.203\). With \(b<.056\), the value of \(N\) exceeds \(.504(.7435)-.3285=.046224\) up to strict endpoints. The plateau stays present. Also \(D_\nu>.82,\ 2\sigma>.97,\ H<1,\ m\le1\). Hence \(-2\sigma I_DD_\nu>.97(.046)^2(.82)>.0016\). Outside this exit interval and with \(.175<z_0<.185\), the unused half of the exit price exceeds \(.005(.005)>.0016(.01)\). This establishes the stated uniform capped slack price.

For each \(x\) in a sufficiently small ball freeze the matching dual field at its own matched exit in this comparison. The reduced gradient vanishes at the certified point and its Hessian exceeds the identity on a smaller ball. Integration along a straight segment proves STATIONARY (2), including its coefficient \(1/2\). The approximation above also gives sharpness of the matched relaxed cost at each such fixed \(x\). The auxiliary geometry may vary during trim and smoothing. No persistence of the local lower estimate through arbitrary smooth perturbations has been inferred.

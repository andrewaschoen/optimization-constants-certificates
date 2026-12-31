# Compulsory overlap in translative tetrahedron packings

Andrew Adams Schoen · 31 December 2026 · proposed bound for [102f](https://teorth.github.io/optimizationproblems/constants/102f.html), pending independent review

For the tetrahedron with even-parity vertices in $\{\pm1\}^3$, I obtain

$$
\delta_T(T) \le 0.36735328.
$$

The corresponding translative cuboctahedron bound is $0.9183832$. The proof uses the negative part of Felix Kamieth's degree-38 auxiliary function at separations up to $24/5$. At this scale the auxiliary balls centered at the translations cover space almost eight times on average in a packing competitive with $18/49$. Counting their overlaps gives a quantitative loss in the upper bound. No contact graph or periodicity hypothesis is needed.

## 1. Input and new inequality

Write $s=8/9$, $V_T=8/3$ and $C=(T-T)/2$. The forbidden open set for center differences is $\operatorname{int}(2C)$, given by $\|x\|_\infty<2$ and $\|x\|_1<4$ simultaneously. This follows by taking the convex hull of the pairwise vertex differences and using $\operatorname{int}(T)-\operatorname{int}(T)=\operatorname{int}(T-T)$. Since $C$ is centrally symmetric, it gives the identical exclusion test. Removing eight unit corner simplices from the cube of side two gives $\operatorname{vol}(C)=20/3=(5/2)V_T$.

Use the polynomials $P,Q$ in [Kamieth v2, exact data and specifications](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/tree/eb65daf234172486cc8039e75a7a8c0b7ab4c09f). In the original tetrahedron coordinates put

$$
F(x)=\frac{P(sx)}{P(0)}e^{-s^2|x|^2},\qquad I=\int_{\mathbb R^3} F(x)\,dx .
$$

Here and below $|\cdot|$ is Euclidean. With the $e^{-2\pi i x\cdot u}$ convention, $\widehat F(u)=(\sqrt\pi/s)^3Q(\pi u/s)e^{-\pi^2|u|^2/s^2}/P(0)$. The input certificate proves $P(0),Q(0)>0$, $Q\ge0$, $F\le0$ on the entire allowed exterior, and

$$
V_T/I=\frac{8s^3P(0)}{3\pi^{3/2}Q(0)}\le B=\frac{367354766}{10^9}.
$$

The new, separately checked estimate is

$$
-F(x)\ge \alpha h(|x|) \quad(x\notin\operatorname{int}(2C)),\qquad
\alpha=\frac{29}{50000000},\quad D=\frac{24}{5},
\qquad h(r)=\left(1-\frac rD\right)_+^2\left(1+\frac r{2D}\right).
\tag{1}
$$

The positive part is taken before squaring. Outside radius $D$ this is the input exterior inequality. The compact verification is described in Section 3.

## 2. From pairs to an arbitrary packing

Every allowed displacement has length at least two. Consequently a bounded region contains only finitely many centers, the entire set is countable, and fixed-width shells of radius $R$ contain $O(R^2)$ centers by disjoint unit balls. Thus the upper density in the problem equals $V_T$ times the limsup of the center counts per unit ball volume, including for outer volume and with contacts allowed.

Choose a sequence $R\to\infty$ realizing that limsup. Write $X_R$ for the centers in $B_R$, $N=|X_R|$ and $\rho=\lim N/|B_R|$. We may assume $\rho\ge \rho_0=27/196$, since otherwise the density is below $18/49$.

The energy of the finite set satisfies

$$
\liminf \frac1N\sum_{x,y\in X_R}F(x-y)\ge\rho I.
\tag{2}
$$

Indeed, the bilinear form $\iint F(x-y)\,d\mu(x)\,d\nu(y)$ on finite real measures is positive semidefinite by Fourier inversion and $\widehat F\ge0$. Apply Cauchy–Schwarz to counting measure on $X_R$ and Lebesgue measure on $U=B_{R+\sqrt R}$. The cross term is $N(I+o(1))$ by the absolute tail integral of $F$ beyond $\sqrt R$. The second measure has energy $|U|(I+o(1))$ since $|U\cap(U+z)|/|U|\to1$ for fixed $z$, with dominated convergence. This proves (2).

Let $A$ be the ball of diameter $D$ and $V=\pi D^3/6$. The ratio $|A\cap(A+z)|/V$ is $h(|z|)$ by integrating the two spherical caps of height $(D-|z|)/2$ for $|z|\le D$. Put $m=\sum_{x\in X_R}1_{x+A}$, supported in $W=B_{R+D/2}$. For every integer $m$, $(m-7)(m-8)\ge0$. Thus

$$
\frac1N\sum_{x\ne y\in X_R}h(|x-y|)
=\frac1{NV}\int_W m(m-1)
\ge 14-\frac{56|W|}{NV}.
$$

This counts ordered pairs exactly, including in regions of high multiplicity. Combining the diagonal $F(0)=1$, (1) and (2) gives

$$
V_T\rho\le B\left[1-\alpha\left(14-\frac{56}{\rho_0V}\right)\right]<0.36735328 .
$$

The final strict comparison only needs $\pi>3.14159$. The right side is uniform in the initial packing. The corresponding bound for $C$ follows from the same center count.

## 3. Exact verification on the compact exterior

Only the rational polynomial and integer coefficients in the pinned JSON are required. In squared variables the one-dimensional signed basis has coefficient $(-8)^j(2a)!/((a-j)!(2j)!)$ at degree $j$ in $(-1)^a H_{2a}(\sqrt2 z)$. Sum the distinct permutations in each orbit of the file's q_int. This reconstructs the exact numerator of $P$. Its common denominator cancels against $P(0)$.

Sort absolute coordinates as $x\ge y\ge z\ge0$. Every accepted cell has a lower bound on $-P(sx,sy,sz)/P(0)$ at least $\alpha$ times an upper bound on $e^{s^2r^2}h(r)$, where $r^2=x^2+y^2+z^2$. Bernstein basis functions are nonnegative with sum one. A cell failing the test is bisected until its children pass or the checker raises an error.

* For $x\ge2$ and $r\le D$, the box for $(x^2,y^2,z^2)$ is $[4,24]\times[0,24]^2$. Discard boxes that miss the chamber or lie beyond the support. In the other boxes lower coordinate endpoints may be replaced by suffix maxima and upper endpoints by prefix minima when bounding the radius. Convert the negative polynomial to a tensor product of Bernstein bases of degree 19, using the identity $t^j=\sum_{i\ge j}\binom{i}{j}B_{i,19}(t)/\binom{19}{j}$. Subdivision uses exact midpoint averages.
* For $x\le2$, the sorted region $x+y+z\ge4$ is the tetrahedron with vertices $(2,1,1),(2,2,0),(2,2,2),(4/3,4/3,4/3)$. For example its barycentric coordinates in that order are $(x-y),(y-z)/2,(x+y+z-4)/2,3(2-x)/2$. Homogenize in four variables to degree 38. The affine substitution in the checker sends $(d,c,a,b)$ to $(6a+4b+6c+6d,6a+4b+6c+3d,6a+4b+3d,3(a+b+c+d))$ before the factor $s$ is applied to the first three entries. The common scale is $27^{38}$ in the integer numerator. Compare each homogeneous coefficient after dividing by its multinomial coefficient. Bisection halves an edge by replacing one vertex with its midpoint in each child. The squared radius is at least $16/3$ by Cauchy–Schwarz and at most the maximum at the vertices.
* If $l\le r^2\le u$, monotonicity gives $h(r)\le h(\sqrt l)$. Round $\sqrt l/D$ down using integer square root. With $v=s^2\min(u,D^2)$ and $n=2^{24}$, use $e^v\le(1-v/n)^{-n}$, rounding the reciprocal and each subsequent square up in units of $2^{-48}$. All comparisons are rational.

## 4. Reproduction and independent implementation

The proof uses the exact JSON in the linked release. No solver, optimised floating-point values or Lean environment are required to replay the integer certificates. From this directory, with Python 3.10 or later, curl and shasum, run

```sh
curl -fLsS https://raw.githubusercontent.com/brainsandmolecules/tetrahedron-c102f-lean/eb65daf234172486cc8039e75a7a8c0b7ab4c09f/certificate/cert_102f_D19_s8_9.json -o coeff.json
curl -fLsS https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py -o verify_102f.py
sh replay.sh coeff.json verify_102f.py
```

The script checks both SHA-256 digests before executing the external verifier. It first replays the original positive-semidefinite matrices, polynomial identity, normalization and unbounded exterior using Nakul Tiruviluamala's published program. It then checks the new inequality using two separately written programs.

1. `check.py` implements Section 3. The reference run has 479 checked tensor leaves, 100 discarded tensor boxes and 169 checked tetrahedra.
2. `alternate.py` reconstructs the Hermite basis by the three-term recurrence for even indices. It uses $X=x^2, Y=(y/x)^2, Z=(z/y)^2$, with $Z=0$ available when $y=0$. The rectangular parameter box $[4,52]\times[0,1]^2$ contains every required point of the square chart, and $r^2=X(1+Y+YZ)$. On the tetrahedron it uses three independent barycentric variables, affine Horner substitution and degree elevation. Both control nets are rounded down to multiples of $10^{-26}$, preserving a lower bound since all subdivision weights are nonnegative. The exponential is bounded using a Taylor sum through index 127 plus twice the next term for argument below 64. The comparison threshold is rounded up.
3. `controls.py` compares every reconstructed monomial, checks that a stronger false overlap claim fails at a known contact, tests the integer inequality and diagonal convention, and submits a positive polynomial to both compact charts to confirm rejection. The base verifier also carries its own 15 rejection tests.

The second implementation is an internal computational cross-check. The proposed bound carries the repository's asterisk pending outside review.

## Credits and scope

Felix Kamieth supplied the [degree-38 witness](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/tree/eb65daf234172486cc8039e75a7a8c0b7ab4c09f) (CC BY-NC-SA 4.0), building on Anders Houlberg's formalization and Theo Coleman's scale. Nakul Tiruviluamala supplied the original [standalone verifier](https://github.com/theslyprofessor/opt-certs-2026-12/blob/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py). Both dependencies are used unchanged from their authors' repositories. The new material concerns the compact inequality, counting argument and numerical improvement. It has no Lean verification.

Andrew Adams Schoen selected the problem, directed the research and authorized submission of validated improvements. OpenAI Codex developed the geometric argument, wrote the programs and prepared this note. Grok supplied lattice and Poisson-summation diagnostics during exploration. Its separate numerical witness is not an input. The computer checks were automated, with no claim that a human independently reviewed the proof or results.

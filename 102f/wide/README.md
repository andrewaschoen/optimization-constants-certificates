# Four radial profiles for translative tetrahedron packing

Andrew Adams Schoen · 31 December 2026 · proposed result for [102f](https://teorth.github.io/optimizationproblems/constants/102f.html)

The proposed bound is $\delta_T(T)\le 0.3673520214$ for arbitrary translated copies, hence $\delta_T(C)\le 0.9183800535$ for the corresponding cuboctahedron. This strengthens the [ball-overlap calculation](https://github.com/andrewaschoen/optimization-constants-certificates/tree/50105f51258065a9fddfc6a4cf669212137626db/102f/ball) by assigning signed weights to concentric shells around each center. It also strengthens the [two-profile estimate](https://github.com/andrewaschoen/optimization-constants-certificates/tree/83ca67a5ebe2993f20be62eb14fd171f8c41dff3/102f/shell). All three calculations start from the same original witness. They are alternatives and their gains are never added together.

## Normalization and input

Take $T$ to be the convex hull of the four even-parity vertices of $\{\pm1\}^3$, of volume $8/3$. A difference between distinct centers is allowed precisely when $\|x\|_\infty\ge2$ or $\|x\|_1\ge4$, by taking the convex hull of the vertex differences. The exclusion is identical for $C=(T-T)/2$, of volume $20/3$ (the cube of volume 8 with eight corner simplices removed). Every set of packing centers is 2-separated in Euclidean distance. This implies local finiteness, countability and $O(R^2)$ centers in fixed-width shells at radius $R$ by disjoint unit balls. The problem's outer volume upper density thus equals body volume times limsup center density for either body.

Use [Felix Kamieth's exact degree-38 witness](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/tree/eb65daf234172486cc8039e75a7a8c0b7ab4c09f) with $s=8/9$. In these coordinates let

$$
F(x)=P(sx)e^{-s^2|x|^2}/P(0),\quad I=\int_{\mathbb R^3}F,\qquad B=367354766/10^9.
$$

Euclidean length is denoted by $|x|$. The input certificate gives $F(0)=1$, $F\le0$ on allowed differences, and with the $e^{-2\pi i x\cdot u}$ convention,

$$
\widehat F(u)=\frac{(\sqrt\pi/s)^3}{P(0)}Q(\pi u/s)e^{-\pi^2|u|^2/s^2}\ge0,\qquad I=\widehat F(0)>0,\qquad (8/3)/I\le B .
$$

## Extracting a loss from signed profiles

Let $W=10^5$. For each of the four integer rows $w$ in the programs, define $c(u)=w_j/W$ on $[j/10,(j+1)/10)$ for $j=0,\ldots,35$, zero elsewhere on the nonnegative half-line. Put $g(x)=c(|x|)/|x|$ for $x\ne0$ and $g(0)=0$. Each $g$ is real, compactly supported and in both $L^1$ and $L^2$ by spherical integration. Write $\widetilde g(x)=g(-x)$ and define

$$
J(|x|)=\frac{1}{2\pi}\sum_g (g*\widetilde g)(x),\qquad \gamma=96\cdot10^{-9}.
$$

The new compact certificate below checks

$$
-F(x)\ge\gamma\max\{J(|x|),0\}
\quad \text{for every allowed displacement of length at most } 36/5 .
\tag{1}
$$

Beyond that radius the right side vanishes, so the input exterior inequality completes (1). The profiles can take both signs. The lower bound on the sum of overlaps follows from a square, without assuming any pointwise lower bound on a signed convolution.

Consider $N$ centers $X_R$ inside the ball of radius $R$ along a sequence realizing the upper center density $\rho$. We may take $\rho\ge\rho_0=27/196$, as smaller densities give $\delta<18/49$. Fourier inversion makes the bilinear form with kernel $F(x-y)$ positive semidefinite on finite real measures. Apply Cauchy–Schwarz to the counting measure on $X_R$ and volume measure on $U=B_{R+\sqrt R}$. Their cross term is $N(I+o(1))$ by integrability and the tail beyond $\sqrt R$. The energy of the latter is $|U|(I+o(1))$ by dominated convergence applied to $|U\cap(U+z)|/|U|$. Consequently the lower limit of $N^{-1}\sum_{x,y\in X_R}F(x-y)$ is at least $\rho I$.

For sufficiently large $R$, all the shifted profiles are supported in $U$. For each profile,

$$
\frac{1}{N}\sum_{x,y\in X_R}(g*\widetilde g)(x-y)
=\frac1N\int_U\left(\sum_{x\in X_R}g(z-x)\right)^2 dz
\ \ge\ \frac{N}{|U|}\left(\int g\right)^2.
$$

Here $\int g=4\pi\int_0^\infty u c(u)du$ and $\int g^2=4\pi\int_0^\infty c(u)^2du$. Subtract the diagonal, sum over profiles and divide by $2\pi$. This bounds the lower limit of $N^{-1}\sum_{x\ne y}J(|x-y|)$ from below by

$$
L=\sum_c\left[8\pi\rho_0\left(\int u c(u)du\right)^2-2\int c(u)^2du\right].
$$

All pairs are ordered. Combining (1) with the unit diagonal now gives

$$
\rho I\le1-\gamma L,\qquad \delta_T(T)\le B(1-\gamma L)\le 0.3673520214 .
$$

For the last inequality it suffices to use $\pi>3.14159265$. For example, the two integrals for a row are $\sum_j(2j+1)w_j/(200W)$ and $\sum_j w_j^2/(10 W^2)$. As a separate sign check, $F+\gamma J$ itself is a continuous positive-definite kernel nonpositive on the allowed exterior.

## Two exact constructions of the radial polynomials

Align the polar axis with a displacement of length $r>0$. For $u=|y|$ and $v=|y-x|$ the change from polar cosine to $v$ has absolute Jacobian $v/(ur)$. Integrating the azimuth cancels $2\pi$. Hence

$$
rJ(r)=\sum_c\int_0^\infty\int_0^\infty c(u)c(v)\mathbf1_{|u-v|\le r\le u+v}\,du\,dv .
$$

The first checker uses unit bins in $t=10r$. Let $B_2(t)=t_+^2-2(t-1)_+^2+(t-2)_+^2$. For bins $j,k$, the allowed area in the unit square of rescaled bin coordinates is

$$
1-\tfrac12\left[B_2(t-j-k)+B_2(j+1-k-t)+B_2(k+1-j-t)\right].
$$

Indeed these are the three disjoint cuts $u+v<r$, $u-v>r$, $v-u>r$. The area below a sum threshold is $B_2/2$ by elementary inclusion-exclusion. Multiply by $w_j w_k/(100W^2)$ and sum. Each interval between integer knots in $t$ has a quadratic polynomial. The program reconstructs $800W^2rJ(r)$ at the endpoints and midpoint of each interval, sufficient to determine it exactly.

The other checker extends each profile oddly to the line. Differentiating $rJ(r)$ across the three integration boundaries gives the sum of the ordinary one-dimensional autocorrelations of these odd extensions. Explicitly the two difference boundaries give $2\int_0^\infty c(u)c(u+r)du$, and the sum boundary gives $-\int_0^r c(u)c(r-u)du$ per profile. These identities hold almost everywhere and the area formulas are absolutely continuous. Form the sequence $a=(-w_{n-1},\ldots,-w_0,w_0,\ldots,w_{n-1})$ for a row of length $n$, zero beyond its range. Set $d_k=\sum_{a,j}a_ja_{j+k}$. The derivative at each knot $k/10$ is $d_k/(10W^2)$ and interpolation between knots is linear by interval overlap. Integrating from zero, for $t=m+z$ with $0\le z\le1$,

$$
200W^2rJ(r)=\sum_{k=0}^{m-1}(d_k+d_{k+1})+2zd_m+z^2(d_{m+1}-d_m).
$$

The cross-check compares all three coefficients on each interval, accounting for the factor four.

## Covering the continuum

The two programs use the same two distinct spatial checks detailed in [Sections 3 and 4 of the ball proof](https://github.com/andrewaschoen/optimization-constants-certificates/tree/50105f51258065a9fddfc6a4cf669212137626db/102f/ball), with the following changes.

* The compact support of the correlation ends at $r=36/5$. For $x\ge y\ge z\ge0$ and $x\ge2$ the first squared Cartesian box is $[4,52]\times[0,52]^2$. The second program uses $(x^2,(y/x)^2,(z/y)^2)\in[4,52]\times[0,1]^2$. At $y=0$ set the last parameter to zero. The tetrahedron for $x\le2$ and $x+y+z\ge4$ is unchanged.
* Each cell needs a lower bound on $-P(sx,sy,sz)/P(0)$ at least $\gamma$ times an upper bound on $e^{s^2r^2}\max(J(r),0)$. For a squared radius interval $[l,u]$ the first program rounds $10\sqrt l$ down and $10\sqrt u$ up on a grid of step $2^{-32}$ and clips at the support endpoint. It bounds the numerator on every intersected knot interval by the largest quadratic Bernstein coefficient or zero, then divides by the positive lower radius. For $a+bt+ct^2$ restricted to $[x,y]$, the three coefficients are the two endpoint values and $a+b(x+y)/2+cxy$. The exponential upper bound uses reciprocal powering with $2^{28}$ steps via 28 squarings, rounding up in units of $2^{-64}$.
* The second program rounds the radius parameter outward in units of $10^{-7}$ and takes each polynomial maximum at endpoints or a concave interior vertex. It uses an upper Taylor bound on the exponential after rounding its argument upward to a multiple of $1/1024$. On the full support $s^2r^2<42$, so truncating through order 127 and adding twice term 128 is sufficient. In the simplex check the lower squared radius uses both $16/3$ and the tangent plane to squared norm at the vertex centroid.

Search used a finite-dimensional fit of shell inner products against sampled minima of the fixed witness. Neither the fit's optimality nor the samples enter the proof.

## Reproduction

With Python 3.10 or newer, curl and shasum, from this directory run

```sh
curl -fLsS https://raw.githubusercontent.com/brainsandmolecules/tetrahedron-c102f-lean/eb65daf234172486cc8039e75a7a8c0b7ab4c09f/certificate/cert_102f_D19_s8_9.json -o coeff.json
curl -fLsS https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py -o verify_102f.py
sh replay.sh coeff.json verify_102f.py
```

The script checks the pinned digests before running the original verification and 15 negative controls. The local controls compare 1,540 spatial monomials and 72 radial quadratics, reject oversized profiles at $(2,-1/3,-1/3)$ and reject an all-positive test polynomial on both compact charts. The file hashes cover all verification programs. The counts below refer to the two compact checks.

| Program | Checked tensor cells | Discarded tensor boxes | Checked simplices | Ceiling rounded upward to 12 places |
| --- | ---: | ---: | ---: | ---: |
| `weighted.py` | 6,666 | 312 | 407 | 0.367352021346 |
| `odd_check.py` | 12,220 | 19 | 289 | 0.367352021346 |

Both checks give the stated ten-place upper bound. This closes about 35.1% of the interval from $18/49$ to $0.367354766$.

## Credits and scope

The degree-38 certificate comes from [Felix Kamieth](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/tree/eb65daf234172486cc8039e75a7a8c0b7ab4c09f) (CC BY-NC-SA 4.0) following Anders Houlberg's formalization and Theo Coleman's scale. The original [exact verifier](https://github.com/theslyprofessor/opt-certs-2026-12/blob/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py) is by Nakul Tiruviluamala. The two external files are used unchanged. The new argument and compact verifiers are separate from the original Lean proof.

Andrew Adams Schoen selected the problem, directed the research and authorized submission of validated improvements. OpenAI Codex developed the weighted argument, wrote the programs and prepared the submission. Grok contributed lattice diagnostics, replayed the earlier ball check and reviewed the signed overlap formula. All checks on the weighted proof were automated within the project. No outside human verification or Lean formalization of the new step is claimed.

## Integer profiles

Each line gives the 36 numerators in increasing order of radius. The denominator is $100000$.

```text
-2865 -6149 -2522 51122 78591 -60513 -174592 -209653 -151919 -19695 109286 141767 74762 3594 -37235 -102167 -65246 48068 163853 229322 258389 134129 -162385 -360389 -358159 -175376 71860 263864 239180 26545 -148714 -145483 -14455 217607 453135 567003
-25165 -66759 -84537 -69935 -17992 61223 127267 146036 106742 26908 -55009 -100781 -95521 -52249 4465 50346 61619 38510 2028 -21665 -15709 24289 73604 82807 26940 -74445 -165874 -187381 -107534 46522 200875 285876 275014 186340 74000 0
28827 81992 122745 146049 150049 138139 120608 106743 100218 97628 90543 70837 36285 -8013 -53004 -89144 -108128 -108004 -92837 -69216 -42545 -15471 14995 55628 107137 160131 197910 204673 174070 115447 50292 0 -24359 -24153 -11102 0
-4345 -12142 -17419 -18984 -16199 -9166 1182 13796 27967 43490 60492 78963 98271 117065 133609 146193 153405 154646 150148 140682 127206 110665 91725 70887 49241 28700 11628 0 -5427 -5646 -3001 0 1732 1787 841 0
```

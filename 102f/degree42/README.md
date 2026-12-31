# A degree-42 overlap bound for translative tetrahedron packing

Andrew Adams Schoen · 31 December 2026 · unrefereed submission for [102f](https://teorth.github.io/optimizationproblems/constants/102f.html)

For arbitrary packings by translates of a fixed regular tetrahedron $T$, the proposed bound is

$$
\delta_T(T)\le 0.367351483369992338.
$$

This improves the [previous four-profile bound](https://github.com/andrewaschoen/optimization-constants-certificates/tree/38c7fa45636c2d5c95d69416fe482736331de8f1/102f/wide) of $0.3673520214$. The new proof uses a different polynomial and four new integer rows. It keeps the dependence on the center density throughout the energy calculation.

## 1. Geometry and the certificate

Take $T$ with vertices $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ and volume $V=8/3$. The vertex differences span the cuboctahedron $T-T$ with vertices given by permutations and sign changes of $(2,2,0)$. The difference of interiors equals the interior of the difference body. Thus an off-diagonal displacement is allowed exactly when

$$
\|x\|_\infty\ge 2\quad\text{or}\quad\|x\|_1\ge 4 .
$$

This includes all contacts. The half-difference body $C=(T-T)/2$ allows the same displacements. It has volume $20/3$, obtained by removing eight unit corner simplices from a cube of volume 8. Its translative density is $5/2$ times that of $T$.

Put $s=8/9$, $D=21$. In [witness.json](witness.json) each entry $(i,j,k,q)$ of `q_int` contributes the sum over the **distinct** permutations of $(i,j,k)$ of

$$
\frac{q}{D_Q}H_{2i}(\sqrt2 z_1)H_{2j}(\sqrt2 z_2)H_{2k}(\sqrt2 z_3)
$$

to $Q(z)$. Here $H_n$ are the physicists' Hermite polynomials and $D_Q$ is the integer in the file. Use the same sum weighted by $(-1)^{i+j+k}$ to define $P$. With Euclidean norm $|x|$, set

$$
F(x)=P(sx)e^{-s^2|x|^2}/P(0).
$$

For the Fourier transform with kernel $e^{-2\pi i x\cdot u}$,

$$
\widehat F(u)=\frac{(\sqrt\pi/s)^3}{P(0)}Q(\pi u/s)e^{-\pi^2|u|^2/s^2}.
$$

Indeed Fourier transformation of $e^{-z^2}e^{2\sqrt2 zt-t^2}$ in the variable $z$ gives $\sqrt\pi e^{-\pi^2u^2}e^{-2\sqrt2\pi iut+t^2}$ by Gaussian integration. Comparing coefficients multiplies order $2i$ by $(-1)^i$. Taking products and rescaling gives the formula.

The certificate checks $P(0),Q(0)>0$, $Q\ge0$ everywhere and $F\le0$ on all allowed differences. Write $I=\int F=\widehat F(0)$. Then

$$
B=V/I=\frac{4096P(0)}{2187\pi^{3/2}Q(0)}<0.367352766151177562.
$$

## 2. The additional kernel

Use the four rows in [ordered.py](ordered.py), independently matched in [verify_profile_grok.py](verify_profile_grok.py). Every entry differs from its counterpart in the earlier degree-38 calculation. For a row $w$ and $W=10^5$, let $c(u)=w_j/W$ on $[j/10,(j+1)/10)$ for $j=0,\ldots,35$ and zero elsewhere on the nonnegative axis. Define $g(x)=c(|x|)/|x|$ for $x\ne0$ and $g(0)=0$. Spherical integration gives $g\in L^1\cap L^2$. Put

$$
J(|x|)=\frac1{2\pi}\sum_g(g*\widetilde g)(x),\qquad
\widetilde g(x)=g(-x),\qquad a=97/10^9.
$$

The correlation is continuous by continuity of translation on $L^2$. It is integrable, positive definite by the integral of a squared translated sum, and vanishes for $|x|\ge36/5$, including tangency. The compact verification below proves

$$
-F(x)\ge a\max(0,J(|x|))\quad\text{for all allowed }x\text{ with }|x|\le36/5.
\tag{1}
$$

Thus $K(x)=F(x)+aJ(|x|)$ is continuous, positive definite and nonpositive on all allowed differences. No other overlap correction is added. Its values needed below are

$$
K(0)=1+aY,\qquad \int K=I+aX,\qquad
Y=2\sum_c\int c^2,\quad X=8\pi\sum_c\left(\int u c(u)\,du\right)^2 .
$$

The factors follow from $\int g^2=4\pi\int c^2$ and $\int g=4\pi\int uc$. Each square in $X$ uses one profile. In particular this works with signed rows.

## 3. Arbitrary translations and the ratio

Every distinct pair has Euclidean distance at least two. Disjoint unit balls imply countability, local finiteness, and $O(R^2)$ centers in fixed-width shells at radius $R$. Outer volume density in the question therefore equals $V$ times upper center density, since boundaries are null and only a bounded-width shell can affect the volume comparison.

Along a sequence realizing this upper center density let $N$ count centers in $B_R$ and $U=B_{R+\sqrt R}$. Use the counting measure of those centers and Lebesgue measure restricted to $U$ in the positive-semidefinite bilinear form with kernel $K(x-y)$. Positive semidefiniteness follows for $F$ by Fourier inversion and for the added terms by the squared sums above, also for finite compactly supported measures. The counting energy is at most $NK(0)$, because it counts ordered pairs and every off-diagonal term is nonpositive. The cross energy is $N(\int K+o(1))$ uniformly by the absolute tail beyond $\sqrt R$. The volume energy is $|U|(\int K+o(1))$ by dominated convergence for $|U\cap(U+z)|/|U|$. Cauchy–Schwarz and $|U|/|B_R|\to1$ give

$$
\delta_T(T)\le V\frac{1+aY}{I+aX}
=\frac{1+aY}{1/B+aX/V}\le 0.367351483369992338.
\tag{2}
$$

This handles zero density too. No assumption on periods, lattice structure, local contacts or a density lower threshold enters (2).

The sums of squared integer moments $\sum_i(\sum_j(2j+1)w_{ij})^2$ and entries $\sum_{ij}w_{ij}^2$ are respectively $7300195900310554$ and $1359368496436$. Hence $X$ is the first times $8\pi/(200W)^2$, and $Y$ is the second times $2/(10W^2)$. The bound increases with $B$ and decreases with $X$. [arithmetic.py](arithmetic.py) uses alternating-series bounds in Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, integer square roots and exact rational operations. The two endpoints enclosing (2) round up to the same 18-place number.

The original JSON claim $0.367352767$ and original multiplier $85/10^9$ give the older linear ceiling $0.367351642938$ at 12 places, as printed by the original profile program. With the unrounded base and the ratio, that multiplier gives $0.367351642063719624$ rounded upward. Equation (1) here is rechecked with the larger multiplier. At $(2,421/1250,421/1250)$, [controls.py](controls.py) proves that $98/10^9$ would be too large, using a lower Taylor sum for the exponential and a lower Bernstein bound on the correlation numerator.

## 4. What the programs prove

The exact Gram data and both exterior trees follow the format of [Kamieth's replay specification](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/blob/eb65daf234172486cc8039e75a7a8c0b7ab4c09f/REPLAY_SPEC.md) with $D=21$. The program checks are part of the proof.

**Fourier sign.** The two base programs check ten symmetric integer Gram blocks with 846 total rows and 406 Hermite orbits. As a separate identity check [gram.py](gram.py) constructs the component polynomials $v$ in ordinary Hermites, scales each row by $2^{-e}$ from `exps` and forms the weighted sum of $2^{-52}v^tWv$. Component weights are positive. It expands products of Hermites one variable at a time and compares all 2,024 coefficients in the squared variables to $Q$ after clearing denominators, without assuming permutation symmetry for the Gram side. For each matrix an integer lower triangular $L$ gives a strictly diagonally dominant residual $2^{160}W-LL^t$ with positive diagonal. The residual and $LL^t$ are positive semidefinite. This proves the Fourier sign.

**Full exterior.** By the orbit construction sort absolute coordinates $x\ge y\ge z\ge0$. When $x\ge2$ set $T=4/x^2$, $U=(y/x)^2$, $Z=(z/y)^2$, taking $Z=0$ for $y=0$. A squared-variable monomial with indices $(i,j,k)$ of total degree $d$ becomes, after multiplying by the common positive factor $81^{21}T^{21}$,

$$
256^d81^{21-d} T^{21-d} U^{j+k} Z^k .
$$

The resulting polynomial extends to $T=0$. Tensor Bernstein conversion uses $t^j=\sum_{i=j}^{21}\binom{i}{j}B_{i,21}(t)/\binom{21}{j}$. Midpoint bisections cover the entire closed cube, including all seams and the unbounded tail. Both base verifiers check 496 leaves. [tail.py](tail.py) checks the sign again with all coefficients of the negated polynomial rounded down in midpoint averaging. Each of the two incomplete-tree controls is rejected.

For $x\le2$ the allowed chamber is the closed tetrahedron with vertices $(2,2,2),(4/3,4/3,4/3),(2,2,0),(2,1,1)$. In this order the barycentric coordinates are $(x+y+z-4)/2,3(2-x)/2,(y-z)/2,x-y$. Homogenizing in these four coordinates to degree 42, the base checks bisect edges and prove strict negativity for 14,190 coefficients on each of four leaves. The two exterior cases meet at $x=2$. Boundary contacts have not been discarded.

**Radial integral.** With $r=|x|>0$ use $u=|y|$, $v=|x-y|$ in spherical coordinates. Changing polar cosine to $v$ contributes $v/(ur)$, so

$$
rJ(r)=\sum_c\int_0^\infty\int_0^\infty c(u)c(v)\mathbf 1_{|u-v|\le r\le u+v}\,du\,dv.
$$

With $t=10r$, in unit bins $i,j$ the allowed fraction is
$1-[B_2(t-i-j)+B_2(i+1-j-t)+B_2(j+1-i-t)]/2$ where $B_2(x)=x_+^2-2(x-1)_+^2+(x-2)_+^2$. These three disjoint cuts come from the three triangle inequalities. Multiplication by the bin area $1/100$ and the two weights gives the first construction. Independently, differentiating $rJ(r)$ almost everywhere gives the sum of autocorrelations of the odd extensions of $c$. The two moving difference edges contribute $2\int_0^\infty c(u)c(u+r)du$ and the sum edge contributes $-\int_0^r c(u)c(r-u)du$. Linear interpolation of the odd step autocorrelation between consecutive knots is exact by interval overlap. Integration from zero gives the second construction. The direct and odd algorithms compare all coefficients of 72 piecewise quadratics after accounting for their respective scalings $800W^2$ and $200W^2$.

**Compact comparison.** On each cell the programs bound $-P(sx,sy,sz)/P(0)$ below and $a e^{s^2r^2}\max(J(r),0)$ above. The former uses nonnegativity and partition of unity of the Bernstein basis. The latter uses outward bounds on the radius and an upper bound for the positive part of $rJ(r)$ divided by the lower radius. Every required radius is at least 2.

* [compact.py](compact.py) runs the Cartesian algorithm of [verify_profile_grok.py](verify_profile_grok.py) with the larger multiplier. The squared Cartesian box $[4,52]\times[0,52]^2$ covers the first region through $r=36/5$. Boxes strictly missing the ordered chamber or wholly outside the support need no added term. It checks the full tetrahedron in the second region by homogeneous substitution. It bounds radial pieces by quadratic Bernstein coefficients and uses $e^v\le(1-v/2^{28})^{-2^{28}}$ with rounding upward.
* [ordered.py](ordered.py) uses $X=x^2,U,Z$ on $[4,52]\times[0,1]^2$, with $r^2=X(1+U+UZ)$. It uses a separate even Hermite recurrence, three independent barycentric variables with Horner substitution, then degree elevation on the tetrahedron. The encoded indices have radix 44, larger than every degree. It rounds both Bernstein nets down, including at every midpoint. It checks the quadratic maxima using endpoints and concave vertices. For $v=s^2r^2\le40.96$ it rounds the argument up to a multiple of $1/1024$ and adds twice term 128 to the exponential Taylor sum through order 127, bounding the tail by a geometric series. On a simplex the lower squared radius uses $16/3$ and the tangent plane of squared norm at the centroid.

| Final compact comparison | Tensor leaves checked | Boxes discarded | Simplex leaves checked |
| --- | ---: | ---: | ---: |
| Cartesian | 2,330 | 181 | 222 |
| Ordered | 3,529 | 12 | 133 |

## 5. Reproduction

Use Python 3.10 or newer, a POSIX shell, curl and shasum. In this directory run

```sh
curl -fLsS https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py -o verify_tir.py
sh replay.sh verify_tir.py
```

The script checks hashes before use. The witness SHA-256 is `756dd860576395f1256514e0d889ddd025102db5537669537131870f574c444e`. It runs Nakul Tiruviluamala's [original verifier](https://github.com/theslyprofessor/opt-certs-2026-12/blob/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_102f_ub_v1/verify_102f.py) unchanged and Grok's base verifier with assertions enabled. They reject 15 and 16 planted errors respectively. The original profile program rejects an inflated multiplier, a changed entry and an altered polynomial. The separate controls check the shared inputs, seven individual boundary cases and the direct obstruction at $98/10^9$. The last line labelled `exact ratio` gives the new ceiling at several precisions. All proof checks use the supplied integer data. Neither numerical optimization nor optimality of the data is an assumption.

## 6. Provenance, changes and license

Andrew Adams Schoen selected the problem, directed the research and authorized submission of validated improvements. The computational replay and manuscript preparation were automated. No independent human verification, peer review or Lean formalization of this new bound is claimed.

* Grok produced the degree-42 witness, the four fitted rows and the two Grok verification programs. Its reported search embedded the [Felix Kamieth degree-38 Gram data](https://github.com/brainsandmolecules/tetrahedron-c102f-lean/tree/eb65daf234172486cc8039e75a7a8c0b7ab4c09f) by zero padding, blended 60% of this lift with 40% of its own degree-42 SDP data, requantized at $2^{52}$ and rebuilt the chart trees. The prior input JSON digest begins `50376c1ba2b4436a`. The blend search was interactive. The finished integer certificate is fully replayable independently of how it was found.
* The upstream work adapts [Anders Houlberg's earlier formalization](https://github.com/joangorting/ainders-tetrahedron-translative-palomar/tree/ddef4fb033bf03bdf1c40950f9eba33886c5857e) and uses [Theo Coleman's scale](https://github.com/c1theo/c102f-tetrahedron-packing-certificate/tree/8f904057c1b26de31bcdecdd98ef91e65d28c14f). Copyright (c) 2026 Anders Houlberg. Copyright (c) 2026 Felix Kamieth.
* The signed-profile construction and original Cartesian and ordered methods come from the [previous submission](https://github.com/andrewaschoen/optimization-constants-certificates/tree/38c7fa45636c2d5c95d69416fe482736331de8f1/102f/wide). Grok adapted the Cartesian method and fitted new rows. OpenAI Codex independently checked the polynomial, Fourier sign, spatial charts, shell integral and rounding, adapted the ordered verifier, increased the multiplier, and prepared this proof and submission. A separate automated analytical review checked the ratio argument at the original multiplier.
* The adapted certificate `witness.json` and accompanying material in this directory are released under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), with the [full license and warranty disclaimer](LICENSE) preserved. This notice applies to this directory only. The separately downloaded verifier is not redistributed here. No upstream endorsement is implied.

# A weighted kissing correction for sphere packing in four dimensions

**Proposed bound for 36a, 31 December 2026.** The higher-point certificate inequalities of Du and Kamieth imply

$$
 \boxed{\Delta_4 < 0.626277526998.}
$$

The proof covers arbitrary packings. Two different implementations checked the new rational calculations. We cite the original multivariate certificates and have not replayed them here. No assumption on a separate spherical-code bound, on local rigidity, or on a lattice is needed.

The [36a catalog](https://github.com/teorth/optimizationproblems/blob/main/constants/36a.md) lists $0.626804^*$, with exact underlying witness

$$
 B=6062069374892843326501437/9671406556917033397649408.
$$

The gain over B is greater than $0.0005257553608$. The known lower endpoint $\pi^2/16$ from $D_4$ remains separated from the new upper bound. We make no claim to determine the optimal density.

## 1. Setup and imported inequalities

The minimum center separation is $r_0=\sqrt{9/(2\pi)}$. A ball of radius $r_0/2$ has volume $V=81/128$. For any center, take any finite subset of displacements $u_i$ to other centers and write

$$
 s_i=2\pi\|u_i\|^2,\qquad p_i=u_i/\|u_i\|,\qquad c_{ij}=p_i\cdot p_j.
$$

Then $s_i\ge9$ and $s_i+s_j-2\sqrt{s_i s_j}c_{ij}\ge9$ for distinct indices. We use the exact constants

$$
 S=71289/2500=28.5156,\quad T=9801/625=15.6816,\quad
 e(s)=\exp(-s/2),\quad w(s)=((T-s)/(T-9))_+.
$$

Call $9\le s\le T$ inner and $T<s\le S$ outer.

### Source and data

Use [Felix Kamieth's revision of G. Du's four-dimensional packing proof, commit 9916b59a792c1d1a2bb749551e64c54de53235d4](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/tree/9916b59a792c1d1a2bb749551e64c54de53235d4). The upstream certificate is `certificate/cert_36a_v1.json`, reported SHA-256 `bfb7feffa0b716e9f1bb27bdd8c531b7c4f2b296b976f65cf1435d32cfeea264`. The included numerical excerpts retain the source's [CC-BY-NC-SA-4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) attribution and license. The numerical entries are unchanged. Only their packaging and selection differ.

| File | Original data |
|---|---|
| radial.json | Original fields through qhat_cheb, in particular cs_num and qhat_cheb |
| local.json | A_L and the first scalar F_L[0][0][0] |
| gram_Q.json | A_Q |
| link_L.json, link_Q.json | F_L and F_Q respectively |

The two verifiers use the original matrices, whose Gram identities are $A_Q=A_LA_L^t$ and $F_Q=F_LF_L^t$ block by block. The second verifier checks these identities from the separately excerpted arrays. Triangular rows are zero padded. Let $T_j,U_j$ denote first- and second-kind Chebyshev polynomials, $T_j(1)=1,U_j(1)=j+1$.

### The three-point Gram kernel

For $0\le\ell\le11$ set

$$
 v_\ell(s)=2^{-40}A_L[\ell]^t
 (T_j(2s/S-1))_{0\le j<6-\lfloor\ell/2\rfloor},\qquad v=v_0.
$$

Write

$$
 A_{ij}=\sum_{\ell=0}^{11}(\sqrt{s_i s_j}/S)^\ell
 \langle v_\ell(s_i),v_\ell(s_j)\rangle U_\ell(c_{ij}),\qquad
 D(s)=\sum_{\ell=0}^{11}(s/S)^\ell(\ell+1)\|v_\ell(s)\|^2.
$$

Then $A_{ii}=D(s_i)$. These are exactly the homogeneous harmonic blocks in [MasterBound.lean](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/C36aUB/MasterBound.lean#L1062-L1232). The kernels $U_\ell(c_{ij})$ are positive semidefinite on the three-sphere by the spherical harmonic addition theorem.

### The link inequalities

We give the inputs explicitly so that their scope and the factor of two in the correction can be checked. Put $d=(1020998811597/2^{40})^2$,

$$
 J(s)=2^{-48}\sum_{j=0}^{5}\mathtt{qhat\_cheb}[j]T_j(2(s-9)/(T-9)-1),
 \qquad \chi_i=e_iw_i,
$$

using subscripts to mean evaluation at $s_i$. For the angular coordinate use $y(c)=(4096c+587)/3509$. Define $Y_0=(0,T_0(y),\ldots,T_{10}(y))$ and $Y_k=(T_0(y),\ldots,T_{10-k}(y))$ for $1\le k\le10$. With $G_k=2^{-80}F_Q[k]$ put

$$
 B(c)=(1,0,\ldots,0)G_0Y_0(c),\qquad
 K(c)=\sum_{k=0}^{10}(1-c^2)^kY_k(c)^tG_kY_k(c).
$$

Below B with an argument denotes this angular function, distinct from the benchmark number. For fixed i the link kernel $K_i(j,k)$ is the upstream bvKernel on directions $(p_i,p_j,p_k)$. For block h its angular factor is the homogeneous Legendre polynomial

$$
 [(1-c_{ij}^2)(1-c_{ik}^2)]^{h/2}
 P_h\left(\frac{c_{jk}-c_{ij}c_{ik}}{\sqrt{(1-c_{ij}^2)(1-c_{ik}^2)}}\right)
$$

times $Y_h(c_{ij})^tG_hY_h(c_{ik})$, summed over h. At zero denominators use the polynomial continuation. In particular $K_i(j,j)=K(c_{ij})\ge0$. The Gram formula and the addition theorem on the two-sphere give

$$
 d+2\sum_{j\ne i}\chi_j B(c_{ij})+
 \sum_{j,k\ne i}\chi_j\chi_k K_i(j,k)\ge0. \tag{1}
$$

The last sum includes j=k. Indeed the constant block is a squared norm with an added first coordinate of one. Blocks of positive degree come from the projections onto $p_i^\perp$. This also follows from the imported four_pt_bv_psd_of_gramLLT lemma.

For the following three statements, **every displacement used in the statement must satisfy** $9\le s_i\le S$, in addition to the center and pair separations above. In particular the first statement does not cover a pair with either parameter above $S$. Section 4 uses the separate radial estimate there.

To check the scaling in the [source domains](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/REPLAY_SPEC.md), take

$$
 \tilde u=s_i/9,\quad \tilde v=s_j/9,\quad
 \tilde t=\sqrt{\tilde u\tilde v}\,c_{ij}.
$$

Then $\tilde u+\tilde v-2\tilde t\ge1$ and $\tilde t^2\le\tilde u\tilde v$. The inner and outer thresholds in these coordinates are $T/9=(33/25)^2$ and $S/9=(89/50)^2$. In the mixed case, order the inner point first. The extra restriction $|\tilde t|\le2937/1250$ follows from $(33/25)(89/50)=2937/1250$. Two outer points fall in the closed domain of S_far. These domains include all required boundary contacts.

1. **S_far and S_mid.** For distinct indices with at least one outer point, $A_{ij}\le0$.
2. **S_in.** For distinct inner points,

$$
 A_{ij}+2w_iw_jB(c_{ij})+
 \tfrac12(J_iw_j+w_iJ_j)K(c_{ij})\le0. \tag{2}
$$

We use the intermediate polynomial inequality **hup_le** in [DomainSin.lean](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/C36aUB/Cert/DomainSin.lean#L1337-L1349), also the actual [S_in target in the exact verifier](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/scripts/verify_36a_exact.py#L629-L690). The original qhat inequality $J_i\ge w_i^2e_i$ on the inner shell is checked again in Section 6.
3. **D_BV.** For three distinct inner points, $K_i(j,k)+K_j(k,i)+K_k(i,j)\le0$. The angular Gram determinant is nonnegative because these are unit vectors. The maximum pair cosine on the inner shell is $1-9/(2T)\le1461/2048$ by monotonicity in each radius since $T<18$.

These are the published [certificate domains](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/REPLAY_SPEC.md), invoked in [Solution.lean](https://github.com/brainsandmolecules/sphere-4d-c36a-lean/blob/9916b59a792c1d1a2bb749551e64c54de53235d4/Solution.lean). Only their higher-point content is needed. The old two-point inequalities C0, C1 and C2 are replaced completely. The numerical density bound B alone would not imply these inputs.

## 2. A local inequality that can be used twice

Choose any vector z in the scalar feature space and any nonnegative multiplier $q_i$ equal to one on the inner shell. Define

$$
 C_{z,q}(s)=2q(s)z\cdot v(s)+q(s)^2e(s)D(s)+w(s)d,\qquad
 \varepsilon_i=J_i-w_i^2e_i.
$$

For every finite star with $s_i\le S$,

$$
 0\le\|z\|^2+\sum_i e_i C_{z,q}(s_i)-
 \sum_{i\ne j\text{ inner}}e_ie_j\varepsilon_i w_j K(c_{ij}). \tag{3}
$$

The last sum is over ordered distinct inner indices.

Proof. Start with the nonnegative three-point Gram form. Its degree-zero contribution is exactly
$\|z+\sum_i q_i e_i v(s_i)\|^2$. All higher harmonics have no origin term. Their feature vectors may be multiplied by the same $q_i e_i$. Add (1) times $\chi_i$ over inner i. The constant and single-neighbor terms are precisely the first two terms on the right of (3). Every ordered pair involving an outer point has coefficient $q_iq_je_ie_jA_{ij}\le0$. Distinct inner triples have nonpositive aggregate by cycling the distinguished point, with common factor $\chi_i\chi_j\chi_k$. For ordered distinct inner pairs, combine the two orientations of the link diagonal by symmetry. After removing $e_i e_j$, the coefficient is

$$
 A_{ij}+2w_iw_j B(c_{ij})+
 \tfrac12(w_i^2e_i w_j+w_iw_j^2e_j)K(c_{ij}).
$$

By (2) this is at most $-\tfrac12(\varepsilon_i w_j+w_i\varepsilon_j)K(c_{ij})$. The two halves coincide in the ordered sum. This proves (3), including the diagonal correction. The origin vector is independent of the values of the nonzero features, and q need not be smooth. Neither z nor q is Fourier transformed.

## 3. The local kissing obstruction

Set $L=17/20=.85$, $a_i=(1-(s_i-9)/L)_+$, and $A=\sum a_i$. We claim

$$
                              A\le24. \tag{4}
$$

Retain only the N positive weights. For this subset take $z_*=-111v(9)/400$, $q=1$, and drop the last, nonpositive term in (3). The small univariate certificate in Section 6 proves

$$
 -e(s) C_{z_*,1}(s)\ge .020077-.0085(s-9),\quad 9\le s\le 9.85,
 \qquad \|z_*\|^2<.494555566.
$$

Hence, with $X=\sum_{i=1}^N(s_i-9)$, we have
$ .020077N-.0085X\le\|z_*\|^2$.
For $N\ge25$ this implies $X>L(N-24)$. Indeed at 25 the required left side is
$25(.020077)-.0085(.85)=.494700$, exceeding the squared norm by more than .0001444346. Each additional neighbor increases that left side by .012852. Thus $A=N-X/L<24$ in this case. For $N\le24$ the result is immediate.

The argument uses integer N and applies independently to a selected subset at each center. It permits more than 24 points in the wider shell. Taking only a count of exact contacts would not bound the weights. The 24-cell attains equality. The first application of (3) is entirely local and uses no packing-density bound.

## 4. The radial perturbation and the second application

Write the original polynomial as

$$
 P(s)=2^{-48}\sum_{k=0}^{37}\mathtt{cs\_num}[k] L_k^{(1)}(s).
$$

Subtract the polynomial g with these ascending coefficients, each divided by $10^{25}$.
```
-100492105178514956979556   -9849984258874234383134
-1468166868613015649389     -75326405683329959565
50549298709391743018        -3559372693578548344
536988658993819245          -47818486971541789
1310161149949913            -9845840056597
```
Put $p=P-g$, $f(u)=e(s)p(s)$. With Fourier phase $-2\pi i u\cdot\xi$, write $\widehat f(\xi)=e(s')h(s')$, $s'=2\pi\|\xi\|^2$. The Laguerre–Gaussian factors pick up signs $(-1)^k$. The polynomial subtracted on the Fourier side has coefficients

$$
 H_j=\sum_{k\ge j}g_k(-1)^j2^{k-j}\binom{k+1}{j+1}k!/j!,
$$

as follows by differentiating the Gaussian transform in the decay parameter. Section 6 checks $h\ge0$ on the entire nonnegative ray, $h(0)>0$, and $p\le0$ for $s\ge17.5$.

Now choose

$$
 b=10^{-5}(530,-645,-180,32,0,0),\qquad z=v(0)+b/2,\qquad M=.01977147.
$$

Starting at 9, q is 1 through T, then 7/8 through 16.25, 4/5 through 16.45, 3/4 through 17.5 and zero beyond. Both adjacent inequalities are verified at each jump. The one-neighbor certificate gives

$$
 p(s)+C_{z,q}(s)\le M(1-(s-9)/L)_+\qquad(9\le s\le S). \tag{5}
$$

The use of (3) with this second origin and the choice of a different q costs nothing in the off-diagonal signs. Apply it to all neighbors through S, add $f(u_i)$, and use the far sign for the rest. This gives

$$
 \sum_{i} f(u_i)\le\|z\|^2+ M e^{-9/2}A-
 \sum_{i\ne j\text{ inner}}e_ie_j\varepsilon_i w_j K(c_{ij}). \tag{6}
$$

All sums may refer to finite packings. The unbounded packing case is handled in Section 7 by taking finite windows.

## 5. Saving the link diagonal

The remaining two univariate estimates are

$$
 \varepsilon(s)\ge\delta=1499/10^9\quad(9\le s\le9.85),
 \qquad
 K(c)\ge86+188c+580c^2\quad(-1\le c\le .55).
$$

For two positive weights, let $x=s_i-9,y=s_j-9$. Then

$$
 c_{ij}\le\frac{9+x+y}{2\sqrt{(9+x)(9+y)}}\le
 \tfrac12\sqrt{1+(x+y)/9}<.55.
$$

Also $e_i\ge e^{-9/2} a_i$ and $e_j w_j\ge e^{-9/2} a_j$ there. The second uses $(1-y/2)(1-y/(T-9))\ge1-y/L$. All omitted terms in the last sum in (6) are nonnegative. The sum is at least

$$
 \eta\big(231 A^2-854 A\big),\qquad
 \eta=(1499/10^9)(123409/10^9).
$$

Indeed $e^{-9}>123409/10^9$ by odd Taylor truncation. After lowering the nonnegative kernel's prefactor, sum the quadratic minorant over positive weights. Including the diagonal, the linear term is nonnegative by the squared norm of $\sum a_i p_i$, and $\sum a_i a_j c_{ij}^2\ge A^2/4$ by the squared Frobenius norm of $\sum a_i p_i p_i^t$. Its trace is A. Subtract at most $854\sum a_i^2\le854 A$ for the diagonal. This remains valid for small A when the resulting minorant is negative.

Let $E(x)=(\sum_{j=0}^{44}x^j/j!)^{-1}$. Since $M E(9/2)>\eta\cdot462\cdot24$, the upper bound $M E(9/2)A-\eta(231 A^2-854A)$ is increasing throughout $[0,24]$. Thus the uniform allowance in (6) is

$$
 \mathcal C=\|z\|^2+24M E(9/2)-260281058037/12500000000000000. \tag{7}
$$

If the stronger intermediate inequality (2) is unavailable, dropping the entire saving and using just the source's ordinary pair inequality still gives $\Delta_4\le0.6262905157718$.

## 6. Auditable finite arithmetic

Run `python3 -B verify_O18.py` or `python3 -B replay_O18.py` from this directory. Both use Python standard-library integers and fractions. The scripts test fixed data and do not perform a numerical search. They verify the implications **after** the higher-point inputs of Section 1. The first builds the angular blocks from triangular factors. The second checks both Gram arrays and contracts the full matrices. They agree on the final rational number.

For any polynomial R of degree m and finite interval $[a,b]$, the coefficient test uses

$$
 d_j=\binom mj^{-1}[t^j](1+t)^m R((a+bt)/(1+t)).
$$

Positive coefficients imply positivity even at the closed endpoints, since the normalized basis weights sum to one. For a ray $[a,\infty)$, just test the ordinary coefficients of $R(a+y)$. One verifier uses homogeneous integer Horner evaluation and the other two binomial expansions. There is no inference from sampling.

**Radial signs.** Verify h on adjacent intervals with endpoints
```
0 8 8.982 10 16 20 21.14 22 27 30.17 31 36 42 45.52 50 53
57 62 67 72 78 84 90 96 102 110 120 130 140 150 160
```
and verify −p using
```
17.5 22 24.78 26 28.5156 33 36.30 37 42 46 50 54 60 65 70
75 80 85 90 96 102 110 120 130 140 150 160
```
In each case continue from 160 by 38 positive shifted coefficients. The appropriate transformed polynomials themselves must be tested. The leading coefficient of this degree-nine g is negative. Inferring far positivity of g, or trying to deduce the new ray signs from monotonicity alone, would be incorrect.

**Compact signs using the first implementation.** On an interval starting at or after a, bound $e(s)$ from above by

$$
 E(a/2)\sum_{i=0}^{24}\frac{(-(s-a)/2)^i}{i!}.
$$

The even Taylor degree proves the inequality. Use a=9 for inner and a=T for outer points. D is nonnegative. For the local minorant in Section 3, first form the lower bound on $-C_{z_*,1}$ using this upper exponential. Check this bracket is positive. Multiply the bracket by the positive lower bound

$$
 .01110899\sum_{i=0}^9 (-(s-9)/2)^i/i!
$$

for $e(s)$ and subtract the proposed affine minorant. The constant .01110899 is bounded by the odd degree-33 Taylor lower estimate at 9/2. The link gap uses the same upper exponential on the negative term. K is a degree-20 polynomial in c.

These are the floors of the least normalized coefficients on the finite subintervals, scaled by $10^{10}$.

| Nonnegative target after the indicated substitutions | Endpoints | Floor |
|---|---|---:|
| h | first long list | 2257 |
| −p | second long list | 35183077 |
| Lower bound on e | 9,9.85 | 72627220 |
| Lower bracket for the first star | 9,9.85 | 18074486493 |
| First star minus affine minorant | 9,9.85 | 19289 |
| Right minus left of (5), q=1 | 9,9.85 | 863 |
| Right minus left of (5), q=1 | 9.85,11,13,T | 2230946 |
| Right minus left of (5), q=7/8 | T,16.25 | 11188021 |
| Right minus left of (5), q=4/5 | 16.25,16.45 | 5286460 |
| Right minus left of (5), q=3/4 | 16.45,17.5 | 12684567 |
| Link gap minus δ | 9,9.85 | 9 |
| Link gap on the remaining shell | 9.85,10.5,11,12,13,13.7,14.2,15,T | 24942 |
| K minus quadratic | −1,−.85,−.7,−.62,−.5,−.37,−.22,0,.25,.4,.46,.55 | 10704227617 |

**Independent implementation.** Expand $g$ in the Laguerre basis using $s^i=\sum_{j=0}^i(-1)^j i!\binom{i+1}{j+1} L_j^{(1)}(s)$ and flip odd coefficients for the Fourier transform. This verifies the inverse change of basis. For (5), let Y be the prescribed right side minus all non-exponential terms on the left. Verify

$$
 Y\sum_{j=0}^{32}(s/2)^j/j!-q^2D(s)>0.
$$

This also forces Y positive, so replacing the sum by $e^{s/2}$ is valid. Use the same procedure for $(J-\delta)e^{s/2}-w^2$. For the first star put $Y_*=-2z_*\cdot v-wd$, verify $Y_*>0$, and check

$$
 Y_*\sum_{j=0}^{32}(s/2)^j/j!-D(s)-
 (.020077-.0085(s-9))\left(\sum_{j=0}^{42}s^j/j!+\frac{44s^{43}}{34\cdot43!}\right)>0.
$$

Here the last parenthesis bounds $e^s$ from above by a geometric series since $s\le9.85<10$. This is the first-star test after multiplication by $e^s$. The implementation proves the angular inequality from the separate F_Q data via Chebyshev products. In total it checks 1,178 Fourier and 1,026 far coefficients, 51 first-star coefficients, 490 one-neighbor coefficients, and 573 link coefficients, all positive.

## 7. Arbitrary packing density

For any finite set of N centers of a packing, (6) and (7) imply

$$
 \sum_{i,j} f(x_i-x_j)\le N\big(p(0)+\mathcal C\big).
$$

Every term in (6) is an ordered displacement. There is no extra factor of two. Take all centers within radius r of any point y, and put $W=B(y,r+\sqrt r)$, $m=|W|$. Nonnegativity of the Fourier transform of the Schwartz function f implies

$$
 0\le\iint f(x-x')\,d\mu(x)d\mu(x'),\qquad
 \mu=\sum_i\delta_{x_i}-(N/m)1_W\,dx,
$$

by Fourier inversion against the squared transform of this finite signed measure. Each integral $\int_W f(x_i-x)dx$ equals $h(0)+o(1)$ uniformly by the absolute tail outside radius $\sqrt r$. The integral of f over $W^2$ divided by m tends to $h(0)$ by dominated convergence applied to the relative overlaps of W with its translates. Both errors are uniform in y. Therefore

$$
 \frac{N^2}{m}(h(0)+o(1))\le N(p(0)+\mathcal C).
$$

For the volume occupied in $B(y,R)$, take $r=R+r_0/2$. All participating centers have been counted, so the volume is at most NV. The case N=0 is immediate. Since $m/|B(y,R)|\to1$, taking the supremum over y and then the limsup in R yields

$$
 \Delta_4\le V\frac{p(0)+\mathcal C}{h(0)}\le0.6262775269971 <0.626277526998.
$$

The exact upper fraction returned by each implementation is
```
349086358782595617278047259239112006701435129079561304543893306933236852071776698186525555013423331033
/
557398826773232831401251187701065580774033891994341428372666832976218411472014263506684831625350479872
```

## 8. Audit limits and controls

* The proof uses only the pinned higher-point data. No 25- or 26-point external spherical-code theorem is needed for this version. The other files exploring those theorems are earlier routes.
* The local certificate does not bound the unweighted count in the whole shell by 24. It bounds a weighted sum. It is essential that (3) holds for **every subset**, so the first application does not pay for distant neighbors.
* A positive one-point residual at exact contact is intentional. A classical radial proof requiring pointwise nonpositivity there would fail. The rescaling of the outer Gram features is valid because both link terms on every mixed pair vanish. Arbitrarily applying that rescaling to inner points would not preserve (2).
* The code checks the scalar certificates and the Gram identities, not the high-dimensional sums of squares in the cited source. A replay of that pinned source and outside review of the new implications are the remaining independent validation steps. No public submission has been made.

### Counterexamples to shortcuts

The exact checks in `python3 -B controls.py` establish all six tests below.

1. $p(9)>1.77$. The changed two-point function is not a classical Cohn–Elkies certificate.
2. Lowering M by $10^{-7}$ fails (5) at 9.
3. Setting q back to one at 16.4 gives a residual greater than .024 at that point.
4. Subtracting an additional constant $10^{-6}$ from p makes h negative at frequency coordinate 8.982.
5. Increasing L to .87 with the same first-star affine minorant loses the 25-point comparison. This does not disprove a stronger weighted lemma.
6. The leading signs of g and H eventually make both separate monotonicity shortcuts fail. Testing the full degree-37 tails avoids this problem.

### Lattice check

With minimum distance 2 the lattice is $\sqrt2 D_4$, of covolume 8. Its first two lengths are 2 and $2\sqrt2$, each of multiplicity 24. Before scaling, the first vectors have two entries $\pm1$, and the next are the eight signed doubled coordinate vectors and sixteen all-sign vectors. The dual is $(\mathbb Z^4\cup(\mathbb Z+1/2)^4)/\sqrt2$, since integral pairwise sums and differences require a common integer or half-integer residue. Its first two lengths are $1/\sqrt2$ and 1, with multiplicities $8+16=24$ and 24. A sharp classical radial Cohn–Elkies certificate would vanish at every nonzero primal length and its transform at every nonzero dual length, by the equality case of Poisson summation. For differentiable functions these roots are stationary away from the first primal boundary, including all nonzero dual roots. Those equality conditions are not imposed here. The 24 first neighbors give equality in (4) after rescaling to the working separation. The next neighbors have s=18, outside the contact shell.

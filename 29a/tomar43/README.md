# A low-memory replay of Tomar’s five-dimensional kissing bound

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

**Result.** We checked that the rounded certificate supplied by Tejasvi Singh Tomar excludes 44 points on the unit sphere in five dimensions with every distinct inner product at most $1/2$. The upper bound of **43** is Tomar's. The exact kissing number remains open.

The scripts reconstruct the inequality from numerical input files, using integer and rational arithmetic in Python and C++17. They include a separate symbolic check of positivity of all 60 zonal kernels. This is an independent implementation of the certificate argument. It does not use a Lean build, Julia, a solver, or a numerical tolerance.

## Sources and credit

- T. S. Tomar, [first version](https://doi.org/10.5281/zenodo.23638109), 27 October 2026, and [expanded v3 paper](https://doi.org/10.5281/zenodo.24093811), 12 November 2026. We use the rounded matrices from `Cos13D543R` and the residual method from `Cos13/V2/DualityRes.lean` in [Tomar's supplement](https://doi.org/10.5281/zenodo.24093810). The input digests are pinned in `inputs.py`.
- D. de Laat, N. Leijenhorst and W. de Muinck Keizer, [Optimality and uniqueness of the D4 root system](https://arxiv.org/abs/2404.18794), for the underlying hierarchy and symmetry reduction.
- A. Houlberg and collaborators, [5D zonal positivity](https://github.com/joangorting/zonal-psd-kissing-numbers/tree/5c6a1c981f111b8142b23b36990d1d774ad48f08), for the Fischer feature construction and the projection formulas. We use those formulas to produce candidates and check their required identities directly.

## Run

From this directory on a Unix-like system with Python 3.10 or later, a C++17 compiler with `__int128` and undefined-behavior sanitizer support, and `shasum`, run

```sh
shasum -a 256 -c SHA256SUMS
sh replay.sh
```

The script downloads `zonal_5.tgz` and `lean_proofs.tar.gz` from [the author's v3 release](https://github.com/tejasvi/kissing-numbers-lasserre/releases/tag/v3), about 1.99 GB in all. Alternatively, `sh replay.sh /absolute/path/to/archives` reads those two files locally. A temporary directory holds the selected data and polynomial coefficients. No upstream code is run. Leave assertions enabled. Large matrix calculations are sequential.

The [replay log](replay.txt) records the checks. The displayed decimals are for readability. The final comparison uses the exact fraction

```text
3163602169190684619707657803288162090752992403929
divided by
71916393931200000000000000000000000000000000000
```

This is about $43.99000000218582$. The conclusion uses the strict inequality with 44. The small residuals are expected because the data here are rounded to 30 decimal places.

## Why this proves the bound

Suppose a 44-element code $C$ exists. For each subset $J$ of size at most two, order its points by a fixed ordering of $C$. For a nonempty subset use its first and last points $p,q$, repeating a singleton. Write $a=p+q$, $b=p-q$, $u=p\cdot q$. Thus $a\perp b$, $\|a\|^2=2(1+u)$ and $\|b\|^2=2(1-u)$.

For each pair of degrees $(l,m)$ with $l\ge m\ge0$, $l+m\le14$, use the indices $0\le i\le l-m$ with $m+i$ even. There are 60 nonempty blocks. For a two-point set, the feature in row $(2,j,i)$ is $u^j$ times the harmonic feature below, for $0\le j\le\lfloor(20-l-m)/2\rfloor$. A singleton contributes only in one-row blocks $m=0$, in row $(1,0,0)$. The empty set contributes a constant unit feature only to row $(0,0,0)$ of block $(0,0)$. Set every other row to zero. The degree-zero feature uses the constant 1 even when its vector arguments vanish.

Write these scaled features as $\phi_{\lambda r}(J)$, with $\lambda=(l,m)$ and row index $r$. For each block let $X_\lambda$ be the rounded symmetric matrix read in the order of set size, then $j$, then $i$. Form

$$
K(J,J')=\sum_{\lambda,r,s} X_{\lambda,rs}
\langle\phi_{\lambda r}(J),\phi_{\lambda s}(J')\rangle .
$$

For every positive semidefinite $X_\lambda$, the total over ordered pairs $J,J'$ is nonnegative. Indeed, the summed feature vectors for each row give a Gram matrix, and its pairing with $X_\lambda$ is nonnegative. The empty union contributes $4399/100$ exactly.

Group all remaining pairs by their union $U$, of size $k=1,2,3,4$. In each case `zon.py` forms the sum $A_k$ of the kernel terms for that union, counting unequal subsets twice by symmetry. The variable order is the lexicographic order of the unordered pairs of points of $U$. The point order within each subset is consistent with the order of $U$. Write $B_k$ for the nonnegative sum-of-squares expression evaluated by `sos.py`. The computed residual polynomial is

$$
R_k=A_k+B_k+\mathbf{1}_{k=1}.
$$

Since each Gram variable has absolute value at most one, $A_k\le\|R_k\|_1-\mathbf{1}_{k=1}$, where the norm sums the absolute monomial coefficients. Hence

$$
44\le\frac{4399}{100}+\sum_{k=1}^4\binom{44}{k}\|R_k\|_1 <44.
$$

The last strict comparison is the integer calculation in `residual.py`. A larger code would contain a 44-element subset.

## Checking the kernels

`features.py` treats two orthonormal frames $(a,b)$ and $(c,d)$ in dimension five. Use the Fischer inner product on polynomials in two auxiliary vectors $x,y$, where distinct monomials are orthogonal and the squared norm of a monomial is the product of the factorials of its exponents. Define

$$
Q_i=(a\cdot x)^{l-m-i}(b\cdot x)^i
\big((a\cdot x)(b\cdot y)-(b\cdot x)(a\cdot y)\big)^m.
$$

The script constructs $H_i$ and verifies that $H_i-Q_i$ belongs to the ideal generated by $x\cdot x,x\cdot y,y\cdot y$, and that all three traces $\Delta_x H_i$, $\sum_r\partial_{x_r}\partial_{y_r}H_i$, $\Delta_y H_i$ vanish. `diff` implements the chain rule in the four frame coordinates and three quadratic invariants, with the dimension entering the pure traces as 10 and the mixed trace as 5. Since the traces are adjoint to multiplication by the three generators, $\langle H_i,H'_j\rangle=\langle H_i,Q'_j\rangle$.

To compute this last pairing, substitute $x=A c+B d$ and $y=C c+D d$ into $H_i$. Apply the differential operator given by $Q'_j$ and evaluate at zero. Concretely, the term with determinant expansion index $h$ uses exponents $(l-j-h,j+h,h,m-h)$, the product of their factorials, and the factor $(-1)^h\binom{m}{h}$. `gram` collects every coefficient in the four cross inner products in the order $a\cdot c,b\cdot c,a\cdot d,b\cdot d$.

For each block one strictly positive scalar relates **all** these pairings to the supplied polynomials. The checker compares exponents, coefficients and support for all 490 lower-triangular files. The opposite triangle follows by transposition and the diagonal is checked for symmetry. Multiplying each feature by the square root of that scalar realizes the required kernel.

For non-unit orthogonal pairs, extend the feature by multiplying by $\|a\|^{l-i}\|b\|^{m+i}$ on the normalized frame, and similarly for the second frame. The exponent differences after removing the cross monomial are checked to be even and nonnegative. This gives exactly the powers of squared lengths used by `zon.py`. Zero vectors follow by continuity, including singleton lists. The empty-set convention was checked separately above.

## Remaining arithmetic

- `parse.py` takes the upper triangular rational entries as candidate data with denominator dividing $10^{30}$. The polynomial vectors and prefactors are read as explicit lists. The proof only uses the resulting candidate, so no trust in an upstream generator is required.
- `pd.py` checks all 60 kernel matrices and 78 sum-of-squares matrices. At each stage an integer symmetric matrix differs from the target by at most one per entry. Subtracting the current dimension times the identity gives a lower bound in the positive semidefinite order by the row-sum bound. A positive pivot reduces the test to the Schur complement. Rounding each entry down restores the same unit error bound. The initial matrix uses an additional exact positive scale of $10^{20}$.
- `zon.py` expands the four cross products by two successive sum/difference substitutions. Monomials use six five-bit exponent fields. The degree limit is 20, so additions of exponent codes in these products cannot carry between fields.
- `sos.py` verifies that every prefactor is a positive multiple of 1, a Gram determinant, or an elementary symmetric function of nonnegative pair weights $(1+t)(1-2t)$ or three-point principal Gram determinants. Each term is that prefactor times a positive semidefinite quadratic form on a polynomial vector.
- `quad.cpp` computes the larger vector products in two integer limbs. It tests the bound on the largest input limb times the square of the total absolute vector coefficient sum against $2^{126}$ before accumulation. Exponent triples index a table of 230,230 possible monomials. Python also compares smaller cases directly and probes the larger products at two evaluations. The full coefficient arrays determine the result.
- `controls.py` rejects a wrong dimension in a trace, an indefinite matrix, a negative multiplier and a unit perturbation of the fourth identity.

### Separate check of the original matrices

The optional `python3 -IBu original.py` streams the 1.00 GB `proof_5_43.tgz` archive, checks its digest and the objective, and verifies positive definiteness of all 138 original rational matrices. It bounds each rational using its leading 80 decimal digits with outward error, then applies the same Schur test. See [the original-matrix log](original.txt). This supplementary test does not evaluate the original unrounded polynomial identities. The proof above uses only the rounded data and their rigorous residual bound.

### Scope

Andrew Adams Schoen directed the work. OpenAI Codex wrote this implementation and note and ran the checks, with research input from Grok. This is a computational verification of Tomar’s result. The mathematical argument, input interpretation, compiler and checker remain open to review. No human audit or formal verification of this implementation is claimed.

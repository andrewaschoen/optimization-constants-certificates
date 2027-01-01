# Further pattern comparisons for unit equilateral triangle avoidance

Andrew Adams Schoen, 31 December 2026. Computational result pending independent third-party verification.

For a Lebesgue-measurable subset of the plane containing no unit equilateral triangle, the proposed upper bound on its upper Banach density is

$$
d^* \leq \frac{544908424453}{10^{12}}=0.544908424453.
$$

The conjectured value is $1/2$. This improves [the merged upper endpoint](https://github.com/andrewaschoen/optimization-constants-certificates/tree/bc0b837656334703d9a811672311ee9b00c81ea1/100a) by 0.001332151332. It keeps the finite probes and spectral polynomial from [Nakul Tiruviluamala’s 25 December certificate](https://github.com/theslyprofessor/opt-certs-2026-12/tree/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4). The new integer tables **replace** the merged 48 overlap tables and their revisions in [restart](../restart), [conditioned](../conditioned), [separation](../separation), [two-wings](../two-wings), [expanded](../expanded) [extended](../extended) and [continued](../continued). Their gains cannot be added. Separating exterior masks allows larger changes on the same matches and improves all three finite maxima. Bounds conditional on a partially fixed mask make verification practical. A [separate Gaussian displacement proof](../heat-displacements) further lowers this endpoint. Apply only that supplement to these tables.

## Reproduction

Use Python 3.10 or later, python-flint (tested with version 0.9.0), a C++17 compiler and curl. Run `sh replay.sh` in this directory. To replay offline, use `sh replay.sh /path/to/certificate.json` with the file from the commit above. Both verification steps require its SHA-256 to be `f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f`. Only data are read from that repository. The verification programs here are separate implementations. The input file is not redistributed.

See [search notes and witnesses](Search.md) for the discovery method. The numerical search is unnecessary for verification. The 48 replacement integer tables are in [overlaps.json.gz](overlaps.json.gz). Python reads the gzip-compressed JSON directly. The three maxima and the rational endpoint are in [claim.json](claim.json). [check.py](check.py) reconstructs the geometry, integer tables, auxiliary inequalities and coefficients. [check.cpp](check.cpp) maximizes without identifying symmetric masks. [controls.py](controls.py) exercises rejection cases. [radial.py](radial.py) checks the entire frequency axis with Arb and an analytic tail estimate.

## 1. Transfer to the plane

First take a Borel periodic avoiding set of square period $P$ with indicator $f$ and density $d$. Observe any finite ordered tuple $(v_j)$ by the bits $f(X+Rv_j)$, where $X$ is uniform modulo the period lattice and $R$ is independent Haar-uniform on $O(2)$, including reflections. Congruent ordered tuples have the same full law. Indeed replacing $v_j$ by $u+Qv_j$ changes the random parameters to $(X+Ru,RQ)$, whose joint law is unchanged by translation invariance conditional on $R$ and right invariance of Haar measure. Pair probabilities thus depend only on distance, and we write them as $p(r)$.

The periodic conclusion suffices. In any square $u+[0,L]^2$, take a compact subset of the given measurable set in the square, losing at most one unit of area by inner regularity. Periodize that subset with square period $L+2$. Distinct copies have distance at least two, so no new forbidden triangle arises. If all such periodic densities are at most $D$, the original area in every such square is at most $D(L+2)^2+1$. Divide by $L^2$, take the supremum in $u$, and then the upper limit. This also avoids any pointwise constraint on a representative changed on a null set.

## 2. The finite inequality

Number the three probes from zero in the order X36, D36, D19_refl33. A coordinate $[a,b,c,e]$ represents

$$
\frac1{36}\big(a+b\sqrt{33},\sqrt{3}(c+e\sqrt{33})\big).
$$

Check distinctness and all unit triples from squared distances in $\mathbb Q(\sqrt{33})$. The probe sizes are 36, 36, 33, and the triple counts are 48, 46, 38. A mask is admissible when it includes no such triple. For an ordered sublist $u$ of indices and a mask $m$ let $[m]_u=\sum_j 2^j m_{u_j}$ starting at $j=0$. All tables below take value zero at unlisted keys.

Start the score $F_i(m)$ with its listed singleton and pair terms from the pinned input. Each input transfer represents the function $h$ whose keys and values alternate in `entries_flat`. Add $w_u h([m]_u)$ for every list on side `pa` and subtract $w_v h([m]_v)$ for every list on side `pb`. Equal total multiplicities and congruent lists make the sum of expected contributions zero.

In the new file a row $[i,j,x,y,k,v]$ defines $h(k_s)=v_s$. Write $\sigma_i$ for the checked distance-preserving permutation in `FLIP[i]`. Make the following further changes, including both lines when $i=j$.

$$
\begin{aligned}
 F_i(m)&\gets F_i(m)-h([m]_x)-h([m]_{\sigma_i x}),\\
 F_j(m)&\gets F_j(m)+h([m]_y)+h([m]_{\sigma_j y}).
\end{aligned}
$$

All four ordered lists have identical squared distance matrices. This suffices for congruence even in lower affine dimension, since the matrices determine the Gram matrices relative to the first point and a linear isometry of spans extends to an orthogonal map. The new terms therefore also cancel in expectation, regardless of their signs or of any overlaps. No independence of patterns is used.

The claimed integer maxima on admissible masks are as follows.

| Probe | Original maximum | Decrease | New maximum |
|---|---:|---:|---:|
| X36 | 183650914838 | 446999989 | 183203914849 |
| D36 | 183050708031 | 440013979 | 182610694052 |
| D19_refl33 | 168785519333 | 440113905 | 168345405428 |
| Sum | 535487142202 | 1327127873 | 534160014329 |

Here is the completeness argument for the finite verifier. Partition the indices of each probe into consecutive blocks of sizes $(14,11,11)$, $(10,13,13)$ and $(5,14,14)$ respectively. Fix the first block, the core. Every original term meets at most one remaining block, as checked from its support. Thus the old score is $b+a(l)+c(r)$, with $b$ counting the terms wholly inside the core. The two lists of extensions independently omit only masks that already contain a forbidden triple. Call the last two blocks the left and right wings.

Assign each added signed table missing the right wing to the left extension score. Of those remaining, assign the ones missing the left wing to the right extension score. Evaluate these contributions exactly. This counts each table with support in the core alone once.

For a table using both wings and a fixed left extension, including the core, project the known bits onto that table. Bound its contribution by the maximum of zero and all signed entries agreeing with those bits. Zero covers every absent key. Sum the bounds over these crossing tables and call the result $V(l)$. Add it temporarily to the corresponding left score, then sort each side in decreasing score order. A row suffix whose core and two side scores sum strictly below the target can be skipped. If this already happens at the first column, all remaining rows can be skipped. For every other pair remove $V(l)$ again, test the combined mask for all forbidden triples and evaluate all the crossing terms on every surviving mask. In particular the allowance is never counted in the exact score. The quantity printed as “upper allowance” is a separate diagnostic equal to the sum over all added signed tables of the larger of zero and their maximum entry.

Every admissible pair is either evaluated or proved strictly below the target. Equality of the computed maximum to the target is required, producing a witness in each probe. The sum of the maximum absolute table entries with multiplicities is checked below $2^{60}$ per probe, giving room for signed 64-bit arithmetic. Codes have at most 30 bits.

As a cross-check, [audit.cpp](audit.cpp) enumerates submasks in reverse order and represents each sparse key by occupied positions in the original probe. It assigns terms supported solely on the core to the core, then bounds the remaining crossing terms by fixing the core **and right wing**, taking the maximum of zero and all entries consistent with those bits. Binary search in the sorted left scores discards only scores too low even with this allowance. For the remaining legal pairs it evaluates the actual terms. This uses the same Python conversion and a second maximization implementation. To run it, retain the pinned input locally as `certificate.json` and use

```sh
c++ -O3 -std=c++17 audit.cpp -o audit
python3 -B check.py ./audit certificate.json
```

For each of the 49 auxiliary rows in the pinned input, let $S=\sum b_j f(X+Rv_j)$ with integer signs $b_j=\pm1$. Subtract the nonnegative quantity $\lambda S(S-1)/2$ from the total score. This subtracts $\lambda$ for each occupied negatively signed site and $\lambda b_j b_k$ for each occupied unordered pair. The grid coordinates are divided by the listed denominator. For the triangular rows use the origin and the two triples of points $r(2,0),r(-1,\sqrt3),r(-1,-\sqrt3)$ divided by twice that denominator, for the two listed integers $r$. Taking expectations gives

$$
K d + \sum_r w_r p(r)\le B,\qquad
 K=1000000000003,\quad B=534160014329.
$$

The 294 radial terms are specified by `bessel_radii` and `bessel_weights` in the pinned input. The verifier checks their sums by exact squared distance, with $G=\sum_r w_r=-19724771957$.

## 3. Continuum certificate

Put $H(t)=\sum_r w_r J_0(rt)$ and $A=-19725641835$. The assertion is $H(t)\ge A$ for **all** $t\ge0$. The details below justify the interval bounds in the code.

Write $c=\sqrt{2/\pi}$ and $y(x)=\sqrt{x}J_0(x)$ for $x>0$. By [Bessel's equation](https://dlmf.nist.gov/10.2.E1), $y''+qy=0$ for $q=1+1/(4x^2)$. The energy $y^2+(y')^2/q$ has derivative $-q'(y')^2/q^2\ge0$ and tends to $2/\pi$ by the [large-argument expansions](https://dlmf.nist.gov/10.17) for $J_0$ and its derivative. Thus $|J_0(x)|\le c/\sqrt{x}$ and $|J_0'(x)|\le c(\sqrt q+1/(2x))/\sqrt{x}$. For $x>5$, the identity $J_0'''=(2/x^2-1)J_0'+J_0/x$ gives $|J_0'''(x)|\le 5c/(2\sqrt{x})$. At every real argument $|J_0'''|\le1$ by differentiating the [integral representation](https://dlmf.nist.gov/10.9.E1).

On each interval in a block starting at $a$, the checker may use only a prefix of the terms. The omitted absolute contribution is at most $\sum_{\rm omitted} c|w_r|/\sqrt{ra}$, and no term is omitted when $a=0$. For the retained sum minus $A$, let $M$ bound its absolute third derivative using the bounds above with factors $|w_r|r^3$. Interpolate at both endpoints and the midpoint of an interval of half-width $h$. The absolute remainder is at most $Mh^3/(9\sqrt{3})\le Mh^3/15$, since $\max_{|u|\le1}|u(u^2-1)|=2/(3\sqrt3)$. If the three values are $l,m,r'$, the quadratic has Bernstein coefficients $l,2m-(l+r')/2,r'$. All three must strictly exceed the remainder bound plus the omitted contribution. Otherwise the checker tries more terms or bisects. The only binary floating-point conversion orders terms for efficiency. Acceptance uses Arb enclosures and exact dyadic endpoints.

This packet includes a fresh Arb replay of the same spectral input, which is byte-identical to the prior version. The finite conversion rechecks all spectral coefficients. The new overlaps change only the three integer caps. The check covers $[0,32768]$ in 20,718 accepted intervals. For all $t\ge32768$ the same energy estimate gives

$$
H(t)\ge -\sum_r \frac{c|w_r|}{\sqrt{32768r}} > -19312017673 > A.
$$

## 4. Fourier conclusion

With Fourier coefficients normalized by the area of the period cell, Parseval gives $\sum_{k\in\mathbb Z^2}|\widehat f(k)|^2=d$ and $\widehat f(0)=d$. Taking the inner product with a translate and averaging its direction gives

$$
p(r)=\sum_{k\in\mathbb Z^2}|\widehat f(k)|^2 J_0(2\pi |k|r/P).
$$

The series is absolutely summable, so averaging and the finite signed sum over radii commute with it. The zero mode contributes $Gd^2$ and the remaining modes contribute at least $A(d-d^2)$. Consequently

$$
869878d^2+980274358168d\le534160014329.
$$

The left side is increasing for $d\ge0$. At the proposed endpoint the left side minus the right side is $692022845445465193226502/10^{24}>0$. The periodic approximation in Section 1 gives the claimed non-strict bound for arbitrary measurable sets.

## Credits and scope

The framework builds on [Czifra, Dúcz, Madarasi, Varga and Zsámboki](https://arxiv.org/abs/2611.23097) and on earlier work of Ambrus, Csiszárik, Matolcsi, Varga and Zsámboki. The three probes and prior transfers come through Tiruviluamala's v4 data, including the work of André Röhrig, G. Du, Sonny, Devin Wright, Ahraz Arifuddin and Nakul Tiruviluamala, as detailed in the [100a history](https://teorth.github.io/optimizationproblems/constants/100a.html). The new tables, proof and checking code were developed using OpenAI GPT-6.3 Astra in Codex under Andrew Adams Schoen's direction. Gemini examined the hexagon wheel and two midpoint inequalities. Neither suggestion enters this certificate. The source JSON is read separately from the pinned repository. See [licensing and provenance](LICENSE.md). All checks here are on the submitter's side. Third-party replay is welcome.

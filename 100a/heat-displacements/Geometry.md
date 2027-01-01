# A lower bound for averaged short displacements

Use $f$ for a periodic avoiding indicator with density $d$. For two sites at distance $s$ write $D(s)$ for the probability of the ordered pattern 10, under a uniform translation modulo the periods and an independent orthogonal transformation sampled with Haar probability. This is half the probability of a mismatch. Let $T=3960$ and take a radius $R_q=2\sqrt{UV}/(T\sqrt q)$ for independent gamma variables $U,V$ of shapes 128 and 1 and rate one. Write $M_j=\mathbb E R_q^j$. We prove
$$
 L:=\mathbb E D(R_q)/M_1\ \ge\ \frac{2d-3E}{3(1-14698/10^6)}\qquad(q\ge725). \tag{1}
$$
The ingredients are an estimate of the interpolation loss at a fixed displacement, the two concentric hexagons, and three nonnegative auxiliary terms already available in the finite proof. The quantity $E$ is defined in §2 below. The geometric arguments do not assume the complement avoids triangles.

## 1. Interpolation

For $t>0$ the [reflected subdivision proof](../short-shifts/Pairing.md) gives, with a small change of constants,
$$
 t\mathbb E D(R_q)\ge D(t)(M_1-13M_3/t^2).
$$
For completeness, in that proof set the target lag to $t$, the slope to $D(t)/t$ and take intervals $[t/(2n+1),t/(2n-1)]$ for $n\ge7$. The reflected matching around $t/(2n)$ applies on the initial range $(0,t/13]$. Its two coefficient ratios $53/51,53/52$ become $15/13,15/14$. Conditional on $U$ the density $p$ of $R_q$ is Rayleigh. On this initial segment $I$ we still have $\int_I r^4|p'(r)|\,dr\le6\int_I r^3p(r)\,dr$. Indeed under the $r^3$-weighted probability, conditioning on an initial segment can only decrease the second moment, so the same derivative estimate works. Thus the bracket multiplying the third moment restricted to $I$ is at most
$$
 6(15/13)^3(15/14)+(15/13)^2(15/14)<13.
$$
On $r>t/13$ use $D(r)\ge (D(t)/t)(r-r^2/t)$ and $r^2\le13r^3/t$. The two estimates use disjoint parts of the third moment, so 13 suffices after adding and averaging over $U$. Since $M_3/M_1=771/(qT^2)$, for $B=9/10^7$ this implies
$$
 D(t)\le (t+B/t)L\qquad(t\ge1/70). \tag{2}
$$
In fact $g=13\cdot771/(725T^2)$ satisfies $g/(1-4900g)<B$.

## 2. Three terms in the finite score

Denote by $S_i$ the mean of $Z_i(Z_i-1)/2$ on the following auxiliary configurations from the pinned input. For a square use four perpendicular or opposite rays from its center. For a triangle use three rays at angular separation $120^\circ$. Take $Z_i$ to be the center bit minus the sum of the inner bits plus the sum of the outer bits. Write $a_i,b_i$ for the distances between adjacent inner sites and between adjacent outer sites, respectively, and $w_i$ for the distance between inner and outer sites on adjacent rays.

| $i$ | Input | $\lambda_i$ | $a_i$ | $b_i$ | $w_i$ | $N_i$ |
|---:|---|---:|---|---|---|---:|
| 0 | `sq9_11_13_32` | 43196739 | $11\sqrt2/32$ | $13\sqrt2/32$ | $\sqrt{290}/32$ | 4 |
| 1 | `tri_16_23_100` | 1589462319 | $16\sqrt3/100$ | $23\sqrt3/100$ | $\sqrt{1153}/100$ | 3 |
| 2 | `tri_3_4_48` | 1626681822 | $3\sqrt3/48$ | $4\sqrt3/48$ | $\sqrt{37}/48$ | 3 |

Set $E=S_0/4+2S_1/3+5S_2/3$. Since $Z_i$ is an integer each $S_i$ is nonnegative. The coefficient formation in the finite verifier subtracts $\lambda_i S_i$ from the mean finite score. This follows directly by squaring, since a singleton of negative sign contributes its bit, a positive singleton contributes zero, and each pair receives the product of its signs. Thus we may add $\sum_{i=0}^2\lambda_i S_i$ **back to the left side** of the finite inequality. All the other auxiliary terms remain discarded.

For the two triangle rows form one group per ray. For the square form two groups of opposite rays. Write $X$ for the center bit and $V_j$ for the sum of outer bits minus inner bits within group $j$, so $Z_i=X+\sum_j V_j$. Subtract the nonnegative means of $(X+V_j)(X+V_j-1)/2$ from $S_i$. Since $X^2=X$, this leaves exactly $\sum_{j<k}\mathbb E V_j V_k$. The cross terms use $N_i$ unordered pairs of adjacent rays, each contributing $2D(w_i)-D(a_i)-D(b_i)$. Therefore
$$
 S_i\ge N_i[2D(w_i)-D(a_i)-D(b_i)].
$$
Subadditivity gives $D(b_i)\le D(w_i)+D(b_i-w_i)$. Cancel one copy of $D(w_i)$ to obtain
$$
 D(w_i)\le D(a_i)+D(b_i-w_i)+S_i/N_i. \tag{3}
$$

## 3. A shorter list of displacements

Take $c=1/\sqrt3$. On six unit rays spaced by $60^\circ$ mark a ray if its center and its sites at radii $c,1$ are all occupied. Two adjacent marked rays would give a unit equilateral triangle with the center. Three marked rays would have to alternate and give a unit equilateral triangle at radius $c$. Thus there are at most two marked rays at an occupied center. Each has probability at least $d-D(c)-D(1-c)$ by charging the first transition to vacancy. Taking expectations gives $2d/3\le D(c)+D(1-c)$.

Use subadditivity to split $c$ at $w_0$ and $1-c$ at $w_1$. Apply (3) to $w_0$ and split the resulting $a_0$ into $w_1,w_2,a_0-w_1-w_2$. Apply (3) to both occurrences of $w_1$, splitting each $a_1$ into two copies of $w_2$ and the remainder. Finally apply (3) to all five copies of $w_2$. Hence
$$
 2d/3\le E+\sum_t n_t D(t),
$$
where the lengths, with multiplicities, are
$$
 \begin{array}{c|l}
 n_t & t\\\hline
 1 & c-w_0,\quad b_0-w_0,\quad a_0-w_1-w_2,\quad 1-c-w_1\\
 2 & b_1-w_1,\quad a_1-2w_2\\
 5 & a_2,\quad b_2-w_2 .
 \end{array}
$$
Each exceeds $1/70$. By enclosing every square root between consecutive multiples of $10^{-12}$, [heat.py](heat.py) checks
$$
 \sum_t n_t(t+B/t)<0.985302.
$$
Substitute (2) to obtain (1). The supplementary script [tangent_audit.py](tangent_audit.py) uses interval subtraction on the expressions for the lengths. Both tests use rational arithmetic.

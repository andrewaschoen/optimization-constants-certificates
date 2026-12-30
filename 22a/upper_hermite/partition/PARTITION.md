# Regional Hermite interpolation using a polynomial partition of unity

This extends the [global moment argument](../moments/METHOD.md). No indicators are used. All 28 weights are everywhere nonnegative and sum to one on the field square. The terms can overlap. They weight the entire helicity integrand.

Use the following seven polynomials of r. Start with $1-r^8-(1-r)^8$. Add, for each $t=r,1-r$, the three polynomials
$$
 t^8-t^{64},\quad t^{64}-t^{512},\quad t^{512}.
$$
The first is nonnegative since $t^8\le t$ on the unit interval. The rest are nonnegative by monotonicity in the exponent and their sum telescopes. Use the four polynomials of $w=s^2$
$$
 1-w^{16},\quad w^{16}-w^{128},\quad w^{128}-w^{1024},\quad w^{1024}.
$$
Take all 28 products $W$. For each choose up to six positive rational Hermite nodes in the square-root coordinate, independently of the other products. If $u=EP^4-1,\ b=\Phi EP^2$, then $Wbp_W(u)\le W\Phi\sqrt E$ by the Hermite error formula. Thus
$$
 H/\pi\ \ge\ \sum_W\sum_{j=0}^{11} [u^j]p_W\,\int W b u^j\,d\lambda.
$$
The degree of each integrand in x and y is at most
$$
 (408+463\cdot11+512,\ 146+186\cdot11+1024)=(6013,3216).
$$
The same proof of exactness applies at 6014 by 3217 nodes. The scale is $2^{180}$ and all the inequalities used in the [cosine and weight proof](../moments/METHOD.md) still hold at that scale. Repeated squaring with integer intervals encloses each power. The inner sum over y uses the four weights in w first. At a fixed x, the remaining seven weights depend only on r, so they multiply the resulting sums. Negative values of the integration weights are allowed throughout. Nonnegativity is required only of the exact polynomial partition in the pointwise comparison.

The output includes all 12 unweighted moments and all 336 weighted moments. The program checks interval overlap between each unweighted moment and the sum of its 28 parts. The separate checker also compares the first eight with the independent degree-seven grid. In each part, the degree-one V1 choice is available. Every candidate polynomial must pass exact interpolation and derivative checks for distinct positive nodes before its bound is considered. Choosing any such minorant is valid, regardless of how its nodes were selected. The checker floors each part in units of $10^{-35}$, sums, and compares with the global alternative. Only the larger of two proven lower bounds is used. This calculation should never be added to the 56-box or degree-seven lower bound.

# A global polynomial lower bound for helicity

Use the degree-58 field in [the V1 certificate](../../upper_dx8/PROOF_NOTE.md). All claims about the tight-knot constant here assume its geometric realization and the V1 field checks. This method uses the same field. The old 56-box correction and the gain here overlap, so they must never be added.

## The polynomial comparison

Use the V1 coordinates $x=2r-1,\ y=2s^2-1,\ w=s^2$, with $-1\le x\le1,\ 0\le s\le1$. Define $d\lambda=(1-x^2)^2(1-s^2)\,dx\,ds/4$. Since $dr=dx/2$, the V1 expression is
$$
 H/\pi=\int\Phi\sqrt E\,d\lambda .
$$
The certificate gives $\Phi,E>0$. Write $z=EP^4,\ u=z-1,\ b=\Phi EP^2$. The quantities we enclose are
$$
 m_j=\int b u^j\,d\lambda,\qquad 0\le j\le 7 .
$$
For positive distinct rational numbers $s_i$, $1\le i\le l\le4$, take the polynomial $p$ of degree at most $2l-1$ matching $(1+u)^{-1/2}$ and its derivative at $u_i=s_i^2-1$. All coefficients are rational. For $u>-1$ the error is nonnegative. Indeed at any point distinct from the nodes, subtract the multiple of $\prod_i(u-u_i)^2$ making the error vanish there. Repeated Rolle gives the multiplier as the positive derivative of order $2l$ divided by $(2l)!$ at some intermediate point. Hence $b p(u)\le\Phi\sqrt E$ where $P\ne0$, and the inequality holds trivially at $P=0$. The integral is bounded below by the resulting linear combination of the moments, taking the lower endpoint for a positive coefficient and the upper endpoint for a negative one.

At one node $s_1=1$ this is exactly the V1 integrand $b(1-u/2)$. A different choice can outperform it without pointwise dominating it. The approximate orthogonal-polynomial roots in certify.py only choose candidate nodes. Exact value and slope identities at all nodes are checked after rounding. No assumption about an approximate root or optimization is needed.

## Exact integration rule

The bidegrees of $\Phi,E,P$ are bounded by $(59,26),(235,54),(57,33)$ by the field formulas and exact division in V1. Hence $bu^j$ has bidegree at most $(408+463j,146+186j)$. For each coordinate take $n$ one greater than the maximum degree, nodes $\cos\theta_i,\ \theta_i=(2i+1)\pi/(2n)$, and weights
$$
 w_i=\frac1n\left(\mu_0+2\sum_{k=1}^{n-1}\mu_k\cos(k\theta_i)\right).
$$
For $1\le h<2n$, the sum of $\cos(h\theta_i)$ is zero by the geometric sum or reflection. Product-to-sum then proves exactness on all $T_k$ through $k=n-1$ for the prescribed moments $\mu_k$. The tensor product is exact on the full bidegree rectangle. Positivity of the computed weights is unnecessary.

For the first variable take $J(k)=2/(1-k^2)$ for even k, zero for odd k, the integral of $T_k$ on $[-1,1]$, using $J(-k)=J(k)$. Multiplication by $(1-x^2)^2$ gives
$$
 \mu_k^x=(6J(k)-4J(k-2)-4J(k+2)+J(k-4)+J(k+4))/16.
$$
For the second, putting $s=\cos(\theta/2)$ gives density $\sin^3(\theta/2)/2$ on $[0,\pi]$. Thus
$$
 \mu_k^y=\tfrac34((1-4k^2)^{-1}-(9-4k^2)^{-1}).
$$
The factor $1/4$ is applied separately.

## Rounding audit

Use integer units $1/B=2^{-148}$. Alternating sums in Machin's formula bracket π in a common floor cell. On the first quadrant the rounded-down argument in costable differs from the true one by at most $1.5/B$, and cosine is 1-Lipschitz. Its degree-56 Taylor error is bounded by $1.6^{58}/58!<1/B$. Each nested multiplication rounds by at most $1/B$. Propagation costs at most $\sum_{k=0}^{27}1.6^{2k}/(2k)! < 3$ in these units. Thus the tabulated cosine error is below ten units including quadrants obtained by reflection. That last sum can be bounded by summing the first three terms and a geometric tail of ratio $2.56/30$.

All exact moments used in the weight formula have magnitude at most two. For an exact moment $m$, exact cosine $c$, and their computed values $m',c'$, use $m'c'-mc=(m'-m)c'+m(c'-c)$. Since $|c'|\le 1+10/B$, this costs at most $21+10/B$ units, so even the looser $21+20/B$ suffices. Doubling the sum, dividing by n and rounding once costs fewer than 48 units. Basis derivatives $T_i'=iU_{i-1}$ have magnitude at most $i^2$ and error at most $10i^2/B$ by the finite cosine expansion of $U_{i-1}$. Products of two basis values have error below $30/B$, multiplied by $i^2$ for an i-index derivative. The code combines those errors with absolute coefficient sums and the derivative factors of two for r and w. Integer floor and ceiling arithmetic encloses every subsequent operation, including division by $1-r>0$. The program checks that the lower bound on the numerator for this division is nonnegative. Machine clocks and decimal diagnostic output never enter a proof comparison.

Finally the volume check puts $r=1-v^2$ and integrates $8(v^2-v^4)F(1-v^2)$ by the Chebyshev recurrence. With the resulting rational $V/\pi$, an upper bound for π and the chosen lower bound $h$ for $H/\pi$, the program rounds the fourth root of $12\pi_{\rm up}(V/\pi)^4/h^3$ strictly upward by an integer comparison.

# Recovering a uniform spectral margin

All estimates here concern the same Bessel polynomial $H$ with 294 radii as in [the finite argument](../further/README.md). Put $M=19725641835$, $T=3960$, $x=t^2/T^2$, $G_j(x)=(1+x/j)^{-128}$ and $W_j=1-G_j$. Let
$$
 \psi_{j,a}(x)=W_j(x)-aW_j(4x),\qquad
 S(x)=1998059070\,\psi_{22910,25211532/10^8}(x)
     +4975406960\,\psi_{23552,25205756/10^8}(x).
$$
The [previous phase estimate](../short-shifts/Phase.md) gives for $t\ge T$
$$
 H(t)+M\ge \max\{6538156602,\ 16850076694\,\psi_{535,a}(x)+S(x)\},\qquad a=34593422/10^8. \tag{1}
$$
Indeed the minimum block lower bound for $H$ in [the complex recurrence](../short-shifts/phase.log) is $-13187485233$ and the infinite tail gives $H\ge-3488947326$. Both cover closed endpoints. The other member of the maximum is the signed comparison from that proof. Neither of these inputs uses the finite mask maxima.

## A signed multiplier from Gaussian averaging

Set $p=725$, $q=281$, $u=565788/10^6$, $w=1-u$, $\lambda=16850076694(1-a)$ and
$$
 K(x)=G_q(x)\left(1+\frac{256x}{q+x}\right),\qquad
 F(x)=1-uG_p(x)-wK(x).
$$
Write $V(x)=\lambda F(x)+S(x)$. We prove
$$
 H(t)+M\ge240000+\frac{26999}{27000}V(x)\qquad(t\ge0). \tag{2}
$$
The choice of $F$ separates an ordinary displacement term from a term of nonnegative integral. Indeed $F=uW_p+w(W_q-2xW'_q)$. The second term integrates nonnegatively by [Gaussian averaging](Gaussian.md), while the first one admits the [geometric lower bound](Geometry.md).

## Low frequencies

On $[0,q/257]$ the function $F$ is convex, with $F(0)=0$ and $F(1)<0$. In fact for $m=128$,
$$
 K'(x)=\frac{m}{q}(1+x/q)^{-130}(1-257x/q),\qquad
 K''(x)=-\frac{m(m+1)}{q^2}(1+x/q)^{-131}(3-257x/q).
$$
Hence $F''(x)/(m(m+1))\ge 2w(257/258)^{131}/q^2-u/p^2>0$ there. In each row of $S$ the ratio $W_j(x)/W_j(4x)$ is nondecreasing for $x>0$, since the derivative ratio $[(1+4x/j)/(1+x/j)]^{129}/4$ is nondecreasing and the ratio of functions is its weighted initial mean. Both signed terms are negative at one, so nonpositive throughout $[0,1]$. The same reasoning shows that their positive parts are nondecreasing on the entire half-line.

The certificate [band.py](band.py) proves lower bounds for $H+M$ on four closed bands of $t$, using the quadratic Bernstein method of the finite proof. A [second implementation](cubic.py) verifies the portions up to $T$ using cubics instead.

| Range | Lower bound |
|---|---:|
| $[0,16]$ | 240000 |
| $[16,32]$ | 226000 |
| $[32,3952]$ | 181000 |
| $[3952,4096]$ | 240000 |

For the cubic method, on a half-width $h$ use four equally spaced nodes including the endpoints. In the normalized coordinate $s\in[-1,1]$ the absolute product of the four linear factors is $|(s^2-1)(s^2-1/9)|\le16/81$. Also $|J_0^{(4)}|\le3/8$ from the integral representation. Thus the remainder is bounded by $h^4\sum |w_r|r^4/324$. At nodes with values $P,X,Y,Q$ the interior Bernstein coefficients are $(18X-9Y-5P+2Q)/6$ and its reversal, as one checks by evaluating the cubic at thirds. All four coefficients must exceed the remainder after shifting by the target floor. The bisections and their nodes are exact rationals enclosed by Arb.

On each band up to $T$, bound $F$ by its larger endpoint value in $x$, by convexity. The rational checks in [heat.py](heat.py) show this suffices for (2) even after dropping $S$. In particular the respective negative credits at $t=16,32,3952$ exceed $17612,70446,3240016$.

## Above the cutoff

It suffices by (1) to prove $H+M\ge V$, since $6538156602/27000>240000$. Set $Z=121/25$. On $[1,Z]$, $F$ is bounded above by its larger endpoint value. Indeed use convexity through $q/257$ and then monotonic increase since $G_p$ and $K$ both decrease there. Together with the two positive parts in $S$ at $Z$, this gives an upper bound on $V$ below $6538156602$.

For $x\ge Z$ it suffices to show
$$
 uG_p(x)+wK(x)\ge G_{535}(x)/(1-a).
$$
Indeed this even drops the favorable term $aG_{535}(4x)/(1-a)$ in the old normalized row. Put
$$
 y=\frac{x}{535+x},\qquad \alpha=1-535/p,\quad\beta=535/q-1,\quad c=\beta+256\cdot535/q.
$$
Divide the left side by $G_{535}$ to obtain
$$
 A(y)+B(y)=u(1-\alpha y)^{-128}+w(1+cy)(1+\beta y)^{-129}.
$$
The checker [heat.py](heat.py) encloses this sum on the entire closed interval $[Z/(535+Z),1]$, covering the unbounded original frequency range. On each rational subinterval $[l,r]$ it uses the lower bound
$$
 A(l)+w(1+cl)(1+\beta r)^{-129}.
$$
The factors are positive. Each bound must exceed $1/(1-a)$, with bisection if necessary. Only rational operations are required.

For a separate check [tangent_audit.py](tangent_audit.py) uses the convexity of $A$. By two differentiations $B$ is concave up to $r_0=(2c-130\beta)/(128\beta c)$ and convex thereafter. On the interval from $Z/(535+Z)$ to $r_0$ use the tangent to $A$ at $r_0$ plus $B$. This is concave with both endpoint values above $1.56$. On $[r_0,1]$ use the tangent to $A+B$ at $19/1000$ in that interval. This line has positive slope and value above $1.55$ at $r_0$. Both constants exceed $1/(1-a)$. This proves (2).

## Checking the additional constant in (1) separately

The [scalar check](ceiling.py) uses the real cosine recurrence and its error proof in [Phase](../short-shifts/Phase.md) on a finer mesh with spacing $1/12$ over $[3960,75960]$ and blocks of length four. Write $b$ for the error allowance minus the smallest recorded score in a block, truncated below at zero. For each block with left endpoint $l$, check $l\cdot13187485233^2\ge b^2$. Beyond 75960 use $|H(t)|\le W/\sqrt t$ with the total absolute normalized weight $W$, checking $75960\cdot13187485233^2>W^2$. Thus the extra bound used here also has a verification independent of the complex phase recurrence. This shorter check is needed only for the constant, while the original pair of longer recurrences checks the signed multiplier.

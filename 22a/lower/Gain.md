# Retaining the chord length in the curvature estimate

This supplement to Lower.md and Disk.md gives the proposed bound
$$
 L(K)>6.09268\,c(K)^{3/4}
$$
for nontrivial knots. The additional certificate [gain.py](gain.py) uses the interval routines in check_local.py and the exponential bound in disk_average.py. Run all the underlying checks as well.

In §3 put $d_*=2\sin(h/2)$, $x=\vartheta/h$, $a=d/d_*\ge1$, $C(x,h)=\cos(xh/2)/\cos(h/2)$. Retain the full factor $a$ in the chord derivative estimate
$$
 \sin\vartheta\ \ge\ a\sin h\, C(x,h)|v_h'|.
$$
As there, the bracket multiplying $\sin\vartheta$ is nonnegative, and $C(x,h)\tan(xh/2)/\tan(h/2)\le1$. Hence the deduction integrand is at least
$$
 \sin h\big[2aC(x,h)B(d)-a E(h)\big]|v_h'|.
$$
Since $E(h)\le.314B(h)$, we may add $2\sin h\,[N(h)-M(h)]_+$ to the old $W_h$, where
$$
 N(h)=\min_{0\le x\le1,\ d_*\le d\le (1-x)h+2\sin(xh/2)}
 \big[aC(x,h)B(d)-.157(a-1)B(h)\big].
$$
We use the gain only for $1.9\le h\le2.7$. Apply Fáry–Milnor to this additional nonnegative weight and use the entire old weight exactly as in Disk.md.

## Numerical verification

The series and interval arithmetic are those of Local.md. Lower values of $B$ are obtained from its 36-term lower sums. For upper values on $[0,2]$ take terms $n=0,\dots,42$ and add $.0005$. Indeed the remaining sum is at most
$$
 \frac{16}{\pi^2}\frac{2}{3\sqrt3}\frac1{3.99}
 \int_{42}^{\infty} u^{-5/2}\,du <.0005
$$
using $I_n\le2/3$, $b_n\le(3n+1)^{-1/2}$. On $[2,\infty)$ use 43 terms of the exterior series. Its omitted sum decreases with $d$, so we bound it by the upper value at $2$ minus the exterior partial sum at $2$.

Use a mesh of width $.001$ for both $h$ and $d$, and $1/128$ for $x$. On each $h$ interval enclose $d_*$ by $[l,u]$. For each $x$ interval round the upper bound on $d$ up to a grid value $v$, taking the right $h$ and left $x$ as in §3. To bound $aB(d)$ below, take the minimum of $s B(s+.001)/u$ over grid intervals $[s,s+.001]$ from the one containing $l$ up to $v$. The code stores these running minima. Multiply by the cosine ratio at the left $h$ and right $x$, rounding the numerator angle up. Subtract $.157(v/l-1)$ times the upper $B$ at the left $h$, then minimize over the $x$ grid for a lower bound on $N$.

For an upper bound on $M$, test fixed values of $\vartheta$ from $0$ through the left $h$ in steps of $.016$. These are admissible throughout the interval. Bound the cosine ratio above at the right $h$ and the argument $h-\vartheta+2\sin(\vartheta/2)$ below at the left $h$, rounding it down to the grid. Take the least resulting upper bound, initially capped at $2$ since $M\le B(d_*)\le1$.

The lower sums using $\sin h=2\sin(h/2)\cos(h/2)$ give
$$
 \int_{1.9}^{2.7}2\sin h\,[N(h)-M(h)]_+\,dh>.01145.
$$
The extra deduction therefore exceeds $4\pi(.01145)>.1438$. In (6) we may increase $d_0$ by $.1438$ with the Disk.md deduction unchanged. The same integer split at $40$ and $41$ now gives margins exceeding $.088$ and $.70$ at $6.09268$. The derivative bound for $f_1$ only improves, and $b-4(d_0+.1438)y^3>0$ through the new $41$ endpoint.

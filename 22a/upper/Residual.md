# An exact post-check of the square-root minorant

The same degree-58 field gives the stricter ceiling
$$
a<8.5688308233495 .
$$
This refinement uses a positive part of the error discarded by the polynomial lower bound for the helicity. It assumes the original analytic realization and the complete integer certificate for the field. It changes no geometry.

Place **remainder.py** alongside **upper.json** and **verify_c22a_v1.py**. The latter is [Ricardo Pinho’s V1 verifier](https://github.com/rpinho/math/tree/98b7a3a4e803a7f08d8430c9cc6601c445ba3327/c22a). Run both commands in that directory.

~~~sh
python3 -B -O -I -S verify_c22a_v1.py upper.json
python3 -B -O -I -S remainder.py
~~~

The first command must succeed and its line for $H_{\rm lo}/\pi$ must begin with $0.150047513794468663$. This is a **downward truncation** by the verifier’s integer division. The second script checks the hashes of those two files and uses this prefix as an input lower bound. It does not repeat the full first computation.

## The local computation

Write $r,w=s^2\in[0,1]$ for the variables of the field and let $t=\sqrt E P^2$. The exact difference between the integrands for $H/\pi$ and $H_{\rm lo}/\pi$ in $dr\,ds$ is
$$
4r^2(1-r)^2(1-w)\Phi\sqrt E(t-1)^2(t+2).
$$
It is everywhere nonnegative. Use the rectangle
$$
1/2\le r\le3/4,\qquad
1-3/1024\le w\le1-2/1024.
$$
Split each coordinate into 16 equal subintervals. The script computes rational enclosures of $E,\Phi,P$ on each resulting rectangle by the following rule.

The checker stores coefficients in $x=2r-1,y=2w-1$, scaled respectively by $32D^4,2D,Z$ for $E,\Phi,P$. First substitute $x=(1+u)/4$ and $y=(1019+v)/1024$, where $u,v\in[-1,1]$. For a univariate polynomial $p$ of formal degree $n$ the routine named sub computes the coefficients of $2^{kn}p((j+x)/2^k)$ by Horner's rule. Each successive stage multiplies the polynomial by $j+x$ and adds the next coefficient multiplied by $2^{ki}$ at stage $i$. Keeping the denominator separately makes these operations exact. Truncate high-degree rows and columns only when the sum of absolute values of all discarded coefficients, after undoing scaling, stays below $10^{-15}$. That sum bounds the tail uniformly on the entire square.

On a subrectangle substitute $u=(2i+1-16+u')/16$, $v=(2j+1-16+v')/16$, $|u'|,|v'|\le1$. The constant coefficient plus or minus the sum of absolute nonconstant coefficients and the discarded tail gives an enclosure. The retained bidegrees are $(136,12)$ for $E$, $(54,10)$ for $P$ and $(51,8)$ for $\Phi$.

An integer square root gives $L\le\sqrt E\le U$ to outward precision $10^{-16}$ at the range endpoints. Let $p_-,p_+$ and $\Phi_-$ be the other bounds. Discard a rectangle if $L,\Phi_-,p_-$ cannot be taken positive. Otherwise put $t_-=Lp_-^2$, $t_+=Up_+^2$, and $\delta=\max(0,1-t_+,t_--1)$. Since $ds/dw\ge1/2$ and $r(1-r)$ decreases in this rectangle, a contribution to the difference is at least
$$
2\Delta r\,\Delta w\,[r_+(1-r_+)]^2(1-w_+)\Phi_- L\,\delta^2(2+t_-).
$$
Here $r_+$ and $w_+$ are the upper endpoints. Rounding each result down to a multiple of $10^{-24}$ and summing all 256 terms gives
$$
H/\pi\ \ge\ \frac{150047513794468663}{10^{18}}+
\frac{22648605010071}{10^{24}} .
$$
The last step uses the exact volume from the field and the same upward Machin bound for $\pi$. It computes the strict upper endpoint for $(12\pi(V/\pi)^4/(H/\pi)^3)^{1/4}$ by integer fourth-root truncation plus one unit in the thirteenth decimal place.

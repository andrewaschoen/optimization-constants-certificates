# 2. A distribution on the four corners of a face

[Contents](README.md) · [Previous](01-geometry.md) · [Next](03-area.md)

## 2.1. The accounting identity

We need $W-\sum g_f\le40/27$. Since $8U-6D=40/27$, assign a total charge $D$ per signed face to its corners, subtracting that face's gap credit $g_f$ just once. It suffices to bound the sum of products plus net charges by $8U$. Most of the proof bounds this sum by $U$ separately at every corner. Later we will combine some corners and occasionally omit a nonnegative gap credit.

Write $t_+=\max(0,t)$ and define

$$
 B(x)=\min\{0.07,(1/2-x)_+^2/3\}\quad (x\ge0),\qquad
 K(t)=(0.04-0.1t)_+ .
$$

They are nonincreasing and $B(x)\ge K(x)$ on $[0,\infty)$, by minimizing the quadratic difference on $[0,0.4]$.

For an active face use the selected cap with magnitudes $u,v$, sum $r$ and depth $d$. From its mark, flipping the sign of the $u$ coordinate gives a corner charged

$$
 M(u,v)=\min\{B(u),K(u-v+d)\}.
$$

Charge $M(v,u)$ at the other single flip and $O=K(r+d)$ at the double flip. Put

$$
 T_f=M(u,v)+M(v,u)+O,\qquad J_f=T_f+g_f .
$$

The **net** charge at the mark is $D-J_f$, which can be negative. Charges at the other corners are nonnegative and at most $0.07$. A missing incidence in a corner estimate always means a zero charge treated as a nonmark. When we change the rule on a face we first remove all four old charges and the old credit on that face.

At a positive corner the charge on an unmarked incidence with axial length $a$ is at most

$$
 R_a=\min\{0.07,\max(B(\min(b,c)),K(b+c-a))\}. \tag{1}
$$

In a transverse escape a length is at most the corresponding away magnitude. For a double flip use also $K(r+d)\le B(u),B(v)$. In the ordinary comparison use Part 1, (3). In an axial escape $b+c-a\le2d-2\le d-3/2$, which suffices even with a toward offset of $3/2$.

## 2.2. A corner without a mark

We prove $P+R_a+R_b+R_c\le U$. Sort $a\ge b\ge c$. Then $R_b\le B(c)$ and $R_c\le B(b)$ by (1). If the $B$ term governs $R_a$, use $P+3B(c)\le U$. Indeed for $c<1/2$ this follows from

$$
 f(c)+(1/2-c)^2=1/4+c^3/4\le9/32 .
$$

For $c\ge1/2$ all three charges vanish in this case.

For $s=b+c\le4/3$ we have

$$
 P+B(b)+B(c)\le V(s):=g(s)+(1-s)_+^2/6 . \tag{2}
$$

Increase $a$ to $2-s$ in the product. At $b=s/2+t,c=s/2-t$ the two unclipped quadratic positive parts divided by 3 gain at most $2t^2/3$ over the midpoint, since their first derivative is continuous with Lipschitz constant $2/3$. The product loses $(2-s)t^2\ge2t^2/3$.

When $K$ governs $R_a$, add at most $\min(0.07,K(2s-2))$ to (2). Up to $s=3/4$, $V(s)<0.187$ by checking the endpoints and differentiating, since the only interior stationary point there is a minimum. For $3/4\le s\le1$ put $z=1-s$. The sum with $K$ is

$$
 0.29-0.05z-z^2/12+z^3/4\le0.29 .
$$

For $1\le s\le4/3$ with $K$ positive the sum is at most $0.29+0.05(s-1)-(s-1)^2/4\le0.2925$. When $K$ vanishes use $g(s)\le U$.

## 2.3. Scalar credits

In the rest of the proof we suppress the subscript of $J_f$ when the face is clear. Define

$$
 j(t)=\min(0.07,(1-t)_+^2/6)+K(t)\qquad(t\ge0).
$$

The following bounds will be used with $p=r-d$:

$$
 \begin{aligned}
 T_f&\ge0.12-0.2r-0.3d,\\
 J&\ge j(p_+),\\
 J&\ge0.12+(7/12-0.3)d-0.2r\qquad(r\le1/2). \tag{3}
 \end{aligned}
$$

The first follows from $M(u,v)\ge0.04-0.1(u+d)$, and the last now follows from the gap estimate in Part 1. To prove the middle one, the two mixed terms together are at least

$$
 \min\big\{0.07,(1-r)_+^2/6,\ 0.08-0.2d,\ 0.11-0.1r-0.1d\big\}. \tag{4}
$$

If both use $B$, take a clipped term alone or use convexity of the unclipped quadratic positive part. If both use $K$, add the two linear lower bounds. With one of each use $B(v)+0.2v\ge0.07$. At $d=0$ the last two entries are at least $\min(0.07,(1-r)_+^2/6)$ for $r\le1$. Check the last entry on $[0,0.4]$ and on $[0.4,1]$ by the endpoints. For $r>1$ use nonnegativity.

For $r\le0.8$ compare (4) with the same expressions at $r=p_+,d=0$. The clipped quadratic has slopes of magnitude below $0.217$ and each of the last two entries loses at most $0.2d$. The opposite charge loses at most $0.2d$. The total loss is covered by $g_f\ge0.475d$. For $r>0.8$ and $p<0.4$ we have $d>0.4$ and $r<0.9$. Minimizing the combined area factor $4-2r-(1.25-r/2)^2-0.25$ at $r=0.9$ in Part 1, (4), gives $3g_f\ge1.31d$, enough since $j\le0.11$.

For $p\ge1$ the claimed bound is zero. In the remaining range $0.4\le p\le1$, $r>0.8$, we need $(1-p)^2/6$. If $d\ge(1-p)^2$, use $g_f\ge d/6$. Otherwise $p>0.7$ since $0.8-p\ge(1-p)^2$ on $[0.4,0.7]$. We have $r=p+d<1$. The quadratic in (4) loses at most $0.1d$ compared with its value at $p$. The last two entries after adding $d/6$ are at least $0.08-d/30$ and $0.11-0.1p-d/30$, both sufficient for $1-p\in[0,0.3]$ and $d<(1-p)^2$. This proves (3).

For each transverse entry $x$, even with the opposite charge omitted,

$$
 M(u,v)+M(v,u)+g_f\ge B(x),\qquad g_0(d)+B(d)\ge0.07 . \tag{5}
$$

For the second inequality, on the unclipped portion the sum is $1/12-d/48+d^2/4-5d^3/12\ge1/12-d/48+d^2/24\ge31/384>2/27$ for $0\le d\le1/2$. For the first, take $x=u<1/2$ and $d<0.28$, since otherwise $B(x)=0$ or $g_0(d)\ge0.07$ by concavity and endpoints. If $M(x,v)$ does not use $B(x)$, the two mixed terms total at least

$$
 \min(0.08-0.2d,\ 0.0825-0.1x-0.1d)
$$

by $B(v)+0.1v\ge0.0425$. Add $g_0(d)\ge0.2d$ and use $B(x)\le0.0825-0.1x$ by clipping up to $0.042$ for the upper estimate and checking the quadratic at $0.042,0.5$ thereafter.

## 2.4. One mark

Let $a$ be the marking axis, $s=b+c$. If $a\le s$, we have $s-a+r\le d$ and $r\le d\le1/2$. By §2.2 we can afford $R_a$ in addition to the other two charges. It is at least $0.04-0.1(d-r)$, so by (3)

$$
 R_a+J\ge0.16-0.1r-0.4d+7d/12\ge0.16>D.
$$

If $a\ge s$, use $R_b\le B(c)$ and $R_c\le B(b)$. For $s\le0.1$, $P+R_b+R_c\le g(0.1)+0.14<D$. For $0.1\le s\le1/2$ use $V(s)\le\max(V(0.1),V(1/2))<D$. Thus suppose $1/2<s\le1$. There is no axial escape. Write $h=2-2s\ge p_+$. It suffices that

$$
 J\ge A(h):=V(1-h/2)-D=11/108-h/8-h^2/48+h^3/32.
$$

This follows from (3) and $j(h)\ge A(h)$. Where the minimum in $j$ is $0.07$ we have $h<0.4$ and $0.11-0.1h>A(h)$. Otherwise use

$$
 (1-h)^2/6-A(h)=(h-2/3)^2(7/48-h/32)\ge0. \tag{6}
$$

This square accounts for the sharp scale of the argument.

## 2.5. Multiple marks and vacancies

With two marks on a positive corner, neither can escape axially, since the long axial length contradicts the other dominance inequality. Adding them shows $2c\le d_i+d_j-r_i-r_j$ for the remaining length. As $ab\le1$ this also bounds $2P$. Every cap satisfies

$$
 J\ge (d-r)/2+0.04 .
$$

For $r\ge1/2$ use $r/2-d/3\ge1/12$ and $g_f\ge d/6$. For $0.1\le r\le1/2$ use $7d/12$. Below $0.1$ the combined lower estimate on the area factor in Part 1 is minimized at $r=0.1,d=1/2$, giving at least $3.8-1.44-0.25=2.11$, so use $0.7d$ plus two thirds of the first line of (3). Thus the two credits cover the product and $0.08$, sufficient for the last nonmark charge.

With three marks let $\Delta$ and $R$ sum the depths and the offset sums. Adding dominance bounds $a+b+c\le\Delta-R$, hence $P\le(\Delta-R)^3/27\le(\Delta-R)/12$. Each $J\ge0.07+0.15(d-r)$, using $d/6$ for $r\ge1/2$ and (3) below it. Their sum exceeds $D+P$, proving the bound.

A vacancy without marks or with one mark costs at most $0.21$ or $D+0.14$, respectively, both below $U$. A vacant double costs at most $U+0.07$. At a triple, write $x_{ij}$ for the entry of cap $i$ toward axis $j$ in matching signs. For some ordered pair,

$$
 x_{ij}\le d_j .\tag{7}
$$

Otherwise every pair has sup distance below 2, and (1) of Part 1 requires

$$
 x_{ij}+x_{ji}\le |x_{ik}-x_{jk}|+d_i+d_j .
$$

Summing over the three pairs gives $\sum_j\min_{i\ne j}x_{ij}\le\sum_jd_j$, a contradiction. Therefore $J_i+J_j\ge B(x_{ij})+g_0(d_j)\ge0.07$ by (5). A vacant triple costs at most $U+D-0.07$.

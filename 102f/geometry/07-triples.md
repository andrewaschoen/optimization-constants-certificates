# 7. A vacant corner with three marks

[Contents](README.md) · [Previous](06-pairs.md) · [Next](08-assembly.md)

The remaining vacancies are isolated or opposite. Suppose a vacancy $V$ has three marks. Reflect its signs to positive, write $x_{ij}$ for the entry of cap $i$ along axis $j$ and put

$$
 r_i=x_{ij}+x_{ik},\quad p_i=r_i-d_i,\quad \tau_i=r_i+2d_i.
$$

If $\sum J_i\ge D$, the vacancy is already paid. Otherwise we will either use a band with three ordinary allowances or transfer a saving from one of the three adjacent positive corners. All three faces at $V$ miss any other vacancy. We first prove the estimate in the absence of another band at the transfer corner. Part 8 verifies simultaneous use.

## 7.1. Consequences of insufficient band credits

On face $i$ use $L_i$ as in Part 6, (2), deducting also the loss of any other arrival assigned to $V$. A second arrival there requires $r_i<1/2$, by the start of Part 6. Its two footprint widths then sum to less than $1/2-r_i$, so it costs at most $1/96$. At most one such additional arrival is possible. All arrivals at the other corners of this face have area at most one by the choice of marks.

A band on $i$ suffices by Parts 3 and 5 if

$$
 L_i+J_j+J_k\ge D+3(0.095)=:C_0<0.43315 .\tag{1}
$$

Indeed it replaces the entire ordinary distribution on $i$ by $D-L_i$ at $V$ and the area and arrival costs at the three other corners. Assume henceforth that (1) fails for all three choices. Then

$$
 d_i<1/3,\qquad \tau_i<1.64,\qquad g_i\ge0.42d_i .\tag{2}
$$

The first follows from $L_i\ge4d_i/3-1/96$. For $r_i<1/2$ the other bounds follow at once. For $r=r_i\ge1/2$, $d=d_i$, put $\ell(t)=t/3-t^2/24$. Expanding the footprint gives

$$
 L_i\ge \ell(\tau_i)+(x_{ij}-x_{ik})^2(1-2d_i)/24 . \tag{3}
$$

Here the equal-offset part is $\ell(r)+d(2-r/2)^2/3\ge\ell(r+2d)$ since $2-r/2\ge1$. Use $\ell(1.64)>C_0$ and monotonicity through 3. Furthermore $F(1-2d)>4-6C_0>1.4$, so $F\ge\max(4-2r,1.4+2.8d)$. In Part 1, (4) the lower estimate for the bracket is minimized at $r=1.3-1.4d$ by monotonicity on each side. There it is

$$
 1.4+2.8d-(0.35+1.2d)^2-d^2=1.2775+1.96d-2.44d^2>1.26 ,
$$

which proves (2).

## 7.2. Linear lower bounds

For either transverse entry $x$ on one of these caps,

$$
 J_i\ge0.07-0.2x+0.22d_i,\qquad
 J_i\ge0.085-0.1p_i+0.2d_i .\tag{4}
$$

The mixed charges at zero gap sum to at least $B(x)$ by the proof of Part 2, (5). They lose at most $0.2d_i$, so use $B(x)+0.2x\ge0.07$ and (2). For the second estimate when $r_i\le0.4$, Part 2, (4) at zero gap plus $K(r_i)$ gives at least $0.1-0.1r_i$, using the clipped constant or $(1-r_i)^2/6\ge0.06$. The decrease is at most $0.3d_i$, with $g_i\ge7d_i/12$. For $r_i\ge0.4$ use the four entries of Part 2, (4), plus $0.42d_i$. The first two entries before this addition are at least $0.085-0.1r_i$ by quadratic minimization and direct comparison. The other two suffice by $0.1r_i\ge0.005+0.08d_i$ and $0.11>0.085$.

We write $i\to j$ for an escape $x_{ij}\le d_j$. There is at least one by Part 2, (7). In a pair with no escape in either direction, if $x_{ik}\ge x_{jk}$ say $i$ wins the comparison, resolving ties arbitrarily. Then by mutual separation

$$
 x_{ij}+x_{ji}\le x_{ik}-x_{jk}+d_i+d_j,\qquad
 p_i\ge p_j+2(x_{ij}-d_i). \tag{5}
$$

No cap can win twice. Adding the two bounds would give $p_j+p_k\le2d_i$, and (4) on $j,k$ and (2) on $i$ would imply $\sum J_i\ge0.17>D$.

## 7.3. Transfer at one sign flip

Fix $i\to j$. Put $x=x_{ij}$, $u=x_{ik}$, $h=u-x-d_i$, $M_i=M(x,u)$, and

$$
 H(h)=\max(0.015,0.103-0.125h).
$$

At the corner $Z$ flipping only $j$ from $V$, let $a,b,c$ be the lengths along $i,j,k$. The $i,k$ faces have nonmark charges here. The pair $V,Z$ meets its combined budget if $b\le d_j$, or if

$$
 J_j+J_k+J_i-M_i\ge H(h). \tag{6}
$$

**Short length.** If $b\le d_j$, the product and the net charge on $-j$ cost at most $D+J_j$. With no mark there use

$$
 P+R_b\le\max\{1/12,f(b),0.07+b^3\}
$$

by the same convexity proof as Part 6, §6.3, valid up to $1/3$. Here $b^3/4\le b^2/12$, so $f(b)-0.42b\le0.58b-(11/12)b^2\le3(0.58)^2/11<D$. With a mark on $-j$ of offset sum $r'$ and depth $d'$, $a+c\le b-r'+d'$. If $r'\ge b$ use $P\le b(d')^2/4\le d'/6$. Otherwise $P\le b(b+d')^2/4\le b^3/4+0.14d'$ and $J'\ge0.07+(7/12-0.3)d'$ by Part 2, (4) at zero gap, the $0.3d'$ loss and $r'<1/3$. Thus $P-J'\le0$ in either case. Charges at $Z$ from $i,k$ are at most $J_i,J_k$ respectively. Together with $3D-\sum J_i$ at $V$ this gives at most $4D=2U$.

**Longer length.** If $b>d_j\ge x$, comparison with $i$ gives $a\ge b+c+h$. In this comparison alone we may replace $h$ by $\min(h,1)$ to cover an axial escape. This leaves $H$ unchanged. It suffices to bound the cost at $Z$ excluding $M_i$ by $D+H(h)$. If $h\le-0.37$ then $H(h)\ge D$ and Part 2 suffices. Assume $h>-0.37$.

First let $-j$ be unmarked at $Z$. For $h\ge0$, put $s=b+c\le1-h/2$. Use $R_b\le B(c),R_c\le B(b)$ and Part 2, §2.4. For $s\le1/2$ the cost is at most $D$. Above $1/2$ use $V(s)\le D+A(h)$ by monotonicity. On $[0,0.7]$, $A(h)\le0.103-0.125h$ since $h^2(h/32-1/48)\le0.7^2(0.7/32-1/48)$. Above $0.7$ use $A(0.7)<0.015$ and monotonicity.

For $-0.37<h<0$ put $q=-h$. If $a\ge\max(b,c)$, use $V(s)$ with $s\le1+q/2$. It is at most $1/4$ through 1 and thereafter $g(s)\le1/4+q/8$. Otherwise interchange $b,c$ for this symmetric estimate so $b\ge c$ and $b>a$. Thus $c<q$. If $a<1/2$ then $b\le a+q-c<0.87-c$ and

$$
 P+R_b+R_c\le0.5c(0.87-c)+0.14<0.235 .
$$

If $a\ge1/2$ then $R_c=0$ and $R_b\le\max(B(c),K(2c-q))$. Hence

$$
 P+R_b+R_c\le f(q)+B(q)
$$

since $f'(c)\ge f'(0.37)>1/3$ on this range and $K(q)\le B(q)$. Through $q=0.35$ the bound is below $0.247$ and thereafter below $0.252$. Both suffice.

Now suppose $-j$ marks $Z$, with parameters $d',p'=r'-d'$. Its axial escape would imply $b>1.5$, incompatible with $a\ge b+c-0.37$. The two comparisons give $2c\le-h-p'$. We need $P-J'+R_c\le H(h)$. For $h\ge0$ we have $c\le1/4$ and $J'\ge0.12+(7/12-0.3)2c$ from Part 2, (3). If $b\ge1/2$ then $R_c=0$ and $P\le c$. Otherwise $a\le b+1/2$ gives $P\le c/2$ and we add at most $0.07$. Both suffice.

For $h<0$ let $q=-h<0.37$. If $p'\le0$, then $J'\ge0.12+0.28(-p')\ge0.12+0.28(2c-q)$. Thus

$$
 P-J'+R_c\le f(c)-0.56c-0.05+0.28q\le0.006+0.28q\le H(h)
$$

using $c\le0.435$ and $f(c)-0.56c\le0.44c-0.89c^2<0.056$. If $p'>0$, use $J'\ge j(p')\ge0.085-0.1p'$ by quadratic minimization and the clipped branch. Since $c\le(q-p')/2$,

$$
 P-J'+R_c\le f((q-p')/2)-0.015+0.1p'
 \le f(q/2)-0.015\le H(h).
$$

Here $f'>0.2$ on the required interval and $f(q/2)-q/8$ increases up to $0.37$. This proves (6) suffices.

## 7.4. Choosing the transfer

Still using $i\to j$ and the original, untruncated $h=u-x-d_i$, the other mixed charge and the double-flip charge give

$$
 J_i-M_i\ge\max(0,0.08-0.2h-0.3x+0.02d_i). \tag{7}
$$

Use $M(u,x)\ge0.04-0.1(u+d_i)$, the linear lower bound on $K(u+x+d_i)$ and $g_i\ge0.42d_i$. In particular (6) holds whenever

$$
 J_j+J_k\ge0.053+0.1875d_j .\tag{8}
$$

Indeed the difference of $0.103-0.125h$ and the maximum in (7) is largest at the change of branch, giving at most $0.053+0.1875x$. Also $0.015<0.053$.

If both $i\to j$ and $k\to j$ occur, use $Z$ as above. In the short case §7.3 applies. Otherwise $b>d_j$ so neither comparison has a transverse escape. With no axial escape, adding gives $p_i+p_k\le2(x_{ij}+x_{kj}-b)\le2d_j$. As in §7.2 this contradicts $\sum J_i<D$. An axial escape on $i$ requires $a>5/3$, precluding escape on $k$. The comparison with $k$ would give $c\ge a+b-x_{kj}-d_k>a-d_k>4/3$, impossible. Interchange $i,k$ for the other axial escape.

If $i\to j\to k$ with three distinct indices, then (4) on $j$ and (2) on $k$ give (8). Suppose $i\to j$ and $j\to i$. The mixed terms at $i$ sum to at least $B(x_{ij})$. Indeed if the designated term does not use that branch then the proof of Part 2, (5), gives

$$
 J_i\ge\min(0.08+0.22d_i,0.0825-0.1x_{ij}+0.32d_i)
 \ge0.08-0.2x_{ij}+0.22d_i .
$$

Together with (4) at $j$ this contradicts $\sum J_i<D$. The same argument with $i,j$ exchanged applies. Thus $\sum J_i\ge0.14+0.22(d_i+d_j)$ by $B(x)+0.2x\ge0.07$. This forces $d_i+d_j<0.038$ and $J_j\ge0.07-0.2d_i+0.22d_j$ suffices for (8).

## 7.5. Two escapes leaving one cap

The only remaining configuration with more than one escape has $i\to j$ and $i\to k$, with neither escape between $j,k$. Let $j$ win against $k$ and put $v=x_{jk}$. Then $\tau_j\ge p_k+2v+d_j$ by (5). Apply (4) at $j$ using $v$, and at $k$ using $p_k$, to obtain

$$
 J_j+J_k\ge0.155-0.1\tau_j+0.3d_j+0.2d_k .
$$

Since $r_i\le d_j+d_k$, Part 2, (3) and (2) here give $J_i\ge0.12-0.2(d_j+d_k)+0.12d_i$. Thus $\sum J_i<D$ forces $\tau_j>1.26+d_j$, and $r_j>1.26-d_j>1/2$. By (3), $\ell'(t)>0.19$ through $1.64$, and (2) at $k$,

$$
 L_j+J_i+J_k\ge\ell(1.26)+0.19d_j+0.12-0.2d_j>C_0 .
$$

This contradicts failure of (1).

## 7.6. Exactly one escape

Let $i\to j$ be the only escape. Put

$$
 x=x_{ij},\quad u=x_{ik},\quad y=x_{ji},\quad v=x_{jk},
 \quad z=x_{ki},\quad w=x_{kj}.
$$

Since $w>d_j\ge x$, cap $k$ wins against $i$. Therefore $j$ must win against $k$, since $k$ cannot win twice. Use (5) twice to get

$$
 \begin{aligned}
 \tau_j&\ge2(v-d_j)+2(z-d_k)+h+2x+3d_j,\\
 y-v&\ge2(z-d_k)+h+2x-d_j .
 \end{aligned}
$$

Using the first bound in (4) on $j,k$ with $v,z$ and then this estimate for $v+z$ yields

$$
 J_j+J_k\ge0.14-0.1\tau_j+0.1h+0.2x+0.3d_j . \tag{9}
$$

Suppose (6) fails. Then $0.103-0.125h$ must be the binding threshold. Indeed if $h\ge0.704$, (9) alone exceeds $0.015$ by (2). Combining (7), (9) and failure of (6), and setting $q=h+1.5x$, gives

$$
 \tau_j>1.17+0.25h-x+3d_j+0.2d_i
 \ge1.17+0.25q+1.625d_j . \tag{10}
$$

Here $q=u+0.5x-d_i\ge-d_i>-1/3$. Thus $r_j>1/2$. Also $M_i=\min(B(x),K(-h))$, so by $x\le d_j$, $B(x)\ge0.07-0.2x$ and (7),

$$
 J_i\ge m(q)-0.2d_j,\qquad
 m(q)=\min(0.07,0.04+0.1q)+(0.08-0.2q)_+ .
$$

Since $\ell'>0.19$ on the required interval, (3) and (10) imply

$$
 L_j+J_i+J_k\ge
 \ell(1.17+0.25q)+m(q)+0.10875d_j+J_k
 +(y-v)^2(1-2d_j)/24 .
$$

The first two terms together are minimized at $q=0.4$ by the slopes of $m$ and $0<\ell'\le1/3$. Their value there is $\ell(1.27)+0.07>0.4261$. For $q\le0.2$ they already exceed $0.444$. If $d_j\ge0.07$ or $J_k\ge0.008$, the full estimate exceeds $C_0$. Otherwise $q>0.2$ and (4) gives $z-d_k>0.31$, so $y-v\ge2(z-d_k)+q-d_j>0.75$. The final term alone adds more than $0.02$. This again contradicts failure of (1), completing the triple analysis.

The alternatives are exclusive in use. At most one of the three faces changes to a band, or one adjacent positive corner absorbs the shortfall with all three ordinary face distributions retained.

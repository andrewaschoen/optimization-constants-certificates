# 6. Two marks and vacancies on a common face

[Contents](README.md) · [Previous](05-band.md) · [Next](07-triples.md)

All faces are active. Choose a positive mark on a face whenever possible, as in Part 1. Write

$$
 B_0=D/2=2/27,\qquad e=B_0-0.07<0.004075.
$$

We first consider a vacant corner $V$ with two marking faces $i,j$ that each contain no other vacancy. We allow a third charge at $V$ of up to $B_0$. For an ordinary double the third charge is at most $0.07$. We will need $B_0$ when discarding a common face of two vacancies. Reflect coordinates so that $V$ has signs $(+,+,+)$ and the two caps have displacements

$$
 (2+d_i,x,u),\qquad(y,2+d_j,v) .
$$

Put $A=J_i+J_j$. If $A$ pays the third charge we are done. Any band on a marking face below has the following justification. No candidate of area greater than one on that face can match any other corner by the selection rule. Moreover if $x+u\ge1/2$ then there is no second arrival assigned to $V$ on face $i$, even of area at most one. Indeed the two offsets would have to differ by more than $1.5$ on each coordinate and by more than $3.5$ in sum. Both changes would have to increase the offsets, since $x,u<1.5$. This contradicts $x+u\ge1/2$.

## 6.1. The band at a deficient double

Suppose $A<0.07$. By Part 2, (5), we must have $x>d_j$ and $y>d_i$. Interchange the faces if necessary so $u\ge v$. The two caps have all coordinate differences below two, so their mutual 1-distance gives

$$
 u\ge x+p-d_i,\qquad p=y+v-d_j>0.35 .\tag{1}
$$

The lower bound on $p$ follows from $J_j\ge j(p_+)$ and $j(0.35)=0.075$. In fact $p>2d_i$. For $p<0.5$ use $J_j\ge1/24$, and for $0.5\le p<0.56$ use $J_j\ge(0.44)^2/6$, with $d_i<0.28$ and $g_i\ge0.2d_i$ by Part 1. Above this range use $d_i<0.28$ alone.

Also $x>0.04$ by $B(x)<0.07$. If $x+u<1/2$, then $J_i\ge1/24$, so $p>0.58$ by $j(0.58)>0.07-1/24$. Moreover $7d_i/12<0.07$, and (1) gives $x+u>0.54$, a contradiction.

Use a band on face $i$. Replace all four charges on it, including the gap deduction, by $D-L_i$ at $V$ and the projected areas times $\lambda$ and arrival losses at the three other corners, where

$$
 L_i=[4-(2-x)(2-u)(1-2d_i)]/6 .\tag{2}
$$

This is the upper estimate for the new net cost from Part 1, (5), with the one arrival at $V$ accounted for separately. We will pay the entire $B_0$ and the three allowances in Part 5 with $L_i+J_j$.

Let $Z$ denote the corner flipping $j$ from $V$, with lengths $a,b,c$ in order $i,j,k$. Comparison with cap $i$ forces $b\le x$ or $a\ge b+c$, by $u-x-d_i\ge p-2d_i>0$ and the axial escape alternative. Thus when $x\le0.3$ we may use the reduced request $N(x)-U$ at $Z$. All other requests are ordinary, $0.095$ each.

Here is the arithmetic. Since $(2-x)(2-u)>1$, we have $2-u>1/2$, hence $(2-u)(1-2d_i)\le2-u-d_i\le2-x-p$ by (1). Write $q=\min(p,1)$. For $p\ge0.35$ one has $j(p)\ge(1-q)^2/6$, including the short clipped interval by its $K$ term. Consequently

$$
 6(L_i+J_j)\ge4x-x^2+(2-x)q+(1-q)^2 .\tag{3}
$$

This increases with $x$ up to $1.5$ at fixed $q$. For $x\ge0.32$ use $x=0.32$, then $q=0.35$, obtaining $2.1881$. For $0.3\le x\le0.32$ use

$$
 (1-q)^2< w:=0.42-2(0.5-x)^2 \tag{4}
$$

by $B(x)+j(p)<0.07$. On $[0.3,0.305]$ use $q>0.413$ from $w\le0.34395$, and on $[0.305,0.32]$ use $q>0.4$. Substitution of the two lower endpoint pairs in (3) gives at least $2.156669$ and $2.164975$, respectively. Each is above $6(B_0+0.285)$.

For $x\le0.3$, (4) implies $q>1-\sqrt w\ge0.4$. Substitution in (3) gives

$$
 6(L_i+J_j)\ge1.92+5x-3x^2-(2-x)\sqrt w .
$$

This exceeds both $1.77$ and $1.24+3x$. For the first inequality use $\sqrt w\le1.6w+5/32$. The remainder above $1.74$ is at least $0.1235-1.372x+5.64x^2>0.03$ by $x\le0.3$ in the cubic. For the second use $\sqrt w\le w+1/4$. The remainder above $1.11+3x$ is at least $0.47-1.83x+3x^2-2x^3>0.13$ by monotonicity. These bounds exceed $6(B_0+0.19+N(x)-U)$ on the respective linear pieces. This proves the band assertion, with spare $e$ for an ordinary double whose third charge is at most $0.07$.

## 6.2. Two vacancies sharing a face

Erase all charges and credits on every face common to the two vacancies. Put $B_0$ at each vacancy per erased face, dropping that face's gap credit. This preserves the total gross charge. At positive corners use a zero nonmark on each erased incidence. The estimates in Part 2 apply to this modified set of marks directly, including when an erased mark previously carried a negative net charge.

If the vacancies are adjacent there are two such faces. Each vacancy costs at most $2B_0+D=U$. If the vacancies have distance two there is one common face, normal to axis $k$. Each vacancy with at most one retained mark costs at most $B_0+D+0.07<U$. The two remaining faces at a double are exclusive to that vacancy. Use §6.1 when $A<0.07$, and the ordinary credits when $A\ge B_0$.

Suppose then that $0.07\le A<B_0$. We need at most $e$ more. Both depths are below $0.3$ by concavity of $g_0$ and $g_0(0.3)=0.075$, $g_0(0.5)=1/12$. Thus each $g_f\ge d_f/4$.

When $x>d_j$ and $y>d_i$ use the ordering and (1) again. For $x\ge0.32$ we have $x+u\ge2x+p-d_i>1/2$ and the ordinary band with (3) suffices. Otherwise

$$
 h=u-x-d_i\ge p-2d_i>p-8(B_0-j(p))\ge13/16-8B_0>0.219 .
$$

Indeed $p+8(1-p)^2/6$ has minimum $13/16$ at $5/8$, and $p\ge1$ is immediate.

If a mutual comparison escapes, orient so $x\le d_j$ without requiring $u\ge v$. By Part 2, (5), $B(d_j)+g_0(d_j)<B_0$, so $B(d_j)=B(x)=0.07$ and $d_j<4e<0.017$. The mixed term $M(x,u)$ must use $B(x)$, since otherwise the two mixed lower bounds in the proof of Part 2, (5), after adding $d_i/4$, give at least $\min(0.08+0.05d_i,0.0825-0.1x+0.15d_i)\ge0.08$. Therefore $d_i+d_j<4e$ and $K(u+x+d_i)<e$. It follows that $h>0.4-18e>0.32$.

## 6.3. A transfer of at most e

In either remaining case the comparison at $Z$ gives

$$
 b\le x\le0.32\qquad\text{or}\qquad a\ge b+c+0.219 . \tag{5}
$$

The opposite vacancy differs from $V$ on $i,j$, so $Z$ is positive. The common face contributes zero there and the $i$ charge is $M_i=M(x,u)\le B(x)$.

Suppose first the face $-j$ is retained and does not mark $Z$. If $b\le x$, then

$$
 P+R_b\le\max(1/12,f(b),0.07+b^3).
$$

To see this put $m=\min(a,c)$. For $m\ge1/2$ the charge vanishes. For $m\le1/2$ and $\max(a,c)\ge b$, use $R_b\le B(m)$ and maximize $bm(2-b-m)+(1/2-m)^2/3$ at an endpoint in $m$ by convexity. Otherwise $P\le b^3$. Now $f(b)+B(b)\le f(0.32)+B(0.32)<0.237$ by differentiation. If instead $a\ge b+c+0.219$, set $s=b+c\le0.8905$. Then $R_b\le B(c)$ and Part 2, §2.4 bounds $P+R_b$ by $D$ for $s\le1/2$, and by $V(0.8905)$ above. Thus

$$
 P+M_i+R_b\le\max(0.237,V(0.8905)+0.07)<0.292<U-e.
$$

If $-j$ marks $Z$, write $d',r'$ for its data. In the short case $P\le b(b+d')^2/4\le b^3/4+0.14d'$, so $P-J'\le0.32^3/4$. In the other case $r'+2c+0.219\le d'$ and $J'\ge0.12+(7/12-0.3)2c\ge c\ge P$. In either case $P+M_i+D-J'<U-e$. This also covers selections where the opposite vacancy had fewer than two marks.

If two transfers meet at $Z$, condition (5) holds also with $a,b$ interchanged. If both are short then $P\le1.36(0.32)^2$ by monotonicity and the two charges sum to at most $0.14$. If one length dominates it is at most $0.32$ by the other condition, so all three are at most $0.32$. Either way the cost is below $U-2e$.

## 6.4. A transfer meeting a band

A band from the other vacancy can meet $Z$ only along $-j$. Its cost replaces the $-j$ charge by $\lambda ac+Q_b$. Condition (5) excludes a strong arrival on $b$.

For an ordinary allowance we need cost at most $U-e+0.095>0.387$. With area plus strip at most $1/12$ the proof of §6.3 with zero nonmark suffices. Otherwise $Q_b=0$. In the short case

$$
 P+M_i+\lambda ac\le(b+\lambda)(1-b/2)^2+B(b)<0.374,
$$

by using the first term at $0.2$ plus $0.07$ up to $0.2$, and at $0.32$ plus $0.03$ thereafter. In the dominant case use $(2-s)(s+\lambda)^2/4+0.07<0.381$ by $s\le0.8905$.

For a reduced allowance $N(x')-U$ we need at most $0.326-e$. The opposite vacancy differs from $Z$ on $i$. Thus $a\le x'\le0.3$ or $b\ge a+c$. Together with (5) this forces $a,b\le0.32$. So $P\le1.36(0.32)^2$, $M_i\le0.07$, and the area with its strip costs at most $\max(1/12,0.32(1.68)/6)$. This suffices.

If both vacancies use bands, Part 5 combines the allowances. A reduced request is always at a corner one sign away from its vacancy. When both reductions occur at the same corner, each flip must be on the other band's axis since neither band contains the other vacancy. Part 3 pays each single band cost. This finishes all pairs of vacancies on a common face.

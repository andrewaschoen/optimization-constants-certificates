# 5. Two full bands at an occupied corner

[Contents](README.md) · [Previous](04-inactive.md) · [Next](06-pairs.md)

This proof concerns two *different* faces. The six signed faces are active. Set $U=8/27$, $D=4/27$, $\lambda=1/6$, $`Q(t)=(1/2-2t)_+^2/3`$, $`B(t)=\min(0.07,(1/2-t)_+^2/3)`$. All decimals in inequalities are exact rationals.

Let $a,b,c>0$ be the lengths, $a+b+c\le2$. The faces with normals on $a,b$ both use the area estimate of Part 1, (5). On each of these faces all early arrivals assigned to the present corner have footprints at most one. Include the actual net charge $Z$ of the third face only, including its own $J$ subtraction if marked here. We seek to bound

$$
 C=abc+Z+\lambda c(a+b)+Q_a+Q_b ,
$$

where $Q_a,Q_b$ are the actual arrival costs. On the $a$ face we have either a strong arrival ($a\ge b+c+1$, $Q_a\le1/6$) or $Q_a\le Q(\min(b,c))$. Likewise for $b$. These follow from Part 1, §1.5. In particular $Z\le D$. If the third face is unmarked here then $Z\le0.07$.

An ordinary allowance at the $a$ face is $0.095$. A reduced allowance

$$
 N(x)-U,\qquad N(x)=\max(0.326,0.22+0.5x),\quad 0\le x\le0.3
$$

can be requested when the face's comparison forces $a\ge b+c$ or a specified transverse length $\le x$. A request on $b$ is defined by interchanging $a,b$. If **both** request reductions we require that their specified lengths are $b,a$ respectively. This is automatic for the bands in Part 6 at distinct vacancies where both reductions apply. Indeed the two vacancies must be obtained from this corner by flipping two different signs. Neither signed band face may contain the other vacancy, so each flip changes the other face's axial sign.

**Claim.** The cost $C$ is at most $U$ plus the two allowances. In using Part 3 below the other erased charge is simply zero. Those proofs bound a missing nonmark charge by its nonnegative majorant. They apply with zero, even if the actual face would have marked the corner.

## 5.1. A strong arrival

Suppose $a\ge b+c+1$. Then $b+c\le1/2$, and the third face cannot mark the corner. Its charge is at most $B(b)$ by Part 2, (1). The other face $b$ has $\lambda ac+Q_b\le1/8$ since $ac\le3/4$ and when $c\le1/4$ one has $\lambda c(2-c)+Q(c)\le1/12$. Also $bc\le1/16$. Consequently

$$
 C\le 1.5b(0.5-b)+(0.5-b)^2/3+1/6+1/96+1/8 <0.424 .
$$

Here $(2-b-c)c$ increases up to $c=0.5-b$. For the needed $0.421$ use a sharper split. For $b\le0.1$ use $1.5b(0.5-b)+(0.5-b)^2/3\le0.114$. For $b\ge0.1$ the same quadratic is at most $0.121$ and $c\le0.4$ gives $\lambda ac+Q_b\le0.64/6$. Both bounds are below $0.421$. A second reduced request is impossible since it requires $a\le0.3$ or $b\ge a+c$. Henceforth assume no strong arrival.

## 5.2. Ordinary allowances and a single reduction

If the smaller projected length is at most $1/4$, the area term and strip term on that face together cost at most $1/12$ by convexity. Otherwise its strip term vanishes. Thus at least one of the two face costs is at most $0.095$, since $c(a+b)\le1$. Applying Part 3 to the other gives $C\le0.391+0.095<U+2(0.095)$.

For a single reduced request at $a$, if $\lambda ac+Q_b\le0.095$ apply Part 3, (1), directly to face $a$. Otherwise $ac>0.57$, $a,c>0.3$ and $Q_b=0$. We have $Q_a\le Q(b)$. The two cases to consider are $a\ge b+c$ and $b\le x\le0.3$.

If $a\ge b+c$ and the third face marks, its own $J$ pays $abc$ by Part 3, §3.2. Here $b\le1/4$ and $C\le D+1/6+1/12<0.421$. Without that mark $Z\le B(b)$. For $b\le1/4$ use

$$
 b(1-b/2)^2+(0.5-b)^2/3+Q(b)+1/6<0.38
$$

by monotonicity. For $b\ge1/4$ increase $b$ to $1-c$ after setting $a=2-b-c$ in the upper estimate. Indeed the derivative of $(2-b-c)bc$ in $b$ for $b\le0.5$ is at least $c(1-c)\ge0.1875$ for $0.3<c\le0.75$, paying the derivative of $B$. For $b\ge0.5$ the latter vanishes. Thus $C$ is bounded by

$$
 c(1-c)+(c-0.5)_+^2/3+c(2-c)/6<0.39 .
$$

Now $b\le x\le0.3$. Without a third mark,

$$
 C\le b(1-b/2)^2+0.07+1/6+Q(b)\le N(b)+0.095 .
$$

The polynomial with $Q$ is increasing through $0.212$. Use the tangent to $b(1-b/2)^2$ at $0.25$ on $[0.212,0.3]$, $Q(b)\le0.002$, and check both endpoints of the affine bound.

For a third mark set $s=a+b$. Then

$$
 C\le D+Q(b)+(2-s)[b(s-b)+s/6]-J_c .
 \tag{1}
$$

If $s\le0.5$ and $b\ge0.06$ the bound is at most $D+Q(0.06)+3/32+1/8<0.421$. For $b<0.06$ use $D+1/12+0.045+1/8$, since $(2-s)b(s-b)\le1.5(0.06)(0.5)$.

For $s\ge1$, Part 3, §3.1 gives $J_c\ge0.12+2(7/12-0.4)(s-1)$, using $c\le2-s$. Thus take $s=1$ in the polynomial since its derivative is at most $b^2$. For $0.5<s\le1$, Part 3, §3.1 gives $J_c\ge j(2-2s)$, where $`j(t)=\min(0.07,(1-t)_+^2/6)+(0.04-0.1t)_+`$. If the clipped constant is used then $s\ge0.82$ and $J_c\ge0.074$. In both the $s\ge1$ and clipped cases (1) is at most

$$
 D+Q(b)+b(1-b)+1/6-0.074\le N(b)+0.095 .
$$

Check at $b=0.212$. The left side increases up to that point, then has slope at most $1/2$.

In the remaining case subtract $(2s-1)^2/6$ in (1) and maximize the quadratic over real $s$. The bound obtained is $D+Q(b)+H(b)$, where

$$
 H(b)=\frac{(1+b)^4}{4(b+5/6)}-2b^2-1/6 .
$$

On $[0,0.25]$ the sum $Q+H$ is convex. In fact $H''(b)=1.5(b+5/6)-11/3+1/[2592(b+5/6)^3]$. Checking $b=0,0.212,0.25$ suffices against $N(b)+0.095$. Above $0.25$ use $H'(0.25)<1/2$ and concavity. This finishes the single reduction.

## 5.3. Two reductions

When $a\ge b+c$, the other request forces $a\le0.3$. All lengths are then at most $0.3$, so $P\le0.027$ and each area with its strip is at most $1/12$. This costs less than $2(0.326)-U$. Interchange $a,b$ if necessary. Otherwise $a,b\le0.3$ and $a\le y,b\le x$ under the requests. If $c\le0.3$ the same argument works. For $c>0.3$ it suffices to prove

$$
 (2-a-b)[ab+(a+b)/6]+D+Q(a)+Q(b)
 \le N(a)+N(b)-U .
$$

After subtracting the right side, the left is separately convex on $[0,0.212]$ and $[0.212,0.25]$ in either coordinate, since $Q''=8/3$. On $[0.25,0.3]$ its derivative in $a$ is at most $0.01$, since

$$
 b(2-2a-b)+(2-2a-2b)/6\le0.51
$$

by taking $a=0.25,b=0.3$. So allow $0.001$ for truncating both variables to $0.25$. At the six unordered pairs from $\{0,0.212,0.25\}$ direct substitution leaves more than $0.01$ of slack in each case. This proves the joint statement.

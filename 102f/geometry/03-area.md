# 3. An occupied corner when one face uses its whole area

[Contents](README.md) · [Previous](02-charges.md) · [Next](04-inactive.md)

We now replace the ordinary distribution on a face by the area estimate of Part 1, (5). Call this using a **band**. It measures empty space from the face to depth $1/2$. We will only apply the following estimates to positive corners where every arrival assigned to the corner on the band face has footprint at most one. Let $a$ be the axial length, $b,c$ the other lengths, and $Z_b,Z_c$ the two retained net charges, either of which can be a zero nonmark. Define

$$
 C=P+\lambda bc+Q_a+Z_b+Z_c,\qquad
 N(x)=\max(0.326,0.22+0.5x).
$$

Here $Q_a$ is the actual arrival loss defined in Part 1. We prove

$$
 \begin{array}{ll}
 C\le0.391 &\text{always},\\
 C\le0.386 &\text{if neither retained face marks here},\\
 C\le0.326 &\text{if }a\ge b+c,\\
 C\le N(x) &\text{if } b\le x\le0.3\text{ or }c\le x\le0.3 .
 \end{array}\tag{1}
$$

## 3.1. General bound

A strong arrival gives $a\ge b+c+1$ and $s=b+c\le1/2$. It precludes both retained marks. By Part 2, §2.4, $P+R_b+R_c\le D$. Hence $C\le D+\lambda/16+\lambda<0.326$. This proves all four assertions in (1) in the strong case. For the remainder of this part, including §§3.2–3.3, suppose no strong arrival occurs. Write $m=\min(b,c)$ and use the strip estimate $Q_a\le Q(m)$. For $m\le1/4$ the area with its strip is at most $1/12$ and Part 2 gives $C\le U+1/12<0.386$. For $m>1/4$ there is no strip cost. A double mark costs at most $U-0.08+\lambda<0.391$ by Part 2, §2.5.

**No marks.** Sort $b\ge c$. Then $R_c\le B(\min(a,b))$. If the $B$ term governs $R_b$, both charges are at most $B(\min(a,c))$. If $a,c\ge1/2$, use $(a+\lambda)bc\le(2+\lambda)^3/27<0.386$. If $a\le c$ and $a\le1/2$, use

$$
 (a+\lambda)(1-a/2)^2+2(1/2-a)^2/3\le3/8
$$

by its positive derivative $1/6-7a/12+3a^2/4$. If $c\le a$ and $c\le1/2$, use $c(2+\lambda-c)^2/4+2(1/2-c)^2/3<0.35$ on $[1/4,1/2]$ by differentiation.

Otherwise take $K(a+c-b)>0$ governing at $b$. We can suppose $b\ge a$, since for $b<a$ we have $K(a+c-b)\le B(c)$. Thus $R_c\le B(a)$. Completing the square in $b-c$ bounds $C$ by

$$
 (a+\lambda)(1-a/2)^2+0.04-0.1a+\frac{0.01}{a+\lambda}+B(a).
$$

For $a\ge1/2$ use $(2+\lambda)^3/27-0.01+0.015$. On $[0,1/2]$ replace $B(a)$ by $(1/2-a)^2/3$. Subtract this upper estimate from $0.386$ and multiply by $a+\lambda$. Its degree-four Bernstein coefficients on that interval, times $144000$, are

$$
 864,\quad1392,\quad145,\quad-252,\quad576 .
$$

To see positivity, take the successive rows of adjacent sums

$$
 (2256,1537,-107,324),\quad(3793,1430,217),\quad
 (5223,1647),\quad(6870).
$$

The first and last entries of each row are positive. Dividing each row by the corresponding power of two gives the endpoint coefficients for subdivision at the midpoint, by expanding in the basis $\binom4j t^j(1-t)^{4-j}$ on each half with its own unit parameter. All basis functions are nonnegative and sum to one.

**One mark.** Suppose it is on $c$. Write $s=a+b$, and $r,d$ for the offsets sum and gap of that cap. If $c<1/2$ then $s\le c+d\le1$, so

$$
 C\le(1/2)(1+\lambda)^2/4+D+0.07<0.389 .
$$

For $c\ge1/2$, $R_b\le B(a)+0.1(s-c)_+$ by (1) of Part 2, since $a+c-b=2a+c-s$. Maximizing

$$
 (2-s)(s-a)(a+\lambda)+(1/2-a)^2/3
$$

over real $a$ gives, for $0\le s\le5/4$,

$$
 R(s)=\frac{(2-s)(s+\lambda)^2}{4}
       +\frac{(2-s)(7/6-s)^2}{12(5/3-s)} . \tag{2}
$$

Consequently $C\le D+R(s)+0.1(s-c)_+-J_c$.

If $s\le1/2$ use $R(s)\le3/14$ by convexity and the endpoints. If $1/2<s\le1$, an axial escape is impossible. When $c\ge s$ use $r-d\le2-2s$ and (3) of Part 2. When $c<s$, $r\le d-(s-c)$ implies

$$
 J_c\ge0.12+(7/12-0.3)(s-c).
$$

In both cases $J_c-0.1(s-c)_+\ge j(2-2s)$. We have

$$
 R(s)-j(2-2s)<0.242\qquad(1/2\le s\le1). \tag{3}
$$

Indeed $R''(s)=1-3s/2+1/[72(5/3-s)^3]\le0.30$ there. Subtracting the quadratic branch $(2s-1)^2/6$ gives second derivative below $-1$, value below $0.24186$ at $0.7$ and derivative there of absolute value below $0.011$. Completing the square proves the estimate on that branch. On the clipped branch $s>0.8$ and $j(2-2s)=0.07+0.2s-0.16$. Use $R''<0$ and $R'(1)>0.2$, so the maximum of the difference is at 1.

Finally if $s>1$, $s-c\ge2(s-1)$ and the bound just used when $c<s$ applies. Since $R''<0$ up to $5/4$ on this range and $R'(1)<0.21$, the residual is at most $R(1)-0.12<0.224$. This proves the general bound since $D+0.242<0.391$.

## 3.2. Axial dominance

Suppose $a\ge b+c$. If $c$ marks, then $a+b\ge c+2b$, so $r+2b\le d$ for its cap. An axial escape on $c$ is impossible. Therefore $b\le1/4$, and

$$
 J_c\ge0.12+(7/12-0.3)2b\ge b\ge P
$$

by Part 2, (3), and $ac\le1$. A single mark costs at most $D+0.07+1/12<0.302$. If both mark, each credit is at least $0.12$, and after one pays $P$ the other costs at most $D-0.12<0.07$.

With neither mark use $R_b\le B(c),R_c\le B(b)$. For $m\ge1/4$ apply $V(s)+s^2/24\le7/24$ with $s=b+c\in[1/2,1]$. Otherwise $bc\le m(1-m)$ and the increasing polynomial

$$
 f(m)+0.07+(1/2-m)^2/3+\lambda m(1-m)+Q(m)
$$

is less than $0.314$ on $[0,1/4]$.

## 3.3. One short projection

Set $t=b\le x\le0.3$. If $b$ marks, then $a+c\le b+d\le0.8$, whence $\lambda bc+Q_a\le1/12$ by Part 1 when $m\le1/4$, and by $bc\le0.24$ otherwise. For two marks use $U-0.08+1/12$. For a single mark on $b$, $P\le b(b+d)^2/4\le b^3/4+0.12d$. Its gap pays the increase, so $C\le D+0.07+b^3/4+1/12<0.309$.

For a single mark on $c\le1/2$, $P\le cb(c-b+d)$ and $cb\le0.15$, hence $P-J_c\le cb(c-b)$. When $c<b$, this is nonpositive and the area with its strip costs at most $1/12$. For $c\ge b$ use

$$
 cb(c-b+\lambda)+Q(b)\le b(2/3-b)/2+Q(b)\le1/12
$$

by convexity through $1/4$ and the maximum of the parabola above.

With no mark and $c\le b$, use $0.14+0.3c(2+\lambda-0.3-c)+Q(c)<0.282$ by convexity to $1/4$ and monotonicity thereafter. With $c\ge b$ and $a\ge b$, $R_b\le B(t)$, so

$$
 C\le0.07+t(2+\lambda-t)^2/4+(1/2-t)^2/3+Q(t).
$$

This increases to less than $0.321$ at $1/4$. From $1/4$ to $0.3$ its derivative is below $0.52$ and decreasing, sufficient for $N(t)$. For $a\le b\le c$, use $R_b\le B(a)$, giving

$$
 C\le0.07+t(2-t-a)(a+\lambda)+(1/2-a)^2/3+Q(t).
$$

This is convex for $0\le a\le t$. At $a=t$ use the preceding case and at zero the expression is below $0.322$.

For a single mark on $c\ge1/2$ put $s=a+t$. The comparison in §3.1 before maximizing in $a$ gives

$$
\begin{aligned}
 C\le{}&D+Q(t)+(2-s)t(s-t+\lambda)+(1/2-s+t)_+^2/3\\
       &-j((2-2s)_+)-2(7/12-0.4)(s-1)_+ .
\end{aligned}
$$

For $s\ge1$ this decreases since $t(t-\lambda)\le0.04$. For $t\le s\le1/2$ the bound is convex in $s$ since $1/3\ge t$. At $s=t$ use $D+Q(t)+(2-t)t\lambda+1/12<0.326$ by convexity up to $1/4$ and monotonicity thereafter.

For $1/2\le s\le1$ put $z=s-1/2$. On the quadratic branch of $j$ discard its nonnegative $K$ term. For $z\le t$ the terms after $D+Q(t)$ are at most

$$
 t-7t^2/6+t(1/6+t)z-(t+1/3)z^2\le t-(16/15)t^2
$$

by $(1/6+t)^2\le0.4(t+1/3)$ and square completion. For $z\ge t$ use

$$
 t-3t^2/2+t(5/6+t)z-(t+2/3)z^2.
$$

Its derivative at $z=t$ is nonpositive, so the same maximum suffices. The clipped branch starts above $z=0.3$ and has derivative $0.2$ in $z$, whereas the expression before subtracting $j$ has derivative $t(5/6+t-2z)\le0.16$ there. Use the bound at the transition. Finally

$$
 D+Q(t)+t-(16/15)t^2\le N(t)
$$

by convexity to $1/4$, checking $0,0.212,1/4$, and the derivative bound $1-(32/15)t<0.5$ above. This proves (1).

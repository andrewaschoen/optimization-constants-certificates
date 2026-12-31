# 8. Simultaneous use and conclusion

[Contents](README.md) · [Previous](07-triples.md)

## 8.1. A transfer meeting an opposite band

Let the transfer in Part 7, §7.3 use $Z$ flipping axis $j$ from a triple. Suppose the signed face $-j$ uses the whole band at the other vacancy. At $Z$ write $a,b,c$ in order $i,j,k$ and $m=\min(a,c)$. The $-j$ charge is replaced by $\lambda ac+Q_b$ with $\lambda=1/6$, using the actual loss from arrivals assigned to $Z$. Here all such footprints are at most one. We prove that the transfer comparison remains valid at extra cost at most

$$
 \eta=0.0955 .
$$

This is a joint charge for the two estimates, so there is no other band cost at $Z$.

For the short case $b\le d_j<1/3$, we need $P+\lambda ac+Q_b\le D+J_j+\eta$. No strong arrival on $b$ is possible. With $m\le1/4$ the last two terms cost at most $1/12$ and the short-length estimate in Part 7 suffices. Otherwise use $J_j\ge0.42d_j$ and

$$
 (b+1/6)(1-b/2)^2-0.42b\le1/6+(5/6-0.42)b-0.875b^2 < D+\eta .
$$

The two incident mixed charges are paid just as in Part 7.

Assume $b>d_j$ and the transfer condition (6) of Part 7. Put $h=x_{ik}-x_{ij}-d_i$, truncated above at 1, and $H(h)=\max(0.015,0.103-0.125h)$. The mixed comparison gives $a\ge b+c+h$. If $h\le-0.37$ then $H(h)\ge D$ and the Part 3 bound $0.391$ on the entire occupied corner suffices. Indeed $J_i+J_j+J_k\ge D$ in that case and no transfer is needed. Otherwise the strong alternative $b\ge a+c+1$ is impossible. If $\lambda ac+Q_b\le\eta$, use Part 7, §7.3 with zero charge on $-j$. We may thus assume $ac>0.573$, $a,c>0.34$ and $Q_b=0$. Write $R_c$ for the Part 2 bound on the other nonmark charge, on axis $k$. Excluding the charge $M_i$ already included in Part 7, (6), we need

$$
 P+\lambda ac+R_c\le D+H(h)+\eta . \tag{1}
$$

### When a is largest

Put $s=b+c\le1-h/2\le1.185$. Then $R_c\le B(b)$, since $a+b-c\ge b$. Increasing $a$ to $2-s$ in the upper bound and maximizing the resulting quadratic in $b$, as in Part 3, gives

$$
 R(s)=(2-s)(s+1/6)^2/4+(2-s)(7/6-s)^2/[12(5/3-s)] .
$$

For $s\le1/2$, $R(s)\le3/14$ by convexity and the endpoints. For $1/2\le s\le1.185$,

$$
 R(s)-s/4\le0.0966 .
$$

Indeed $R''(s)=1-3s/2+1/[72(5/3-s)^3]$ is decreasing and is below $-0.15$ for $s\ge0.8$. At $s=7/8$ the difference is less than $0.09655$ and its derivative has absolute value below $0.002$, sufficient by completing the square. On $[0.5,0.8]$ the derivative of the difference is concave and positive at $0.8$, so it suffices to check the two endpoint values of the difference. Now $0.0966+1/4<D+0.103+\eta$, proving (1).

### When another length is larger

Necessarily $h<0$. Put $q=-h<0.37$. If $b>a$ then $c<q$ and $a<1$, contradicting $ac>0.573$. If $c>a\ge b$, then $b<q$ and $R_c\le\max(B(b),K(2b-q))$. Put $F(b)=(b+1/6)(1-b/2)^2$. Both $F(b)+B(b)$ and $F(b)+K(2b-q)$ increase for $0\le b\le q$, since $F'(b)=(1-b/2)(5/6-1.5b)>0.22$, and below $0.2$ its derivative is above $1/3$. Therefore

$$
 P+\lambda ac+R_c\le F(q)+B(q).
$$

For $q\le0.25$ use $F(0.25)+B(0.25)<0.34$, and otherwise $F(0.37)+B(0.37)<0.363$. Both suffice for (1).

## 8.2. Assembly for opposite vacancies

Select positive marks where possible. A vacancy with no more than one mark is paid on its own. Any triple uses either its three own credits, a band as in Part 7 or a transfer at one adjacent corner. An opposite triple using a transfer uses a distinct adjacent corner. No gap or incidence charge is duplicated. When both vacancies require bands, Part 5 gives the sum of their allowances. A double uses Part 6, §6.1 only if deficient. The three other corners on a band face are occupied and have no assigned large early arrival, by the preference for positive marks and the fact that the opposite vacancy is off the face.

The only remaining intersection is a transfer meeting an opposite band, necessarily at the diagonal from the opposite vacancy on its band face. Thus the allowance there is ordinary. For a deficient double the spare $e=2/27-0.07$ in Part 6 covers $\eta-0.095$. In a triple band the two unaffected occupied corners each cost at most $0.391$ by Part 3, and

$$
 2(0.391-U)+\eta < 3(0.095).
$$

This proves the joint comparison also in that case.

## 8.3. Exhaustion of cases

At a fixed center, start with the six face integrals. If at least one face is inactive, Part 4 proves the required bound. If there are at least three vacancies, $W\le5U$ regardless of activity. In the remaining case every face has an active candidate and there are at most two vacancies.

* With no vacancy, sum Part 2 at all eight corners.
* With two vacancies sharing at least one face, apply the common-face assignment and the two exclusive pairs of Part 6, or its adjacent case.
* With one vacancy or two opposite vacancies, use Part 2 for unexceptional corners, Part 6, §6.1 for each deficient double, and Part 7 for each deficient triple. Use Part 3 at corners of single bands, Part 5 for two bands, and §§8.1–8.2 for interactions with transfers.

To be explicit about the sum, make all face replacements before counting products. At each corner without a special estimate include $P$ once and just the remaining charges, using a zero nonmark for omitted incidences. The total gross charge is $6D$. Each band replaces an entire face, incorporating its gap by Part 1, (5), and each retained face uses only its own credit. Faces erased in Part 6 can forgo their gaps. A transfer uses the combined budget of its two corners and leaves all face assignments unchanged. The allowances at every common corner are joint upper bounds on the excess above one copy of $U$. They are paid by the credits reserved at the corresponding vacancies. Thus the final accounted sum lies between $W+6D-\sum g_f$ and $8U$.

We have proved at every center

$$
 W-\frac13\sum_f G_f\le8U-6D=40/27 .
$$

By Part 1, every packing of translates has upper tetrahedron density at most $18/49$. The lattice in §1.1 attains that density. The same admissible sets of centers give supremal translative density $45/49$ for the regular cuboctahedron. $\square$

# Three disjoint directed passages on a Möbius strip

In the strict model with disjoint closed projected creases, a Möbius strip with **three station-disjoint directed passages** in one station period has
\[
                            L>3.30 .                                \tag{1}
\]
Interiors may be used for disjointness. This includes the case where three of the open short rim loops from [track 4, Möbius order](../gate/mobius-order.md) cover the boundary. We have not proved that three loops suffice for a knot. The estimate on a single passage in §1 does not require any comparison lift or crease nonintersection. Use width one throughout.

## 1. The opposite chord in the development

A passage of duration d starts with \(A(a)\) and ends with \(B(b)\), \(a<b\), with either continuous A,B labeling. The two points have the same projection, or
\[
           A(a)-B(b)=\lambda\,Q(k)/|Q(k)|,\quad \lambda>0
\]
and both are on the actual ruling k strictly inside the interval. Here \(Q=B-A\) is the planar ruling vector, p the shear. Always \(d\ge(r_a+r_b)/2\ge1\), writing \(r=\sqrt{1+p^2}\) at an individual station. For an ordinary contact sum the two rim chord estimates. For the directed case use the same estimates with the inserted marks at k as in [All points §4](../gate/all-points.md), which gives an additional \(\lambda\).

For \(1\le d\le1.30\), let \(\theta\) be the absolute net change of the oriented ruling argument. Its total variation is at most \(2d<\pi\), so it equals the smaller angle in absolute value. The unit bisector n has positive dot product with every intermediate Q. Indeed the two angular distances from any intermediate argument to the two end arguments add to at most \(2d\), so the deviation from their average is at most d. Write \(R=(r_a+r_b)/2\). Project the **other** two end marks on n and use the straight chord in the intrinsic development. The developed strip on the cover contains that straight chord, even when it goes outside the two terminal crosscuts. For an open piece bounded by these cuts the chord itself stays between the cuts by their affine equations on the unit width. We obtain
\[
  2R\cos(\theta/2)+\lambda\cos d
     \le n\cdot(B(a)-A(b))\le
       \sqrt{1+(d-(p_a+p_b)/2)^2}
     \le\sqrt{1+(d+\sqrt{R^2-1})^2}.                             \tag{2}
\]
Use \(\lambda=0\) for ordinary encounters. The last step follows by concavity of \(\sqrt{r^2-1}\) on \(r\ge1\).
Putting \(q=\sqrt{R^2-1}\), the upper bound for \(4\cos^2(\theta/2)\) is
\[
                    \frac{1+(d+q)^2}{1+q^2}.
\]
Its derivative in q has the sign of \(1-q^2-dq\) and \(0\le q\le\sqrt{d^2-1}\). The endpoint is a maximizer up to \(d=2/\sqrt3\), the positive root thereafter. Hence
\[
 \theta\ \ge\
 \begin{cases}
    \arcsin(1/d),&1\le d\le2/\sqrt3,\\
    2\arccos\big((\sqrt{d^2+4}+d)/4\big),&2/\sqrt3\le d\le1.30.
 \end{cases}                                                       \tag{3}
\]
For the first value use \((1+\sqrt{1-1/d^2})/2\) as the bound on \(\cos^2(\theta/2)\). At the root \(q(q+d)=1\).

In particular throughout this interval
\[
                     \theta\ge\pi/2-.235-2(d-1).                 \tag{4}
\]
The maximum of \(\arccos(1/d)-2(d-1)\) on the first range occurs at \(d^2=(1+\sqrt2)/2\) by differentiation. This d lies between 1.098 and 1.099 and \(\arccos(1/d)<.430\) since \(\cos(.430)\le1-.430^2/2+.430^4/24<1/1.099\). On the second range the speed of the lower bound in (3) is at most \(2(.387)/\sqrt{1-.922^2}<2\), using \(c=(\sqrt{d^2+4}+d)/4<.922\), \(c'<.387\) at 1.30 and monotonicity.

## 2. Three passages

If \(L\le3.30\), all three passages satisfy §1. Put \(t=L-3\), and write \(d_i=1+t_i\), so the remaining station amount is \(s=t-\sum t_i\ge0\). The net lift angle around the Möbius period is an odd multiple of \(\pi\) of magnitude at most \(2L<3\pi\). Reflect the plane to use \(+\pi\). Each of the three intervals contributes \(+\theta_i\) or \(-\theta_i\), independent of the chosen labels. The complement contributes in \([-2s,2s]\).

If all contributions are positive their sum including the complement is at least \(3(\pi/2-.235)-2t>\pi\). If at most one is positive it is at most \(2+2t<\pi\). For two positive intervals i,j and a negative one k use the [arbitrary endpoint angular estimate, Time pairs §2](../gate/time-pairs.md), which gives
\[
      \theta_i\le 2(d_i+.0648)/1.1026 .
\]
This uses the disjointness of actual projected crease interiors, not disjointness involving either terminal ruling. The estimate there is geometric and uses no contact beyond the existence of an interior crease. Summing with (4) gives
\[
 \pi\le \frac{4(1+.0648)}{1.1026}-\pi/2+.235+2t
       <3.864-1.5707+.235+.60<\pi,
\]
a contradiction. This proves (1).
## 3. The cover connection

Parametrize the single rim by A on the station circle of length \(2L\), with the opposite endpoint \(B(t)=A(t+L)\). A directed passage \([a,b]\), \(0<b-a<L\), in the labeling where the first occurrence is on A gives the open short interval \(I=(b-L,a)\) in this circle. Choosing the other labeling translates both marks by L. On the station circle of length L, its complementary closed arc is precisely the passage \(K=[a,b]\) modulo L. Thus \(t\in K\) means **neither** of the two antipodal lifts of t is in I. Each open short interval contains at most one lift.

If three open intervals cover the \(2L\) circle, their three K arcs are pairwise disjoint. Otherwise at a point of two K arcs only the remaining short interval could cover the two lifts, impossible. In fact (1) applies to *any* three disjoint passages, whether or not their omitted rim intervals give a cover. Hence any nontrivial strip of \(L\le3.30\) must use at least four loops from the interior-cover theorem, and the family of all its passage intervals has packing number at most two. This argument does not exclude four or more loops.
## 4. Every directed encounter turns forward at low length

For a strict projected-disjoint Möbius ribbon of \(L\le3.16\), reflect the plane so the directed ruling angle increases by \(\pi\) over one period. This normalization is available since \(2L<3\pi\). Then every directed passage of span \(d<L\), including a genuine projected opposite-rim contact, has strictly **positive** net argument change \(\Delta\).

Indeed a complement of any duration pays at least
\[
     L-d\ge k|\pi-\Delta|/2-.0648,\qquad k=2\sqrt3/\pi.
\]
For an arbitrary lift change use the lifted [sharp span](../angle/sharp-span.md) between the first and last actual creases and the two partial-panel debits from [Time pairs §2](../gate/time-pairs.md). With no actual crease use just one partial-panel debit. If \(\Delta\le0\) then \(d\le3.16-\sqrt3+.0648<1.50\), so (2) applies without change since \(d<\pi/2\). Over the full interval \(1\le d\le1.50\),
\[
       |\Delta|\ge2\arccos c(d)\ge 2(1.50-d),
       \qquad c(d)=(\sqrt{d^2+4}+d)/4 .
\]
The first inequality follows by allowing all \(q\ge0\) in the maximization. For the second, \(c(1.50)=1,\ c'\ge1/3\), and \(1-\cos x\le x^2/2\le x/4\) on \([0,.50]\). Thus \(d+k|\Delta|/2\ge1.50\). Adding the complement gives \(L\ge1.50+\sqrt3-.0648>3.16\), impossible.

In fact the same proof gives the uniform positive lower bound
\[
          \Delta\ge\frac{2}{k}\big(1.50+\sqrt3-.0648-L\big)
\]
**when \(d\ge1.50\)**, directly from the complement. For \(d<1.50\) put \(x=1.50-d\). The two lower bounds on \(\Delta\) are \(2x\) and \(2(1.50+\sqrt3-.0648-L-x)/k\). Their maximum is at least \(2(1.50+\sqrt3-.0648-L)/(1+k)\), valid for every passage.

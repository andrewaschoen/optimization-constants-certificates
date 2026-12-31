# Averaging the subdivision error

This proves the refinement of (2) used in [the short-displacement proof](README.md). Let $R=2\sqrt{UV}/(T\sqrt q)$ for independent unit-rate gamma variables of shapes $m=128$ and 1, respectively, $q\ge535$ and $T=3960$. Write $M_j=\mathbb E R^j$. Then
$$
 \mathbb E D(R)\ge(2d/3)(M_1-46M_3). \tag{1}
$$
In particular the loss here is cubic in the scale. Using only a ceiling on the number of steps gives a quadratic loss.

## The two lags

Fix $s=1/\sqrt3$ or $1-1/\sqrt3$. Put $v=D(s)/s$ and $e(r)=D(r)-vr$. For $r>0$,
$$
 e(r)\ge -vr^2/s,\qquad e(r)+e(r')\ge0\quad\text{if } r+r'=s/n,\ n\in\mathbb N.
$$
For the first inequality use $D(s)\le\lceil s/r\rceil D(r)$ for $r\le s$ and nonnegativity above $s$. For the second repeat the two collinear displacements $n$ times.

Conditioning on $U$ gives a Rayleigh density $p(r)=2r\exp(-r^2/a^2)/a^2$ at some $a>0$. With $m_j$ denoting the conditional moment, differentiation and $m_5/m_3=5a^2/2$ give
$$
 \int_0^\infty r^4 |p'(r)|\,dr\le m_3+2m_5/a^2=6m_3.\tag{2}
$$

## Matching the density on each side of a center

For $n\ge26$ let $l=s/(2n+1)$, $u=s/(2n-1)$, $z=s/(2n)$ and $\Delta=u-l$. These intervals partition $(0,s/51]$ up to endpoints. On $[l,2z-l]$ pair $r$ with $2z-r$ using the smaller of the two densities. The matched contribution to the integral of $e$ is nonnegative. Write $V=\int_l^u|p'|$. The unmatched mass in that symmetric part is
$$
 \int_l^z |p(r)-p(2z-r)|\,dr\le (z-l)V.
$$
The remaining interval has length $\Delta/(2n)$, so its mass is at most $(\int_l^u p)/(2n)+\Delta V/(2n)$ by bounding the density by its mean plus $V$. Since $z-l=\Delta(1-1/(2n))/2$, the possible negative contribution on the entire interval is at most
$$
 \frac{v}{s}\left[\frac{u^2\Delta}{2}\left(1+\frac1{2n}\right)V
 +\frac{u^2}{2n}\int_l^u p\right].
$$
For every $r\in[l,u]$, use $u/l\le53/51$, $z/l\le53/52$ and $\Delta=2ul/s$ to obtain
$$
 u^2\Delta/2\le(53/51)^3r^4/s,\qquad
 u^2/(2n)\le(53/51)^2(53/52)r^3/s.
$$
For $r>s/51$ use $r^2\le(51/s)^3r^5$ in the first estimate on $e$. Summing the disjoint intervals, applying (2) and unconditioning gives
$$
 \mathbb E e(R)\ge -\frac{vM_3}{s^2}
 \left[6(53/51)^3(53/52)+(53/51)^2(53/52)+\frac{51^3 M_5}{s^2 M_3}\right].
$$
All expectations exist by the gamma moments. In particular
$$
 \frac{M_5}{M_3}=\frac{10m+15}{qT^2},\qquad
 \frac{M_3}{M_1}=\frac{6m+3}{qT^2}.
$$
Both squared lags exceed $89/500$. With $q\ge535$ the bracket is below $81/10<46(89/500)$, as [clear.py](clear.py) checks with rational numbers. Thus $s\mathbb E D(R)\ge D(s)(M_1-46M_3)$. Add the two lag inequalities. The lags sum to one and the moment factor is positive, so the two-hexagon bound gives (1).

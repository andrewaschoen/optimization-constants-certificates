# Three refinements in the flipped quadrisecant argument

Supplement, 2 January 2027 UTC. All lengths use diameter one. Use the notation and preceding lemmas of [the first supplement](https://doi.org/10.5281/zenodo.25746537) and [the precision paper, §8](https://doi.org/10.5281/zenodo.25885625).

## 1. Keep the distance common to both projections

In the tilted cut of (ZF5) with $n\in P$, let $z-b=-C e_0+S v_z$, $n=z+H u_0$, $1\le H\le H_{\ast}$. Use $\eta\le\alpha,\ \alpha+\eta\le\pi/2$ and $s_{\ast}=\sin(\alpha-\eta)$, $c_{\ast}=\cos(\alpha-\eta)$. For $0\le a<\pi/2$ set $D=c_{\ast}\cos a-s_{\ast}\sin a$. In the support estimate for $e_a=e_0\cos a-v_0\sin a$ one may take

$$
 Y_a=(1+C)\cos a+S\sin a-\max(D,H_{\ast}D).
$$

Keep the previous nonnegativity condition $1+C-H_{\ast}c_{\ast}\ge0$.

Indeed $u_0\cdot e_0\le c_{\ast}$ and $u_0\cdot v_z\ge s_{\ast}$ by the cone about $\cos\alpha\,e_0+\sin\alpha\,v_z$. The radius of $n$ is at least its projection $S+Hs_{\ast}$. The plane is through $c$, with $|bc|\ge1$. Thus

$$
 (c-n)\cdot e_a\ge (1+C)\cos a+S\sin a-H D.
$$

Take the smaller endpoint. The gain over evaluating the axial term at $H_{\ast}$ and the transverse term at 1 is
$(H_{\ast}-1)\min(c_{\ast}\cos a,s_{\ast}\sin a)$.
The later use of $Y_a$ in $d=\min(A/4,\sin\delta,Y_a)$ is valid since it still bounds the displacement from below.

## 2. A forced turn on approach to $c$

Consider $m\in Q,\ Y=|c-m|\ge1$, with second hit $b,m,x$ in that order on the line. Use $H=|b-m|,\ s=|b-c|$, $\gamma=\angle cbm,\ \psi=\angle xmc$, $e_0=(c-b)/s$. As in (O1) and its extension, assume the length from $m$ to $c$ via $Q$ is less than $\pi+G(Y)$. Thus the first essential hit $m,n_{\ast},w$ toward $x$ via $c$ places $w$ between $c$ and $x$ and the subarc from $c$ to $w$ avoids $n_{\ast}$ in the sense of that argument. Put $\eta=\angle xmw$, $L_c=|\gamma_{wc}|$. Assume

$$
\begin{gathered}
 1\le s\le1.021,\quad 1\le H\le1.150,\quad
 .950\le\gamma\le1.210,\quad\cos\gamma-H\ge-.8,\\
 \psi-\eta\ge\pi/2+.10.
\end{gathered}
$$

For any $D\ge0$ bounded above by

$$
 \arcsin(H\sin\gamma/Y)
 -\arcsin\sqrt{(1+2s)(s^2-1)}
$$

and $0\le d\le\min(.10,D/4)$ one has

$$
 L_c\ \ge\ \psi-\eta+1+d-\tfrac14(\sin D-\sin(D-4d)).       \tag{1}
$$

If no such $D$ exists use $L_c\ge\psi-\eta+1$. Combine (1) with the radial estimate by taking their maximum.

**Proof.** Parametrize the knot by arclength $c(v)$ with $c(0)=c$, positive toward $w$, and tangent $T(v)$. Both intrinsic gaps from $b$ to $c$ exceed $\pi/2+1$ by the four initial arc bounds. Thus $|c(v)-b|\ge1$ for $|v|\le1$ by thickness. Since the tangent is 2-Lipschitz,

$$
 1\le|c(\pm v)-b|^2\le s^2-2s v |T(0)\cdot e_0|+(1+2s)v^2
$$

for $0\le v\le1$ with the adverse sign. Use the tangent approximation with error at most $v^2$ in the cross term and chord at most $v$ in the squared term. Minimizing at $s|T(0)\cdot e_0|/(1+2s)$ bounds the axial tangent component by $\sqrt{(1+2s)(s^2-1)}/s$.

By the earlier $F_{\ast}$ bound $L_c>.10$. On $0\le v\le.10$, $|c(v)-m|\ge1$. The gap via $c$ increases and the other gap via $x$ is at least $\pi/2$ by intervening arcs. Until the increasing gap reaches $\pi/2$, its chord is nondecreasing by integrating the endpoint tangent bound $\cos(2t)$. Thereafter use thickness.

Write $u=(x-m)/|x-m|,\ V(v)=(c(v)-m)/|c(v)-m|$ and $\theta(v)=\arccos(u\cdot V(v))$. Angular speed is at most one. Since
$\cos\psi=(s\cos\gamma-H)/Y\ge-.8$ and $\arccos(-.8)+.10<5\pi/6$, we have $\pi/2\le\theta(v)\le5\pi/6$. Use $\cos(5\pi/6-.10)\le-\sqrt3(.995)/2+.05<-.8$.
The unit direction $e(v)=(u-\cos\theta(v)V(v))/\sin\theta(v)$ of decreasing polar angle has speed at most two. Indeed the meridional and azimuthal unit directions have orthogonal images of lengths $1,|\cot\theta|$ under the derivative of this field on the sphere. Direct substitution gives $e(0)\cdot e_0=H\sin\gamma/Y$. Latitude relative to $e_0$ is 1-Lipschitz in angular distance. Hence the angle between $e(v)$ and $T(v)$ is at least $D-4v$ up to $d$. Thus

$$
 -\theta'(v)=e(v)\cdot T(v)/|c(v)-m|\le\cos(D-4v).
$$

Integrate to $d$. The remaining arc to $w$ costs at least $F_{\ast}(\theta(d)-\eta)=\theta(d)-\eta+1$ by the same first essential hit and $\theta(d)-\eta\ge\pi/2$. Add $d$ to get (1). $\square$

For intervals use the upper endpoint of $s$ for the slope, the lower endpoint of $\gamma$ in the sine, $H\ge1$ and the upper endpoint of $Y$ for the first arcsine. Round $D,d$ down and the difference of sines up.

## 3. The plane at $n$ in (ZF6)

For $n\in Q$ in (ZF6) keep $g+\eta\ge\pi/2$, $U<2$. Where the argument uses $\eta\ge\pi/3$ to handle $T\cos\eta>1$, it also works if

$$
                   \eta\ge\pi/4,\qquad T\le3 .
$$

Here $T=|zy|$ and $H=|zn|$ as in (ZF6). For $T\cos\eta\le H$ use the same plane. Otherwise $T\sin\eta\ge T\cos\eta>1$ and

$$
 0<\frac{T\cos\eta-H}{T\sin\eta}
 \le 1-\sqrt2/3<1/\sqrt3.
$$

The ratio is at most $\cot\eta-1/(3\sin\eta)$, decreasing on the specified interval. Thus $\pi/2-\arctan((T\cos\eta-H)/(T\sin\eta))>\pi/3>\arccos(1/U)$. The angle is also at least $\pi/2+H-T\cos\eta$. These are the two estimates for projection from $n$. The charge at $y$ uses only $g+\eta\ge\pi/2$. The intervening case cannot arise on $wy$ for $n\in Q$.

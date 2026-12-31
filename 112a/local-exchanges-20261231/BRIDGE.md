# A five-point bridge with no prior charge

**Claim.** With the same process and the same dominant-corner family as in [RESULT](RESULT.md), we may add more than $0.00001870$ per point from one type of five-point component. Both legs are whole MST edges untouched by Gupta's accepted family. This gain adds to the four-point contributions.

## 1. Shape

Name the path $P,A,B,C,D$. Set $r=|BC|$ and use units of r, with $B=(0,0)$ and $C=(1,0)$. Let $p=|PA|,\ a=|AB|,\ d=|CD|$ in these units, all strictly between 0 and 1. Require the four-step path's five unit discs to contain no other Poisson points. Write $L=\pi/6$, and $e_\omega=(\cos\omega,\sin\omega)$. Up to reflection we take
$$
 A=a e_\theta,\qquad P=A+p e_{\theta+\eta},\qquad
 D=C+d e_\delta,\qquad \theta=\pi/2-s .
$$
Use the following disjoint ranges, ignoring their measure-zero boundaries.

| Region | s | $\delta$ | $\eta$ |
|---|---|---|---|
| I | $(-L,a/2)$ | $(-2L,L)$ | $(s-a/2,2L)$ |
| II | $(-L,0)$ | $(L,2L)$ | $(s,2L)$ |

In both regions $\theta$ and $\theta+\eta$ lie between 60 and 180 degrees, and $|\eta|<60^\circ$. Thus $\angle PAB>120^\circ$ and $\angle BCD>120^\circ$. All chords between the triple $P,A,B$ and the pair $C,D$, except BC, are strictly longer than 1. Here is a check including the near-collision of P and D.

* $\cos\theta=\sin s<a/2$, so $|AC|>1$. The projection of $A-C$ on $e_{\theta+\eta}$ is $a\cos\eta-\cos(\theta+\eta)>0$ since $\cos\eta\ge1/2$ and $\theta+\eta>\pi/2-a/2$. Thus $|PC|>1$. Also $|BD|>1$.
* In region II, A and P have negative horizontal coordinates while D is strictly to the right of C. In region I, either $X=A,P$ has nonnegative height and horizontal coordinate at most $a(a+p)/2<1$. For $\delta\le0$, D goes away from both.
* In region I with $0<\delta<L$, write $X=\rho e_\alpha$, where $60^\circ<\alpha<180^\circ$ by the two directions comprising X. If $(X-C)\cdot e_\delta\le0$, the distance to D exceeds the distance to C. Otherwise $\rho>\rho_0=\cos\delta/\cos(\alpha-\delta)\ge1$. The perpendicular distance to the line $C+\mathbb R e_\delta$ is $\rho\sin(\alpha-\delta)+\sin\delta$, increasing in $\rho$. At $\rho_0$ the projection onto the line is C itself, with distance $|\rho_0 e_\alpha-C|\ge1$ since $2\cos\alpha\le1$. Thus the distance to D exceeds 1 as required.

The five vertices form an entire component at scale r. Immediately below that threshold the components inside it are precisely the path triple and the pair. The triple's two edges are nearest-neighbor edges from P and B to A. The pair is mutual. BC, the shortest exit from the pair, is forced. These four MST edges give unique labels, since the longest edge BC separates the sides of size three and two and its endpoint B is a leaf of the triple.

## 2. Why the two legs can be used

BC is not a nearest-neighbor edge. Only C can propose across it, since A already has P at normalized distance below 1. The C proposal has zero gain. Thus **no eligible corner uses BC**. The positive corner at B using BA and BC is a valid MST substitution outside Gupta's candidate list. Its gain is precisely the extra quantity we will use.

No eligible internal competitor for AB exists. The corner at A made of PA and AB has zero gain. Any further internal candidate would require a chord absent from the already forced tree. An outside proposal involving AB at A is impossible because both P and B are within 1 of A. At B, an outside proposal cannot have its required empty disc about A. Consequently an outside competitor requires an incoming nearest-neighbor edge to A or B.

Exclude such arrivals only when they could give a positive competitor using AB. For a candidate at normalized distance $t\ge1$, the direction measured from AB or BA is between $\arccos(a/(2t))$ and $2\pi/3$. At B the side toward C is impossible since the resulting angular separation from BC would be less than 60 degrees. At A the side toward P is partially obstructed. Set $\alpha_l=\arcsin(l/(2t))$. The available widths are bounded as follows.

* One side at B and the side away from P at A each give at most $L+\alpha_a$.
* On the side toward P the direction must also be at least $\pi/2-\alpha_p$ from AP. The gap from AB to AP on that side is $\pi-|\eta|\ge 2\pi/3$. Its available width is therefore at most $(\alpha_a+\alpha_p-|\eta|)_+$.

Using $\alpha_l\le Ll/t$ and $\alpha_a+\alpha_p\le2L$, the sum is at most
$$
 2L+Lw/t,\qquad
 w=2a+(a+p)\left(1-\frac{|\eta|}{2L}\right)\in[0,4].
 \tag{1}
$$
When there is no such incoming threat, both AB and BC are free. Retain every accepted corner and add the positive B corner. The gain from the three-terminal formula, by rationalization, is at least
$$
 r\frac{a}{1+a}(1-\cos(L+s))
 \ge r\,a\frac{40-16a}{49} c_s(L+s)^2,
 \quad c_s=\begin{cases}.488 &s\le0,\\ .456 &s>0.\end{cases}
 \tag{2}
$$
The affine lower bound on $1/(1+a)$ is its tangent at $a=3/4$. The cosine bounds follow from the fourth-degree upper polynomial and $L+s\le L+1/2$.

## 3. Protection cost

Let U be the original five-disc union area. By the crescent bound in [RESULT](RESULT.md),
$$
 U\le V=\pi+2(1+a+p+d)-(1+a^3+p^3+d^3)/12 .
$$
Set $q=27/20,\ b=9/2$. The radial Jacobian of four edge vectors has scale $r^7 dr$, and (2) gives one more power of r. Leave empty the sectors of (1) to distance q. For farther arrivals use Mecke and the [half-area lemma](HALF.md) exactly as in Section 5 of RESULT. After removing the prefactor $105\sqrt\pi/32$, the usable scale integral is at least
$$
 F(U,w)=(U+K(w))^{-b}-c(w)(\pi q^2+U/2)^{-b},
\quad K(w)=\pi(q^2-1+w(q-1))/6,\quad c(w)=1/6+3w/(40q).
 \tag{3}
$$
Indeed the cost is bounded by $b\int_q^\infty (\pi t/3+\pi w/6)(\pi t^2+U/2)^{-b-1}\,dt$. Substitute $z=\pi t^2+U/2$ and use $1/t\le q^{-1}\sqrt{(\pi q^2+U/2)/z}$. The absence of outside threats is not treated as independent of the local void.

For $U\le\pi+8$ and $0\le w\le4$, the ratio $(U+K(w))/(\pi q^2+U/2)$ is below 1.1 and $c(4)1.1^7<1$. Thus F is positive, decreasing and convex separately, with nonnegative mixed partial as in RESULT. Replace U by V.

Condition on all shape coordinates except $\eta$. Its uniform interval is $(-e,2L)$ with $0\le e\le2L$. Putting $z=e/(2L)$ gives
$$
 \mathbb E\left[1-\frac{|\eta|}{2L}\right]
 =1-\frac{1+z^2}{2(1+z)}\le2-\sqrt2<.586 .
$$
The bound (2) does not depend on $\eta$. Jensen and monotonicity therefore allow replacement of w by $2a+.586(a+p)$ after averaging. This is why the adverse sector at A cannot simply be counted as a full third signed sector.

## 4. Integration

Integrating $c_s(L+s)^2$ over the two angular boxes in Section 1 gives the following polynomial in a:
$$
 H(a)=3L\left[.456(3L/4+a/24)(L+a/2)^3+.032(3L/4+a/6)L^3\right]
       +.488(3/4)L^5.
$$
For instance in region I put $x=L+s$, so the $\eta$-width is $3L+a/2-x$, the $\delta$-width is $3L$, and x runs from 0 to $L+a/2$ with the change in $c_s$ at L. In region II the widths are $3L-x$ and L, and x runs from 0 to L. All powers of L have nonnegative coefficients. Set L to $3.14159/6$ in H to get a pointwise lower polynomial $H_0$ before averaging the positive bound (3).

Use the moments
$$
 J_i=\int_0^1 a^{i+2}(40-16a) H_0(a)\,da/49,\qquad \mu=J_1/J_0 .
$$
The other independent lengths have measure $p\,dp\,d\,dd$, of mass $1/4$, with normalized means $2/3$ and third moments $2/5$. Hence
$$
 V_*=\pi+2(1+\mu+4/3)-(1+J_3/J_0+4/5)/12,
 \qquad w_*=2\mu+.586(\mu+2/3).
$$
The crossed-copy Jensen argument of RESULT applies successively in each independent length coordinate. Both V and the replacement for w are increasing in every length, so after each conditional average the remaining functions are still coordinatewise nondecreasing. This gives a lower bound $F(V_*,w_*)$ on the normalized average.

The free rotation contributes $2\pi$ and reflection contributes two. There is **no** reversal divisor since the triple end is distinguished. The added saving per area is at least
$$
 4\pi\frac{105\sqrt\pi}{32}\frac{J_0}{4}F(V_*,w_*)>0.00001870.
$$
[check_bridge.py](check_bridge.py) evaluates the radial moments from two different angular decompositions using rational arithmetic. Its certified expression exceeds $0.0000187119$.

## 5. Compatibility

Distinct qualifying five-point components are disjoint by the threshold nesting argument. No four-point component at any radius can intersect a qualifying bridge component. Below r it would have to lie in a part of size at most three. At or above r it would have to contain the entire five-point set. Hence all additions here are compatible with the four-point corrections in RESULT. No accepted pair removed or changed by a four-point correction can use either of the two newly selected edges here, which are free even in the whole-plane rule. The finite-square restriction and the mean limit are exactly as in RESULT. These additions use whole edges and no subdivision.

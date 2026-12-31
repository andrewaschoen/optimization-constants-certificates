# A second, disjoint five-point bridge

**Claim.** Attaching the bridge to the **middle** of a three-point path adds more than $0.00002060$ per point. Together with the [endpoint attachment](BRIDGE.md) the additional saving using only whole, undivided MST edges exceeds 0.00003930. The two cases have different tree shapes.

## 1. Geometry

Use the normalization and notation of BRIDGE, except that the short leg of length p is BP instead of AP. Thus $B=0, C=(1,0)$, $A=a e_\theta,\ P=p e_{\theta+\lambda},\ D=C+d e_\delta$. As before $0<a,p,d<1$, $L=\pi/6$, $\theta=3L-s$. Put $x=L+s$. The allowed intervals are

| s | $\delta$ | $\lambda$ |
|---|---|---|
| $(-L,0)$ | $(-2L,2L)$ | $(4L-x,6L+2s)$ |
| $(0,a/2)$ | $(-2L,L)$ | $(3L,6L+s)$ |

Take no further point in the union of the five unit discs. The chord conditions on A,C,D are unchanged from BRIDGE. P has bearing between 150 and 270 degrees, hence negative horizontal coordinate, so PC and PD exceed 1. Its angular separation from BA is between 90 and 180 degrees, so PA exceeds both a and p. Thus A and P have B as nearest neighbor, C and D are mutual, and BC is the shortest edge between the two clusters. The four forced MST edges are AB, PB, BC and CD.

P and A are unambiguously distinguished. The angle from BC to BP in $[0,\pi]$ exceeds $\theta$. Indeed $\theta+\lambda>150^\circ>\theta$, and the upper limits ensure $\theta+\lambda<2\pi-\theta$. Thus A is the closer ray in angle to BC, and no leaf-order factorial is needed. As before, the longest edge BC separates a triple and a pair, but now B has two neighbors within the triple. This separates the event from BRIDGE even before the angular conditions.

## 2. Whole-edge comparison

Again the only possible proposal across BC is C's, with zero gain. The target corner AB,BC may conflict with the internal candidate AB,BP, of gain $g(a,p,\lambda)$ if $\lambda<4L$, zero otherwise. For $\lambda>\pi$ its actual angle is $2\pi-\lambda>120^\circ$. Guard against exterior eligible competitors on AB as below. An outside proposal at B is impossible because both A and P are internal. An outside proposal at A using AB is impossible because P is within 1 of A's partner B. Thus only incoming nearest-neighbor edges can interfere.

If the internal corner was accepted, restore its two edges, then replace AB,BC. Otherwise both target edges are free and we add that corner. This substitutes one corner for another or adds one. The old internal gain is deducted only in the former case. The following uniform lower bound works even if we always subtract the possible internal gain.

Normalize gains by r. For $\lambda\ge4L$, use $.488x^2$ when $s<0$ and $.456x^2$ when $s>0$, multiplied by $a/(1+a)$, as in BRIDGE. When $\lambda<4L$, let $y=4L-\lambda\in(0,\min(x,L))$. Monotonicity in the second leg gives
$$
 g(a,1,\theta)-g(a,p,\lambda)
 \ge g(a,1,\theta)-g(a,1,\lambda)
 \ge\frac{a}{1+a}(\cos y-\cos x)
 \ge\frac{a}{1+a} c'_s(x^2-y^2).
$$
The middle comparison rationalizes the difference of square roots. The last uses $\sin t\ge t(1-x^2/6)$ on $[0,x]$, so $c'_s=.476$ for $s<0$ and .41 for $s>0$ suffice. The formula for the auxiliary corner with second leg 1 still holds since the angle is at least 90 degrees. All the changes are strictly improving.

## 3. Interference

One incoming sector at B on the side of C is excluded as in BRIDGE. At A keep both signed sectors. Together they contribute at most $2L+2La/t$ at distance $t\ge1$. For the remaining side at B, let $\chi$ be the angle from BA on the side opposite C. It lies in $[2L,4L]$. A point there must also avoid being closer to P. With $\alpha_l=\arcsin(l/(2t))$, the additional angular width is at most
$$
 (\lambda-6L+\alpha_a+\alpha_p)_+ 
$$
when $\lambda\ge4L$. Indeed $0\le\lambda-\chi<\pi$ in this case and it must be at least $3L-\alpha_p$. For $\lambda<4L$ there is no such direction because $|\lambda-\chi|\le2L$ and $p<t$.

For $\lambda\ge4L$, put $z=\lambda-6L$. For $z<0$ the last width is at most $(1+z/(2L))L(a+p)/t$. For $z\ge0$ use $z+L(a+p)/t$. The gain lower bound in this part is independent of $\lambda$. In the first row z is uniform on $(-2L,2s)$ and the mean multiplier of $L(a+p)/t$ is at most $1/2$. In the second row z is uniform on $(-2L,s)$, the mean multiplier is $(L+s)/(2L+s)\le2/3$ and the mean of its positive part is $s^2/(2(2L+s))\le L/6$. Consequently, **after the convexity step described next**, use total angular bound
$$
 kL+Lw/t,\qquad k=13/6,\quad w=2a+2(a+p)/3.
$$
The same bound is valid when $\lambda<4L$ where the third sector is absent.

For clarity, before averaging z the constant coefficient k and the coefficient w use their actual individual upper bounds, which are at most 3 and 4 respectively. The scale estimate of BRIDGE with these variables reads
$$
 F(V,k,w)=(V+K)^{-9/2}
 -\left(k/12+3w/(40q)\right)(\pi q^2+V/2)^{-9/2},
 \qquad K=\pi k(q^2-1)/12+\pi w(q-1)/6
$$
for $q=27/20$. V is the same crescent upper bound in the lengths as in BRIDGE. This function is convex jointly in $(k,w)$ for fixed V, being a convex function of one affine form minus an affine form. Thus one can replace the coefficients by the larger bounds on their means **after** Jensen. For the initial domain $V\le\pi+8, k\le3,w\le4$, the ratio $(V+K)/(\pi q^2+V/2)$ is below 1.11 and $(3/12+3\cdot4/(40q))1.11^7<1$. Positivity, separate monotonicity and convexity in V, and the nonnegative mixed partial with w follow as in BRIDGE. This also justifies replacing the actual union area by V before the z average.

## 4. Moments

Integrating the indicated gain factors over the two rows yields the polynomial
$$
 H(a)=(2\cdot.488+2\cdot.476/3)L^5
 +3L\int_0^{a/2}\left[.456(2L+s)(L+s)^2
  +.41\left(L(L+s)^2-L^3/3\right)\right]ds.
$$
Indeed the first row has free width $2x$ and a comparison interval of length x with integral $2x^3/3$ of the squared deficit difference. Its D-angle width is $4L$. The second row has free width $2L+s$, comparison interval of length L, and D-angle width $3L$.

As in BRIDGE let $J_i$ integrate $a^{i+2}(40-16a)H(a)/49$ on $[0,1]$, setting $L=3.14159/6$ in this positive-coefficient angular polynomial first. Put $\mu=J_1/J_0$. Average over lengths with the same crossed-copy Jensen inequality and mean area formula as in BRIDGE, now with $w_*=2\mu+2(\mu+2/3)/3$. The exact rational check in [check_center.py](check_center.py) gives
$$
 4\pi\frac{105\sqrt\pi}{32}\frac{J_0}4 F(V_*,13/6,w_*)>0.00002060 .
$$
The boundary and simultaneous replacement argument is the one for BRIDGE. If an internal accepted corner was used, all of its vertices are in this five-point component. Other changes cannot touch it.

# 102d · Coupling the two sides of a Voronoi edge

**Theorem.** For arbitrary independent rotations the upper packing density of congruent regular icosahedra is below **0.8855967100**. This strengthens [Icosahedra.md](Icosahedra.md) by proving that each of the same truncated cells has volume above **5.70695**. We use the notation, theorems and estimates there, including [Hales (L12)](https://arxiv.org/pdf/1110.0402#page=5). No computational spatial certificate is required. The last section of [check_shifted.cjs](check_shifted.cjs) verifies all new scalar margins by integer arithmetic.

## 1. An intersection line constrains two faces

Write $r,r'\in[1,U)$ for distances from the origin to two retained planes and $c$ for their normal dot product. Call a vertex of the hull in §8 **far** when $r\ge r_0=1.115$, corresponding to a center distance of at least 2.23. An edge incident to that vertex allows a reduction in the shortfall charged at **each** end.

If the planes intersect, the squared distance from 0 to the line of intersection is

$$
 W=\frac{r^2+(r')^2-2rr'c}{1-c^2}
   \ \ge\ \frac1{1-c_*^2},\qquad c_*=\frac{r^2+(r')^2-1}{2rr'} .
$$

Indeed $c\le c_*<1/U$ by separation. The expression for $W$ decreases in $c$ up to $c_*$ since $cr<r'$ and $cr'<r$. At $c_*$ the numerator equals one. Since $c_*$ increases in both radii, whenever at least one radius is at least $R$,

$$
 W\ge w(\max\{r^2,R^2\}),\qquad w(y)=1/(1-y/4).
$$

An opposite parallel plane contributes no shortfall at all. At the face of distance $r<T$, if the angle relative to the line normal in that face is $\theta$, the endpoint squared distance along this line is $W+(W-r^2)\tan^2\theta$. These formulas refer to the entire line, whether or not the actual side is clipped by other constraints.

## 2. A common upper bound for the shortfall

Retain $f(D)=(D^2-3T^2+2T^3/D)/6$ and put

$$
 S=T^2-1,\qquad x=(T^2-r^2)/S,\qquad b=(x/r^2)^{1/5},\qquad k=r b^2.
$$

Use the original azimuth target $k f(U)$ in both tables, before any weakening to $x^{2/5} f(U)$. For each row below, if either endpoint has radius at least $R$, its line shortfall on **either face** is below the indicated price. An inactive face, $r\ge T$, has no shortfall to pay.

| $T,U$ | $R$ | $w_0<w(R^2)$ | $a$ | $\delta$ | Price |
|---|---:|---:|---:|---:|---:|
| $1.208,1.256$ | 1.115 | 1.45097 | .441 | .0101 | .000932 |
| $1.208,1.256$ | 1.1175 | 1.45391 | .447 | .0067 | .000910 |
| $663/550,1.247$ | 1.115 | 1.45097 | .441 | .003 | .000632 |

In each row

$$
             (W-r^2)/x>a,\qquad (T^2-W)/b<\delta.                  \tag{1}
$$

To check these put $x_R=(T^2-R^2)/S,\ b_R=(x_R/R^2)^{1/5}$. The scalar inequalities are $w_0-R^2>a x_R,\ 0<T^2-w_0<\delta b_R,\ 2(T^2-w_0)<T^2-R^2$. For $r\le R$, $x,b$ are at least $x_R,b_R$ and $(W-r^2)/x=S-(T^2-W)/x$. For $r\ge R$, $w'(r^2)=w(r^2)^2/4>1/2$, so

$$
             T^2-W\le (T^2-w_0)x/x_R .
$$

Now use that $x/b=(r^2 x^4)^{1/5}$ decreases in $r$, as follows from $T^2<5r^2$. This proves (1).

Put $H=U^2-T^2,\ v=k\tan\theta$. Since $k^2 b=x$, the line endpoint satisfies $D^2-T^2\ge b(a v^2-\delta)$. If $D\le U$, the exact factorization in §8 gives

$$
 f(D)=\frac{1+2T/D}{6(D+T)^2}(D^2-T^2)^2
     \ge f(U)b^2\,\frac{(a v^2-\delta)_+^2}{H^2}.
$$

If $D>U$ the shortfall is zero, since $f$ increases above $T$ and $b\le1$. Thus the integrated positive part of $k f(U)-r f(D)$ on the entire half-circle is at most

$$
 2 f(U)\int_0^{z}
       \left(1-\frac{(a v^2-\delta)_+^2}{H^2}\right)
       \frac{dv}{1+v^2},
 \qquad z=\sqrt{(H+\delta)/a}.
$$

Here $k\,d\theta=dv/(1+v^2/k^2)\le dv/(1+v^2)$. Integrate the full square first. The over-subtracted part up to $\sqrt{\delta/a}$ is bounded above by dropping its denominator $1+v^2$. The resulting upper bound is

$$
 \frac{2f(U)}{H^2}
 \left[(H^2-(a+\delta)^2)\arctan z
      -a^2z^3/3+(a^2+2a\delta)z+\tfrac8{15}\delta^2\sqrt{\delta/a}\right].
$$

It is strictly below the respective prices. The checker brackets $z$ with rational endpoints within $10^{-10}$ and uses the alternating lower sum through degree 27 at its lower endpoint for the negative arctangent coefficient.

## 3. A distant plane with few sides has exposed circular arcs

At a far active face each neighboring line can end the azimuthal interval before the cutoff $U$ on at most

$$
                    2\arctan\sqrt{(U^2-W)/(W-r^2)}
$$

radians if $W<U^2$, and on none otherwise. This width is below 1.33. Indeed replace $W$ by $w(r^2)$, then $U$ by 1.256. In $y=r^2$ the ratio's derivative has sign given by

$$
  U^2-w(y)-w'(y)(U^2-y)<0
$$

since $w'>1/2$ and $2w(y)>U^2+y$ already at $y=1.115^2$, with the difference increasing. Substitution at 1.115 bounds the square root by .781, and $2\arctan(.781)<1.33$.

On circular azimuths the excess over the target is $(r-k)f(U)$, greater than .00040 per radian in the larger pair and .00030 in the smaller, since $k$ decreases and is below .756 at 1.115. These excesses may be retained together with the line estimates in §2. Indeed start by splitting the actual azimuths into the circular ones and the ones ending on a line. Extend the positive shortfall on the latter to the full line only after retaining the circular surplus.

Let $j$ count adjacent hull vertices at the chosen far face. For $N\ge4$ it is at least two, including the planar hull case. Relative to the bound (8) of Icosahedra.md, a single far vertex therefore saves at least

$$
  2j(b_*-b_1)+(6.28-1.33j)_+\,c_1 ,                                  \tag{2}
$$

where $b_*$ is the original line price, $b_1$ the improved price and $c_1$ the circular gain per radian above. Both incidences of each edge have been counted. Only one distinguished far vertex is used. The max with zero in the definition of the effective cap $G$ weakens the lower bound and permits retaining this gain. For an inactive distinguished vertex we can instead omit all its own charges, saving $j b_*$. Inactive opposite endpoints can also pay the improved price since their raw contributions are nonnegative.

In the three rows of §2 the guaranteed savings exceed, respectively, **.00126, .00148, .00117**. Check $j=2,3,4,5$ in (2), then use monotonicity from 5 on. The same claims follow from $2b_*$ in the inactive case.

## 4. When the thirteenth center is closer

As in §11 of Icosahedra.md, use the larger pair if at most thirteen centers lie at distances below 2.512. Otherwise use the smaller pair. Let $N$ denote the retained count at the chosen radius. For the smaller pair take $m=\min(4,N-13)$ when $N\ge14$, and 0 otherwise.

The following lower bounds come directly from the previous tables, before any savings from §§2–3.

* For the larger pair, the base bound exceeds 5.70552 in every model and exceeds 5.70695 in models C and D.
* For the smaller pair with $m=0,1$ it exceeds 5.70580 in every model and exceeds 5.70695 in C and D. For $m=2$ every model exceeds 5.70695.
* For $m=3$ there are exactly 16 retained planes. Keep the angular correction in this case. At the largest shifted thirteenth excess .31778 the cap is still above .00526. The loss in $\psi$ is below .17 by $\psi(.23978)<.73,\ \psi(.31778)>.56$ and concavity. Thus the volume exceeds

$$
  5.6874137+.01896+.00526(12.45786-.17)-84(.00075)>5.70695.
$$

* For $m=4$ add .104 to the thirteenth model excess and append four .494 entries. The §11 prefix argument is identical, since there are at least seventeen retained centers. The cap-only gain exceeds .0228 by evaluating at .23978 and .34378. Hence the volume exceeds $5.6874137+.0228>5.70695$, using the cap bound alone.

For $N\le12$ save at least six original line charges compared to 66 if $N\ge4$, or use the bound above 6 if $N<4$. Thus only models A and B with $N\ge13$ and at most one appended entry need further work.

If the actual $e_{13}<.23$, move .0068 excess from the thirteenth to the twelfth model entry. If $.23\le e_{13}<.235$, move .0018 instead. These transfers preserve order and leave all prefixes except the twelfth unchanged. They are valid because the original thirteenth model excess $p$ is at least .2368, and the actual $S_{13}$ is at least the model $S_{13}$ by the same Hales argument. Thus $S_{12}$ is at least the original model prefix plus $p-e_{13}$.

Writing $G$ as a function of excess, throughout the lower transfer interval $e\in[.069,.077]$ one has $-G'(e)>.57$. Indeed the cap contributes $\pi(T^2-r^2)/2$ and the magnitude lost in the angular term is at most $.007054\cdot2r/(5(T^2-r^2))$, using $r\le1.039$. Throughout the upper transfer interval $e\ge.23$, $-G'(e)<.34$ from the cap derivative alone wherever the derivative exists. Hence each transfer gains more than .23 times the amount moved. This argument applies to the model sum independently of the actual-cell savings in (2).

Finally, for $e_{13}<.23$ the gain is above $.23(.0068)$. For the larger pair with $.23\le e_{13}<.235$ it is above $.00126+.23(.0018)$, and with $e_{13}\ge.235$ it is above .00148. For the smaller pair with $e_{13}\ge.23$ use .00117. In every case the volume exceeds 5.70695. The disjoint-cell density argument of §12 gives

$$
        C_{102d}\le\frac{10\sqrt3(7-3\sqrt5)}{5.70695}
                 <\frac{5.054057}{5.70695}<.885597.
$$

The final strict product margin is $.885597\cdot5.70695-5.054057=.00000079915$.

### Outward rounding

For a ten-significant-figure ceiling one can retain the exact numerator, giving

$$
 .8855967099 < \frac{\sqrt{28200-12600\sqrt5}}{5.70695}
                < \mathbf{.8855967100}.
$$

The lower inequality brackets the value of this upper-bound expression only. Both inequalities follow by squaring twice, as checked at the end of [check_shifted.cjs](check_shifted.cjs).

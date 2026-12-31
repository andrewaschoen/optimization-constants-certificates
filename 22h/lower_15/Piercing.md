# Locating the piercing edge from the clipped chord

This uses the [four-step descent at 3/2](Four.md) and gives a new topological cut for [Ten](Ten.md). It is independent of the proposed local optimum. Use the same generic-limit convention and let $C=|EF|^2-1$. Set $d=W'-W$ for the intervening unit edge. The four internal vertices of the direct arc are $F,G,H,E$. The complementary path from $F$ goes through $Q,X,Y,U,W,W',U',Y',X',P$ to $E$.

## A counting lemma

Suppose $p$ belongs to a side $IJ$ disjoint from $E,F$, with fraction $z$ on that side. Suppose both $pE,pF$ are essential along a subsequence and

$$
 |Ep|^2+|Fp|^2\le3/2+K,\qquad 0\le K\le .42.
$$

Then $IJ$ is **exactly** $WW'$ and

$$
 |(F-E)\cdot d|\le 1-\sqrt{1-2K}.                          \tag{1}
$$

In fact, let $H_I=|EI|^2+|FI|^2-2$ and likewise $H_J$. These are nonnegative. Interpolation gives

$$
 (1-z)H_I+zH_J+2(z-1/2)^2\le K.
$$

With $u=\min(z,1-z)>0$,

$$
 H_I+H_J\le 2-2u-(1/2-K)/u\le 2-2\sqrt{1-2K}\le1.2.
$$

Every cross distance thus has square at most $2.2$. Moving the essential secants to either endpoint of $IJ$ keeps their bilinear excess at most $1.2$, below the transition threshold. All four resulting secants are essential. Each has cyclic span at least five, by Four and the shorter-span exclusions. Number the vertices cyclically from $F=0$ along the eleven-edge path to $E=11$. Indices at cyclic distance at least five from $F$ are 5 through 9, and those at distance at least five from $E$ are 2 through 6. Their intersection is exactly $\{5,6\}$. The support is therefore $WW'$. Taking the signed difference of the four squared distances gives (1).

## When the clipped arc is essential

Suppose $|EF|^2\le7/2$ and the three-step arc itself is essential on a subsequence. Choose a first essential prefix in either allowed orientation and its piercing point $p$ as in the [transition argument](README.md). The support is disjoint from the three steps since the prefix reaches the third edge and both subsecants are essential. With $a=|Ep|^2$, $b=|Fp|^2$ we have $a,b\ge3/4$ and

$$
 |EF|^2\ge a+b+\tfrac{46}{27}\sqrt{ab}.
$$

Indeed the terminal rays have angle at least $2\pi-3\alpha$ by the antipodal pair on the path, and $\cos(3\alpha)=-23/27$. Thus $a+b<3/2+K$ whenever

$$
 |EF|^2<3/2+K+\tfrac{46}{27}\sqrt{(3/4)(3/4+K)}.        \tag{2}
$$

Use $K=.42$ for squared chord $\le7/2$, or $K=1/8$ for squared chord $\le3$. These are strict by direct squaring. The two interior vertex radii are below $3/2$ as otherwise the total angular length is at most $2\arcsin(2/3)+\alpha<\pi$. The endpoint radii are below $3/2$ by (2). Thus the essential subsecants slide to both endpoints by the bilinear argument in [Four](Four.md). At each of the four vertices of the three-step path the squared radius minus one plus $z(1-z)$ is strictly below $3/2$, and between consecutive vertices the excess is affine. The counting lemma applies. In particular if $|EF|^2\le3$, **every selected shortest-prefix piercing side is $WW'$ and $|(F-E)\cdot d|\le1-\sqrt3/2$**.

## If an essentiality transition occurs

Suppose $s\le1.3$ and $|EF|^2\le7/2$. Move $b,c$ simultaneously and linearly to $E,F$, respectively. Let $X,Y$ be their running parameters on $PE,QF$ at a limiting transition, and call the new endpoints $b',c'$. Denote by $p$ the piercing point of a borderline chord at that transition. By the essential subsections its supporting side is disjoint from both moving supports, even if the limiting configuration is degenerate. Put

$$
 Z=(z-1/2)^2,\qquad T_E=|Ep|^2-3/4-Z
$$

and similarly for $P,F,Q$. These four excesses are nonnegative. Then

$$
 |b'p|^2=h_X^2+Z+(1-X)T_P+XT_E,\qquad
 |c'p|^2=h_Y^2+Z+(1-Y)T_Q+YT_F.
$$

Put $G(X,Y)=\Delta(X,Y)-(2-X-Y+2XY)=|b'c'|^2-2-(X+Y-1)^2$. Then

$$
 G(X,Y)\ge4Z+1.6(XT_E+YT_F).                          \tag{3}
$$

To prove this, begin with the two lengths $\sqrt{h_X^2+Z},\sqrt{h_Y^2+Z}$. Their sum squared is at least $2+(X+Y-1)^2+4Z$ by the triangle inequality for vectors with common first component $\sqrt{1/2+Z}$. Increase the two squared lengths to their actual values. During this change each length stays between $1/\sqrt2$ and $\sqrt{7/2}-1/\sqrt2$ by collinearity and convexity of distance on the simultaneous slide. The derivative of the squared sum with respect to each squared length is therefore greater than $1.6$.

Consequently the same counting lemma follows whenever (2) holds and, along the entire slide,

$$
 G(X,Y)\le1.6 K\min(X,Y).                               \tag{4}
$$

At a transition with positive parameters (3) gives $2Z+T_E+T_F\le K$. A zero parameter could only occur at the start of the slide, where $s\le1.3<\sqrt2$. The essential secants from $p$ to $b',c'$ slide to $E,F$ respectively. At the starting pairs their distances are at most $\sqrt{7/2}-1/\sqrt2<1.17$, with bilinear excess below $3/2$. At $p,E$ and $p,F$ the excesses equal $T_E,T_F\le K$, and between these pairs the excess is affine. The conclusion holds regardless of which arc lost essentiality, since the index argument detects the correct side. If no transition occurs use the previous section. Condition (4) is two scalar quadratic tests on the unit interval, with the bilinear function $G$ having corner values $l-2,A-1,B-1,C-2$.

To check (4) let $m=\min(x,y)$. Along the simultaneous slide $\min(X,Y)=(1-t)m+t$. The Bernstein coefficients of $G$ in degree two are

$$
 G_0=s^2-2-(x+y-1)^2,\qquad G_1=(\Delta(1,y)+\Delta(x,1)-2-x-y)/2,\qquad G_2=C-2.
$$

Put $u=8Km/5-G_0$, $v=8K/5-G_2$ and $w=G_1-4K(m+1)/5$. A sufficient test is $u,v\ge0$ and either $w\le0$ or $w^2\le uv$, by expanding $u(1-t)^2-2wt(1-t)+vt^2$.

## Angular consequence

Since $se=(1-m)(Q-P)+m(F-E)+(y-m)(F-Q)-(x-m)(E-P)$, where $m=\min(x,y)$, (1) implies

$$
 s(e\cdot d)\le(1-m)\sqrt{1+l}+m(1-\sqrt{1-2K})+|x-y|.
$$

For the arm sum $V$ of Ten we need $e\cdot d\ge s-V$. The resulting test uses both arms and the location of the independent piercing edge. It can be applied with interval bounds on $C$ from $xy C=\Delta-(1-x)p-(1-y)q+(1-x)(1-y)l$.

## A worked box

For an explicit test of this method consider the following closed rectangle in the order $x,y,s,p,q$.

$$
 [.3124,.3126]\times[.3336,.3339]\times[1.2,1.2001]
 \times[.6046,.6049]\times[.5847,.5851].
$$

Here $r>.7851$, $r'>.7775$, $\Delta<.87765$, $A,B\ge1.25$, and $l\le(q-1.25x)/(1-x)<.284$. Consequently

$$
 \Delta(1,y)=\frac{\Delta-(1-x)p}{x}<1.48,
 \qquad
 \Delta(x,1)=\frac{\Delta-(1-y)q}{y}<1.465.
$$

The latter estimate yields $C\le(1.465-1.25(1-x))/x<1.94$. Along the simultaneous slide the quadratic $G$ has endpoint values below $-.55$ and $-.06$. Its middle Bernstein coefficient is

$$
 \tfrac12(\Delta(1,y)+\Delta(x,1)-2-x-y)<.15.
$$

Thus $G<0$ throughout since $.15^2<.55\cdot.06$. There can be no transition. The clipped arc is essential with squared chord below 3, so (1) gives $|(F-E)\cdot d|<.134$.

For either arm the first partial step angle is bounded by $\arcsin(y/s)$ or its reflection, respectively below $.283,.264$. The first whole step has angle below $.985$ on each arm by $J(r+q,r,1)$ and its reflection. Each other step costs below $1.207$ by $r,r'>.7775$. Hence when the hits occur by $U,U'$ the angular bounds through them are $3.682,3.663$, respectively. The upper axial components of the terminal points $W,W'$ are then less than $.246,.237$ using $1+\sqrt{.7775}\cos K$. A hit on the last step instead gives a strictly negative axial component by the endpoint formula of Ten. These rounded trigonometric constants can also be checked by the alternating series for sine and cosine through degrees 13 and 14 at arguments of absolute value below 1.21, using $3.14159<\pi<3.14160$ for the reductions.

It follows that $s(s-V)>1.2(1.2-.483)=.8604$, whereas the upper bound in the angular consequence is at most

$$
 (1-.3124)\cdot1.134+.3124\cdot.134+.0215=.8431.
$$

This box is also checked with rational inequalities in [qa.py](ten/qa.py).

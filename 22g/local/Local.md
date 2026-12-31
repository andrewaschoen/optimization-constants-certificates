# A strict local lower bound at the eight-fold limiting trefoil

Proof note, 31 December 2026. Use the [eight-fold construction and its numbering](../upper_trefoil/REPORT.md). Write $s=\sqrt2,\ H_*=2+2s$.

**Statement.** In a neighborhood of the limiting polygon, every width-one eight-fold configuration satisfying the nonnegative rim advances and the following six exclusions has length at least $H_*+k\rho$, for some $k>0$. Here $\rho$ measures displacement of the eight vertices after removing rigid motions. The exclusions are
$$
 F_3\text{ vs panels }0,4,\qquad F_7\text{ vs panels }1,5,\qquad
 F_6\text{ vs panel }1,\qquad F_4\text{ vs panel }0 .
$$
Each fold must miss the interior of the indicated panel. The ranks $(1,6,4,0,2,5,7,3)$ and their reversal imply all six by (L2). No assumption of a doubled path, prescribed perturbation, symmetry, or constant crossing pattern is needed here. The proof is at a particular limit and does not constrain different numbers of folds.

## Normalization and first variations

Double all coordinates, so the half-width is one. Write $X_i=V_i+(-1)^i a_i$, $Y_i=V_i-(-1)^i a_i$ in the notation of the construction, scaling both the vertices and half-vectors by two. These are material rim labels. Fix $Y_7=O$ and the direction $Y_7X_7$ to be horizontal to the right. Put
$$
 O=(0,0),\quad P=(2,2),\quad V=(2s,0),\quad T=(s,s),\quad U=(2,0).
$$
The two lists of limiting endpoints are
$$
 X=(P,P,O,O,O,P,P,U),\qquad Y=(O,V,V,T,V,V,O,O).
$$
Use for $\rho$ the maximum vertex displacement in this normalization, in doubled coordinates.

If the assertion fails, take a converging sequence of nonidentical configurations with $\limsup (L-H_*)/\rho\le0$. Extract a limit of the normalized vertex displacements. It has maximum norm one. Use a dot for the corresponding linear variation. Every core edge has positive limiting length and every adjacent pair changes direction, including the two reversals. Hence all endpoint maps and directed edge angles are smooth locally, using the formula for a in the construction. Signed rim advances are smooth dot products even at zero. No differentiable competing curve is assumed.

Let $\theta_i$ denote the variation of the angle of directed panel i. The nominal directed angles in degrees are $0,225,135,315,45,180,270,90$, respectively. All variations use radians. Each crease line rotates at the mean of the variations on its two adjacent panels, by reflection. In particular $\beta=(\theta_6+\theta_7)/2=0$. Put $\alpha=(\theta_2+\theta_3)/2$. Reversing creases have minimum length two in doubled coordinates and therefore zero length variation. With
$$
 v=(1,1)/s,\quad n=(-1,1)/s,\quad z=\dot X_3,\quad y=z_y,\quad h=n\cdot z,\quad H=h+y
$$
we have $\dot X_7=0,\ \dot Y_3=z+2\alpha n$.

Each panel has one rim edge with zero limiting advance. Write $m_i\ge0$ for the variation of that advance. Use
$$
 A=m_2+m_7,\quad B=m_3+m_6,\quad I=m_0+m_1,\quad K=m_4+m_5 ,
$$
$$
 p=\theta_0-\theta_1,\quad q=\theta_5-\theta_4,\quad
 u=\theta_2-\theta_7,\quad w=\theta_3-\theta_6,\quad
 Z=p+q,\quad W=u+w=2(\alpha-\beta).
$$
The short sides give
$$
 \dot Y_0=(0,m_7),\quad \dot Y_6=(0,m_6),\quad
 \dot X_2=z-m_2 n,\quad \dot X_4=z-m_3 n,
$$
$$
 \dot X_1=\dot X_0+m_0(1,0),\quad
 \dot X_5=\dot X_6+m_5(1,0),\quad
 \dot Y_1=\dot Y_2+m_1 v,\quad
 \dot Y_5=\dot Y_4+m_4 v .
$$

## Two expressions for the length derivative

First,
$$
 \dot L=(s-1)Z+W+\tfrac12(A+B+I+K).                     \tag{1}
$$
Indeed each doubled core length is the shorter rim advance plus the absolute change in the signed crease shear, where the shear is measured per unit transverse distance in material coordinates. The larger rim advances are on Y for panels 0,2,3,5 and on X for 1,4,6,7. Thus summing the absolute changes telescopes at folds 3 and 7. At each of the other six folds it counts twice the positive magnitude of shear, $\cot(|\mathrm{turn}|/2)$. Dividing back by two gives the half-sum of the short advances plus the six magnitudes. At the four right-angle turns their combined variation is
$$
 (\theta_0-\theta_7)+(\theta_2-\theta_1)+(\theta_3-\theta_4)+(\theta_5-\theta_6)=Z+W .
$$
The two middle turns have magnitude $3\pi/4$, with combined contribution $-(2-s)Z$. This gives (1).

The parallel rims of each panel stay at distance two. In differentiating any such width the normal displacement difference equals the angle variation times the initial longitudinal displacement. For the first traversal this gives the following coordinates. Subscripts x and y on dotted points denote coordinate components.
$$
 \begin{array}{ll}
 \dot X_{0,x}=-2\theta_7,&\dot X_{0,y}=m_7+2\theta_0,\\
 \dot Y_{1,y}=m_7+2s\theta_0,& n\cdot\dot X_1=h-m_2+2s\theta_1,\\
 n\cdot\dot Y_2=h-m_2+2\theta_1,& v\cdot\dot Y_2=v\cdot z+2\theta_2 .
 \end{array}
$$
For example the lines through $Y_0,X_0$ on panel 0 have longitudinal offset two. For the long side $Y_0Y_1$ the transverse change is $2s\theta_0$. The last equation uses the long side from T to V, of direction $-n$ and length two. The same equations hold with indices $0,1,2,7$ replaced by $5,4,3,6$ for the corresponding angles and short advances, and points $X_0,X_1,Y_1,Y_2$ replaced by $X_6,X_5,Y_5,Y_4$ respectively. Line rotations do not depend on which direction a rim is traversed.

Substituting the short sides into the two equations for $n\cdot\dot X_1$ and $\dot Y_{1,y}$ gives
$$
 2\theta_0+2\theta_7-4\theta_1=s h-s m_2-m_7+m_0,\qquad
 4\theta_0-2\theta_1-2\theta_2=s y-s m_7-m_2+m_1 .
$$
Adding, and doing the same on the second traversal, gives
$$
      6p-2u=sH-(1+s)A+I,\qquad 6q-2w=sH-(1+s)B+K.       \tag{2}
$$
Consequently (1) also reads
$$
             \dot L=(2+s)Z-sH+(1+s/2)(A+B).              \tag{3}
$$

## Six one-sided inequalities

The four inner panels 0,1,4,5 all limit to the same triangle OPV. Its diagonal side has the triangle below it in the n coordinate, and its horizontal side has the triangle above it. If an excluded fold limits onto a subsegment of an open side, at fixed interior points it must stay outside the supporting line to first order. Otherwise the other panel inequalities are strict there, giving a forbidden interior point for all sufficiently large sequence indices. Use any fixed point strictly between the indicated endpoints, then take the continuous limit of the linear inequality to the endpoint. In particular this method works at O without assuming the other side inequalities strict at O itself.

* Compare $F_6$ with the diagonal $X_2X_1$ of panel 1 at O, and $F_4$ with the horizontal $Y_0Y_1$ of panel 0 at O. These give $m_6/s\ge h-m_2$ and $y-m_3/s\le m_7$, so
$$
                         H\le A+B/s .                     \tag{4}
$$
* Compare $F_3$ at T with the diagonal $X_4X_5$ of panel 4, and $F_7$ at U with the horizontal $Y_6Y_5$ of panel 5. These give $h+2\alpha\ge h-m_3+2\theta_4$ and $2\beta\le m_6+2\theta_5$. Hence
$$
                         W+2q+B\ge0 .                     \tag{5}
$$
* Compare $F_3$ at T with the diagonal crease $F_0$ of panel 0, and $F_7$ at U with the horizontal crease $F_2$ of panel 1. The sides have the respective angular derivatives $(\theta_0+\theta_7)/2$ and $(\theta_1+\theta_2)/2$. Thus $h+2\alpha\ge m_7/s+\theta_0+\theta_7$ and $2\beta\le y-m_2/s+\theta_1+\theta_2$. Subtraction gives
$$
 W\ge p-u+A/s-H=-2p-(1-1/s)H-A/2+I/2 ,                \tag{6}
$$
using (2).

## Positive linear certificate

Average (5) and (6) in (1). Then
$$
 \dot L\ge -(2-s)Z-\tfrac12(1-1/s)H+A/4+3I/4+K/2 .
$$
Give this lower bound weight $(2+s)/4$ and (3) weight $(2-s)/4$. The Z terms cancel, leaving
$$
 \dot L\ge \tfrac{6+s}{16}A+\tfrac14 B
           +\tfrac{3(2+s)}{16}I+\tfrac{2+s}{8}K
           -\tfrac{4s-3}{8}H .
$$
By (4) the resulting coefficients of A and B are $(12-7s)/16$ and $(3s-4)/16$, respectively. Both are strictly positive. Thus $\dot L\le0$ forces every short advance derivative to vanish, $H=0$, and equality in (5) and (6). The two component inequalities of (4) give $h=y=0$, hence $z=0$. By (3), $Z=0$. By (2), $W=0$, so (5) and (6) give $p=q=0$, followed by $u=w=0$.

The component equations before (2) now imply $\theta_0=\theta_1=\theta_2=\theta_7$ and $\theta_3=\theta_4=\theta_5=\theta_6$. In (5) both constituent inequalities must be equalities. Since $\beta=0$, they imply $\theta_5=0$. The relation $\theta_6+\theta_7=0$ kills the other common angle too. The short sides and the displayed coordinate equations give zero variations of all endpoints. This contradicts the normalization of the vertex displacements and proves the assertion.

This local result uses six directed comparisons. See [AllOrders](AllOrders.md) for arbitrary ranks and [Packets](Packets.md) for extra folds.

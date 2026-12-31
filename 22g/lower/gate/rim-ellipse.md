# Two opposite differences use one ellipse on each rim

This adds a constraint to [annular depth](../angle/depth.md) and to [polar geometry](polar-geometry.md). It retains both tangential ranges and is valid even if the four gates are not separated by one line.

## 1. Ellipse on a single closed path

Mark positions \(P_i=(z_i,t_i)\), \(1\le i\le4\), in cyclic order along a closed planar curve of length L. Positions may repeat. Take any orthogonal frame z,t. Write
\[
        W=z_1-z_2+z_3-z_4,\qquad U=t_1-t_3,\quad V=t_2-t_4 .
\]
Let P be the length on arcs 12 and 34 together and H the length on 23 and 41 together. With \(l=L/2\),
\[
 P\ge\sqrt{W^2+(U-V)^2},\qquad H\ge\sqrt{W^2+(U+V)^2},
\]
\[
 \boxed{\quad |U|,|V|\le l,\qquad
             (l^2-U^2)(l^2-V^2)\ge l^2 W^2 .\quad}              \tag{1}
\]
On the first matching take the two endpoint displacement vectors with the z increments oriented from even toward odd, and reflect the second t increment. The two norms sum to at least the displayed square root by the triangle inequality. On the other matching the same procedure yields \(U+V\) up to sign. Their combined bound is the sum of distances from \((U,W)\) to the foci \((\pm V,0)\), at most \(2l\). This gives (1) by the ellipse equation, including the degenerate limit when \(|V|=l\). The same conclusion follows by squaring twice.

## 2. Application to two annular rims

Write \(U_A,U_B,V_A,V_B,W_A,W_B\) for the respective quantities on rims A and B at four actual or interpolated gates of a width-one annulus, retaining their signs. For the first matching of core lengths P and its complement H one has
\[
  2P\ge\sum_{R=A,B}\sqrt{W_R^2+(U_R-V_R)^2},\qquad
  2H\ge\sum_{R=A,B}\sqrt{W_R^2+(U_R+V_R)^2}.                   \tag{2}
\]
Indeed the sum of the length on both rims of one material arc is twice its core length. Also
\[
 U_B-U_A=Q_{1,t}-Q_{3,t},\quad V_B-V_A=Q_{2,t}-Q_{4,t}.
\]
Multiplying (1) on both rims gives
\[
                 l^4 W_A^2 W_B^2\le
    \big[(l^2-U_A^2)(l^2-U_B^2)\big]\,
    \big[(l^2-V_A^2)(l^2-V_B^2)\big].                            \tag{3}
\]
This step allows independent estimates for the two opposite pairs.

## 3. Scalar elimination

For one opposite pair suppose \(|U_A-U_B|\ge S\ge0\) and \(\max(|U_A|,|U_B|)\ge M\ge0\). Define \(x=\max(S/2,M)\), \(y=(S-x)_+\). There is an immediate contradiction if \(x>l\). Otherwise
\[
        (l^2-U_A^2)(l^2-U_B^2)\le(l^2-x^2)(l^2-y^2).            \tag{4}
\]
Indeed for fixed larger magnitude \(X\ge x\), the other is at least \((S-X)_+\). This product is nonincreasing in X above \(S/2\), by concavity of \(\log(l^2-X^2)\) or differentiation up to S, then directly. Apply likewise to V.

For [depth §2](../angle/depth.md) at an acute opposite pair of weakly opposite angular signs, use
\[
 S=\sin x_i+\sin x_k,\qquad
 M=\left(\frac{\sin(x_i+x_k)}{\max(\cos x_i,\cos x_k)}
                 -\max(\tan x_i,\tan x_k)(b_i+b_k)\right)_+ ,
\]
where the angles x are absolute and b are the inward depths. Indeed the angular sines of Q have opposite signs and \(r\ge1\), giving S. For M, if both sines vanish the claim is trivial. Otherwise, in the first branch of that note's nonintersection argument the far-end difference is at least S minus the depth term. In the second the near-end difference is at least
\[
 \min\big(\sin x_i+\cos x_i\tan x_k,\
                    \sin x_k+\cos x_k\tan x_i\big)
\]
minus the same depth term. The minimum equals the displayed sine quotient and is at most S. The maxima in M may be enlarged and the positive term decreased for interval bounds. In any opposite pair one can always use \(M=0\), or \(S=M=0\) if its directions are undetermined. A carrier of total depth \(B=\sum b_i\) may charge \(b_i+b_k\le B\) in each bracket or keep separate budgets.

When both pairs meet the same acute condition and the gates alternate strictly, the lower bounds on \(|W_A|,|W_B|\) are the respective far-end cosine sums plus B. Thus (3) and (4) give a fully scalar improvement on the product of the individual diameter relaxations. This is an additional necessary test, with no claimed numerical threshold from it alone.

In the notation of [polar geometry §2](polar-geometry.md), without assuming common separation, one can instead use exactly
\[
\begin{aligned}
 W_A&=\sum h+C_j+C_l,& U_A&=v_i+v_k,&V_A&=v_j+v_l-S_j-S_l,\\
 W_B&=\sum h+C_i+C_k,& U_B&=v_i+v_k-S_i-S_k,&V_B&=v_j+v_l.
\end{aligned}
\]
In particular (2) preserves the difference between the two horizontal budgets which is lost when taking a common direction in a sum of both rim estimates.

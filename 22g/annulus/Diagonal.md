# The developed diagonal and a signed price at each end

Use width one. In an annulus of length \(L<3.361\), take any two actual folds strictly on opposite sides of a line. Orient the material arc under consideration from low to high. The two parallel material rims are labeled A and B so that each chord Q from A to B has positive component along the upward normal. This is a hypothesis on these two chords only. Write \(x_i\in[0,\pi/2)\) for the absolute inclinations to that normal. The tangential components can have either sign.

Let P be core length on this arc, \(p_i\) the signed developed longitude of B minus that of A in this traversal, \(r_i=\sqrt{1+p_i^2}\), \(C_i=r_i\cos x_i\), \(S_i=r_i\sin x_i\). Then \(|p_i|\le L/2<1.6805\). Indeed one can reduce the longitudinal difference modulo L when drawing a developed chord between its endpoints, and every developed segment maps to a path of the same length. The given fold has length \(r_i\) even in projection. Write b for the sum of the two nearest depths from the line, and
\[
 q_x=\frac{\cos x}{1+\sin x},\quad M(x)=2q_x,\qquad
 M_*(x)=\begin{cases}2\cos x-1/(2\cos x)&x\le\pi/6,\\ M(x)&x\ge\pi/6.\end{cases}
\]
There are charges \(G_i\) satisfying
\[
 2P\ge2b+G_1+G_2,\qquad G_i\ge M_*(x_i).                         \tag{1}
\]
For \(x_i\le\pi/6\) they also satisfy
\[
              G_i\ge\sqrt{4\cos^2 x_i(1+p_i^2)-1}-p_i .          \tag{2}
\]
The same charges retain a quantitative dependence on shear in §3. In particular their signed terms on two arcs incident at a gate use opposite shear conventions if one arc is reversed to make it run upwards.

## 1. Three chords

The diagonal from the low A endpoint to the high B endpoint has developed longitude
\(R=P+(p_1+p_2)/2\). Each rim advance equals \(R-p_i\) for the i whose Q is subtracted from the physical diagonal D. Its normal component is \(H=C_1+C_2+b\). Put \(U=\sqrt{1+R^2-H^2}\). Straight paths on the development and the actual rim arcs give
\[
    |D_{\rm tan}|\le U,\quad |D-Q_i|\le R-p_i,\quad
                  R-p_i>0,\quad R-H\ge p_i-C_i.                \tag{3}
\]
The diagonal need not lie in the subarc between the folds, since the whole developed strip is available. The sign of R in the rim advances matters.

First suppose \(H>R\). Put \(\tau=\arctan R,\ \beta=\arctan(U/H),\ W=\tau+\beta\). Then \(W<\pi/2\), immediately if R is nonpositive and otherwise since \(\cos\beta>\sin\tau\). We claim, writing \(u_i=\arctan p_i\), that
\[
                              x_i+u_i\le W .                    \tag{4}
\]
Suppress i. When \(S\ge U\), (3) gives \((H-C)^2+(U-S)^2\le(R-p)^2\). On expanding, \(\sec\tau\sec u\cos(x-\beta)\ge 1+Rp=\sec\tau\sec u\cos(\tau-u)\). Since \(0<\tau-u<\pi\), this proves (4). When \(S<U\) one has \(x+u\le\pi/2\). For \(R\le0\) this follows from \(u<0\). Otherwise \(U<1\), whereas \(x+u>\pi/2\) would give \(S>1\). Failure of (4) would now give \(0\le\beta<x+u-\tau<x\) and
\[
 U=\sec\tau\sin\beta<\sin(x+u)-R\cos(x+u)
 \le\sin(x+u)-p\cos(x+u)=S ,
\]
a contradiction. This case split avoids using the upper bound U as if it were the physical tangential displacement.

In fact \(W>0\). Otherwise \(R\le0\) and \(u_i\le-x_i\) would give \(H\ge2\), impossible since \(-1.6805<R\le0\). Now \(H=\cos W+R\sin W\) gives
\[
 2P=2b/\sin W+\sum_i G(x_i,u_i,W),\qquad
 G(x,u,W)=\frac{2\cos x\sec u-\cos W}{\sin W}-\tan u .
\]
Use these two G values. For (2) use \((2C-\cos W)/\sin W\ge\sqrt{4C^2-1}\) by Cauchy–Schwarz.

When \(H\le R\) instead, assign \(G_i=2C_i-p_i+(p_i-C_i)_+\). Then (1)'s first inequality follows by bounding each positive part by \(R-H\), and (2) is immediate. If \(p_i\le C_i\), this charge is \(G(x_i,u_i,\pi/2)\) with (4). Otherwise it is \(C_i>\cot x_i\), with \(x_i>0\), because \(p_i>C_i\) requires \(u_i>\pi/2-x_i\).

## 2. Scalar minimum

For fixed W in \((0,\pi/2]\), the derivative of G in u has the sign of \(2\cos x\sin u-\sin W\). At \(u=W-x\) this is the sign of \(\sin(W-2x)\). Minimizing over \(u\le W-x\) thus gives
\[
 \begin{cases}
  \tan(W-x)+\cot W,& W\le2x,\\
  (\sqrt{4\cos^2x-\sin^2 W}-\cos W)/\sin W,& W\ge2x.
 \end{cases}
\]
The first expression is \(\cos x/(\cos(W-x)\sin W)\), at least M(x), with unrestricted minimum at \(W=(\pi/2+x)/2\). If \(x<\pi/6\), this minimum lies past \(2x\). On the second branch put \(A=4\cos^2x\ge2\). The derivative has the sign of \(1-A\cos W/\sqrt{A-\sin^2 W}\). It is nonnegative exactly when \(\cos^2 W\le1/(A+1)\). For \(\pi/6\le x\le\pi/4\) this holds already at \(W=2x\). For \(x\le\pi/6\) the minimum is at \(\cos W=1/\sqrt{A+1}\) and equals \((A-1)/\sqrt A\). This proves (1), including x=0. Also \(M_*\le M\) by evaluating at the unrestricted first-formula minimizer with \(u=W-x\), and \(\cot x\ge M(x)\) for \(x>0\).

## 3. Signed deviation from the minimum

Suppose \(.74\le x\le1.20\) and \(0\le v\le.17\). If \(p\ge q_x+v\) or \(p\le q_x-v\), the charge is at least
\[
                   M(x)+.327 v^2 .                             \tag{5}
\]
To prove it take \(\tan e=q_x\pm v\) respectively. In this range \(0<e<\pi/2-x\) and \(e<x\), since \(.187<q_x<.442\) and \(\cot x-q_x\ge q_x\). Also \(\tan e\ge\cot(2x)\), using \(q_{\pi/4}-.17>\cot(1.48)\) below \(\pi/4\), and nonpositivity of that cotangent of twice x above it. Thus \(2\cos x\sec e\cos(x+e)\le1\). The derivative of \(G(x,e,W)\) in W has the sign of \(1-2\cos x\sec e\cos W\), so its minimum for \(W\ge x+e\) occurs at \(x+e\).

For \(u\le e\) in the minus test, and \(W\ge x+e\), the derivative in u is nonpositive up to e because \(2\cos x\sin e\le\sin(x+e)\) as \(e\le x\). For \(W<x+e\) use the first branch of §2, decreasing up to \(x+e\) since \(e\le(\pi/2-x)/2\). For \(u\ge e\) in the plus test, \(2\cos x\sec u\cos(x+u)\le1\) persists up to \(u=\pi/2-x\). Hence the minimum in W is at \(x+u\), and \(\tan u+\cot(x+u)\) increases past \(e\ge(\pi/2-x)/2\). The remaining case \(p>C\) pays at least the value at \(\pi/2-x\) in the plus test. In each case the lower bound is
\[
 \tan e+\cot(x+e)=2q_x+\frac{2q_xv^2}{1+q_x^2\pm2q_xv}.
\]
Its last coefficient exceeds .327 throughout the stated range. This argument depends only on (3) and the acute endpoint angles.

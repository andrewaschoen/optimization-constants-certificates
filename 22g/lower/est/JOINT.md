# Two restrictions from sharing a gate

Use the alternating annular pose and notation of [IMBALANCE](IMBALANCE.md). Twice the core length between any two selected gates is the sum of the corresponding lengths on the two rims. All four inclinations are real lifts. Only the selected edges and endpoints are named. Between successive marks there can be any number of extra folds.

## 1. Two arcs through different middle gates

Use the hypotheses and notation of the first section of IMBALANCE. In particular all cosines are positive and \(s_i\le0\le s_j,s_h\). Let \(d\) be any nonnegative lower bound for \(|p_j-p_h|\), initially zero. Write
\[
 H_d=c_j+c_h+\min(c_j,c_h)(\sqrt{4+d^2}-2),\quad
 e_i=2b_i+b_j+b_h,\qquad e_k=2b_k+b_j+b_h.
\]
The sum of the two normal distances to the line at j and h on their outward rim N is at least \(H_d+b_j+b_h\) by the triangle inequality on \((1,p_j),(1,-p_h)\). Thus the normal variations on N through i and through k are at least \(H_d+e_i\) and \(H_d+e_k\) respectively.

Let \(B\) be a proved nonnegative lower bound for the total depth. If \(2(H_d+B)>T\) the two arcs cannot fit. Otherwise the tangential variation Z on N through i satisfies
\[
 \begin{aligned}
 Z^2 &\le (T-H_d-e_k)^2-(H_d+e_i)^2\\
     &=(T-2H_d-e_i-e_k)(T+e_i-e_k)\\
     &\le (T-2H_d-2B)(T+2B).
 \end{aligned}
\]
Indeed replace the last factor by \(T+e_i+e_k\). The product with the first factor decreases with \(e_i+e_k\ge 2B\). The first step uses the triangle inequality on the two absolute velocity components on the arc through i and reserves the length of the other arc.

Set
\[
 V=\left(2|s_i|+s_j+s_h-\sqrt{(T-2H_d-2B)(T+2B)}\right)_+.
\]
For ij the signed tangential increments on the two rims differ in absolute value by \(r_i|s_i|+r_js_j\), meaning the magnitude of their difference. The analogous estimate holds on ih. Hence V lower bounds the tangential variation on F through i. By the length-difference identity and depth transfer in IMBALANCE,
\[
              |p_j-p_h|\ \ge\ \sqrt{(2c_i+2B)^2+V^2}+H_d-T .
\]
The right side and zero give a fresh admissible d. Compare each iterate with the shear upper bound in IMBALANCE. No convergence is required. Every iteration is a necessary inequality, with all lower bounds rounded down and the upper bound for Z rounded up.

## 2. A phase bound with a specified sign of the shear

On a selected arc let \(\lambda\) denote the sign of the normal displacement in the chosen periodic traversal. At a shared selected gate the preceding and following arcs have opposite \(\lambda\) because their other ends are strictly on the opposite side. Hence on at least one arc the favorable shear angle \(u=\arctan(\lambda p)\) at this gate is nonpositive. An independent favorable choice at both ends would discard this information.

Let the absolute inclinations at the shared and other gate be \(t\in[l,r]\) and \(s\in[n,o]\) with both intervals inside \((0,\pi/2)\). In the nonpositive case choose a threshold z satisfying
\[
 0<z<\min(l,n),\qquad z\ge Z(n),\qquad \tan z\ge\cot^3 l ,
\]
with M and Z from [the endpoint calculation](../angle/phase-radius.md). Then
\[
  2\ell\ge \min\{t+s-2z,\ \cot t+M(s)\}.
\]
If the angle reaches absolute value at most z or at least \(\pi\), use the speed bound and \(s+t<\pi\). Otherwise use [the phase bracket](../angle/phase.md) with this z. Its contribution from the other endpoint is at least \(M(s)\sin W\), since \(z\ge Z(s)\). In the shared bracket replace \(u\le0\) by 0, decreasing both the secant cost and the integration interval. The resulting lower bound is
\[
  \cos t+\int_{\min(t,W)}^W \frac{\sin z}{\cos(w-z)}\,dw .
\]
For \(W\le t\) this is at least \(\cot t\sin W\). For \(W>t\) the integrand is increasing and its initial value is at least \(\cot t\cos t\). Clearing denominators gives \(\tan z\ge\cot^3 t\). The tangent inequality for sine proves the same conclusion. Divide the sum by the common positive \(\sin W\).

Use this bound in the angular cancellation of IMBALANCE. For the same-sign chain \(y,z,w\) take the minimum of the two sums obtained by improving one edge at the common gate z and paying the ordinary price on the other. For the chain \(x,y,z\) the common gate is y. The angular surplus is unchanged. The primary code rounds \(\cot^3 l\) up as a sufficient bound on its arctangent. It rounds \(\cot r\) down and uses the existing interval envelope for \(M(s)+\kappa s\). If prerequisites are absent it keeps the old costs.

## 3. Charging an angular excursion

The first branch \(s+t-2z\) in a threshold estimate can also be charged at
\[
     \kappa(s+t-2z)-.08598565,\qquad \kappa=1.10265779.
\]
For endpoint angles of opposite signs the angular advance itself has magnitude \(s+t\), so the single sharp span bound suffices. For equal signs orient them positively. If the angle reaches z or less, take its minimum on the arc. If the maximum reaches \(\pi\), use that maximum. An extremum occurs at an actual gate, since inclination is monotone on each intervening panel. In either case the sum of absolute advances to and from it is at least \(s+t-2z\). In the maximum case use \(s+t<\pi\). Apply the [open span bound](../angle/sharp-span.md) twice, including the factor of two on length. An extremum at an endpoint also works, with a zero subarc. If the cutoff already exceeds the smaller endpoint the direct span suffices. If a signed angle goes below \(-\pi\) it has also passed through zero. These arguments require no assumption that all intermediate inclinations are acute.

The arctangent upper bound for \(0\le b<1\) may be taken to be \(b-b^3/3+b^5/5\). The polynomial is increasing, so evaluate at an upper enclosure. For larger arguments use b or \(\pi/2\). Taking the maximum of the ordinary excursion charge and this span charge preserves the inequality regardless of the search for a good cutoff.

## 4. One phase maximum on an arc

There is only one \(W\in(0,\pi/2]\) in the integrated phase inequality, even though the two endpoint brackets differ. Under [the variable cutoff hypotheses](VARIABLE.md), form the two lower supporting lines for each bracket. For the endpoint interval ending at r take \(C\le\cos r,\ f(a)=C\sec a,\ R=f'(a)\). The constant C is always a lower bound. The other line is
\[
                 f(a)-R(r+a)+RW
\]
when \(0<a\le(\pi/2-r)/2\) and \(R\cos(r+a-z)\le\sin z\). This is exactly the intermediate affine estimate in VARIABLE, before using a tangent to sine. Sum either choice at one endpoint with either at the other endpoint. A lower enclosure \(q+pW\) of the sum uses the upper derivative bound in the negative intercept term and the lower derivative bound in the slope.

If \(q,p>0\), choose any \(w\in[0,\pi/2)\) with \(p\sin w\le(q+pw)\cos w\). Then
\[
 \frac{p}{\cos w}\sin W\le p\tan w+p(W-w)\le q+pW .
\]
Thus \(p/\cos w\) is a lower bound on twice the core length on this branch. The other branch pays the excursion cost from §3. Take the minimum of both branches, then the maximum of valid trials. No monotonicity of the rounded trial costs is required. The implementation uses only same-sign endpoint pairs for this additional comparison.

The second program works with the tangent \(I+SW\) to sine at w directly. It rounds both \(I=\sin w-w\cos w\) and \(S=\cos w\) upward and uses \(\min(q/I,p/S)\) when both denominators and both lower coefficients are positive. A positive constant q with zero slope can be used without a tangent. It tests a different grid of thresholds, reimplements the affine enclosures, bounds \(\cot t+\kappa t\) by a midpoint tangent using convexity on the acute interval, and checks the required shear through its normal cost. The normal and angular budgets are not added to the same arc a second time. Both programs use the earlier edge tests, including the strengthened excursion charge, and the same basic trigonometric enclosures.

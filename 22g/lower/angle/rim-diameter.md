# Displacement of an opposite pair along the two rims

Use [the alternating-pose notation](support.md). Let \(B=\sum b_i\) and write
\[
 W_\pm=\sum_i(\pm\sigma_i c_i)_+,\qquad
             w=\min(W_+,W_-),\quad W=\max(W_+,W_-),\quad l=L/2 .
\]
The quantity \(W_\pm+B\) lower bounds the sum of the absolute endpoint distances from the separating line on the given material rim.

## The horizontal budgets

The projected range along the tangent to the line on each of the two material rims is at most
\[
                    D_\pm=\sqrt{l^2-(W_\pm+B)^2}.             \tag{1}
\]
Indeed the coordinate variation along the normal is at least \(2(W_\pm+B)\) by the four strict alternations. Variation along the tangent dominates twice the full tangential range. Apply the triangle inequality to the vector of absolute speeds around a rim of length L. This also proves \(0\le B\le l-W\).

For two selected marks whose sines have opposite weak signs one obtains
\[
                        D_++D_-\ge |s_i-s_k|,                 \tag{2}
\]
since the difference of the two matched tangential displacements is \(r_i s_i-r_k s_k\). Moreover the larger absolute tangential displacement on the two rims is exactly
\[
              |X_i-X_k|+\tfrac12|r_i s_i-r_k s_k|.
\]
When i and k form an opposite pair as well, [the supporting-line bound (2)](support.md) uses \(q_j\le|s_j|\). Its radial terms cancel against the last expression. With \(P_{ik}=R_{ik}+\frac12|s_i-s_k|\) this gives
\[
         \sqrt{l^2-(w+B)^2}+\tau_{ik}(b_i+b_k)\ge P_{ik}.    \tag{3}
\]

## Elimination of B

Each eligible pair gives (3) with \(b_i+b_k\) replaced by B. If both opposite pairs are eligible and both \(\tau\)'s positive, also use
\[
  \tau=(\tau_{13}^{-1}+\tau_{24}^{-1})^{-1},\qquad
  P=\tau(P_{13}/\tau_{13}+P_{24}/\tau_{24})
\]
in \(\sqrt{l^2-(w+B)^2}+\tau B\ge P\), by summing the two inequalities after division by their \(\tau\)'s. For any such test let \(B_{\max}\) be an upper bound on B. The maximum of its left side on this interval occurs at
\[
 B_*=\operatorname{clip}_{[0,B_{\max}]}\big(l\tau/\sqrt{1+\tau^2}-w\big).
\]
Use \(B_{\max}\le l-W\) to ensure the square root is well defined.

In addition to that bound, one may take
\[
 B_{\max}\le l-\tfrac12\sum_i R(x_i)
\]
by the [phase supporting line](phase-tangent.md), with R here referring to its **single endpoint** value. Finally write \(K_{ij}\) for an independent bound on twice the arc length, taken to include \(S_{ij}=B_*(x_i)+B_*(x_j)\) from [the unsigned phase bound](balanced.md). The same proof adds \(2(b_i+b_j)\) to this S. Hence one may also use
\[
 B_{\max}\le\tfrac12\left(2L-\sum K_{ij}
                         +\min_{\mathcal M}\sum_{ij\in\mathcal M}(K_{ij}-S_{ij})\right)
\]
where the minimum is over the two perfect matchings by adjacent pairs. This follows by using the strengthened S on the two chosen arcs and K on the other two. All of these are necessary conditions and do not assume that the chosen line meets any specific other crease.

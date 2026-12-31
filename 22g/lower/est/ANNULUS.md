# Annular branch at \(L=3.350\)

The geometric reduction uses the [alternating-line barrier](../gate/dual-lines.md), [pair-balance criterion](../angle/balanced.md), and [depth inequalities](../angle/depth.md). The integer verifier completes a cover at \(T=3.350\).

## Geometric reduction

Assume an annulus with a nontrivial core has \(L<T\) at full width one. The signed winding \(m\) of its transported ruling direction is measured in multiples of \(\pi\). It is even by annular closure. The closed winding bound \(L\ge\sqrt3|m|\) gives \(m=0\) at this cutoff. The [open-span debit](../angle/sharp-span.md) gives
\[
 L\ge \frac{2\sqrt3}{\pi}\operatorname{osc}\theta-2F,\qquad
 F=\max_{q\in[0,\pi/2)}\left(\frac{2\sqrt3}{\pi}q-\tan q\right)<.0215.
\]
These angular estimates use the nonintersection of the relative interiors of projected actual folds. Thus \(\operatorname{osc}\theta<(T+.044)/1.10265<3.080\). The replay checks the scalar comparisons and the upper bound on \(F\).

In the space of oriented affine lines, the strictly alternating quadruples of actual folds cover an essential loop for every nontrivial core. Tracking the loop by single-fold replacements holds one opposite pair fixed at each replacement. Since \(m=0\), repeating the loop in either direction winds the lifted line normal while all ruling angles stay bounded. The two opposite-pair mean inclinations relative to the normal must therefore have weakly opposite signs at an actual pose. Reflect the angular coordinate to put a largest absolute inclination in the pair of nonpositive mean, then cyclically reorder and reverse as needed. The four real inclinations in material order are
\[
 (x,y,z,w)=(-a,-d,b,c),\qquad
 0\le c\le a,\quad |b|\le a,\quad |d|\le c,\quad a+c\le3.080,\quad a+b\le3.080.
\]
The bounds on the sums use the oscillation. In particular \(|x_i+x_j|\) and \(|x_i-x_j|\) are at most 3.080 for any adjacent pair \(ij\). Each complete fold lies strictly on its prescribed side of the separating line. This selection works for any finite fold count.

## Box tests

Let \(b_i\) be the nearest depth of mark \(i\) from the separating line and \(p_i\) its developed shear, so the ruling length is \(\sqrt{1+p_i^2}\). Put \(B=\sum_i b_i\), \(l=T/2\), and \(W_\pm=\sum_i(\pm\sigma_i\cos x_i)_+\), where \(\sigma_i=\pm1\) is the side of gate \(i\). Let \(K_{ij}\) bound \(2\ell_{ij}\), twice the core length between adjacent marks.

| Test | Geometric input |
| --- | --- |
| Arc sum | Four lower bounds \(K_{ij}\) must sum to less than \(2T\). Each is the maximum of the angular, phase, weighted chord and transformed-endpoint prices. Use the sharper constants derived below. [Depth §§1, 5–6](../angle/depth.md), [phase radius](../angle/phase-radius.md), [variable threshold](VARIABLE.md) |
| Rim normal variation | Each rim has length \(L\), so \(W_\pm+B\le L/2<l\). Its tangential diameter is at most \(D_\pm(B)=\sqrt{l^2-(W_\pm+B)^2}\). [Depth §1](../angle/depth.md) |
| Adjacent matchings | If \(C_{ij}\) is the phase and weighted chord bound before depth, then \(2\ell_{ij}\ge C_{ij}+2\cos((x_i-x_j)/2)(b_i+b_j)\). Each edge matching pays \(B\) using the least of its two depth coefficients. [Depth §1](../angle/depth.md) |
| Opposite pairs | Two same-side gates cannot cross. For a qualified acute pair of opposing inclinations, this gives one of two bounds on the pair displacement, one on the far rim and one on the near rim. The checker tests both branches. The two tangential diameters also cover the range of the four signed sines. [Depth §§2 and 6](../angle/depth.md) |
| Two-edge paths and common weights | Use the outward-rim path bound, a developed chord to a gate midpoint, and a common signed rim weighting. The signed length difference telescopes over all four arcs in the last test because both full annular rims have length \(L\). [Depth §§3–4](../angle/depth.md) |
| Rim ellipse and matched displacements | If \(u_R,v_R\) are the tangential displacement magnitudes of the opposite low and high pairs on rim \(R\), then \((l^2-u_R^2)(l^2-v_R^2)\ge l^2(W_R+B)^2\). Chord matching on each rim additionally controls \(|u_R-v_R|\), with budget \(2T-\max(K_{xy}+K_{zw},K_{xw}+K_{yz})\) across both rims. [Depth §§6–7](../angle/depth.md) |

## Constants for the angular tests

Put \(k=2\sqrt3/\pi\) and \(p=\sqrt{k-1}\). Differentiating the span debit gives \(F=k\arctan p-p\). The [rational checker](../check_constants.py) encloses \(p\) from both sides and uses a 17-term alternating upper sum at its upper endpoint. It verifies
\[
k>\kappa=1.10265779,\qquad 2F<.04299283,\qquad 4F<.08598565 .
\]
Use \(2\kappa\) and the first debit for a single angular price. For [phase cancellation](../angle/phase-radius.md), (4) follows with the second debit because \(k(|a+c|+|b+d|)\ge\kappa(a+b+c+d)\), regardless of the individual signs. Thus both H terms use the same fixed \(\kappa\). Retain the cap in (5) since \(\kappa\pi/2-2F>1.689\), and apply that improvement only when both inputs are nonnegative. All other tests are unchanged.

## Variable threshold

For each eligible pair of acute intervals take the maximum of the existing arc tests and the [variable-threshold bound](VARIABLE.md). This changes only the lower bound on twice the connecting length. The independent depth terms and the cancellation test keep their previous hypotheses.

## Additional necessary inequalities

Apply [the two-rim estimate, angular cancellation and depth matching](IMBALANCE.md). Then apply the [joint estimates](JOINT.md). They use the same shear on adjacent edges, the actual normal cost of both arcs, and the same maximum phase for the two endpoints on an arc. The three additional slots of the previous calculation are still numbered 9 through 11, with the improved arc-budget test in slot 9 and shared-shear cancellation in slot 10. Slot 12 is the common-phase test. The angular excursion bound is also used in the earlier edge prices.

## Certificate

The root is the closed box \([0,3.080]\times[-3.080,3.080]\times[0,1.540]\times[-1.540,1.540]\) in variables \((a,b,c,d)\). Its tightening preserves every feasible point by the display in the reduction. The algorithm bisects a longest side at an integer midpoint, keeping that midpoint in both children. A leaf is accepted only if its clipped box is empty or one of the inequalities excludes it.

The integer enclosure scale is \(Q=10^{14}\). Lower bounds round down and upper bounds round up. For the available depth, \(\lfloor Q B_{\rm upper}\rfloor\) is compared to integer lower bounds, and propagation uses one more unit as a continuous upper bound. For the cubic phase test, the integer coefficients bound the polynomial from below on \(v\ge0\). Strict positivity at both endpoints, together with the derivative test or nonpositive discriminant, certifies positivity throughout. The [checker notes](../angle/depth/README.md) specify the rounding conventions for every test. The arithmetic module supplies rational Horner bounds with alternating remainders for sine and cosine. The replay independently checks its enclosure of \(\pi\).

[check_annulus.py](../check_annulus.py) verifies all 913,963 nodes, ending with 456,982 accepted leaves. It rejects an incomplete run. The cover excludes \(L<3.350\) given the geometric lemmas.

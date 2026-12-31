# Angular gain on an open arc and a 3.04 annular obstruction

I use the geometric hypotheses of [pair.md](pair.md). The open estimate needs no layers and no knot condition. The annular application uses the four-crease selection and angular calibrations for a strict folded annulus with a nontrivial core. No bound on the number of creases is needed.

Write
\[
 c=2\sqrt3/\pi,\quad \eta=\pi/6,\quad f(a)=ca-\tan a,\quad
 F=\max_{0\le a\le\eta} f(a)<.022,\quad s(a)=(-f(a))_+.
\]
Here \(F=f(\arctan\sqrt{c-1})\), as in [the scalar check](pair-audit.md). For a physical gate set \(q_i=|\arctan p_i|\), where \(p_i\) is its signed longitudinal shear. Define
\[
 E(q)=
 \begin{cases}
 \displaystyle\max_{q\le a\le\eta}f(a)-f(q)/2,&0\le q\le\eta,\\
 0,&q\ge\eta .
 \end{cases}
\]
In particular \(0\le E\le F\), and \(E(q)=f(q)/2\) for \(\arctan\sqrt{c-1}\le q\le\eta\).

**Open estimate.** On any material arc between actual crease midpoints of length \(\ell_{ij}\), the lifted transverse ruling angle satisfies
\[
 \boxed{\ \ell_{ij}\ge \tfrac c2|\theta_j-\theta_i|-E(q_i)-E(q_j).\ } \tag{1}
\]
Any angular backtracking is allowed. A finite partition at actual gates therefore gives
\[
 L\ge\tfrac c2\sum|\Delta\theta|-2\sum E(q_i)
\]
over a cyclic list of cuts. In particular for a zero-winding annulus, with \(\operatorname{osc}\theta=2t\), one has \(L\ge2ct-4F>2ct-.088\). A strict annular knot has
\[
                              L>3.04.                         \tag{2}
\]
The last assertion concerns the whole strict annular class, since nonzero winding costs at least \(2\sqrt3\).

## 1. Proof on an open chain

Reflect the plane to make \(\theta_j>\theta_i\), the only case needing proof. As in [records.md](records.md), \(v_l=\theta_l+z_l=\theta_{l+1}-z_{l+1}\), and the step of \(v\) at gate \(l\) has signed size \(2z_l\), with \(q_l=|z_l|\). Follow the finite walk from \(\theta_i-q_i\) to \(\theta_j+q_j\). Include the first gate's step only if positive and the last gate's step only if positive. Thus the two prescribed levels really are the initial and final walk values. Keep the strict ascending records from the initial value, then retain just those whose left endpoints are strictly smaller than all subsequent record left endpoints. Every discarded interval is contained in the last suffix minimizer of its left endpoint. This gives ordered actual records covering the specified level interval, with both endpoints strictly increasing and successive overlaps nonnegative. We do not truncate the first or last interval.

Let the first and last retained records have tilts \(a,b\), with full left and right endpoints \(\theta_i-d_1,\theta_j+d_2\). Then \(d_1\ge q_i,\ d_2\ge q_j\). On the retained portion the augmented cost is the physical length plus \((\tan a+\tan b)/2\). Split into maximal homogeneous blocks and use the [homogeneous theorem](winding-audit.md) and [mixed estimate (7)](pair.md). The exact open-chain accounting gives
\[
 C_{\rm arc}\ \ge\
 \tfrac c2(\theta_j-\theta_i+d_1+d_2)
 +\tfrac12(s(a)+s(b))-\sum_{\rm external\ shallow} f(w).
 \tag{3}
\]
Indeed each strictly internal shallow block has both neighbors, so its deficit is paid by half of the mixed estimate. Each switch contributes its shorter advance and \(c/2\) times its overlap, enough for at most two half-charges. A block at an exterior end has its outward high-end half-surplus unused. A shallow exterior block of mass \(w<\eta\) costs at least \(\tan w\), so just its deficit \(f(w)\) remains. A single block that occupies both ends has only one deficit, which may be assigned to either end. No periodic identification is used.

At the first end let \(\ell_0\) be the cost before the first retained record and put \(q=q_i,\ d=d_1\). Nonnegative rim advances imply \(2\ell_0\ge|\tan a-\tan q|\), independent of the relative shear signs. Its boundary contribution after removing the augmentation in (3) is therefore at least
\[
 \ell_0+\tfrac12(cd-\tan a+s(a))
 \ \ge\ \tfrac12[f(q)+s(a)]+(\tan q-\tan a)_+
                  +\tfrac c2(d-q).                         \tag{4}
\]
This is nonnegative since \(s\) is nondecreasing and \(s(q)-s(a)\le\tan q-\tan a\) for \(q\ge a\). If there is a shallow exterior block then \(a\le w<\eta\). For \(q\le\eta,\ w\ge q\), the possible remaining deficit is at most \(E(q)\) immediately. If \(w<q\le\eta\), use \(f(w)-(\tan q-\tan a)\le f(q)+c(w-q)\). If \(q\ge\eta\), the first two terms on the right of (4) total at least \(\tan\eta-\tan a\ge f(w)\), by monotonicity of \(\tan q+cq\) and \(\tan w\ge\tan a\). The other end is identical. This proves (1).

For growth of the panel phase itself, consider gates \(i+1,\ldots,j\), with \(i<j\) and endpoints \(v_i,v_j\) of the phase walk. Apply the same selection to that walk, reflected for positive gain. The material before the first and after the last retained records pays the differences of half-tangents from the two outer actual gates. Dropping the nonnegative overcoverage and surpluses in (3) gives
\[
 \ell_{i+1,j}+\tfrac12(\tan q_{i+1}+\tan q_j)
 \ge \tfrac c2|v_j-v_i|-2F.                              \tag{5}
\]
Thus cutting a closed phase walk at panels \(i\) costs at most \(\min(\tan q_i,\tan q_{i+1})\) per cut in addition to \(2F\) per excursion. In detail the omitted panel has length at least \(|p_{i+1}-p_i|/2\), so after restoring the panel the exact penalty is \((|p_i|+|p_{i+1}|-|p_{i+1}-p_i|)/2\), zero for opposite shears. The phase \(v_i\) is the direction normal to the core velocity up to sign. At a thin reversing pair the penalty can be large even though the ruling angle barely changes. This is why (1) uses the ruling angle directly.

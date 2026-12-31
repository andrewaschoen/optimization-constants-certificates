# Two nonnested walls

## 2. Extra payment on central levels

For a good x cut and no perpendicular good y cut put \(t_y=2+\epsilon\). Let v be a nonnegative length of levels inside the y band \((N,M)=(P_*-1,Z_*+1)\) with at least six crossings almost everywhere, and put \(\eta=\epsilon-v\ge0\). Such levels are supplied by [three rays](three-rays.md) on the projection of the open unit-disk intersection. Retain the notation of [overlap return](overlap-return.md) §§1–2,8 and [mixed return](mixed-return.md).

The bounds (2), (4)–(7) of overlap return are valid with \(\eta\) in place of \(\epsilon\), as is the alternation exclusion when \(2d>1+\eta\). They only charge extra crossings outside \((N,M)\). The four-station bound (3) also improves to
\[
              j=H-F\le 1-d+\eta/2.                              \tag{1}
\]
In fact the cyclic four values used to derive it count at most four hits of each generic level on their linearly interpolated polygon. The actual y variation contains at least that payment plus two more over all v special levels. The single-cut bound \(H'-F'\le\epsilon\) in mixed return §1 is retained with its original \(\epsilon\), since that proof uses six hits in the central band.

## 3. Two nonnested walls

For any such slab the following holds, including disjoint ranges.
\[
                       d\le .5+\epsilon-v/2 .                   \tag{2}
\]
In the disjoint case use \(2+\epsilon\ge1+2d\) to get \(d\le .5+\epsilon/2\). In the overlap case suppose (2) fails. Write
\[
       r=1-d+\eta,\qquad r+\epsilon<d,\qquad 2r<1 .
\]
In particular \(2d>1+\eta\). We can assume \(\eta<.5\), since otherwise (2) is automatic. By (1) we have \(j\le r\). To justify the two separate budgets below, we need \(j<2(1-d)\), or can arrange this by the following coarea test. The simpler bound \(3d\le2+\epsilon\) suffices when \(v\le.25\), the only range needed for a fixed conservative radial payment. In this range a violation forces
\[
 \epsilon<.25+.75v,\qquad d<.75+.25v,\qquad
 \eta<.25-.25v,\qquad 1-d>\eta/2 .
\]
For larger v one can use the same proof if \(v<1\), since \((1-v)/4>(1-v)/8\). If \(v\ge1\), then \(\epsilon\ge v\) makes (2) automatic. Thus (1) gives the desired strict separation throughout.

As in overlap return §8.1 set \(N_0=H+d-1,\ M_0=F+1-d\), so \(N_0\le N<M\le M_0\) if the central band is nonempty. In any case \(N_0<M_0\). The extra half-counts on the tails below \(N_0\), above \(M_0\) have masses \(\eta_-,\eta_+\) with sum at most \(\eta\). Hence \(r_\pm=1-d+\eta_\pm\) satisfy
\[
                 r_-+r_++\eta\le2(1-d)+2\eta=2r<1.
\]
Now use the two-wall proof in [mixed return §2](mixed-return.md). The following checks specify where to keep the larger budget.

* At the last point of the closing interval the enlarged one-cut comparison remains \(R\ge H-\epsilon>F+r-d\), using \(r+\epsilon<d\). This is the one place where the full budget is necessary. In particular one can choose \(e(w)\) in \((F+r-d,\min(F,H-\epsilon))\) for the tilted case.
* On the common interval all estimates (4)–(7) of overlap return hold with \(\eta\) or their individual tail budgets. In particular \(X\ge H-r_-\), \(Y\le F+r-d\). As before \(p<s_H\) or \(s_H\le p\le q\le s_F\) cannot give a reversed pair, since \(d>r+\eta\). For \(q>s_F\) the common interval \([q,1]\) has \(A\ge H-r_--\eta_-\) and \(B\le F+r_+\). Its gap is less than one by the budget sum, so its horizontal sign is the terminal one. The endpoint comparison for the concavity test is strict at zero by \(F+r-X\le2r<1\), and at w by the choice of \(e(w)\).
* The ordered last and first marks, intervening crease, and closing-segment test are now exactly those in mixed return. They use the strict inequalities just checked and impose no further budget.

This proves (2). Unlike the single-wall test, the last station outside the common interval can use the central mixed cost and is why (2) retains half of v in comparison with the threshold \(.5+\eta\).

## 4. Pointwise use

If v is in \([0,1)\), the lower bound from (2) and \(3d\le2+\epsilon\), or its disjoint-range counterpart, is
\[
 w+\epsilon\ \ge\ \min\left\{
      v+\sqrt{1-(.5+.5v)^2},\
      .25+.75v+\sqrt{1-(.75+.25v)^2},\
      1\right\}.
\]
Indeed the two upper bounds on d exchange order at \(\epsilon=.25+.75v\). On either side the corresponding square-root lower bound on \(w+\epsilon\) is concave. For \(\epsilon\ge1\) the last entry is immediate. In the nonnested case add \(W_x+v_x\) to \(w\) for the x variation by the opposite-side selection of [radial floor](radial-floor.md), retaining the full directional width \(W_x\).

## 5. Independent checks of the 3.27 and 3.29 assemblies

[One-wall rays §§1–5](one-wall-rays.md) passes. In §3 for a middle reversed pair both budget debits can occur in the bound for the gap. At p itself only the lower debit is necessary since the upper height is already at most the test h, and at q only the upper debit is needed. Thus the two separate tests against (6) are valid. In §4 the large-\(\epsilon\) concave test has endpoint values \(.5+\sqrt{11}/6\) and 1. In §5 the four cyclic marks have successive differences of absolute magnitude at least \(j+d,\ j+2d,\ j+d,\ j\), respectively. Each of their four interpolation segments meets an ordinary level at most once. Whenever there are six physical crossings, two are therefore available beyond this interpolation pointwise. This recovers \(j\le1-d+\tau/2\) with no upper bound on \(\epsilon\). At \(\tau=.366,.767\) the last scalar comparison is respectively above .884 and .914.

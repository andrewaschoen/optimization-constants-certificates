# Tilted levels when the perpendicular direction has no good cut

**Current strongest bound is \(t_x+t_y\ge3.822\) in §8. Read §§1, 2, 5, 8 for that proof.** Sections 3, 4, 6 and 7 record earlier, weaker versions.

**Proposed strict-model bound.** For any orthogonal pair of axes on a knotted width-one folded Möbius ribbon with an embedded lift and disjoint closed projected actual creases,
\[
                            t_x+t_y\ge3.772.                        \tag{1}
\]
Here the t's are half the variations of the coordinates on the single physical boundary K. The new input is a restriction on repeated excursions when horizontal two-crossing cuts of depths below one are absent. It permits the two level lines to tilt toward one another near the opposite edge in the one-wall argument. The two-wall argument uses parallel lines.

Use [the exclusion of perpendicular good cuts](rectangle-tilt.md), the generic slab choice in [thin slab, §§1–2](../slab/thin-slab.md), the overlapping theorem in [two planes](../slab/two-planes.md) and the disjoint-range estimate in [wall extension, §§1–3](wall-extension.md). The sharper §6 of the last note is unnecessary here. The proof below uses the same strip sections and straightening as two planes, §§4–6.

## 1. Coarea and order

Suppose a good vertical cut exists and no good horizontal cut exists. Write
\[
        t_y=2+\epsilon,\qquad P_*=\max_K y,\quad Z_*=\min_K y,\quad
        N=P_*-1,\quad M=Z_*+1 .
\]
For almost every level in the range the boundary has at least two crossings, and for almost every level in the interval \((N,M)\) at least four. Indeed the latter interval, if nonempty, consists of levels of both depths below one, and the width of K in any direction is at least one by Möbius reversal. Thus \(\epsilon\ge0\), also when \(P_*-Z_*\ge2\). If there are four or more crossings on an interval below N or above M then its length is at most \(\epsilon\). In particular if four boundary points in cyclic order have alternating low and high heights, with the two lower heights at most l and the two higher heights at least b, then
\[
                     l\ge\min(b,N)-\epsilon,\qquad
                     b\le\max(l,M)+\epsilon.                     \tag{2}
\]
This follows by charging the extra crossings on \((l,b)\) outside \((N,M)\). The inequalities are automatic for \(l\ge b\).

Take a slab \(0\le x\le w<1\) from one cut or two opposite cuts with active interval I. Use A and B for the lower and upper heights on I, writing \(a(s),b(s)\) for their respective x coordinates. Thus
\[
  B-A\ge\sqrt{1-(b-a)^2}\ge d=\sqrt{1-w^2},\qquad
  H=\max_I A,\quad F=\min_I B,\quad r=1-d+\epsilon.
\]
Assume the ranges overlap, so \(H\ge F\). We will only use parameters with \(2d>1+\epsilon\). In a one-wall slab (including nested cuts) orient I from a lower terminal X on the wall \(x=0\) to an upper terminal Y on that same wall. As in two planes §2, there are stations \(i<j\) with \(A(i)\ge B(j)\). Otherwise a strictly increasing section between the two paths would close on the wall to give an unknot.

For a level z between those values, there cannot be three ordered stations of the types
\[
         A\ge z,\quad B\le z,\quad A\ge z
\]
or the reversed inequalities with A and B exchanged. In the displayed case B has two peaks at least \(z+d\) separated by a valley at most z. The complementary boundary arc includes the middle A height at most \(z-d\). Thus \(M\le z-d+1\), and (2) gives \(z+d\le z-d+1+\epsilon\), impossible. The reversed case follows by reflecting y. Consequently a maximum station \(s_H\) for A precedes a minimum station \(s_F\) for B. Indeed otherwise the ordered pair \(i,j\) together with these extrema gives one of the prohibited triples.

For two nonnested cuts reflect y to make both terminal events on A and orient I so \(s_H<s_F\), reflecting x so that the initial contact X is at \(x=0\) and the final contact Y at \(x=w\). This choice is always possible because actual extrema of A and B with overlapping ranges cannot occur at the same station. In both cases
\[
                          0\le H-F\le 1-d+\epsilon/2\le r.         \tag{3}
\]
Indeed \(A(s_H),A(s_F),B(s_H),B(s_F)\) occur in that cyclic order on K and have values \(H,\le F-d,\ge H+d,F\). Their variation alone gives \(t_y\ge2d+2(H-F)\).

## 2. The two excursion restrictions

Suppose \(p\le q\le s_F\). Apply (2) to the cyclic points \(A(p),A(q),A(s_F),B(s_H)\). Since \(N\ge H+d-1\) this gives
\[
         \max(A(p),F-d)\ \ge\ \min(A(q),H+d-1)-\epsilon.         \tag{4}
\]
Whenever \(s_H\le p\le q\), use \(B(s_H),B(p),B(q),A(s_F)\) to get
\[
         \min(B(q),H+d)\ \le\ \max(B(p),F+1-d)+\epsilon.         \tag{5}
\]
These hold for coincident stations by their weak form. The point \(A(s_F)\) in (4) can also be placed **before** p if \(s_F\le p\le q\), with the appropriate high point between the two lows. Explicitly, for \(s_F\le q\le m\le1\), the cyclic list \(A(s_F),A(q),A(m),B(s_H)\) gives
\[
         \max(A(m),F-d)\ge\min(A(q),H+d-1)-\epsilon.              \tag{6}
\]
In particular by (4) with \(q=s_H\) and (5) with \(p=s_F\),
\[
       A(s)\ge H-r\quad(s\le s_H),\qquad
       B(s)\le F+r\quad(s\ge s_F),                               \tag{7}
\]
using \(d>r\). Thus \(X\ge H-r\) in both cases. In the one-wall case \(Y\le F+r\). In the two-wall case \(Y\le F+r-d\).

Here and below the intervals in station order have been parametrized by \([0,1]\). The restrictions record the heights of individual rim points. They do not require monotonic motion along either rim.

## 3. One-wall test

For any \(0<\delta<1\) the following conditions suffice for a contradiction.
\[
 \begin{split}
   & 2r<1,\qquad d>\tfrac32r+\epsilon,\qquad
   D:=\sqrt{1-\delta^2}>2r+2\epsilon,\\
   & d+\lambda\delta>2r+\epsilon,\qquad
             z=r/2,\qquad \lambda=z/w .                         \tag{8}
 \end{split}
\]
Use the lines
\[
 \begin{split}
       h(x)=C-\lambda x,\quad & C=\max(Y,H+z),\\
       e(x)=E+\lambda x,\quad & E=\min(X,F-z).
 \end{split}
\]
Everywhere on I we have \(A\le H\le h\), \(B\ge F\ge e\). Also \(h\ge e\) on the slab. Put \(C'=\max(C,F+1-d)\), \(E'=\min(E,H+d-1)\). The following bounds will be used:
\[
 \begin{split}
                 &C'\le\max(F+r,H+z)\le H+r,\qquad
                  E'\ge\min(H-r,F-z)\ge F-r,\\
                 &C'-E'\le\max(2r-(H-F),r+z,H-F+2z)\le2r.        \tag{9}
 \end{split}
\]
They follow from (3), (7) and \(z=r/2\).

We claim every station with \(A\ge e(a)\) precedes every station with \(B\le h(b)\). Suppose instead
\[
                 p\le q,\quad B(p)\le C-\lambda b(p),\qquad
                               A(q)\ge E+\lambda a(q).           \tag{10}
\]
There are three cases.

* If \(p<s_H\), (7) bounds A below by \(H-r\) up to p. For every \(m\le p\), apply (2) to the B peaks at m and \(s_H\), with valleys at p and \(A(s_F)\). Thus \(B(m)\le C'+\epsilon\), since \(H+d>C'+\epsilon\). If \(b(p)\ge\delta\), then
\[
            d+\lambda\delta\le C-H+r\le2r,
\]
a contradiction. Otherwise the continuous difference \(b-a\) is positive at the initial station and at most \(\delta\) at p. Somewhere up to p it has absolute value at most \(\delta\). There the gap is at least D, but it is at most \(2r+\epsilon\).
* If \(q>s_F\), (7) bounds B above by \(F+r\) from q onward. By (6), A is at least \(E'-\epsilon\) there, since \(F-d<E'-\epsilon\). If \(a(q)\ge\delta\), then \(d+\lambda\delta\le F+r-E\le2r\). Otherwise \(b-a\ge-\delta\) at q, and is negative at the final station where B is on the wall. This again gives a gap at least D, impossible.
* Otherwise \(s_H\le p\le q\le s_F\). By (4) on \([p,q]\) with last station q, A is at least \(E'-\epsilon\), and by (5) with first station p, B is at most \(C'+\epsilon\). If \(b(p)\ge\delta\) or \(a(q)\ge\delta\), applying the corresponding bound at p or q in (10) yields \(d+\lambda\delta\le2r+\epsilon\), impossible. Otherwise \(b-a\le\delta\) at p and \(b-a\ge-\delta\) at q, giving a gap at least D somewhere between. This contradicts \(D>2r+2\epsilon\).

Let \(s_-\) be the last station with \(A\ge e(a)\), and \(s_+\) the first with \(B\le h(b)\). Both sets are nonempty by the two extrema, and we proved \(s_-<s_+\). At these two events there is equality with the respective line. If the two abscissae differ by \(\ell\), the vertical distance is at most \(2r-\lambda\ell\) by (9) and is nonnegative since \(C-E\ge2z\). The squared distance is at most
\[
                      \ell^2+(2r-\lambda\ell)^2<1.
\]
Indeed use convexity on \([0,w]\), \(2r<1\), and \(2r-\lambda w=\tfrac32r<d\). The two points are on opposite material rims. A single flat panel would keep them at least one apart, so there is an actual crease strictly between these stations.

## 4. Two-wall test

Take nonnested opposite cuts and use their long depths \(a_*,b_*<1\), so that on the two exterior arms throughout which just one endpoint has left the slab the absolute horizontal separation is at most \(\max(a_*,b_*)\). Suppose
\[
 \begin{split}
         &2r<1,\qquad D=\sqrt{1-\delta^2}>2r+2\epsilon,\\
         &\lambda>0,\quad \lambda\delta>3r-1,\qquad
              d>r+\lambda w+\epsilon,\qquad
              \max(a_*,b_*)\sqrt{1+\lambda^2}<1.                \tag{11}
 \end{split}
\]
Write \(z=\lambda w\). If \(X>F+r-d\), use the horizontal lines \(h=H,\ e=\min(F,X)\). Otherwise use
\[
                         h(x)=H+\lambda x,\quad e(x)=X+\lambda x .
\]
In the latter case \(w>\delta\) if \(D>d\). More generally we only need \(z>2r-d\). This follows directly from (11) for \(w\ge\delta\) since \(3r-1=2r-d+\epsilon\). If \(w<\delta\), then \(d>D>2r\), making the latter case impossible by \(X\ge H-r\). In the tilted case
\[
              Y\le F+r-d< X+z<F,\qquad X<F .
\]
Here the first strict inequality uses \(X\ge H-r\), and the second uses \(d>r+z\). Thus in either case the final wall contact is strictly below e, A is everywhere at most h, B at least e, and \(H-e(0)\le r\).

Again suppose \(p\le q\) with \(B(p)\le h(b(p)),\ A(q)\ge e(a(q))\). If \(p<s_H\), (7) gives \(B(p)\ge H-r+d>H+z\), impossible. If \(s_H\le p\le q\le s_F\), (4) gives \(A(p)\ge H-r-\epsilon\), since \(e(a(q))\ge H-r\) and \(F-d<H-r-\epsilon\). Hence \(B(p)\ge H-r-\epsilon+d>H+z\), again impossible.

If \(q>s_F\), (7) gives \(A(q)\le F+r-d\), already impossible in the horizontal case. In the tilted case \(X+\lambda a(q)\le F+r-d\), so \(\lambda a(q)\le2r-d\). Thus \(a(q)<\delta\). On \([q,1]\), (6) gives \(A\ge H-r-\epsilon\), and (7) gives \(B\le F+r\). At q the horizontal difference \(b-a\) is at least \(-\delta\), and at the final station it is negative since A reaches the right wall. Some gap is at least D, impossible.

As before, there is an actual crease between the last \(A\ge e(a)\) and the first \(B\le h(b)\). The two marked positions have absolute vertical difference at most \(r+z<d\). In the complementary base interval D of [slab creases, §1](slab-creases.md), take a closing ruling parallel to both lines. Such a ruling exists by Möbius reversal applied to the transverse difference in \(y-\lambda x\), or just y in the horizontal case. It cannot occur in I or its two exterior arms by the final strict bound in (11), since the horizontal span there is at most \(\max(a_*,b_*)\). Its portion between the walls is the closing segment.

## 5. Straightening the two tilted levels

This section finishes both tests. Use the actual crease c just obtained between \(s_-,s_+\). Raise h and lower e by sufficiently small positive constants, retaining the strict inequalities \(B>h\) on the initial interval through c and \(A<e\) from c onward, which held before the perturbation by the definitions of the two stations. Also retain \(h(0)-X<1\) by (8)–(9) or (11). In the two-wall case avoid the closing line for both parallel levels and keep \(Y<e(w)\). Now \(A<h,\ B>e\) on I and \(h>e\) throughout the closed slab.

Follow the section in the vertical plane over h up to c, descend along c to the plane over e, and follow that section on the rest of I. At the final end use the terminal ruling to join the section to Y. In the one-wall case this last connector lies above e and below h except at its attachment on e, because \(e(0)<Y<h(0)\). In the two-wall case the connector lies below e.

At the initial end extend the h section backwards onto the first exterior panel, exactly as in [two planes §5](../slab/two-planes.md). For completeness, in that panel the rim lines have equations
\[
                  y=X+mx,\qquad y=X+\sqrt{1+m^2}+mx.
\]
Both rims initially move to decreasing x going backward, and B remains on the positive side until at least the first exterior crease U. This crease must occur before A returns to the wall in the one-wall case, or before B reaches the opposite wall in the two-wall case. Write \(\mu\) for the slope of h, possibly negative. If \(m-\mu\ge0\), then on this extension B has \(y-\mu x\ge X+1>h(0)\). Otherwise that coordinate only increases going backward, so B stays above h as well. The ruling's point on the wall has height at least X since the panel is between the two rim lines. Stop at the first meeting of the section with the wall, or on U with a connector along U from the h section to the wall. The latter connector stays strictly above e, by its two endpoints. In particular the connectors on U and c, if both present, are disjoint in projection because they lie on distinct actual creases.

Use the wall arc in the one-wall case, or both wall arcs and the parallel closing ruling in the two-wall case, to complete the core. The station labels run once around the strip in order, with pauses on rulings, hence this is a section up to small adjustments in material collars. The wall arcs can be straightened in their planes relative to attachments because every other strand is in the open slab except at those attachments. Next straighten the arcs on h and e in their vertical planes. Within the open slab these planes are free of competitors except at the prescribed ends. In the one-wall case one can enlarge the unused far boundary slightly, retaining strict separation of h and e. Projected coincident endpoints can be separated slightly within the respective plane, tapering the changes on incident segments and preserving all unrelated strict separations, as in [two planes §6](../slab/two-planes.md). These are isotopies of embedded arcs in planes without other interior strands.

In the one-wall case the only possible crossings involve the final straight connector with either U or c. In the two-wall case crossings can involve only the parallel closing ruling, meeting at most U and c if between the levels, or just the final connector if below both. Small generic perturbations preserve these separations. Thus the diagram has at most two crossings and the knot is trivial, a contradiction.

## 6. Numerical assembly

Suppose \(t_x\le t_y\) and \(t_x+t_y<3.772\). Then \(t_x<2\) and generic good x cuts exist by the coarea selection in [moving cuts, §4](../slab/moving-cuts.md). The perpendicular theorem excludes all good y cuts, so write \(u=t_x-1,\ \epsilon=t_y-2\ge0\), with \(u+\epsilon<.772\). For a limiting slab of width at most u, two planes and wall extension give
\[
             t_x+t_y\ge1+u+3\sqrt{1-u^2}.
\]
The right side exceeds 3.772 on \([0,.73]\) by concavity and its endpoint values. Thus \(.73<u<.772\). Choose \(v>u\) arbitrarily close with \(v+\epsilon<.772\). The slab selection gives either one cut of long depth at most v, or two opposite cuts whose long depths have sum at most \(1+v\), with gap \(w\le v\). In the latter alternative use either cut alone if one of the depths is at most \(v+.013\). If both are larger than this, both are below .987. A nested pair is a one-wall case with the original common gap w as width.

All slabs to be used have \(w\le .785\), hence \(d>.619\), while \(\epsilon<.042\). The nonoverlap alternative contradicts \(t_y<2.042\) already by [wall extension §§1–3](wall-extension.md), since \(1+2d>2.238\). We are therefore in the overlapping setting of §1.

**One wall.** Here \(w\le v+.013\). To bound r and \(r+\epsilon\), substitute \(w=v+.013,\ \epsilon=.772-v\). The resulting r is increasing and \(r+\epsilon\) decreasing on the entire interval in v, since \(1<(v+.013)/\sqrt{1-(v+.013)^2}<2\). The following rational bounds use the lower estimates \(\sqrt{1-.743^2}>.669,\ \sqrt{1-.763^2}>.646,\ \sqrt{1-.785^2}>.619\).
\[
 \begin{array}{c|c|c|c|c}
       v & w\text{ at most} & r\text{ below} & 2r+2\epsilon\text{ below} & \delta\\ \hline
       [.73,.75] & .763 & .376 & .830 & .55\\
       [.75,.772]& .785 & .381 & .796 & .60
 \end{array}
\]
In each row \(D>2r+2\epsilon\). Since \(d=1+\epsilon-r\), the other nontrivial tests in (8) reduce to
\[
                       2.5r<1,\qquad (3-\delta/(2w))r<1 .
\]
Both follow by the displayed upper bounds in each row, using the fact that a negative factor in the second test makes it automatic. Thus §3 applies.

**Two nonnested walls.** Here \(w\le v\), both long depths are below .987 and we use \(\delta=.59,\ \lambda=.16\). Substitute \(w=v,\ \epsilon=.772-v\) as before. The same derivative tests using \(\sqrt{1-.73^2}>.683,\ \sqrt{1-.772^2}>.6355\) give \(r<.3645,\ 2r+2\epsilon<.802\). Now
\[
 \sqrt{1-.59^2}>.807,\quad
 .16\cdot.59=.0944>.0935>3r-1,\quad
 2r+.16\cdot.772<1,\quad .987^2(1+.16^2)<1 .
\]
These are the conditions in (11), so §4 applies. The contradiction in both alternatives proves (1).

The proof is stated for disjoint closed projected creases and a strict embedded lift. Extension to a relaxed contact convention would require a separate check of the straightening and tilted levels under the appropriate wall perturbations.

## 7. Stronger test by retaining the sign of the transverse difference

**This section supersedes (1). The new floor is**
\[
                       \boxed{t_x+t_y\ge3.8.}                     \tag{12}
\]
For review use §§1, 2 and 5 above, and the proof below. It does not need the estimates in §§3, 4 or 6. Use the same hypotheses and \(H,F,d,r,\epsilon\) as before and put \(j=H-F\), with \(0\le j\le r\). The common assumption for both improved tests is
\[
           d>\tfrac12+2\epsilon,\quad\text{so}\quad
                 2r+2\epsilon<1,\qquad d>r+\epsilon.              \tag{13}
\]
The improvement comes from intervals where the vertical gap stays below one. There \(b-a\) has a fixed nonzero sign, so a single endpoint abscissa controls the full horizontal span of the corresponding ruling.

### 7.1. One wall

Condition (13) alone gives a contradiction. Take
\[
     \lambda=(r-j)/w,\qquad
     h(x)=F+r-\lambda x,\qquad e(x)=H-r+\lambda x,\qquad
     Q=2r-j .
\]
Thus \(h(0)\ge Y,\ e(0)\le X,\ h(w)=H,\ e(w)=F\). The two lines are correctly ordered throughout the slab. The concavity inequality
\[
             \sqrt{1-l^2}+\lambda l> Q+\epsilon
                              \qquad(0\le l\le w)                \tag{14}
\]
holds because the endpoint values are \(1\) and \(d+r-j\), and (13) handles both.

Suppose \(p\le q\) with \(B(p)\le h(b(p))\), \(A(q)\ge e(a(q))\).

* If \(p<s_H\), (7) gives \(A\ge H-r\) on \([0,p]\). For \(m\le p\), use (2) with the B peaks at m and \(s_H\), and the low points at p and \(A(s_F)\). It gives
\[
                \min(B(m),H+d)\le F+r+\epsilon,
\]
since \(B(p)\le F+r\) and \(M\le F+1-d\). Thus \(B(m)\le F+r+\epsilon\) by (13). The gap is at most \(Q+\epsilon<1\) throughout \([0,p]\), so \(b-a\) stays positive as at the initial wall. At p the span is at most \(b(p)\). Consequently
\[
           \sqrt{1-b(p)^2}+\lambda b(p)
                       \le B(p)-A(p)+\lambda b(p)\le Q ,
\]
contrary to (14).
* If \(q>s_F\), then \(B\le F+r\) on \([q,1]\) by (7), and \(A\ge H-r-\epsilon\) there by (6) and \(F-d<H-r-\epsilon\). The gap is below one and \(b-a\) stays negative as at the final wall. At q the span is at most \(a(q)\), giving the same contradiction to (14) using \(l=a(q)\).
* In the remaining case \(s_H\le p\le q\le s_F\), use (4) and (5) to obtain \(A\ge H-r-\epsilon,\ B\le F+r+\epsilon\) throughout \([p,q]\). The gap is at most \(Q+2\epsilon<1\). A positive sign of \(b-a\) bounds the span at p by \(b(p)\), giving the left side of (14) at most \(Q+\epsilon\) there. A negative sign bounds the span at q by \(a(q)\), with the same contradiction there.

It follows that the last station with \(A\ge e(a)\) strictly precedes the first with \(B\le h(b)\). Both sets are nonempty by the extrema and both inequalities are equalities at these stations. If their marked abscissae differ by l, the vertical difference is nonnegative and at most \(Q-\lambda l\). By (14) their distance is strictly less than one, forcing an intervening actual crease since they lie on opposite rims. The initial extension in §5 applies because \(h(0)-X\le Q<1\). The two tilted sections and the one-wall closing give the contradiction of §5.

### 7.2. Two nonnested walls

In addition to (13), suppose that for some \(\lambda>0\) the following hold, with \(a_*,b_*\) the long depths of the two cuts:
\[
      \max(a_*,b_*)\sqrt{1+\lambda^2}<1,\qquad
              2r-d<z=\lambda w<d-r-\epsilon.                     \tag{15}
\]
If \(X>F+r-d\), take \(h=H,\ e=\min(F,X)\). Otherwise take \(h(x)=H+\lambda x,\ e(x)=X+\lambda x\). In the tilted case
\[
             Y\le F+r-d<X+z<F
\]
by (7), \(X\ge H-r\), (15) and \(X\le F+r-d\). In either case \(Y<e(w),\ e(0)\ge H-r,\ h\ge H,\ e\le F\), and \(h\ge e\) throughout.

Suppose again that \(p\le q\) with \(B(p)\le h(b(p)),\ A(q)\ge e(a(q))\). If \(p<s_H\) then \(B(p)\ge H-r+d>H+z\) by (7). If \(s_H\le p\le q\le s_F\), then (4) gives \(A(p)\ge H-r-\epsilon\), hence \(B(p)>H+z\) by (15). Both are impossible. In the remaining case \(q>s_F\), (7) gives \(A(q)\le F+r-d\), already impossible for horizontal lines. For the tilted lines, (6) and (7) give \(A\ge H-r-\epsilon,\ B\le F+r\) on \([q,1]\). The gap is below one by (13), so \(b-a\) keeps the negative sign of the final station where A reaches \(x=w\). At q,
\[
           \sqrt{1-a(q)^2}+\lambda a(q)
               \le B(q)-A(q)+\lambda a(q)\le F+r-X\le 2r.
\]
This is impossible by concavity, as the endpoint values of \(\sqrt{1-l^2}+\lambda l\) are \(1\) and \(d+z\), both strictly greater than \(2r\).

The marked positions at the last \(A\ge e(a)\) and the first \(B\le h(b)\) have absolute vertical difference at most \(r+z<d\), so again there is an intervening actual crease. The parallel closing ruling exists in the complementary cross-slab interval by Möbius reversal of the transverse difference in \(y-\lambda x\), or y for horizontal levels. Indeed on I and its two exterior arms the absolute horizontal difference of the ends is at most \(\max(a_*,b_*)\), so (15) prevents this difference in the tilted coordinate from vanishing there. Apply §5 with \(h(0)-X\le r<1\) to get the contradiction.

### 7.3. Scalar calculation for (12)

Suppose \(t_x\le t_y,\ t_x+t_y<3.8\). Again \(t_x<2\) so good x cuts exist, no perpendicular good cuts exist, and \(u=t_x-1,\ \epsilon=t_y-2\) satisfy \(u+\epsilon<.8,\ \epsilon\ge0\). The two-planes and nonoverlap bounds on limiting slabs give
\[
                 t_x+t_y\ge1+u+3\sqrt{1-u^2}.
\]
The right side exceeds 3.8 for \(0\le u\le .72\) by concavity, with \(\sqrt{1-.72^2}>.6939\). Thus \(.72<u<.8\). Choose \(u<v<.8-\epsilon\), and select a one-wall slab of width at most v or opposite cuts with sum of long depths at most \(1+v\) and gap at most v, by thin slab. If either of those opposite cuts has long depth at most \(v+.03\), use that cut alone. Otherwise both long depths are strictly below .97. For a nested pair take the larger short arc with the original slab gap as width.

All the selected widths satisfy \(w\le v+.03\). Thus (13) holds, since
\[
                \sqrt{1-(v+.03)^2}>\tfrac12+2(.8-v)
                         \qquad (.72\le v\le .8)
\]
by concavity, using \(\sqrt{1-.75^2}>.66\) and \(\sqrt{1-.83^2}>.5\). Nonoverlap is impossible by wall extension §§1–3, since \(1+2d>2+\epsilon\). Therefore §7.1 excludes the one-wall and nested cases.

For two nonnested cuts take \(\lambda=1/4\). Then \(.97^2(1+1/16)<1\). Also \(w\le v\) and
\[
                 2+2\epsilon-3d < w/4 < 2d-1-2\epsilon .         \tag{16}
\]
For the first inequality, maximize \(2+2(.8-v)-3\sqrt{1-w^2}-w/4\) at either \(w=0\) or \(w=v\) by convexity in w. The value at zero is negative. The value at \(w=v\) is convex in v, negative at .72 and zero at .8. For the second inequality use \(w\le v\) and strict concavity of \(2\sqrt{1-v^2}-1-2(.8-v)-v/4\), positive at .72 and zero at .8. Since \(2r-d=2+2\epsilon-3d\) and \(d-r-\epsilon=2d-1-2\epsilon\), (16) gives (15). The contradiction of §7.2 proves (12).

By the orthogonal envelope, there is a pair with sum at least four. Using (12) for the rest and splitting at .318 gives
\[
              L\ge 4\sin(.318)+3.8(\pi/4-.318)>3.02667 .
\]
For the final inequality it suffices to use \(\sin(.318)>.318-.318^3/6\) and \(\pi/4>.7853981\). This is a strict-model statement.

## 8. Separating the two excursion costs and choosing the closing ruling by its ends

**Improved floor.** Under the same strict-model hypotheses,
\[
                        \boxed{t_x+t_y\ge3.822.}                  \tag{17}
\]
For this version use §§1, 2, 5 and the proof below. In §5 the two-wall closing segment need only miss both level lines throughout the closed slab. Its being parallel was used only to ensure that separation. The other material and projection arguments of §5 are unchanged.

### 8.1. Improved one-wall test

Suppose the ranges on I overlap and \(0\le\epsilon<.122\). I claim
\[
                            d\le\tfrac12+\epsilon.                \tag{18}
\]
Suppose otherwise. The earlier overlapping theorem gives \(3d\le2+\epsilon\), so \(d<.708\) and by (3) the difference \(j=H-F\) satisfies \(j\le1-d+\epsilon/2<2(1-d)\). Thus
\[
                   N_0=H+d-1<M_0=F+1-d .
\]
These levels satisfy \(N_0\le N,\ M_0\ge M\) with the notation in §1. Let \(\epsilon_-,\epsilon_+\) be the respective integrals of half the crossing multiplicity minus one on the parts of the boundary's height range strictly below \(N_0\), strictly above \(M_0\). They are nonnegative and \(\epsilon_-+\epsilon_+\le\epsilon\) by §1. In (2) one can use the two separate estimates
\[
             l\ge\min(b,N_0)-\epsilon_-,\qquad
             b\le\max(l,M_0)+\epsilon_+.
\]
In particular (4), (6) hold with \(\epsilon_-\), and (5) with \(\epsilon_+\). The two conclusions of (7) hold with \(1-d+\epsilon_-\) and \(1-d+\epsilon_+\), respectively, in place of r.

Set
\[
 \begin{split}
 R_-&=\max(j,1-d+\epsilon_-),\qquad R_+=\max(j,1-d+\epsilon_+),\\
 Q&=R_-+R_+-j,\qquad \lambda_\pm=(R_\pm-j)/w .
 \end{split}
\]
We have \(R_\pm\le r\), \(Q\le2(1-d)+\epsilon\). For the second inequality, if either maximum is attained by j, Q is the other maximum, and otherwise add the two budgets. Consequently
\[
                     Q+\epsilon<1,\qquad r+\epsilon<d .
\]
Use
\[
             h(x)=F+R_+-\lambda_+ x,\qquad
             e(x)=H-R_-+\lambda_- x .
\]
Thus \(h(0)\ge Y,\ e(0)\le X,\ h(w)=H,\ e(w)=F\). For either choice of sign,
\[
            \sqrt{1-l^2}+\lambda_\pm l>Q+\epsilon
                          \qquad (0\le l\le w),                  \tag{19}
\]
since the two endpoint values are \(1\) and \(d+R_\pm-j=Q+d-R_\mp\). Use concavity.

Suppose \(p\le q\) with \(B(p)\le h(b(p)), A(q)\ge e(a(q))\). We record the common interval bounds explicitly.

* If \(p<s_H\), then throughout \([0,p]\) we have \(A\ge H-R_-\) by the sharper (7). The high pair at any m in this interval and \(s_H\) with low points at p and \(A(s_F)\) gives \(B(m)\le F+R_++\epsilon_+\), since \(B(p)\le F+R_+\), \(M_0\le F+R_+\), and \(H+d>F+R_++\epsilon_+\).
* If \(q>s_F\), then throughout \([q,1]\) we have \(B\le F+R_+\) by the sharper (7) and \(A\ge H-R_--\epsilon_-\) by the sharper (6), since \(A(q)\ge H-R_-\), \(N_0\ge H-R_-\), and \(F-d<H-R_--\epsilon_-\).
* If \(s_H\le p\le q\le s_F\), then throughout \([p,q]\) we have \(A\ge H-R_--\epsilon_-\) and \(B\le F+R_++\epsilon_+\) by the sharper (4), (5).

On the applicable interval the gap is at most \(Q+\epsilon<1\), so \(b-a\) never changes sign or vanishes. In the first case it is positive, in the second negative. In the third case either is possible. A positive sign at p bounds the full span there by \(b(p)\) and gives
\[
          \sqrt{1-b(p)^2}+\lambda_+ b(p)
                 \le B(p)-A(p)+\lambda_+b(p)\le Q+\epsilon_- .
\]
A negative sign at q similarly gives
\[
          \sqrt{1-a(q)^2}+\lambda_- a(q)
                 \le B(q)-A(q)+\lambda_-a(q)\le Q+\epsilon_+ .
\]
Both contradict (19).

Thus the last \(A\ge e(a)\) precedes the first \(B\le h(b)\), and equality holds at both events as before. For marks differing in abscissa by l, their vertical separation is nonnegative and at most \(Q-\min(\lambda_+,\lambda_-)l\). By (19) their distance is below one. Hence there is an actual crease between them. Apply §5 with \(h(0)-X\le Q<1\) for a contradiction, proving (18).

### 8.2. Two-wall test using the last horizontal ruling

Take the nonnested two-wall setup of §§1–2. Suppose
\[
         2r+\epsilon<1,\qquad d>r+\epsilon,\qquad
                \sqrt{1-\alpha^2}>2r-d,                          \tag{20}
\]
where \(\alpha\) is the larger of the two long depths. These conditions suffice for a contradiction.

If \(X>F+r-d\), take \(h=H,\ e=\min(F,X)\), as in §7.2. Otherwise take \(h=H\) horizontal, \(e(0)=X\), and choose
\[
          F+r-d<e(w)<\min(F,H-r+\sqrt{1-\alpha^2}).
\]
This is possible by (20) and \(H\ge F\). Write \(\lambda=(e(w)-X)/w>0\). In either case \(H-r\le e(0)\le e(w)\le F\), \(e(0)\le X\), and \(Y\le F+r-d<e(w)\).

Suppose \(p\le q\) with \(B(p)\le H,\ A(q)\ge e(a(q))\). If \(p<s_H\), then \(B(p)\ge H-r+d>H\) by (7). If \(s_H\le p\le q\le s_F\), then \(A(p)\ge H-r-\epsilon\) by (4) and again \(B(p)>H\). If \(q>s_F\), then \(A(q)\le F+r-d\), already impossible with horizontal levels. In the tilted case (6), (7) give \(A\ge H-r-\epsilon,\ B\le F+r\) throughout \([q,1]\). The gap is below one, so \(b-a\) is negative as at the final station. Hence
\[
       \sqrt{1-a(q)^2}+\lambda a(q)
                       \le B(q)-A(q)+\lambda a(q)\le F+r-X .
\]
The left side as a function of \(a(q)\in[0,w]\) has endpoint values \(1\) and \(d+e(w)-X\), both strictly above \(F+r-X\) by (20) and the choice of \(e(w)\). Concavity gives the contradiction. Thus the usual last and first marks exist in strict order. The difference of heights is at most \(H-e(0)\le r<d\), forcing an intervening actual crease.

If e is horizontal take an ordinary horizontal closing segment on the complementary interval of cross-slab rulings, denoted here by \(\mathcal D\). Otherwise the following choice is needed. Orient \(\mathcal D\) in station order after I and its final exterior arm. Its last station has right contact at \(x=w\) on the **upper** endpoint of the initial exterior arm of the next traversal of I. Its other endpoint, on the initial exterior arm's lower rim, has abscissa strictly below zero. This is the Möbius exchange in [slab creases §1](slab-creases.md), after reflecting x so the initial wall is the left one.

That lower endpoint has height at least \(H-r\). Indeed the cyclic order of the physical boundary includes \(A(s_F),B(s_H)\), this lower point, and then \(A(s_H)\), so (2) applies exactly as for (7). At the last station of \(\mathcal D\) the two x coordinates differ by at most \(\alpha\), and hence the right wall contact has height at least \(H-r+\sqrt{1-\alpha^2}>e(w)\). Its height strictly exceeds the left contact's height.

Use §5 to raise h a little and lower e a little before making the final choice of closing segment. In the tilted case vary the two endpoint heights of e independently by arbitrarily small downward changes, retaining the strict inequalities at the chosen crease, \(Y<e(w)\), its positive slope, and \(e(w)<h\). Ensure that no ruling of \(\mathcal D\) has exactly this pair of wall heights. This generic choice is possible since on each flat panel the two wall heights are rational functions of one parameter, with nonzero denominator on \(\mathcal D\) because the horizontal span is at least w. Their joint image is a finite union of piecewise smooth arcs and points. Avoid the height of the last horizontal ruling for the three individual levels \(h,e(0),e(w)\) as well.

From the last horizontal ruling until the final station of \(\mathcal D\), the continuous wall heights \(\ell(s)\) at zero and \(R(s)\) at w satisfy \(\ell\le R\). If the horizontal ruling misses both levels, use it. Otherwise its height lies strictly between \(e(0)\) and \(e(w)\). At the final station \(R>e(w)\). Follow the two wall heights to their first exit from
\[
                         \ell\ge e(0),\qquad R\le e(w).
\]
At the exit both heights are below h, since \(\ell\le R\le e(w)<h\). They cannot reach both bounding equalities simultaneously by the generic choice of e. Arbitrarily close on the outside, both contacts are therefore strictly on the same side of e and still below h. Use that ruling to close the section. Its whole segment misses the two planes by linearity.

The remaining construction is §5 with \(h(0)-X<1\) after the small increase. The closing ruling misses both sections, and by its position can cross at most the initial and middle connectors, or only the final connector. This contradicts nontriviality.

### 8.3. Scalar assembly for (17)

Assume \(t_x\le t_y,\ t_x+t_y<3.822\), so \(u=t_x-1,\ \epsilon=t_y-2\) satisfy \(\epsilon\ge0,\ u+\epsilon<.822\). As before, \(t_x<2\) gives at least one good x cut, excluding perpendicular good cuts, and the prior slab bounds give \(t_x+t_y\ge1+u+3\sqrt{1-u^2}\). By concavity and the values at zero and .70, this requires \(.70<u<.822\). In particular \(\epsilon<.122\).

Choose \(u<v<.822-\epsilon\), and select slabs as in §7.3, now using a single cut whenever its depth is at most \(v+.044\). A pair with both depths greater than this has both depths below .956 since their sum is at most \(1+v\). For every selected width \(w\le v+.044\),
\[
           d\ge\sqrt{1-(v+.044)^2}>\tfrac12+(.822-v)
                                     >\tfrac12+\epsilon .
\]
Use concavity in v and the endpoint tests \(\sqrt{1-.744^2}>.622,\ \sqrt{1-.866^2}>.5\). Disjoint ranges contradict wall extension §§1–3, and the one-wall or nested case contradicts (18).

In the remaining two-wall case \(w\le v\), so \(d\ge\sqrt{1-v^2}>\tfrac12+1.5(.822-v)\) by concavity, using \(\sqrt{1-.70^2}>.714,\ \sqrt{1-.822^2}>.5694\). This gives the first two conditions of (20). For the last one,
\[
            2r-d\le 2+2(.822-v)-3\sqrt{1-v^2}
                         <.292<\sqrt{1-.956^2}.
\]
The middle expression is convex in v, so the stated bounds at .70 and .822 suffice. Thus §8.2 gives the final contradiction, proving (17).

The orthogonal envelope at this floor, split at .3, gives
\[
                  L\ge4\sin(.3)+3.822(\pi/4-.3)>3.03727 .
\]
For the numerical check use \(\sin(.3)>.2955202\) by the alternating series through degree seven and \(\pi/4>.7853981\).

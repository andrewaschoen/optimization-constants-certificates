# Subtract the six-crossing interval before the one-wall estimate

Use the strict Möbius assumptions and the [three-ray theorem](three-rays.md) in its proved length range. Let \(U\) be the open intersection of the unit disks centered on the rim and assume it is nonempty. Let \(v_x,v_y\) be its widths, or any smaller nonnegative numbers. Write \(t_x,t_y\) for the rim half-variations in generic perpendicular directions and \(W_x,W_y\) for the full rim widths. Then \(1\le W_i<2\). Every generic level in the projection of U gives six or more crossings, and is inside the central band of depths less than one.

**One-wall bound.** Suppose there is a good x cut and \(t_y=2+\epsilon<2.5\). For any one-wall slab of active width \(w<1\), including a nested pair, one has
\[
        \boxed{\quad d=\sqrt{1-w^2}\le\tfrac12+\epsilon-v_y .\quad}       \tag{1}
\]
If all good x cuts have one short-side orientation, this gives
\[
 t_x+t_y\ \ge\
       \min\{3+\sqrt3/2+v_x+v_y,\ 4+v_x\}.                         \tag{2}
\]
In (2) the hypothesis \(t_y<2.5\) is unnecessary. The same scalar conclusion holds if the limiting two-cut choice is attained along a sequence of nested pairs. For two nonnested walls, the last closing segment of [mixed return §2](mixed-return.md) needs its own analysis and is not used here.

## 1. The outside budget

Perpendicular exclusion implies there is no good y cut. Put \(P=\max_K y,\ Z=\min_K y,\ N=P-1,\ M=Z+1\) for the projected rim K. Then \(N<M\), and the baseline multiplicity is two hits throughout the full range and two additional hits on \((N,M)\). This costs exactly two in half-variation. The interval projected from U already consumes at least \(v_y\) above that baseline, wholly inside \((N,M)\). Therefore, with \(m(z)\) the multiplicity of a level z, the two quantities
\[
 \delta_-=\int_Z^N (m(z)/2-1)\,dz,\qquad
 \delta_+=\int_M^P (m(z)/2-1)\,dz
\]
are nonnegative and satisfy
\[
           \delta_-+\delta_+\le\tau:=\epsilon-v_y .
\]
For any alternating cyclic quadruple of rim points with both lows at most l and both highs at least b,
\[
    l\ge\min(b,N)-\delta_-,\qquad b\le\max(l,M)+\delta_+.           \tag{3}
\]
Indeed between the two levels at least four hits are necessary. Only this outside budget is needed for excursion control. The full mixed-height estimate below uses \(\epsilon\) separately, without adding the losses.

## 2. Active-interval inequalities

Use [overlap return §§1–2 and 8.1](overlap-return.md), taking the larger short interval for nested cuts. On its complementary active interval I, normalized to \([0,1]\), both endpoints stay in the chosen slab \(0\le x\le w\). Let A and B denote the lower and upper heights, a and b their x coordinates, \(H=\max_I A,\ F=\min_I B,\ X=A(0),\ Y=B(1)\), with \(a(0)=b(1)=0\). Then \(B-A\ge d\). The single-cut hull or increasing-section test gives \(A(i)\ge B(j')\) for some \(i<j'\), so \(H\ge F\). By [mixed return §1](mixed-return.md) on that single cut,
\[
                    0\le j=H-F\le\epsilon<.5.                    \tag{4}
\]
This applies for nested cuts as well, since I is exactly the active interval of the larger short arc.

Suppose \(d>.5+\tau\). Formula (3) excludes three stations in order with \(A\ge z,\ B\le z,\ A\ge z\), for any z. The two high B values are at least \(z+d\), with an intervening low at most z and a complementary low at most \(z-d\) on A. Thus \(M\le z-d+1\) and \(z+d\le z-d+1+\delta_+\), impossible. Reflection gives the other alternation. Taking z between the ordered witness heights gives \(s_H<s_F\) for the extremizing stations. Put
\[
  R_-=\max(j,1-d+\delta_-),\quad R_+=\max(j,1-d+\delta_+),\qquad
  Q=R_-+R_+-j .
\]
By (4), the assumption on d and \(\tau<.5\),
\[
         R_\pm<.5,\qquad R_\pm+\tau<d,\qquad Q+\tau<1.           \tag{5}
\]
For the last comparison, if a maximum equals j then \(Q\) is the other maximum. Otherwise \(Q+\tau\le2(1-d)+2\tau<1\). No comparison of \(j\) with \(1-d\) is needed.

The inequalities (4) and (6) of overlap return hold with \(\delta_-\) instead of \(\epsilon\), and (5) there with \(\delta_+\), directly by (3) and \(N\ge H+d-1,\ M\le F+1-d\). Thus \(A\ge H-R_-\) up to \(s_H\), and \(B\le F+R_+\) from \(s_F\) onward. These estimates use \(d>1-d+\delta_\pm\).

## 3. Tilted levels

Take
\[
 \lambda_\pm=(R_\pm-j)/w,\qquad
 h(x)=F+R_+-\lambda_+x,\quad e(x)=H-R_-+\lambda_-x .
\]
Then \(h(0)\ge Y,\ e(0)\le X,\ h(w)=H,\ e(w)=F\). Concavity and (5) give
\[
    \sqrt{1-l^2}+\lambda_\pm l>Q+\tau\quad(0\le l\le w)             \tag{6}
\]
since the endpoint values are \(1,\ Q+d-R_\mp\).

Suppose \(p\le q\) with \(B(p)\le h(b(p)),\ A(q)\ge e(a(q))\). The same excursion estimates as in overlap return §8.1 now give the following bounds.

* For \(p<s_H\), on \([0,p]\) one has \(A\ge H-R_-\) and \(B\le F+R_++\delta_+\). For the latter use the B highs at the tested station and \(s_H\), the lows at p and \(A(s_F)\), and \(H+d>F+R_++\delta_+\).
* For \(q>s_F\), on \([q,1]\) one has \(B\le F+R_+\) and \(A\ge H-R_--\delta_-\) by the lower excursion test after \(s_F\). Here \(F-d<H-R_--\delta_-\).
* For \(s_H\le p\le q\le s_F\), on \([p,q]\) one has \(A\ge H-R_--\delta_-\) and \(B\le F+R_++\delta_+\) by the two interior excursion tests.

In the applicable interval the vertical gap is at most \(Q+\tau<1\), so \(b-a\) has constant strict sign. On the initial interval it is positive, on the final one negative. With positive sign use p, where the horizontal span is at most \(b(p)\), giving
\[
 \sqrt{1-b(p)^2}+\lambda_+b(p)
          \le B(p)-A(p)+\lambda_+b(p)\le Q+\delta_- .
\]
With negative sign use q and \(a(q)\) to obtain the analogous upper bound \(Q+\delta_+\). Both contradict (6).

It follows that the last \(A\ge e(a)\) precedes the first \(B\le h(b)\), with equality at both marks. Their vertical separation is nonnegative and at most \(Q-\min(\lambda_+,\lambda_-)l\) for horizontal separation l, so their distance is below one by (6). There is an actual crease strictly between them by the opposite-edge separation of any one panel. The one-wall construction in [overlap return §5](overlap-return.md) now applies, using \(h(0)-X\le Q<1\), the same strict interior inequalities on the two sides of the crease and the same endpoint conditions. Its contradiction proves (1).

## 4. Scalar form

As in [radial floor §2](radial-floor.md), \(t_x\ge2-G_x+v_x\), where \(G_x\) is the measure of good levels. Put \(u=t_x-1-v_x\). A limiting slab of the specified type has width at most \(1-G_x\le u\). If \(S=t_x+t_y<4+v_x\), then \(u+\epsilon<1\), so \(0\le u<1\) and \(\epsilon<1\). On taking limits the overlapping theorem gives
\[
                  3\sqrt{1-u^2}\le 2+\epsilon .
\]
For \(.5\le\epsilon\le1\) this would imply
\[
    u+\epsilon\ge \epsilon+\sqrt{1-((2+\epsilon)/3)^2}\ge1
\]
by concavity and the endpoint values. Thus \(\epsilon<.5\) and (1) applies. When \(0\le\tau\le(\sqrt3-1)/2\), the two endpoint values and concavity give
\[
          u+\tau\ge\sqrt{1-(.5+\tau)^2}+\tau\ge\sqrt3/2 .
\]
For larger \(\tau\) use \(u>\sqrt{11}/6\) from the overlapping theorem, giving the same conclusion. Since \(S=3+v_x+v_y+u+\tau\), this proves (2).

## 5. An unclipped version with the four-mark saving

With the observation in [radial two-wall §2](radial-two-wall.md), (1) holds **for every \(\epsilon\)**. In fact under \(d>.5+\tau\) the alternation argument still applies, so take the cyclic four rim marks \(A(s_H), A(s_F), B(s_H), B(s_F)\) of heights \(H,\le F-d,\ge H+d,F\). Their linear interpolation in rim order contributes at least \(2d+2j\) in half-variation and at most four crossings per level. The true rim has at least this many crossings at each generic level, and at least two extra over the projection of U. Thus \(2d+2j\le2+\tau\), i.e.
\[
                  j\le1-d+\tau/2 .
\]
This now replaces (4). Under the contradiction hypothesis \(\tau<.5\) and \(R_\pm\le1-d+\tau<.5\), so (5) and all remaining steps through (1) apply without a bound on \(\epsilon\).

For \(\boldsymbol{v_x\ge.1,\quad 0\le v_y\le.2}\) one consequently obtains
\[
                    t_x+t_y\ge3+\sqrt3/2+v_x+v_y .                \tag{7}
\]
Indeed the basic six-crossing bound \(t_x\ge W_x+2v_x\) gives \(u\ge v_x\ge.1\). Otherwise \(u+\tau<\sqrt3/2\) implies \(\tau<.767\). For \(\tau\le(\sqrt3-1)/2\) use (1) as in §4. For \(.366\le\tau\le.767\) use the overlapping estimate directly to obtain
\[
  u+\tau\ge\sqrt{1-((2.2+\tau)/3)^2}+\tau>.88
\]
by concavity and the two endpoint tests. This proves (7). One can always truncate \(v_y\) to .2 if its measured value is larger. The restriction to one-wall or nested slabs remains.

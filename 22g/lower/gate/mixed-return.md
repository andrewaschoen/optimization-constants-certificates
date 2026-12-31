# Full mixed-height cost and the common slab of opposite cuts

Use the strict-model hypotheses and notation of [overlap return, §§1, 2, 5 and 8](overlap-return.md), now with the [mixed-word exclusion](four-mixed.md). Under these assumptions I obtain
\[
              \boxed{t_x+t_y\ge 3+\sqrt3/2,\qquad L>3.0595.}      \tag{1}
\]
No further classification of four-crossing words is needed. In particular this proof makes no assumption about the number of same-sign whole-gate episodes at other levels.

## 1. The full mixed interval costs variation

Suppose there is a good x cut and \(t_y=2+\epsilon\). The [perpendicular exclusion](rectangle-tilt.md) gives \(\epsilon\ge0\). For any **one** good x cut let \(I'\) denote its active interval and \(H'=\max_{I'} A,\ F'=\min_{I'} B\), with A the lower endpoint and B the upper. Then
\[
                           H'-F'\le\epsilon .                    \tag{2}
\]
This holds on the entire height overlap, including the part outside the central band.

Indeed if \(F'<H'\), every generic level strictly between them has at least four boundary crossings. If the maximum precedes the minimum, take the cyclic boundary marks \(A(s_{H'}), A(s_{F'}), B(s_{H'}), B(s_{F'})\), whose heights are alternately above and below. In the reverse order they are alternately below and above. Thus each such level **outside** the band \((y_{\max}-1,y_{\min}+1)\) has at least two extra crossings over the ordinary two. Inside the band the mixed-word exclusion gives at least six, again two extra over the baseline four. The baseline contributes at least two to half the variation by coarea, including when the band is empty. This proves (2). All exceptional offsets are immaterial for integration. If joint genericity requires varying the x cut as well, take generic nearby cuts on the same open good interval. Their terminal stations vary continuously in the same panels, so the two extrema converge.

## 2. The one-wall and two-wall thresholds coincide

Suppose \(0\le\epsilon<.19\). For any of the active slabs in [overlap return](overlap-return.md), with \(w<1\) and \(d=\sqrt{1-w^2}\), I claim
\[
                              d\le\tfrac12+\epsilon .             \tag{3}
\]
Suppose otherwise. If the two ranges on I are disjoint, the [nonoverlap bound](wall-extension.md) gives \(t_y>1+2d>2+\epsilon\). Otherwise \(3d\le2+\epsilon\) by [two planes](../slab/two-planes.md), hence \(d<.73\). In particular \(j=H-F\le1-d+\epsilon/2<2(1-d)\) by overlap return (3). The two tail budgets \(\epsilon_-,\epsilon_+\) in overlap return §8.1 are available without change. The earlier cutoff .122 in that section was used only to ensure this separation of the thresholds. We have
\[
       \epsilon_-+\epsilon_+\le\epsilon,\qquad
       r_\pm=1-d+\epsilon_\pm,\qquad r=1-d+\epsilon,\qquad
       r+\epsilon<d,\quad r_-+r_++\epsilon<1.                   \tag{4}
\]
In the one-wall or nested case the rest of §8.1 applies verbatim. This leaves two nonnested cuts, so use the orientation of overlap return §§1 and 8.2. In particular A travels between the two walls, from \(X\) at \(x=0\) to \(Y\) at \(x=w\), and \(s_H<s_F\). The upper endpoint B remains in the slab on I and on the two exterior arms. The gap between the exterior arms, denoted \(\mathcal D\), consists of rulings crossing both walls.

There are just two modifications to §8.2.

**The end of the closing interval.** The whole of I together with the initial exterior arm is the active interval \(I'\) for the single cut at \(x=w\), whose short side is to the right. Throughout this enlarged interval B is the upper endpoint by the strict long-depth bound. Thus \(H'\ge H\), and (2) gives \(B\ge F'\ge H'-\epsilon\ge H-\epsilon\) everywhere on it. In particular, at the last station of \(\mathcal D\) the right wall height R, which is precisely B at the start of this initial exterior arm by Möbius exchange, satisfies
\[
                   R\ge H-\epsilon> F+r-d                        \tag{5}
\]
by \(d>r+\epsilon\). This replaces the estimate using the larger external depth in (20) of overlap return. It allows the tilted choice in that proof with
\[
                   F+r-d<e(w)<\min(F,H-\epsilon).
\]
The interval is nonempty by \(H\ge F\) and \(d>r+\epsilon\).

**The sign argument on the last part of I.** For clarity, use \(h=H\). If \(X>F+r-d\), take \(e=\min(F,X)\) horizontal. Otherwise take \(e(0)=X\) and the tilted choice just given. As in §8.2, \(Y\le F+r-d<e(w)\), \(H-r\le e(0)\le X\). A reversed pair \(p\le q\) with \(B(p)\le H,\ A(q)\ge e(a(q))\) is impossible for \(p<s_H\) by (7) of overlap return, or for \(s_H\le p\le q\le s_F\) by (4) there, since \(d>r+\epsilon\). For \(q>s_F\), (7) there gives \(A(q)\le F+r-d\), so only the tilted case remains. Keep the separate budgets in (6), (7) there. On \([q,1]\) they give
\[
         A\ge H-r_--\epsilon_-,\qquad B\le F+r_+ .
\]
Indeed \(A(q)\ge X\ge H-r_-\) and \(F-d<H-r_--\epsilon_-\). Thus the gap is below one by (4), so \(b-a\) has the negative sign of the final station. For \(\lambda=(e(w)-X)/w\) we get
\[
           \sqrt{1-a(q)^2}+\lambda a(q)
                           \le F+r-X .
\]
Both endpoint values of the left side as a function of \(a(q)\in[0,w]\) strictly exceed \(F+r-X\). At zero use \(F+r-X\le2r<1\), and at w use \(e(w)>F+r-d\). This contradicts concavity.

The last and first marks are now strictly ordered and at distance below one, giving a separating actual crease just as in §8.2. The proof of the closing segment in that section uses only \(R>e(w)\) at the end of \(\mathcal D\), supplied by (5), and the positive slope of its final ruling. The choice after the last horizontal ruling, generic changes of the two levels and straightening in §5 therefore yield the same diagram with at most two crossings. This completes (3).

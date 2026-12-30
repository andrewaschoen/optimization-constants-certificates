# Reusing the length-two tests above 2

Take a rational length \(L\in[2,2.20]\), and put
\[
 t_0=\frac{5-L^2}{2L},\qquad T=\frac{L^2-1}{2L},\qquad a=\sqrt{1+t^2},\quad h=L-t .
\]
We require \(t_0\le t\le T\), so \(0<t<.875\). As in [COVER](COVER.md) let
\[
 \begin{gathered}
 x,y=a/2\pm\omega,\quad p,q=(L+t)/2\pm\delta,\quad r=p-t,\quad l=r+\beta,\quad l_-=h-l,\\
 f=(L+t)\delta-a\omega,\qquad j=h\delta+a\omega,\qquad
 2L\delta=f+j,\quad 2La\omega=(L+t)j-h f .
 \end{gathered}
\]
The four excesses are \(F,G=F_0+C_0\pm f,\ J,J_-=J_0+C_0\pm j\) with
\[
 F_0=(L^2+2Lt-5)/4,\quad J_0=(L^2-2Lt-1)/4,\quad C_0=\delta^2-\omega^2-E,\quad E=H^2-1.
\]
The diameter bound gives \(x,y\le T\), so \(x,y>.125,\ |\omega|<.375\), and \(p,q\ge1\) implies \(p-t,q-t>0\). The two triangle inequalities \(L+t\ge\sqrt{a^2+4H^2}\) and \(h\ge\sqrt{a^2+4E}\), the second from the two diagonal excesses, give
\(E\le\min(F_0,J_0)\le (L^2-3)/4\le .46\). Hence \(|\beta|<1,\ 0\le v<.22\).
Also
\[
 2L|\delta|\le |f|+|j|\le (L^2-3)/2+2\delta^2 ,
\]
so \(|\delta|\le (L-\sqrt3)/2<.234\), excluding the larger root by \(p,q\ge1\). Each of \(|f|,|j|\) is at most \(.92+.234^2<1\); \(F,G,J,J_-<2\). The lower-side excess condition for the reverse product in STEP is tested directly in the program. Every \(AC,BC\) diagonal is a proper cut since \(p,q>0\), \(p,q<L\) (use \(p,q\le L+t-1<L\)) and the displacement to the opposite edge is \(L-p\) or \(L-q\). All matched rulings are cuts. The positive denominators and \(H-mx>0\) for \(m\le1\) used in DUAL are preserved. The cut test beyond \(w=d\) uses the checked height condition of COVER, independent of the extra length-2 simplification in VARIATION-REVIEW.

The proof of [COVER](COVER.md) otherwise uses the actual arc and cut lengths, not a special numerical threshold involving 2. In particular its angle proof for slopes up to one is valid for general \(L\). The two endpoints of the outer sweep can now be 0 and 1 with contraction to \([t_0,T]\), since the discarded portion is empty by the first paragraph. As before, the maximum on the base can be placed on \(BD\) by reflecting the T before testing a full signed box. In a sample run only the final interval tests matter for a particular point. A nonzero number of unexcluded samples disproves coverage by the selected tests, without constructing actual strips.

# Every Möbius half-rim has length at least two

**The sharpest conclusion here is §3**. Every straight gate of a strict nontrivially knotted Möbius strip satisfies \(L>2+|p|\). The only topological input is the strict interior covering theorem in [Möbius order](mobius-order.md). The single-direction argument of §§1–2 leads to a stronger argument integrating all directions.

Assume the strict finite Möbius hypotheses of [Möbius order](mobius-order.md), including disjoint projected actual creases and a nontrivial core. Use an arbitrary station 0 in a continuous ruling foliation. The result holds for any straight gate in one closed flat panel by approximating with strict additional rulings.

Orient the labels so the developed B longitude exceeds the A longitude at 0 by \(M=|p_0|\). Set \(r=\sqrt{1+M^2}\). The B arc from 0 to L runs from \(B(0)\) to \(A(0)\), and its length is \(U=L-M\). Parametrize this arc by B length \(b\in[0,U]\), also writing \(b_s\) for the B length at station s. Let x be the coordinate in the unit direction from \(B(0)\) to \(A(0)\). Then \(x(U)-x(0)=r\).

**Theorem.** One has
\[
             \boxed{\quad L\ \ge\ M+\max\left(r,\frac{3r+4}{5}\right).\quad}      \tag{1}
\]
The second inequality improves the ordinary intrinsic chord test for \(r<2\). In particular it improves the extreme-shear bound whenever \(L<2+\sqrt3\).

## 1. The protected middle interval

Suppose \(U<2\). Choose any station m with \(U-1<b_m<1\). The loop through \(B(m)\) supplied by [Möbius order](mobius-order.md) and [all points §4](all-points.md) contains this occurrence strictly inside its true rim interval. That interval has station span strictly below L. In continued labels it is an interval of the real B lift through m, with earlier and later endpoints v and t. Here \(v<m<t\) and \(t-v<L\).

Both ends necessarily belong to \([0,L]\). In fact suppose first \(t=L+w>L\). Then \(0<w<v<m\) and the ending point is \(A(w)\). Either \(A(w)=B(v)\) or it lies between \(B(v)\) and \(B(c)\) on an actual crease \(w<c<v\), by the directed order in the theorem. To see the labels, start the development at m with the new A equal to old B. Both marked times \(L+w,L+v\) then lie after L and the intervening crease is directed from old A to old B. In both alternatives
\[
        |A(w)-B(w)|\le b_v-b_w <1
\]
by convexity of the disk about \(B(w)\), an impossibility. In the other case \(v=w-L<0\), one has \(m<t<w<L\). Now the initial point \(A(w)\) is equal to \(B(t)\) or lies between \(B(c)\) and \(B(t)\) on a crease \(t<c<w\) directed from old B to old A. This gives the same contradiction with \(b_w-b_t<1\).

Thus \(0\le v<m<t\le L\). An ordinary contact has \(B(v)=B(t)\). In the directed case the intervening actual crease has station between t and \(v+L\). If that station c is at most L, the crease starts at \(B(c)\), then meets \(B(v)\), then \(B(t)\), directed toward \(A(c)\). If the station is \(c+L\) with \(0\le c<v\), the crease ends at \(B(c)\), after meeting \(B(v)\) then \(B(t)\). The convention at \(c=L\) uses the continuous transverse labels there.

In particular there is a closed interval of B lengths containing \(b_m\) in its **interior** on which the net x displacement is nonpositive. Use \([b_v,b_t]\) if \(x(b_t)\le x(b_v)\). Otherwise the first directed case gives \(x(b_c)\le x(b_v)\), so use \([b_v,b_c]\). The second gives \(x(b_c)\ge x(b_t)\), so use \([b_c,b_t]\).

## 2. Cost of the covering

Put \(\delta=U-r\). The deficit measure \(\mu=(1-x'(b))\,db\) has total mass \(\delta\) and density in \([0,2]\). Each interval from §1 has mass at least its length. Take a finite subcover of a compact middle subinterval of \((U-1,1)\) using the open interiors, and then an inclusion-minimal subcover. Its multiplicity is at most two off endpoints. Indeed among three intervals with a common interior point the leftmost and rightmost cover the third, with redundant nested intervals also removable.

Write C for the union length and O for the doubly covered length. Summing the interval tests gives
\[
                   C+O\le 2\delta,\qquad C+O\le\delta+2O.
\]
Adding yields \(2C\le3\delta\). Exhausting the protected middle interval gives
\[
               2-U\le\tfrac32(U-r),\qquad U\ge(3r+4)/5 .
\]
If \(U\ge2\), the second bound follows directly from \(U\ge r\) and \(U\ge2\). This proves (1).

For an actual crease strictness follows by [openness](model.md), since widening at fixed core changes the normalized length and keeps the normalized shear of an actual crease fixed. An additional limiting panel diagonal need only satisfy the weak bound asserted above. In a panel of center length d with terminal shears p and q, one may take \(M=d+|p+q|/2\) by testing both diagonals.

## 3. Two chords and all directions

**Theorem.** In the strict finite model with nontrivial Möbius core, any straight gate within a single closed panel satisfies
\[
              \boxed{\quad L>2+|p|.\quad}                        \tag{2}
\]
Thus for a panel of center length d and endpoint shears p and q,
\[
                    d+\tfrac12|p+q|< L-2 .
\]

Use the notation at the start. The length of the projected arc B on \([0,L]\) equals its material length U, since every side of every flat chart is isometric. Its diameter is at least \(r\ge1\). Define t to be the **first** station where the prefix \(B[0,t]\) has diameter one and v to be the **last** station where the suffix \(B[v,L]\) has diameter one. They exist by continuity of the diameters. Then some \(u<t\) and \(w>v\) satisfy
\[
                  |B(t)-B(u)|=|B(w)-B(v)|=1.                      \tag{3}
\]
Indeed a realizing pair of the prefix diameter must use the last point of the prefix by minimality, and likewise for the suffix. If \(t\le v\), disjoint rim advances already give \(U\ge 2\). Assume \(v<t\).

For every \(v<m<t\), **both the prefix through m and the suffix from m have diameter strictly below one**. Consequently the loop through \(B(m)\) from [Möbius order](mobius-order.md) has both rim ends in \([0,L]\). This is the mixed-end exclusion of §1 with diameter in place of length. In detail, if the end comes after L, the mismatched A point lies in the convex hull of B points of the prefix and is at distance at least one from its own B mate in that same prefix. If the start precedes zero, the same holds for the suffix. Each is impossible because taking the convex hull preserves diameter.

**No line can meet the parametrized B arc just once, transversely at such an m.** Suppose one did. Let x be a signed affine coordinate zero on the line, negative before m and positive after m. Write the loop's true rim interval as \([i,j]\), with \(0\le i<m<j\le L\). Ordinary coincidence is impossible by the strict signs. In the directed alternative the crease occurs between j and \(i+L\) in the development based at m. If its station is \(c\le L\), it starts at \(B(c)\) and passes through \(B(i)\) then \(B(j)\) in that order. The middle point of this list is negative, while both outside ones are positive. If the crease station is \(c+L>L\), it passes through \(B(i)\) then \(B(j)\) and ends at \(B(c)\), where \(c<i\). This time the middle point is positive while both outside ones are negative. Both contradict linearity along the crease. This is precisely the last argument of §1 in the line's own normal direction.

Fix any unit direction n and the scalar function \(f=n\cdot B\) on \([0,L]\). For almost every level y, count its preimages with multiplicity in the parameter. This count is at least the sum of the two indicators
\[
  {\bf 1}_{\{y\text{ strictly between } f(u), f(t)\}}
  +{\bf 1}_{\{y\text{ strictly between } f(v), f(w)\}} .
\]
Each individual indicator gives a preimage by continuity. When both are one, a unique preimage would have to lie in
\((u,t)\cap(v,w)\subset (v,t)\), contradicting the preceding paragraph. It suffices to omit the finitely many values of f at all rim vertices and the selected endpoints. All remaining hits are transverse, and multiple occurrences of the same projected point count separately.

Integrating over y gives
\[
             {\rm TV}(n\cdot B)\ \ge\
               |n\cdot(B(t)-B(u))|+|n\cdot(B(w)-B(v))| .
\]
This follows also by summing the lengths of the scalar intervals on individual edges. Integrate over \(n=(\cos\theta,\sin\theta)\), \(0\le\theta<\pi\). Each fixed vector z contributes \(2|z|\), so the left side integrates to \(2U\) and the right side to four by (3). This proves \(U\ge2\), hence the weak form of (2).

As before, any straight gate of a closed panel is actual or a limit of auxiliary interior gates that can be inserted into a foliation. Taking the larger absolute shear of the two diagonals gives the weak panel bound, and it dominates every absolute shear in that panel. To obtain strictness, widen at fixed core by a factor \(1+\eta>1\) using [openness](model.md) and then normalize to unit width. The actual signed shears p and q are unchanged, while d and L are divided by \(1+\eta\). The weak panel bound for this new strip gives
\[
                  L-d\ \ge\ (1+\eta)(2+|p+q|/2)>2+|p+q|/2 .
\]
This supplies the strict panel bound and (2) for all gates. No disjointness of the *auxiliary* projected gates is used.

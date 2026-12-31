# The cost of partial panels

## 2. Angular cost with arbitrary endpoints

Write \(u=\angle(Q(i),Q(j))/2\in[0,\pi/2]\), using the smaller angle. Put
\[
    k=2\sqrt3/\pi,\quad f(z)=k\arctan z-z,\quad
    m=\sqrt{k-1},\quad F=f(m).
\]
Here \(1.1026<k<1.1027,\ F<.0216\). For the last bound integrate
\[
     F=\int_0^m\frac{m^2-z^2}{1+z^2}\,dz
       \le m^3(2/3-2m^2/15+2m^4/35)
\]
using \(1/(1+z^2)\le1-z^2+z^4,\ .1026<m^2<.1027,\ m<.3205\).

Apply the [sharp open-span bound](../angle/sharp-span.md) between the first and last actual creases of the interval. This costs at least k times half their angular distance, minus F. A single crease has zero intermediate span and satisfies this too. No contact is possible with both points on a single flat panel.

There may also be two partial panels outside the actual crease chain. For each one the angular travel is the absolute difference of the two arctangents of signed shear, and the length is at least half the absolute shear change. Thus the excess of k times half the angular travel over the length is at most half the integral of the positive part of \(f'\) between the two shears. On each side of zero this integral is bounded by F. If the two shears have opposite signs, on the side of the outer endpoint shear p we can use the finer bound \((k-1)|p|\), since \(f'\le k-1\). If the two shears have the same sign the bound F for the full integral already suffices.

Adding and using concavity of \(r\mapsto\sqrt{r^2-1}\) on \([1,\infty)\) gives
\[
 \boxed{ku\le s+2F+\min(F,(k-1)\sqrt{R^2-1}) .}                \tag{3}
\]
No disjointness of the terminal auxiliary rulings from the crease chain was assumed.

# Independent desk review of Theorem 10

I reviewed [matching.md](../extremal/matching.md) and the radial sampling and compactness arguments it uses from [angular.md](../extremal/angular.md) on 2026-12-29 UTC. This was a mathematical desk review with no computational check. I found no substantive error. The result is a necessary condition for a positive inverse-square deficit, with no claim that the condition must fail for every extremal pair.

## Variable polygons

Interpret the greedy support loss as comparing the block itself to its two endpoints. This explicitly ensures that simultaneous replacements preserve support. For successive retained vertex indices \(i_j\), the failed extension spans edges from \(i_j\) through the edge starting at \(i_{j+1}\). Adjacent extended blocks share just that last edge and their open turning intervals are disjoint. Each arc length is counted at most twice, even for consecutive one-edge steps. The two projected tangent bounds force turn greater than \(\delta(1/s_1+1/s_2)\ge4\delta/(s_1+s_2)\). Cauchy–Schwarz gives at most \(\sqrt{2sw/(4\delta)}\) failed extensions and two additional retained vertices. The circular example has the right leading constant for changing input polygons.

A side exactly at an arc endpoint costs at most two additional marks. A nonempty arc with no edge normal in its interior needs just one common vertex there. These conventions also work for a segment. Weak convergence of the surface measures follows from uniform convergence of support functions and convergence of total masses, independently of the polygon vertex counts. Taking the partition fixed until after the \(n\)-limit is essential and is done here. The \(n^{-4}\) errors are uniform and multiply by at most \(1/\iota_n\).

## Compactness and cut constants

The compact sets needed are precisely the thresholded \(E_\beta\). The inball center disappears by balance, giving the mass bound even if it is not the origin. Vanishing terms may be removed and merged normals retain at least the threshold weight. To avoid suggesting that an arbitrary union over \(\beta\) is closed, I would say “Each \(E_\beta\) is compact” in the definition. A near-optimal sequence violating the enlarged cut has a limiting triple with an indicated pair outside both open unions, impossible. The uniform positive tolerance follows by contradiction with \(n\to\infty\).

Four marks per angle step of length \(2\sqrt2\,\epsilon\) give the coefficient \(\sqrt2\), and the cosine loss is at most \(\epsilon^2\). Large and small weights have total masses at most \(1/\iota_n\) and \(3\beta\), respectively. Their respective support tolerances therefore charge at most \((1-\chi)r_n\epsilon^2\) and \(\chi r_n\epsilon^2\). The whole-circle count after multiplying by \(\epsilon\) is at most
\[
 \sqrt{\frac{3\beta}{2\chi r}}\sum_J\sqrt{|J|S_Q(J)}+o(1)
 \ \le\ \sqrt{\frac{3\pi\beta\,\operatorname{per}(Q)}{\chi r}}+o(1).
\]
For any fixed strict excess of \(C\) above the cost sum the constant overhead fits eventually. Visit-order joining and rescaling cannot lower the support-based witness. These estimates prove (4) with the stated constants.

Real-valued vertex capacities cause no issue in finite max-flow min-cut. Possible shared interval endpoints in the product are handled by upper sums against continuous nonnegative test functions. The differentiation theorem applies to shrinking intervals containing the point, also for the singular part by comparison to a centered interval of twice the length. The square-root densities have bounded \(L^2\) norm, hence uniform integrability in \(L^1\). Scaling by \(\sqrt{1-\chi}\), then first choosing small \(\chi\) and next small \(\beta\), allows any target mass below \(G\) while keeping one compact support set.

## Concurrency and area

Differentiability of the one translation cost at a minimizing angle gives a single exceptional null set for all its supporting sinusoids. This avoids taking an uncountable union of null sets. Moving a contact through a nontrivial exposed face changes the derivative by the positive weight times a nonzero signed distance, impossible. Every active triple is tight at any chosen optimal translation by nonnegative slack and balance. Perturbing an averaged finite collection by a signed dependence preserves balance and, after normalization, tightness. There is no three-term restriction on a lower witnessing sinusoid. The derivative therefore respects all finite linear relations. A basis of the span gives the same center for all indicated normals, translated with the chosen placement. The center need not be unique when the span is one-dimensional.

Along a subsequence attaining the area limsup, the fitting ratio tends to one. The expansion \((1-z)^{-2}-1=2z+O(z^2)\) with \(z=1-\rho_n/\rho\) and the uniform angular estimate gives \(d\le2G^2\) with the same limiting pair for every target mass below \(\sqrt{d/2}\).

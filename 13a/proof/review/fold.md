# Independent review of the two-placement unfolding

29 December 2026 UTC. I read [the local theorem](../witness/fold/local.md), [its rational verifier](../witness/fold/fold.py), the [scale verifier](../witness/mini-input/check.py), [the cycle supplier](../witness/mini-input/cert.py), and the [A1](../lower/a5/mini-input/probes/A1.txt) and [tuned](../lower/a5/mini-input/probes/tuned.txt) inputs. This is an independent AI desk review with inherited project context. I ran no computation, assessed no actual PASS record and made no literature check. The further results below are my derivations and should be checked before reliance.

**Verdict.** The theorem as stated passes. The given normals meet the extra triple requirement explained below. An application still needs the complete exact local test, including the independent rotation cycle. The local theorem provides no global upper bound on other paths.

## Mathematical objections considered

* The half-turn \(p\mapsto U+V-p\) is direct. Reflecting the last link across \(M-\mathrm{line}\ h\) takes \(V\) to \(M-H_hU\), by conjugation with that half-turn. The parameter on the line \(f\) is unrestricted. Its unique quadratic minimum gives the required lower bound even if some points of \(f\) are outside the nominal polygon. The nominal \(U\) is interior to the side by strictness of all other inequalities there.
* The two rows in each slot system are smooth sinusoids of angle. Positive dependence of \(a,c,f\) makes its coefficient on \(f\) strictly positive. With repeated endpoint labels this row has the same value in both poses at every common angular increment, since after a half-turn the endpoints are exchanged by a translation. At its level one there is a translation fixing the corner and imposing exact contact with \(f\), by balance. If the second row were strictly smaller, a small rotation decreasing the first would contradict that their maximum is at least the intersection value. This argument uses a common interval where both derivatives retain opposite strict signs. The equality case of unfolding forces a straight traversal with no backtracking. The transverse intersections exclude both disappearing bends and extra straight pieces across a purported bend.
* For a whole perturbed curve the support rows need not be differentiable. Only the nominal derivatives at zero are required. There each supporting time is unique on the whole path by the strict vertex inequalities, since the adjacent links project strictly away from that time. Uniform convergence of the support values and an intermediate-value argument give a common crossing tending to zero. Every choice of maximizing times converges to the corresponding nominal times by compactness. The rows and chosen points at a crossing agree simultaneously, even with repeated sides, since one maximizer may be chosen per side. Finitely many other extreme rows have a uniform strict margin there, since every such row uses a positive weight on an inactive side. Thus \(r(T)\ge1\) implies \(F_\sigma\ge1\) for these four labels. This does not require uniqueness of a perturbed support crossing.
* The two interior labels are distinct visits in the correct order. On each discarded tail, the force coefficient at almost every time is a proper subset sum, including the empty sum where appropriate. The signs are reversed on the initial tail, immaterial after taking a norm. Taking the last initial and first final visit as the two core endpoints is essential. The little-oh bound in (3) is uniform by integrating the continuous derivatives on segments between nearby label configurations. Even for highly oscillatory competitors, the sum of all label displacements is at most three times the discarded length. The same argument works if normalized arclength convergence alone does not give a uniform upper bound on total length. For minimization one can also restrict to lengths at most \(L+1\).
* The two interior coordinates can be adjusted independently by the implicit function theorem. Both \(q_\sigma\) are positive and the residual fourth-slot weight in each stationary combination is positive. Length is smooth on the three nonzero links. Hence the restoration cost has the factor \(1/L\), since the checked force vector is \(L\nabla\ell\). The nonnegative loss from shortcutting can be retained throughout. Equality forces its vanishing, so each of the three intervening portions of the continuous curve is a monotone traversal of its chord.
* The unit-arclength version follows by rescaling, as do strict local maximality and uniqueness modulo direct motions. If a nearby path of length \(L\) attains scale at least one, the rigidity argument gives the nominal path up to direct motion. Conversely, when rescaling a sufficiently close path with \(\ell(T)\le L\), the length tends to \(L\) by lower semicontinuity, so it stays in a prescribed local neighborhood.

## Verifier and a necessary input check

The code variable named \(L\) is the manuscript's \(L^2\). The constructor uses a line parameter of speed \(|n_f|\), puts the vertex at the intersection of \(a,c\), and projects the affine unfolded displacement onto the perpendicular of its derivative. The two nonzero line denominators and \(0<s<t<1\) suffice for the two transverse intersections. The integer coordinates have common denominator \(2D\) for \(W/2\), so an accepted squared scale \(1/4\) implies \(r(W)=1\). The scale verifier checks primal containment at a rational similarity and a positive winding of balanced dual inequalities. Each polygonal dual edge has its line at distance at least the certified radius and positive angular advance less than \(\pi\). Consequently every direction has a row of at least that projected value. No correctness of the supplier's hull choices is needed.

At the force step the coefficients of each row are complementary determinants normalized by the positive support pairing. The stationary weights are \((u w-v x)/(u-v)\) at derivatives \(v,u\) as in the code. The extra sign on the reverse row is the half-turn. The squared lengths of the three scaled link vectors, the two interior force identities, both endpoint sums and every proper nonempty subset of the three endpoint forces are checked by rational arithmetic. The empty subset is harmless.

The present generic code checks for exactly two extreme rows but does not explicitly test that one is supported on \(\{a,c,f\}\). In this application this is verified directly. In units of \(10^4\) the three normals are \((-0.2488,-1),(1,0.3581),(-1,0.1278)\) in that order. Their cyclic determinants are
\[
 1-0.2488(0.3581),\qquad 0.1278+0.3581,\qquad 1+0.1278(0.2488),
\]
all strictly positive, with decimals here exact terminating rationals. The offsets are all positive. The same normals occur in the tuned input. For generic uses add \(\min b_i>0\) and an explicit check that some accepted row satisfies \(w_k=0\), \(k\) the interior label. A positive triple and positive offsets already imply boundedness and nonempty interior. At A1 this additional input check is independent of any PASS line.

## Simplification of the force identities

The multiplier and vector identities actually follow from stationarity of the unfolded segment and the two slope tests. Only the strict proper-subset norm tests still need checking. This is an optional shortcut, and retaining the verifier's direct checks gives redundancy.

Write \(d=Z/L\). The two exterior unit directions are the linear reflections of \(d\) in lines parallel to \(g,h\), respectively. The first has positive \(g\) projection, the middle has negative \(g\) and \(h\) projections and the last positive \(h\) projection. Thus \(t_1-t_2\) is a strictly positive multiple of \(n_g\), and \(t_2-t_3\) a strictly negative multiple of \(n_h\). Choose positive \(q_\sigma\) by the two interior gradient identities. Consider
\[
 \mathcal E=L\nabla\ell-q_+\nabla F_+-q_-\nabla F_-
\]
on the four actual vertices, with endpoint labels repeated. The two interior components vanish. Translation and rotation invariance imply that its endpoint components are opposite vectors parallel to \(V-U\).

Vary \(U\) along \(f\), fix \(V\), and reconstruct both interior vertices by the same unfolded intersections. For all sufficiently small changes the two \(F_\sigma\) remain exactly one, since both prescribed balanced rows attain one at angular increment zero. The length of this curve of configurations is the norm of the affine unfolded displacement, stationary at the given \(U\). Therefore \(\mathcal E_U\) is orthogonal to line \(f\). But \(V-U\) is not parallel to \(n_f\), by the nonzero angular derivative of the \(a,c,f\) row. Both endpoint residuals vanish. Pairing with the vertices gives \(q_++q_-=L^2\) as in the proof.

## Quantitative stability

The proof gives a local quadratic deficit. There exist \(C<\infty\) and a neighborhood of \(W\) in normalized arclength time such that
\[
 r(T)\ge1,\quad 0\le \ell(T)-L=\delta\le1
 \quad\Longrightarrow\quad
 \inf_{A\in {\rm SE}(2)}\ \sup_{0\le t\le1}|A T(t)-W(t)|\le C\sqrt\delta .
\]
The statement includes the unbounded-link case. Here is a proof with no extra computational assumptions.

Keep the discarded length \(e\), shortcut \(C_0\) and restored path \(C_1\) of the local proof. Write \(j=\ell(T)-e-\ell(C_0)\ge0\). The proof gives the stronger inequality
\[
 j+\frac{\gamma e}{2L}+\ell(C_1)-L\le \delta .
\]
All three terms are nonnegative. The changes of the two interior vertices have size \(O(e)\). Apply the direct motion in the four-point argument to the entire configuration. After that motion the core endpoint \(U'\) satisfies \(|U'-U|=O(\sqrt\delta)\), by the strict quadratic minimum with derivative vector nonzero and the upper bound \(|Z(U')|^2\le(L+\delta)^2\).

Unfold the two crossings of \(C_1\) used to prove (2). The resulting curve \(\Gamma\) has endpoints \(S'=H_gU'\), \(E'=U'+V-H_hU'\) differing from the nominal ones by \(O(\sqrt\delta)\). At normalized arclength time \(v\),
\[
 |\Gamma(v)-(1-v)S'-vE'|^2
 \le v(1-v)\{\ell(C_1)^2-|E'-S'|^2\}=O(\delta).
\]
This follows by the two bounds on the distances to the endpoints and the variance identity for two points. The two unfolding times differ from \(s,t\) by \(O(\sqrt\delta)\), by evaluating the affine nominal line tests there and using transversality. The second folded line moves by \(O(\sqrt\delta)\) since its translation depends on \(U'\). Folding back preserves the bound, since between displaced and nominal fold times each path moves by at most its speed times the time difference. Hence the normalized \(C_1\) is uniformly within \(O(\sqrt\delta)\) of \(W\).

Finally \(C_0\) and \(C_1\) differ uniformly by \(O(e)\) in normalized arclength time. Indeed their corresponding vertices differ by \(O(e)\) and the normalized break times by \(O(e)\). Each of the three subarcs shortcut in \(T\) has chord deficit at most \(j\), so the same two-endpoint estimate gives \(O(\sqrt j)\) distance to its chord at corresponding relative arclengths. The normalized times shift by \(O(e+j)\), and each omitted tail stays within \(e\) of its core endpoint. This proves the estimate. In particular for unit paths \(X\) near \(W/L\), take \(T=X/r(X)\) and use continuity of the scale to obtain a uniform squared-distance lower bound on \(1/L-r(X)\), modulo direct motions.

## A linear support obstruction on a cone of offsets

There is an additional payoff for fixed normals. Let \(P_b\) denote the polygon with variable support offsets \(b\). Parameterize \(U=P_f+tJ n_f\), where \(P_f=b_f n_f/|n_f|^2\), and write the unfolded displacement as \(Z_0(b)+tZ_1\). Its derivative \(Z_1\) is fixed and \(Z_0(b)\) linear. Thus
\[
 L(b)=\frac{|\det(Z_1,Z_0(b))|}{|Z_1|}.
\]
On either nondegenerate sign cone the unit direction \(d=Z/|Z|\) is constant. More strongly, all four folded vertices are linear functions of the offsets. The optimized parameter is \(-Z_0(b)\cdot Z_1/|Z_1|^2\), and \(Z\) is parallel to \(JZ_1\). Each interior intersection can be written \(H_gU+\tau JZ_1\) with \(\tau\) linear, since the line being intersected has fixed normal and affine offset linear in \(b\). All vertex maps have rational coefficients for rational normals.

Suppose at a fixed base polygon the only optimal angles of this path are \(0,\pi\). One way to verify that additional assumption is to inspect the dual cycle. Every edge whose distance comparison is equality must have outward unit normal \(\pm(1,0)\). Indeed in any minimizing direction a cycle segment meeting its positive ray gives a projection at least its line distance, with equality only at perpendicular incidence. This added assumption is not tested by the current PASS LOCAL condition.

Then on some open polyhedral cone of offsets about the base offsets the condition
\[
                         L(b)\ge1
\]
is necessary for direct universality. For a finite proof use the following construction. At \(0,\pi\) use the two rows with strict opposite angular derivatives and their indicated contact labels. They have value one identically in \(b\) at the respective endpoints. Each row gives a strict excess just to its assigned side. Away from these four half-neighborhoods the angular cost has strict excess over one on a compact set. It is the maximum of finitely many labeled triple rows. Hence finitely many closed intervals of angular length below \(\pi\), each with one row exceeding one at both endpoints, suffice there. Take all interval endpoints to have rational sine and cosine, possible by density and strictness. Each endpoint comparison is a homogeneous linear inequality in \(b\) after clearing the row's positive denominator, since all four vertices are linear in \(b\). Keep these strict comparisons and the strict ordering and incidence inequalities of the construction. Positive interpolation of a sinusoid proves each interval at once. The resulting open cone therefore certifies \(r_{P_b}(W(b))\ge1\). This implies the necessary bound on \(L(b)\) by scaling to length one. The same obstruction holds for any body with sampled supports \(b_i=h_K(n_i)\) in the cone, because \(K\subset P_b\).

Even without the uniqueness assumption, any displayed finite collection of such angular intervals covering the circle works on its own cone, with weak endpoint comparisons also allowed. No claim is made that the cone covers every relevant body.

## Receipt addendum after the desk review

The completed records were fetched while I was writing the review. I then inspected the [A1 log](../lower/a5/refineA03/probes/A1.log), [tuned log](../lower/a5/refineA03/probes/tuned.log), their two status files, both zero, the input digest list and the [A1 cycle record](../lower/a5/refineA03/probes/A1.json) in job 331091998698. Both applications have a PASS LOCAL line with input \((4,5,13,10,9)\). In both, the largest squared proper endpoint force after division by \(L^2\) is below the rational \(984/1000<(992/1000)^2\), according to the certified truncated outputs. Thus \(\gamma=L/125\) is valid in (3), and in a sufficiently small neighborhood
\[
 \ell(T)-L\ \ge\ j+e/250+\ell(C_1)-L
 \qquad\text{when }r(T)\ge1 .
\]
This is a source and receipt inspection. I did not rerun the verifier, independently evaluate any large rational certificate, recompute hashes or verify the optional angular uniqueness check. To perform that last check in the earlier winding verifier, for every edge whose squared line-distance inequality is equality, require that the two first coordinates in the dual plane agree. For a nonzero vertical edge the normal is horizontal, which supplies exactly the extra hypothesis in the preceding section.

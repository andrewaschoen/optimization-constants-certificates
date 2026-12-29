# A locally extremal arc from two opposite placements

This is an exact local criterion for a polygon \(P\). It treats arbitrary rectifiable competitors, including competitors with any number of additional links of vanishing length. In the application the proposed active sides were inferred from two near-minimal angular costs of an asymmetric test path. Reflection is used only to unfold lengths of broken lines.

Let \(P=\{z:n_i\cdot z\le b_i\}\) with zero in its interior. Assume no two distinct normals are parallel. For any compact path \(T\), let \(r(T)\) be the least dilation of \(P\) which admits the path by a translation and a rotation. Let \(\ell(T)\) denote length. Fix five distinct sides \(a,c,f,g,h\). Let \(V\) be the intersection of lines \(a,c\) and let \(U\) vary on line \(f\). Denote reflection in line \(i\) by \(H_i\). Minimize over this whole line the squared norm of the affine vector
\[
 Z(U)=U+V-H_h U-H_g U .
\]
Suppose it is nonconstant as a vector, giving a unique minimizer \(U\). Write \(Z=Z(U),\ L=|Z|>0,\ M=U+V\). Let \(X,Y\) be the intersections of the segment from \(H_g U\) to \(M-H_h U\) with line \(g\), then with the half-turn image \(M-\text{line }h\). Require that the intersections are transverse at parameters \(0<s<t<1\). The arc \(W=(U,X,Y,V)\) has length \(L\) by unfolding. The exact conditions on the two placements are as follows, listing contacts by side and vertex, with every other vertex-side inequality strict.
\[
\begin{array}{c|cccc}
 +:W & a:V & c:V & f:U & g:X\\
 -:M-W & a:U & c:U & f:V & h:Y
\end{array}                                                        \tag{1}
\]
Here the vertex symbols in the second row refer to the original times, so the label \(a:U\) means that \(M-U\) touches side \(a\). Assume \(r(W)=1\), which can be certified independently by a winding cycle as in [the rotation checker](../argument.md).

## Finite force test

For each row of (1), write \(\sigma=1,-1\), respectively, and \(p_i\) for the tagged vertex in the original frame. On the four indices use nonnegative balanced coefficients with \(\sum w_i n_i=0,\ \sum w_i b_i=1\). Check that there are exactly two extreme rows \(w^+,w^-\) and the derivatives
\[
 D(w)=\sum w_i n_i\cdot J(\sigma p_i)
\]
have strictly opposite signs, where \(J\) is a positive quarter-turn. The row supported on \(a,c,f\) must be one of them. Let \(w^\sigma_0\) be the unique convex combination with zero derivative. This defines one vector \(v_{\sigma i}=\sigma(w^\sigma_0)_i n_i\) for each of the eight slots in (1).

Let \(t_1,t_2,t_3\) be the unit directions of the links and set
\[
 G=L(-t_1,t_1-t_2,t_2-t_3,t_3).
\]
Check that there are positive multipliers \(q_+,q_-\) such that at each vertex the forces \(q_\sigma v_{\sigma i}\) in its slots sum to the corresponding component of \(G\). Then \(q_++q_-=L^2\) by pairing with the vertices themselves. Finally check that at each endpoint the sum over **each proper subset** of its three slots has norm strictly below \(L\).

**Local theorem.** Under these hypotheses, for paths sufficiently close to \(W\) in the uniform topology in normalized arclength time,
\[
                      r(T)\ge1\quad\Longrightarrow\quad \ell(T)\ge L.
\]
Equality in the consequent, under the hypothesis, is possible only for a directly congruent copy of \(W\). Equivalently \(W/L\) is a strict local maximizer of the required scale among all unit arcs, modulo direct congruences.

## Four labeled points near their assigned vertices

Fix one placement. Give its four slots independent point coordinates \(z_i\) near the assigned vertices. At angles differing from the nominal one by \(\theta\), the two extreme rows have values
\[
                 H_w(\theta,z)=\sum w_i n_i\cdot R_\theta(\sigma z_i).
\]
They coincide at \(\theta=0\) for the nominal labels, both with value one. For sufficiently small perturbations, the two functions have fixed opposite strict monotonicities on a common small interval and intersect at a unique interior point. Write \(F_\sigma(z)\) for the common value. The implicit function theorem gives smooth dependence on the four points. By taking the zero-derivative combination before differentiating at the base configuration, the gradient in slot \(i\) is precisely \(v_{\sigma i}\). Moreover the maximum of the two rows is at least \(F_\sigma\) throughout that interval.

For four actual vertices \((U',X',Y',V')\) near \(W\), repeat endpoint labels as in (1) to define \(F_+,F_-\). Suppose both are at least one. Turn and translate the configuration by a small motion to put \(V'\) at \(V\) and \(U'\) on line \(f\). This is possible because the \(a,c,f\) row has nonzero derivative. Its value one places \(U'\) on line \(f\) after \(V'\) is fixed, by balance and the positivity of its three weights. Now the opposite placement is the half-turn about the midpoint of the endpoints. In each of these placements the \(a,c,f\) row equals one. The other row must have value at least one as well, since otherwise a small angle change would make both smaller than one. The other row assigns positive weight to the remaining slot. Thus \(X'\) is on or outside line \(g\) and \(U'+V-Y'\) on or outside line \(h\).

It follows that the path crosses line \(g\), then \(U'+V-\text{line }h\), allowing equality. Indeed use the portion from \(U'\) to \(X'\) and the portion from \(Y'\) to \(V\), whose outer endpoints are strictly inside. Unfolding these two crossings and using the triangle inequality gives
\[
 \ell(U',X',Y',V)\ge |U'+V-H_hU'-H_gU'|\ge L .                      \tag{2}
\]
Equality forces \(U'=U\) by strict quadratic minimality. The unfolded path must trace the straight segment in order, so folding back yields exactly \(W\). The transverse intersections guarantee genuine turns.

## Why additional short links do not help

Let an arclength-parametrized competitor \(T\), with its time rescaled to \([0,1]\), be uniformly close to \(W\) and have \(r(T)\ge1\). For each placement the two rows can now be evaluated using the support values of the whole path in place of the labeled projections. They are continuous in angle and converge uniformly to the original support rows. At the base angle every supporting time on each of the four sides is unique by (1), even at the double endpoint. For the two rows the angular derivatives at zero are therefore the indicated opposite nonzero values. This follows directly by bounding a difference quotient using maximizing points at its two endpoints. The perturbed support rows intersect at angles tending to zero. All their chosen maximizing times tend to their prescribed times. One may take any intersection in a shrinking interval provided by the opposite signs on the left and right.

At this intersection the common value is at least one. Indeed at fixed angle the minimum scale allowing translation is the maximum over all normalized balanced rows applied to the support values. This is Farkas' lemma, with extreme rows supported on at most three indices. At the base placement every extreme row other than the two specified has strict slack, by (1). There are finitely many, so the slack persists near it. Choose one maximizing time for each side at this angle, the same one in both rows. Their four labeled points now have \(F_\sigma\ge1\), by the uniqueness of the crossing for fixed labels. Do this separately for both placements.

For the three labels near the beginning take their **last** visit as the core starting point. For the three near the end take their **first** visit as the core ending point. Join these by the polygonal path through the two labeled interior visits in their limiting order. Call it \(C\), and let \(e\) be the total length of the two portions removed at the ends. Thus \(\ell(T)\ge\ell(C)+e\). Write \(\Delta_\sigma\) for the difference of \(F_\sigma\) on the independent labels minus its value on \(C\). Both differences are \(O(e)\). For some fixed \(\gamma>0\),
\[
                 \sum_\sigma q_\sigma\Delta_\sigma
                  \le (L-\gamma)e+o(e).                            \tag{3}
\]
Here and below the relative errors tend uniformly to zero as \(T\) tends to \(W\), with zero error required at \(e=0\). To see (3), differentiate between the collapsed and independent labels. The linear terms are sums of endpoint forces paired with the displacements of their labels from the two core endpoints. Integrate those displacements along the omitted portions. At almost every time before the core starts, the coefficient up to sign sums just the slots already visited, thus a proper subset, since a last slot is at the core start. On the other end sum the slots still to be visited. Before the first visit or after the last the subset is empty. The finite force check gives the bound \(L-\gamma\). Continuity of the gradients controls the remaining error.

Restore the values of \(F_\sigma\) on the independent labels by varying just the two interior vertices of \(C\), one per row. Each changes only its own function and the gradient there is nonzero, so such changes of size \(O(e)\) exist along the gradient directions. For the new four-point path \(C'\), the length expansion, using the force identities at the two interior vertices, is
\[
                  \ell(C')=\ell(C)+L^{-1}\sum_\sigma q_\sigma\Delta_\sigma+o(e).
\]
Now (2) applies to \(C'\). Together with (3), for all sufficiently close paths this gives
\[
 L\le\ell(C')\le\ell(T)-\gamma e/(2L).
\]
Equality requires no omitted length and equality for the two chords and remaining middle chord in the shortcut, hence the same traversal as \(W\) up to direct motion. This proves the result. \(\square\)

## Arithmetic

For rational input everything can be checked rationally. The minimizer projects the affine vector onto the perpendicular of its derivative. The points \(X,Y\) use rational intersection parameters on the unfolded line. The three vectors \(Lt_i\) are the actual links divided by \(s,t-s,1-t\), respectively. Thus the force comparisons use squared rational norms. The [checker](fold.py) uses the earlier [winding verifier](../mini-input/check.py) for \(W/2\), requiring squared scale \(1/4\). This permits use of a checker for paths of length at most one while the actual three-link stationary path can have length just above one. The application requires the full PASS LOCAL line. The [cycle supplier](find.py) is untrusted.

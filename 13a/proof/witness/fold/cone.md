# One three-link obstruction over an explicit range of sampled supports

This strengthens the application of the [two-placement criterion](local.md). We prove that an entire neighborhood of possible cover shapes must obey a **single linear inequality** in five support values. The neighborhood is in the space of sampled supports. Bodies in it need not be polygons. Their boundary can curve between the sampled directions.

Write the controlling polygon as \(P_b=\{p:n_i\cdot p\le b_i\}\), taking the integer normals in the data and dividing the third column by 100. Fix reference supports \(b_i^0>0\), and put \(b_i=t_i b_i^0\). All formulas that follow refer to the same fixed normals. Let the indices in the folding construction be \(a,c,f,g,h\). Assume the stated checks of the reference data pass.

**Construction.** Use the intersections and reflections of [the local argument](local.md). In the formula \(U=P_f+\lambda Jn_f\) with \(P_f=b_f n_f/|n_f|^2\), the unfolded displacement
\[
                       Z=U+V-H_gU-H_hU
\]
is affine in \(\lambda\), with constant nonzero derivative \(u\). Minimize its squared norm by taking \(\lambda=-Z(0)\cdot u/|u|^2\). In particular \(U\) and \(V\) are linear in \(t\). Let \(d\) denote the minimizing displacement at \(t=\mathbf 1\). It is nonzero, and \(Z=r(t)d\) with \(r\) linear and \(r(\mathbf1)=1\). Intersect the line \(H_gU+\eta d\) with lines \(g\) and \(U+V-\text{line }h\), giving parameters \(s,t'\). The denominators of these intersections are nonzero constants and the two parameters are linear functions of the offset vector. Where
\[
                       s>0,\qquad t'-s>0,\qquad r-t'>0
\]
the three-link path with these interior vertices and endpoints \(U,V\) has length \(|d|r(t)\), by unfolding. Denote it by \(W(t)\). Every vertex is linear in \(t\). Its two nominal placements are \(W(t)\) and \(U+V-W(t)\). The active equalities persist identically. Impose strict positivity for the remaining slacks of both placements. These are again linear conditions.

**Angular certificate.** For each labeled positive triple in the reference dual cycle take its balanced determinant weights \(w_i\), vertex labels \(p_i\) from \(W(t)\), and vector
\[
           A(t)=\frac{\sum_i w_i\big(n_i\cdot p_i,\det(p_i,n_i)\big)}
                            {\sum_i w_i b_i}.
\]
The denominator stays positive. Direct placement in \(\lambda P_b\) at rotation angle \(\alpha\) implies
\(\lambda\ge A(t)\cdot(\cos\alpha,\sin\alpha)\) for each such vector. The reference cycle has consecutive positive determinants and every segment stays at distance at least one from zero. Its winding number is positive, since each consecutive pair sweeps a positive angle less than \(\pi\). The factor of two relative to [the cycle verifier](../mini-input/check.py) comes from using the path \(W\) itself in this formula.

Consider a segment with reference endpoints \(A_0,B_0\). Put \(n=J(A_0-B_0)\). When \(n\cdot A_0>|n|\), choose a rational \(z>|n|\) with \(n\cdot A_0>z\). Impose
\[
                n\cdot A(t)>z,\qquad n\cdot B(t)>z ,
\]
which are linear inequalities after clearing denominators. When equality holds at the reference instead, check \(n_y=0\) and that \(n\cdot A(t)=n\cdot B(t)=|n_x|\) identically. Check both horizontal signs occur.

Under all these conditions each edge lies in a closed half-plane avoiding the open unit disk. The straight segment in support space joining the current offsets to the reference stays in the same cone. Thus the displayed angular cycle deforms without crossing the origin, and keeps positive winding. Every ray meets the cycle. Its unit vector has scalar product at least one with at least one cycle vertex. At a minimizing angle equality requires that the ray meet the unit circle on one of the two vertical supporting lines, hence the only minimizing angles are zero and \(\pi\). In particular the least dilation for this path is exactly one.

**Support obstruction.** If \(K\) is an arbitrary direct cover with \(h_K(n_i)=t_i b_i^0\) in this cone, then \(K\subseteq P_b\). The unit-length normalization of \(W(t)\) fits in \(K\). By homogeneity,
\[
                      r(t)\ \ge\ 1/|d|.
\]
Only five terms of \(r(t)\) can be nonzero. A translation of \(K\) changes the two endpoint constructions by the same vector, and leaves this inequality unchanged. Interpolating the angular certificate used no approximation to the paths that \(K\) must cover.

**Box inside the cone.** For each strict homogeneous linear inequality \(\sum l_i t_i>0\), take \(\rho_l=\sum l_i/\sum|l_i|\). The intersection contains \(\max_i|t_i-1|<\min_l\rho_l\), also intersected with \(t_i>0\). The [checker](cone.py) evaluates every such linear form on the coordinate basis, checks the identities there, checks the winding certificate at the reference and rounds the relative radius down to integer parts per billion. A successful numerical application requires the corresponding PASS CONE record.

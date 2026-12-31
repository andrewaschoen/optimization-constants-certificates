# Finite links and the retained Gauss integral

The [earlier notes][base] state the corrected bound for knots. These are the extensions used in the [proof](README.md) for finite links, including split links.

## Regularization

Use total length and the infimum of circumradii of triples on the entire link. By [CKS, Lemmas 1–2 and §2](https://arxiv.org/pdf/math/0103224), the thickness equals reach and the normal injectivity radius. Scale a positive-thickness link to reach one. A zero crossing number gives a trivial inequality.

To reduce to smooth links, mollify the periodic unit-speed parametrizations, which are $C^{1,1}$. Velocities converge uniformly, speeds tend to one and second derivatives have norm at most one. The curvature bound becomes $1+o(1)$. Straight interpolation preserves the embedding for sufficiently small smoothing. On uniformly short arcs all interpolated velocities have positive projection on the original first tangent, and away from the diagonal compactness gives separation. Isotopy extension preserves the link type. Doubly critical distances have lower limit at least two, since any counterexample has a converging subsequence and the positive projection excludes coalescence on the same component. The curvature and doubly critical distance criterion now allows rescaling by factors tending to one to restore reach at least one. Only the final length inequality needs to pass to the limit.

## Crossing count

Take all ordered intercomponent pairs and ordered pairs on one component at shorter arclength separation at least $\pi$. The [modified-crossing lemma for links of Varlamov and Klotz, §2][vk] states that these chords have length at least two and that

$$
 4\pi c\le G_P=\iint_P\frac{|(x-y)\cdot(T_x\times T_y)|}{|x-y|^3}\,d\mu(x)d\mu(y).
$$

Here $\mu$ sums arclength measures. Dilation from reach one to larger reach preserves the integral on previously retained pairs and can only enlarge the set.

For clarity, the short-arc argument in that lemma works without deleting short components. Each length is at least $2\pi$ by Fenchel. Hence every crossing arc shorter than $\pi$ is uniquely shorter and two such arcs cannot cover a component. Greedily choosing disjoint arcs in decreasing length hits an endpoint of every short crossing. The convex hull argument in the lemma puts each hull except the endpoints in the corresponding interior open normal tube. The arc and its projecting chord are both graphs over the midpoint tangent, so interpolation as graphs straightens them in disjoint tubes.

To round a collapsed projection let $m$ be its midpoint tangent and $e$ the projection direction. The chord has nonzero advance along $m$, so $(m\cdot X,\pi_e X)$ gives linear coordinates. In disjoint small planar disks only the two exterior ends at each collapsed point remain. The ends and chord still form a graph in the first coordinate. Join the two disk cuts by a simple planar arc with the original collars, interpolating as graphs in space between the cuts. This introduces no crossings. Thus the retained count bounds $c$ from above. The secant area formula gives mean $G_P/(4\pi)$ since opposite pair orders contribute at antipodal directions.

## Analytic inputs

* Short pairs are precisely the shifts $\pm h$ on each component with $0<h<\pi$, up to null boundaries. This includes components of length $2\pi$. The convolution in Local has no intercomponent overlap because the smoothing radii are one. Subharmonic comparison on retained pairs includes all mixed pairs.
* Each centered moving average stays on its own parameter circle. Its speed is at least $2\sin(h/2)/h$ and its unit tangent derivative in original arclength has norm at most one by Lower §3. For one nontrivial component the isotopy in Local and Fáry–Milnor give total curvature at least $4\pi$. For two or more components Fenchel on every regular moving average already gives a sum at least $4\pi$. The original curves give $L\ge4\pi$ in the same way. This also applies to the separate deduction in Gain.
* In Lower §§1–2 and 5, sum every measure, Fourier coefficient and moment tensor over the components **before** forming the quadratic forms. This includes every cross term. The transform identities are linear, integration by parts has zero boundary on each component and the spectral inequalities apply to the total coefficients. The scalar tests use the corrected expansion from the [coefficient audit][audit].
* The open unit tubes are disjoint. Their Jacobian formulas sum to give volume $\pi L$. At each moving-average point the ellipsoid of Mixture §2 is contained in the corresponding component's tube. Use the full uniform tube measure for the test center on every component. Normal-disk averaging, the tail charge and rearrangement in the proof then use total volume only.

[vk]: https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex
[base]: https://github.com/andrewaschoen/optimization-constants-certificates/tree/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower
[audit]: https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/audit/Lower-audit.md

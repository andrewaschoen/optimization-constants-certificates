# Problem 22f — a second quadrant test for the two horizontal cuts

**Certified lower bound: (C_{22f}ge 411/200 = 2.055).** The full cover cleared all 128 dyadic roots with 5,940,846 nodes and 2,970,487 leaves. The new predicate closes the two logged (2.052) pockets near (t=.49, v=0) and all six roots exhibiting tiny unresolved boxes in the earlier (2.055) sweep. The maximum outer subdivision depth was 31. The horizontal-cut leaf accounted for 1,475,715 leaves. [Complete 2.055 replay receipt](replay-2055.log)

Problem 22f asks for the infimum \(C_{22f}\) of the aspect ratios of smooth isometrically embedded flat Möbius bands with knotted boundary. This work uses the disjoint T-pattern reduction, stretching and trimming argument, and geometric leaf proofs of the proposed \(2.051^*\) certificate. If a competitor has aspect ratio \(L_0<L\), restrict it to the centered subband of width \(L_0/L\) before rescaling to width one. Its boundary is isotopic to the original, and the rescaled subband has aspect ratio \(L\) and a positive extension across its boundary. Excluding knotted boundaries at this exact replay length therefore suffices for \(C_{22f}\ge L\). The changed leaf works for every boundary knot type covered by the reduction. The proof and verifier have the same computer-assisted, unreviewed status as the earlier proposal. [Prior \(2.051\) certificate and proof references](https://github.com/teorth/optimizationproblems/pull/1665)

## The new predicate

The inherited double-horizontal test cuts the boundary using two verticals, an interior horizontal connector, and a horizontal ray on each exterior side. Write \(X_i\) for the horizontal coordinate increasing outward on side \(i\), \(h_i\) for the infimum of positive regular levels with a unique base hit, and \(z_i\) for the inherited ceiling that accounts for both the base and the required band of ray heights. Let \(i'\) be the opposite side, with \(X_{i'}=-X_i\).

The construction requires the side-\(i\) upper arc to avoid \(X_i\le h_i,\ Y\le z_i\), and the opposite upper arc to avoid \(X_{i'}\le0,\ Y\le z_i\). The earlier code used a two-focus length test for the opposite quadrant. The new predicate also certifies that quadrant by the inequalities below, reflected into the opposite arc's coordinates. It uses the same additional test on \(X_i\le m,\ Y\le z_i\) when the old horizontal-variation charge applies only to \(m\le X_i\le h_i\). Each test excludes the entire closed quadrant with strict inequality. The inherited height, charge, ray-existence and topological checks therefore apply to the same cuts.

### Derivation

Choose either upper arc as the trial arc and suppress its side subscript. Let its length be \(q\), its endpoints be \(A=(y,0,0)\) and \(C=(0,H,0)\) in the projected-side coordinates, and its excess be \(G=q^2-y^2-H^2\). The base on the opposite side has slope \(\beta\), excess \(E_*=l_*^2-y_*^2-v^2\), and diagonal excess \(J_*\). Write \(K=\sqrt{1+\beta^2}\), \(a=\sqrt{1+t^2}\), \(\beta_+=\max(\beta,0)\) and \(b_-=\max(-\beta,0)\). For \(P=(X,Y,Z)\) on the trial arc at arclength \(j\), define
\[
j_0=\frac{G+2y(y-X)+2HY}{2q},
\qquad
U=2a(y-X)-2t j_0,\qquad
V=2(K+\beta_+)(H-Y)-2b_-(q-j_0).
\]
If \(B\) is the opposite exterior endpoint and \(D\) the base junction, the squared distance deficits are
\[
B_*=1+(j-t)^2-|P-B|^2,\qquad
D_*=1+(q+\beta-j)^2-|P-D|^2.
\]
They obey
\[
B_*D_*\le E_*,\qquad B_*\le J_*.
\]
The product inequality follows from the matched straight ruling and the two cones from the opposite base endpoints. The second inequality follows from the monotonicity of the cross-edge deficit from the first opposite endpoint. [Inherited ruling-deficit lemma](reference/LORENTZ.md)

For the endpoint slacks \(d_A=j^2-|P-A|^2\ge0\) and \(d_C=(q-j)^2-|P-C|^2\ge0\), expansion gives
\[
2q(j-j_0)=d_A-d_C,\qquad
B_*=U+(1-t/q)d_A+(t/q)d_C,\qquad
D_*=2K(H-Y)+2\beta(q-j)+d_C .
\]
Thus \(B_*\ge U\) when \(0\le t\le q\). If \(\beta\ge0\), \(q-j\ge H-Y\) gives \(D_*\ge V\). If \(\beta<0\), substituting \(j-j_0\) leaves nonnegative coefficients \(-\beta/q\) and \(1+\beta/q\) on \(d_A,d_C\), provided \(q+\beta\ge0\), so again \(D_*\ge V\).

The gradient of \(U\) is \((-2(a-ty/q),-2tH/q)\), and that of \(V\) is \((-2b_-y/q,-2(K+\beta_+-b_-H/q))\). The inherited guards check these signs, \(q>t\), \(q+\beta>0\), and \(E_*\le4\) for both choices of trial arc. Both expressions increase weakly as either \(X\) or \(Y\) decreases. At the upper-right corner \((w,z)\), either of the strict tests
\[
U>J_*,\qquad\text{or}\qquad U>0,\quad V>0,\quad UV>E_*
\]
therefore excludes every point with \(X\le w,\ Y\le z\) from the trial upper arc. Strictness allows the small perturbations from limiting infima to actual regular cut levels. See [the inherited quadrant lemma](reference/QUADRANT.md) and [the horizontal-cut construction](reference/DOUBLE-HORIZONTAL.md).

This explains the observed gap in the distance test. For example, near the center of the old root-62 pocket at \(L=2.052\), the focal sum for the left upper arc at \(X_L=0,\ Y\approx .199\) is about \(1.340\), below its allowed length \(1.367\). At the same corner the new comparison gives \(U\approx .573>J_*\approx .400\). The numerical example illustrates the predicate. All accepted leaves use interval enclosures.

## Replay

From this directory, run the complete cover with two single-threaded jobs at nice level 19.

~~~sh
nice -n 19 python3 verifier/replay.py 2055
~~~

The inherited domain gives
\[
\frac{5-L^2}{2L}\le t\le\frac{L^2-1}{2L},
\]
which lies in \([0,1]\) at the replay lengths here. The other four coordinates \(f,j,\beta,v\) and their contractions are the inherited T-pattern enclosures. [T-pattern parameter bounds](reference/STRETCH.md)

The runner compiles with assertions enabled, fast math and contraction disabled. It checks every root \([i/128,(i+1)/128]\), each process exit status, zero unresolved leaves, and the binary-tree identity. It reports a complete cover only after all 128 distinct roots have run. New leaves use the inherited outward-inflated binary64 interval operations and require correctly rounded basic arithmetic and square roots. The cover and tests are standalone C++17 plus Python 3 or a POSIX shell for the drivers.

Run the pocket certificates and the negative control with one command.

~~~sh
nice -n 19 sh verifier/replay-pockets.sh
~~~

The pocket control checks closed boxes enclosing both previously printed failures at \(2.052\) and the six printed pairs at \(2.055\). The negative control feeds the new quadrant test a ceiling that includes its arc endpoint \(C=(0,H)\). All eight pocket checks returned CLEAR. The endpoint-containing quadrant returned FAIL with process status 1 as expected. The wrapper distinguishes that result from an unexpected pass, an infeasible input, or a build error. [Pocket replay receipt](pocket-results.log)


## Higher-target diagnostics

The same predicate cleared roots 61–66 at \(L=2.060\). I stopped the exploratory sweep with 37 of 128 roots cleared while roots 31 and 32 were still subdividing in the \(t\approx .24\)–\(.26\) region. This establishes an extension through the original pockets at \(2.060\). The global certificate ends at \(2.055\). [Partial 2.060 replay receipt](replay-2060.log) A deterministic 600,000-draw sample produced zero unresolved cases out of 422,629 accepted inputs at \(2.060\), and eight unresolved inputs out of 427,835 at \(2.065\). All eight had \(t\) between \(0.2475\) and \(0.2604\). These diagnostics measure coverage by the predicate suite. The sampled inputs satisfy the verifier's initial relaxation and need not correspond to embedded bands. [Dense sample receipt](sample-higher-dense.log)

# Exact dilation of a candidate worm in a fixed polygon

This is a finite version of the convex section in [the angular argument](../extremal/angular.md). A short certificate gives both inequalities for one path. It can establish failure of a smaller homothet or certify a quantitative separation between a path and its reflected partner. It does not establish that the input shape is the best possible universal cover.

Use the same convention \(100 n_i\cdot y\le h_i\) as in the [upper proof](../upper/soundness.md), now with raw integer normals \(n_i\) and offsets \(h_i\). The path vertices are \(X_j/D\), with \(X_j\) integral. Each edge is charged the ceiling of the square root of its integer squared length. Their sum must be at most \(D\). A path of length less than one is an admissible obstruction, since it can be extended or scaled to unit length. The computed dilation is for the listed path itself.

For a pair \(z=(c,s)\) write \(R_z=\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)\). The certificate supplies rational \(z\ne0\) and translation \(t\) satisfying
\[
 100 n_i\cdot(R_z X_j/D+t)\le h_i \quad\text{for all }i,j.
\]
Then the path fits under a direct rotation and translation in the dilation \(\rho K\), \(\rho=1/|z|\).

Conversely, for a triple of side indices take the positive balanced weights \(w_i\) given by coherently signed complementary determinants, and choose one path vertex \(j_i\) for each. A row in the plane of rotation coordinates is
\[
 b=\frac{100\sum_i w_i(n_i\cdot X_{j_i},\det(X_{j_i},n_i))}
                 {D\sum_i w_i h_i}.
\]
Balance and positive denominator are checked. A placement of the path in \(rK\) with rotation \(R_e,\ |e|=1\), implies \(b\cdot e\le r\) for every row, simply by summing the three corresponding inequalities. A finite cycle of rows \(b_1,\ldots,b_m\) is checked for
\[
 \det(b_i,b_{i+1})>0,\qquad
 \det(b_i,b_{i+1})^2\ge\rho^2|b_i-b_{i+1}|^2
\]
including the last-first pair. Each successive polar angle increases by an amount strictly between zero and \(\pi\), so the cycle winds at least once. For every \(e\) some segment between consecutive rows intersects the positive ray through \(e\). Its supporting line is at distance at least \(\rho\) from the origin. Taking the dot product along that ray proves that at least one row has \(b_i\cdot e\ge\rho\), hence \(r\ge\rho\). No assumption that the cycle is the complete hull is needed.

[check.py](mini-input/check.py) verifies the displayed statements with integers and rational arithmetic. It reads only the polygon and one JSON file. Run it on each reflected path separately and check that the input coordinates are reflections. The [search](mini-input/opt.cpp) uses numerical angles and a local optimization of edge directions and lengths. [cert.py](mini-input/cert.py) rounds paths and constructs rational certificates of the exact dilation for those rounded paths. The optimizer and constructor are untrusted. Starting data include numerical initializations from Cutler's [supplement](https://doi.org/10.5281/zenodo.25544530), straight, cup and zigzag families, and random chains. The final proof depends only on the rational data accepted by the checker.

## An exact asymmetric three-link test for the new fifteen-sided shape

For the proposed [A1 polygon](../batches/multi2/mini-input/worm/A1.txt) use the path \(W\) through the following points in order, divided by \(10^{12}\).
\[
 (0,0),\quad (114449175896,116190885597),\quad
 (616998506813,149324321097),\quad
 (897011274517,330045858260).
\]
Write \(\bar W\) for the reflection in the horizontal axis and \(\ell\) for the sum of the three Euclidean link lengths of \(W\), including the common denominator. The two unit-length tests are \(W/\ell,\bar W/\ell\). Let \(\rho\) denote the minimum homothetic scale of A1 admitting the indicated path by direct motion.

**Proposition.** Let \(p,q\) be the rational numbers \(1/(c^2+s^2)\) from the first two entries of the placement fields of the [first record](../batches/multi2/multi208/worm/exact/1.json) and [reflected record](../batches/multi2/multi208/worm/exact/1r.json), respectively. Then
\[
 \rho(W/\ell)^2=p/\ell^2,\qquad
 \rho(\bar W/\ell)^2=q/\ell^2,\qquad
 p/q=1.005656758920134971\ldots .
\]
In particular any universal homothet of A1 has area at least \(p|{\rm A1}|/\ell^2\). A contraction of A1 by 21420 parts per billion or more is impossible, even using only three links.

**Proof and receipt.** The [small verifier](../batches/multi2/mini-input/worm/check.py) and [mirror comparison](../batches/multi2/mini-input/worm/pair.py) accepted these two records in job b60c00f6c644. See [lines 119–123](../batches/multi2/multi208/worm/details). The recorded paths have six vertices. The two target paths before normalization retain indices \(0,1,3,5\) only. Inspection of the last three entries of **every** row in the two cycles shows that all chosen vertices are retained. The dual comparisons are therefore unchanged. Both placements restrict, so the two exact dilation costs are unchanged as well. The length is at most one by shortcutting. The expansion of the ratio uses integer division with truncation. Finally \(p=0.999957162512551771\ldots>(1-21420/10^9)^2\), giving the contraction limit. No assertion that this path attains the global maximum for A1 enters the result. \(\square\)

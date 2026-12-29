# Independent desk review of Theorem 9

Reviewed [perimeter.md](../extremal/perimeter.md) and [perimeter_check.py](../extremal/perimeter_check.py) on 2026-12-29 UTC. I took the stated [Theorem 6](../extremal/pressure.md) and the published sector theorem as inputs. I checked the matrix, geometry, sign argument and rational inequalities by hand, and read the short checker line by line. I did not execute the checker or reprove those two input theorems. I found no material error.

## Record-wise and conditional facts

There is a direct check of the image inclusion and positivity. For \(w\in K\), set \(F(w)=\sum_i p_i(h(u_i)-u_i\cdot w)Y_i\). The coefficients are nonnegative with sum one, by balance and normalization. Hence
\[
 M(w-w')=F(w')-F(w)\in O(Q-Q)\subset K-K .
\]
Since \(K-K\) is bounded with interior, each eigenvalue of \(M\) has modulus at most one. Symmetry and trace one then force positivity in the semidefinite sense.

Fix the body axis \(e\) before conditioning. For almost every path under the one law of Theorem 6, disintegrate over that path (including its marks where present). One can now use any one of its oriented diameters as first axis. The interval indicator has squared norm \(\tau\le1\), so the conditional dyad dominates \(\operatorname{diag}(d^2/\tau,0)\). The triangle difference body contains the stated disk. Between visits, the variation in the transverse coordinate is at most \(\sqrt{\tau^2-d^2}\) since the integral of \((\xi,|\eta|)\) has norm at most \(\tau\). The transverse coordinate returns to its original value, so the range is at most half this variation. The two tails and the unrestricted maximum over \(\tau\ge d\) give the stated \(a\) bound.

The quarter integrals are nonnegative because \(S\) contains \((1,0)\). Their sum is \(\operatorname{per}(TQ)/d-2\) by central symmetry and additivity of integrated support under Minkowski addition. The closing chord of the transformed path is at most \(d\). The same \(S\) serves every conditional placement of this one path. Both the arc-length argument for projective directions and the double-angle monotonicity in (18) survive arbitrary orthogonal frame choices.

## Sign accounting

When \(R>0\), assign \(+R\) probability \((1+c/R)/2\). If \(R=|c|>0\) the sign cannot change. For \(R>|c|\) either sign is covered by the \(k_0\) bound, since \((1/2-a)^2/(1-a)\) decreases up to \(1/2\). This augmentation preserves the original matrix law and gives \(\mathbb E C=B\). For a small sign, its expected absolute contribution is at most the displayed square root by (17) and Cauchy–Schwarz. The other sign contributes at most this plus \(|B|\).

For the two large signs the Cauchy–Schwarz estimate gives \(\sum_\pm (L\pm B)^2/(8p_\pm k_\pm)\) on the left. We have \(p_\pm k_\pm\le k(1\pm x)^2/2\), and \(\sum p_\pm k_\pm=k(1+vz)\le k(1+x^2)\). If neither probability vanishes, \(|x|<1\). Multiplying by \(2k(1-x^2)^2\) gives exactly the manuscript's inequality. On substituting the proposed strict negation of (19), the determinant of the resulting two-variable quadratic form is \(x^2(1-x^2)^2(2-x^4)\), including the semidefinite equality at \(x=0\). No mixture of different paths' support budgets or separately chosen laws enters this calculation. The unconditional isotropic expectation for this very same law is essential at the end.

## Constants and optional quantitative consequence

The three determinant budgets follow from \(2|K|\), with the unconditional one using \(\pi<22/7\). The sector's reflection symmetry converts improper placements into direct ones. The checker uses exact fractions throughout. Its angle test is the squared inequality \(\Delta^2(1+m^2)\le y^2\). Its square-root eliminations have the needed sign tests, and \(g'(y)=1/(4y\sqrt{(1+y)/(2y)})\le1/(4y)\). I verified all three rows by hand, including the close determinant test on the last row and intercept test on the middle row. Expanding the final polynomial gives precisely the three coefficient tests in the checker.

For a quantitative form using only the checked inequalities, put
\[
 \delta=\min\left\{ m(y-1/2)-\frac{43}{200}(1-y)-2\sqrt{4k_0(1-y)+2k_0^2},
 \ \frac{m^2(y-1/2)^2-2r(1-y)-r^2/2}{m}\right\}>0 .
\]
In the second case divide the squared slack by \(m(u-1/2)+L\le 2m(u-1/2)\le m\). Both cases give conditional mean at least \(1/2+\delta\sin W\) for the long paths. Positivity on all records then gives lower mass \(2\delta\sin W/(1+2\delta\sin W)\) for the strictly shorter paths. This strengthening uses no extra numerical threshold.

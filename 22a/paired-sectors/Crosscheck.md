# Independent checks and attempted failure cases

## An unrelated certificate for the one missing crossing count

The main geometric proof and the following one-line repair share the upstream estimates, but their **additional** losses come from disjoint steps. Use either alone. In Lower §7 the Gaussian ball overlap integral was bounded below by replacing $\operatorname{erfc} X$ with $e^{-X^2}/(\sqrt\pi X)$, $X=2\sqrt\eta R$. Two integrations by parts give

$$
 \frac{e^{-X^2}}{\sqrt\pi X}-\operatorname{erfc}X
 =\frac1{\sqrt\pi}\int_X^\infty t^{-2}e^{-t^2}\,dt
 \ge \frac{e^{-X^2}}{2\sqrt\pi X^3(1+3/(2X^2))}.
$$

Indeed the integral equals $e^{-X^2}/(2X^3)-(3/2)\int_X^\infty t^{-4}e^{-t^2}\,dt$, and the last integrand is at most $X^{-2}$ times the original integrand. This is spare **positive** overlap and is subtracted from the budget. Multiply by $p_0 h_0 R^3$, where $p_0=16/(9\pi^2)$, $h_0=1.23110$, $\eta=.091067$. The extra deduction is at least

$$
 \frac{p_0 h_0}{16\sqrt\pi\,\eta^{3/2}}\,
 \frac{e^{-X^2}}{1+3/(2X^2)} .
$$

For $4.3959<R<4.3960$, $7<X^2<7.1$. The first factor exceeds $.28$ by $\pi<22/7$, $\sqrt\pi<1.773$, $\sqrt\eta<.302$. Also $e^{7.1}<(2.72)^7/.9<1250$ by the exponential series. The deduction exceeds $.28(.0008)(14/17)>.000184$. It is taken before the same outward rounding as in Lower §7, so all subsequent errors were already covered. At 49 and 6.115691 this leaves margin greater than $.000114$ even without an angular argument. The derivative estimate in Sector gives $C_{22a}\ge6.1156912$ from this check alone, since the increase is at most $.000096$ and the enlarged 49-radius still lies in the displayed interval.

## Independent rational checks of Uniform §4

For hand reproduction clear the denominator of each polynomial. Use the following integer coefficients of $10^9 P$, with zeros omitted, and denominator 1 unless specified.

* $P_0$ has coefficients $1635843697,76970327,1018564514,-16844751610$ at powers $0,1,2,4$.
* $P_1$ starts with the same first two. At powers $2,4,7$ use $(-2855486,-1517806860,-14657000000)$ in the first row and replace the first of those three by $-7536486$ in the second.
* For $P_2$ start with $(1635843697,76970327,1018564514,-1284401610)$ at powers $0,1,2,4$. Subtract $q(y^2+(9298/10000)y^5+(9298/10000)^2 y^8)$, with $q=1026101000000/985$ or $1026101000$, respectively.

For a coefficient list $c_j/b$ of $10^9 P$ and $y=u/v$, use $\sum c_j u^j v^{8-j}/(10^9 b v^8)$, and for the derivative use $\sum_{j\ge1}j c_j u^{j-1}v^{8-j}/(10^9 b v^7)$. Direct integer substitution gives the following values multiplied by $10^{12}$ and truncated toward zero. Each displayed number differs from its exact scaled value by less than one.

| $u/v$ | $10^{12}P$ | $10^{12}P'$ |
|---:|---:|---:|
| 1000/3857 | 1648153697138 | −569156423313 |
| 1/4 | 1648084285542 | −44368928734 |
| 10/41 | 1648044703889 | −36394982855 |
| 441/2000 | 1648143348448 | 45569425 |
| 2/11 | 1647994912212 | 38090360003 |

The first derivative in the table is for the polynomial only. Its extrapolation to smaller radii is unnecessary and would not justify the exponential bound. Uniform uses the exact function's derivative there. As a separate cross multiplication the floors of $10^6 A^4(1.64816)^3$ and $10^6(4/3)^4(4\cdot3.14159265)^3$ are 6271653405 and 6271689325.

## Failure tests

1. **Do not assume angular equidistribution.** A long thin tube viewed from one end can occupy a very small solid angle. In Sector the radius-$2.6R$ ball costs a factor $2.6^3$ when converting areas to volumes. The remote part is charged separately. Ignoring that factor invalidates the inference.
2. **Do not apply the improved multiplicative coefficient at 4.04.** At that radius $3(1.143909)/(4R^2(.985)(1-.9298/R^3))>.0541$. This exceeds the kernel certificate cap $.054$. Using the additive comparison through 4.1 fixes the gap.
3. **Do not extend the polar estimate to infinity.** Its sublevel coefficient grows linearly in $R$. Above 5.5 the original large-radius bound suffices. The old polynomial at $y=.2205$ without the new gain exceeds $1.64816$ by more than $.0007$. Hence the improved middle comparison is substantive.
4. **Exclude fake double counting.** The ellipsoid gives exact angular cancellation even if its points lie in a favorable sector. Count only points outside it for any new angular saving. The two geometric proofs share this saving and cannot be added. At the outer kink the correction derivative can approach its old lower bound as $|u|\to1$. A spatial improvement uniform in direction would fail. The polar-volume proof charges just these near-axial directions to a small subset of the same angular sector.
5. **Split components and boundary chords.** Arbitrarily distant split components invalidate any unconditional diameter cap. Both arguments use a pair-tail cost with arbitrary $q$ before claiming a gain. For a round unit circle, complementary arcs of length $\pi$ end exactly at distance two. The strict short-arc rule, open unit disks and measure-zero boundary in the ordered integral accommodate this equality.

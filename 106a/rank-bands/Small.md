# Direct small-defect contradiction at 0.1106

Work on a strongly connected extremal sequence as in [Rank.md](Rank.md). Use WD v2 §8 with β≥0.1106, δ=1/9−0.1106=23/45000, α>.33, α≤m/2 and L=κ₃. This note treats 0≤c≤.007. All terminating decimals are rationals. See [Proof.md](Proof.md) for the preliminary reduction and [Middle.md](Middle.md) for the remaining range.

Put r=(3α/m−1)₊, k=c²/2. The excess cost above m/3 is at most E=mrL/3. The basic saving up to m/3 from WD §8.3 is
$$
 A=\frac{c(1+c)}{18}+\frac{c(2-5c)^2}{72}\ge .109c .
$$
At any upper bound H for κ₄ we have, for 0≤x≤1/12,
$$
 \delta+E\ge A+m x(1/4-H-x/2).
$$
This follows by integrating the cap over normalized ranks s/m from 1/4 to 1/4+x. The extension to m/3 is by a nonnegative upper bound even when α<m/3.

## Lower bound on L

Use g=1/2−α−c(α−c/2). We have g≤.17−.333r, and for r>0 even g≤.167−.333r. WD (21) gives H=2L+g. If L≤.0235 take x=.033. The constant part of the saving is at least .993(.033)²/2>δ, and .333x>L/3, impossible. Thus L>.0235. By WD (22) the first 11 removal steps have F_j≥.046, and B₁₁<.63<2α/m. We can take H=L+11k+g.

Suppose L≤.047. For r=0 use H≤.21727 and x=.0327. The saving exceeds δ since .993(.0327)²/2>δ. For r>0 use H≤.21427−.333r and x=.048. Then .993(.048)(.25−.21427−.024)>δ and .048(.333)>.047/3. Contradiction in both cases.

## Short image and residual cost

Since L>.047, the first 16 arguments F_j exceed .092. Thus B₁₆<.49, so by the actual image construction of WD (22) there is a sequence of words z with limsup |z|/n²≤ℓ=16k=8c² and limsup |Qz|/n≤b=.49m. One can choose a diagonal subsequence with the slacks tending to zero. For r>0 use [Singleton.md](Singleton.md) at i=16, with 3B−1≤.47, q≤.647. We obtain
$$
 E\le \frac{.47(.647)L c^2}{24(L-19k)^3}\le 6c^2.
$$
The last prefactor decreases with L and is below 5.91 at L=.047, c=.007. At c=0 the finite-step limit gives r=0. At r=0 the estimate on E is automatic.

## Degree and clique area

Put u=.215+12ℓ. At every t>u, the limiting lower minimum degree in E(t)[Qz], divided by n, is at least η=.0045. Indeed choose a regular time v slightly above .215 with v+11ℓ<t. By WD Lemma 5.2, f(v)≥.425 since 2(.215−.007²)/(1+.007)>.425, also true when f(v)=m. In [Rank.md](Rank.md), take N=12 and use P_m(y,f(v))≥P₁(y,.425) by the variational definition. The increasing majorant y↦y−P₁(y,.425)+.0045 starting at 1 gives y₁₂<.3296, contradicting α>.33. This argument also works for ℓ=0.

Take R(t)=(ω(t)−b/2)₊ and T=u+ℓ. By [Clique.md](Clique.md), we may use K=64 since (.5−.215)/.0045<64. Therefore
$$
 \int_T^\infty R(t)\,dt \le 32ℓ(.5-u-b/2)_+\le 32ℓ(.042).
$$
Truncate the gap integrand at height T on [b/2,m/3]. As in WD Corollary 9.2 the excess has limiting integral at most the last display, by the length of the portion of ranks above b/2 with gap greater than t. For s=my the WD linear upper bound is at least 1/2−y here. Thus relative to the linear upper bound the truncation saves at least
$$
 m\int_{.245}^{1/3}(1/2-y-T)_+\,dy
 =\frac m2(.040-13ℓ)^2 .
$$
The upper endpoint of the positive part is below 1/3 and above .245 for the stated c. The resulting net saving below 1/9 is at least
$$
 .109c+\frac{.993}{2}(.040-104c^2)^2 - 256c^2(.042)-6c^2
 \ \ge\ .0007944+.109c-20.884c^2>\delta .
$$
For the final inequality the quadratic is concave, and at .007 it equals .000534084. This contradicts β≥.1106.

The three short rational recurrences used above can be checked analytically using WD (8). The outward integer bounds are in [Arithmetic.md](Arithmetic.md). This argument needs no doubling certificate or numerical integration.

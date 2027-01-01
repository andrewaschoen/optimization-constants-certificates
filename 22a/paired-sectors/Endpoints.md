# The 29-crossing extension and checks for 6.12025

This completes [Paired](Paired.md). The [previous estimate](Uniform.md) supplies a comparison. The new derivation is an analytical estimate, conditional on the same corrected analytic and finite inputs. In this note lower-case $s$ in the kernel means $|z-w|/R$ for two uniform tube points, distinct from the smoothed-point radius in the polar calculation.

## 1. Crossing split

Set $A=6.12025$. A shorter representative can be dilated to $L=A c^{3/4}$ while retaining reach at least one and preserving its link type. Then $R^{12}=(3A/4)^4 c^3$. For the four endpoints below the floors of $(4R^3/(3A))^4$, by integer powering, are

| $R$ | 3.824 | 3.8566 | 3.8567 | 3.88 |
|---|---:|---:|---:|---:|
| Floor | 22023 | 24385 | 24393 | 26221 |

Compare with $28^3=21952$, $29^3=24389$, $30^3=27000$. Thus $R<3.824$ for $c\le28$, $3.8566<R<3.8567$ for $c=29$ and $R>3.88$ otherwise. The old additive mixture applies directly from 3.88 on. Only the short interval for 29 needs the next section.

## 2. Keep the test at physical scale 3.88

Let $S=3.88$, $\alpha=R/S$, and take set 1 in [Mixture §§1–4](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Mixture.md). At this physical scale the smoothing shifts are exactly those allowed by the set 1 table. The normal-disk displacement parameter is at most $1/S$ as required. All tube volumes in the proof remain the **actual** volumes $4\pi R^3/3$. In particular the ellipsoid fraction still uses $R^3$, and the radial estimate in Paired §5 is

$$
 Z\ge\frac{P L}{S}\mathbb E F(\alpha s)
     \ge\frac{P L}{S}\mathbb E F(s),\qquad P=1.143909 .
$$

The second inequality uses monotonicity of the extended profile. After factoring out $L^2/R^2$, we can therefore subtract any coefficient through $3P/(4RS)$ times $F(s)$.

The old set 1 proof alone does not certify the kernel derivative at this smaller $R$. To remedy this, put

$$
 \theta=\frac{R^{-2}-S^{-2}}{2.1^{-2}-S^{-2}},\qquad
 0<\theta<.00505,\qquad
 \delta=(1-\theta)\frac{3P}{4S^2}< (1-\theta)\,.057 .
$$

This coefficient is available by the previous paragraph. The interpolation below concerns the derivative **lower bound** and the edge kernel without the Gaussian. It is not interpolation of the Gaussian itself.

* **Derivative through 2.** In [Lower §6](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Lower.md) use the common lower bound for $-s^3 K_R'(s)$ with $x=s^2/6$, namely $8\varphi/(3\pi)+12x^2(H-G-(.6/R^2)G_k)'(x)$, taking $\varphi=.055$ through .5 and $.963$ above. This bound is affine in $R^{-2}$. At $S$ the [set 1 test](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/mixture.py) bounds it below by $.057 s^3|F'(s)|$ with positive buffer. At 2.1 the [old confinement test](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/confinement.py) bounds it below by zero. The convex combination proves monotonicity with the coefficient $\delta$ on all smooth pieces. The kernel is continuous across the splice of the flat part and at the profile nodes through 2.
* **Jumps beyond 2.** The bare kernel $K^0_R$ omitting the Gaussian is affine in $R^{-2}$ here and decreases through $\sqrt6$, by the same old derivative bound. At each downward jump just after $u=2.04,2.10,2.15$, the set 1 check at $S$ gives

$$
 K^0_S(2)-K^0_S(u)>.057[F(2)-F(u+)]+g_S+.00001 ,
$$

where $g_S$ is the actual positive Gaussian subtraction at 2. The code uses an upper bound for this subtraction, which is **at most** .00022. We do not substitute .00022 as a lower bound. At radius 2.1 the bare drop to 2.04 exceeds .002 by the old confinement test and increases through every later jump. Interpolation therefore covers the required profile drop plus $(1-\theta)(g_S+.00001)+.002\theta$. To see that this pays for the new Gaussian let $g_R=\lambda R^2 h_0(\eta/\pi)^{3/2}e^{-4\eta R^2}$. Since $4\eta(S^2-3.8566^2)<.066$ and $.005<\theta<.00505$, we have

$$
 g_R-(1-\theta)g_S\le g_S(e^{.066}-1+\theta)
 <.00022(.066/.934+.00505)<.000017
 <(1-\theta).00001+.002\theta .
$$

The actual kernel decreases between jumps through $\sqrt6$. The initial plateau through 2.04 needs no change. This proves the edge comparison.
* **Tail and angular charge.** We have $g_R<.00020$ directly, using $R^2\le3.88^2$, $(\eta/\pi)^{1/2}<.171$ and $\exp(4\eta R^2)>\exp(5.3)>200$. The two old bare comparisons $K_R^0(2)>.167$, $K_R^0(2)-K_R^0(2.24)>.022$ hold at this radius by Lower §6. With $\delta<.057$ and $F(2)=.15470$ this gives the same continuation loss $>.0129$ past 2.24 as in Uniform, including the $.142$ distant tail. The charge for the two sectors in Paired thus applies without any reduction.

The resulting ball deduction is at least

$$
 \frac{16R^4}{9}\delta\langle F\rangle
   > 1.02142\,(1-\theta)(R/3.88)^2 R^2>1.004 R^2 ,
$$

where $1.02142(1-.00505)(3.8566/3.88)^2>1.00404$. The additive ellipsoid deduction $14.657/R^3$ uses the true tube volume and the old cumulative masses independently of $S$.

## 3. Seven scalar comparisons

Use Mixture (2) with $m=1.635843697$, $b=.076970327$, $t=1.018564514$, $d=1.28960161$, $e=1.13813712$, $\eta=.091067$, $I_0=15.56035$, $a=.9298$. These letters are the scalar parameters from the old proof. We bound the normalized upper budget

$$
 m+by+ty^2-(d-e\exp(-4\eta/y^2))y^4-J(R)y^4,\qquad y=1/R .
$$

Use the original fixed deduction $I_0$ for $c\le28$. Row I of Paired gives $J(R)=Q R^2+14.657/R^3+.0362I_0$ with $Q=1.004$ at 29, $1.02142$ from 3.88 to 4 and $1.026101$ from 4 to 4.1. For $R\ge4.1$ the deduction is $1.026101 R^2/[f(1-a/R^3)]$, with $f=.968,.971,1$ on the three consecutive ranges below. The last range is unchanged from Mixture.

For $R\ge3.824$, $4\eta R^2>5.3$ and $\sum_{j=0}^{13}5.3^j/j!>200$, so $e\exp(-4\eta R^2)<.0058$. Write $D=d-.0058$ and use

$$
\begin{split}
 P_0(y)&=m+by+ty^2-(D+I_0)y^4,\\
 P_1(y;Q)&=m+by+(t-Q)y^2-(D+.0362I_0)y^4-14.657 y^7,\\
 P_2(y;f)&=m+by+ty^2-Dy^4-\frac{1.026101}{f}(y^2+a y^5+a^2y^8).
\end{split}
$$

The geometric sum in $P_2$ is a lower bound for the multiplier of the deduction. At smaller radii in the first row we use the exact exponential until bounding its value at the endpoint.

The last two columns are values multiplied by $10^{12}$ and truncated toward zero, with error less than one scaled unit. These are integer substitutions.

| Range | Polynomial | $y$ | Scaled value | Scaled derivative |
|---|---|---:|---:|---:|
| $c\le28$ | $P_0$ | $125/478$ | 1646853956994 | −595220070270 |
| $c=29$ | $P_1(\cdot;1.004)$ | $10000/38567$ | 1647276775601 | −75449993064 |
| $[3.88,4)$ | $P_1(\cdot;1.02142)$ | $1/4$ | 1646798037808 | −64948892484 |
| $[4,4.1)$ | $P_1(\cdot;1.026101)$ | $10/41$ | 1646879426925 | −55505525070 |
| $[4.1,5.25]$ | $P_2(\cdot;.968)$ | $531/2500$ | 1647279184216 | −19844881 |
| $(5.25,6.1]$ | $P_2(\cdot;.971)$ | $4/21$ | 1647181580412 | 20403533549 |
| $R>6.1$ | $P_2(\cdot;1)$ | $10/61$ | 1647218608888 | 48407492210 |

For replication, use coefficients of $10^9P$. Powers 0 and 1 are 1635843697 and 76970327. For $P_0$, powers 2 and 4 have coefficients 1018564514 and −16844151610. For $P_1$, power 2 has coefficient 14564514, −2855486 or −7536486 respectively, and powers 4 and 7 have coefficients −1847086280 and −14657000000. For $P_2$ take 1018564514 at power 2 and −1283801610 at power 4, then subtract $(1026101000/f)(y^2+a y^5+a^2y^8)$. For $y=u/v$ clear the common coefficient denominator and multiply by $v^8$ before integer evaluation, using $v^7$ for the derivative.

* For $c\le28$ the derivative of the exact normalized expression in $y$ is at most $b+2ty-4(d+I_0-e)y^3$ by $(1+x/2)e^{-x}\le1$. That cubic and its derivative are negative at $125/478$, and the derivative decreases thereafter. Hence the first endpoint suffices.
* In the $c=29$ row $t-Q$ is positive. Nevertheless $P_1''\le 2(t-Q)-12(D+.0362I_0)y^2<0$ on $y\ge1/4$. The other two additive polynomials are concave everywhere on the positive ray. All three derivatives are negative at the indicated left endpoints in $y$.
* The three $P_2$ polynomials are concave. At $.2124$ the tangent slope lies between $-.000020$ and zero. Over the fifth row the maximum is at most $1.647280+.000020(.022)<1.647281$. For the last two rows the positive derivative at the right endpoint in $y$ gives the maximum there.

All normalized upper bounds are strictly below $1.647281$. Cross multiplication gives

$$
 6.12025^4(1.647286)^3<6271.678<6271.689<(4/3)^4(4\cdot3.14159265)^3.
$$

The two outer values, scaled by $10^6$ and rounded down, are 6271676843 and 6271689325. It follows that $4\pi c/R^4>1.647286$, exceeding the upper budget by **more than .000005**. Thus smooth representative lengths cannot meet the cap. The approximation in [Links](Links.md) preserves link type and tends to the original length after restoring reach. Taking infima first over representatives then over all positive-crossing types gives $C_{22a}\ge 6.12025$. The margin in the ratio over 6.11781 is .00244. This does not require existence of a minimizer.

## 4. Audit details and negative controls

1. **Pricing the same pair tail twice would be invalid.** After the linear charge in Paired, the lower bounds per $R^3 q$ are .012164, .016329 and .053802 respectively, rounded down. The retained square-completion coefficients .012, .016, .053 yield losses below .000609, .000538, .000094 in the corresponding gain parameters. Using the entire original tail again would invalidate this step.
2. **One-sided angular concentration is possible in the local relaxation.** Equation (1) of Paired gives only a minimum. Two disjoint small balls of masses $p,1-p$ lying strictly in opposite sectors with all cross distances above $2.24R$ and own diameters below it give $q=2p(1-p)$ in the abstract probability model. At equal masses both inequalities are equalities. This is not claimed to be an admissible tube. It rules out improving the coefficient using only two masses and their ordered cross pairs. We charge the smaller mass and integrate the larger side to full threshold.
3. **The exterior requires the linear transverse sine.** At row II's outer edge, $T R_+B/.636<.898$ and $.898^2+(1.12/2.59)^2<1$. With only the older quadratic lower bound $.318 b^2/(Rs)$, even $b=1$ gives less than $.042$ there. That weaker bound cannot place this sublevel in the two sectors. The exact cutoff limit is essential to this version.
4. **Geometric ledger.** Substituting the upper rational proxies listed in Paired §4 gives the following further upper bounds for $(H_1,H_2,H_3,H_4)$, prior to rounding for the proof.
   * I gives $(.025500,.047303,.040440,.023593)$.
   * II gives $(.023762,.079491,.037508,.037302)$.
   * III gives $(.018877,.073032,.029412,.025406)$.
   In III one must allow more than .0730 in the second entry with these proxies. The proof uses .0731.
5. **The original profile cannot simply be applied at 29.** The unadjusted $3P/(4R^2)$ exceeds .057 at $R=3.8567$, and the derivative certificate stops at parameter $.6/3.88^2$. The physical rescaling and interpolation address distinct issues. Likewise the old Gaussian *upper* allowance .00022 cannot be used as a lower bound on a certified jump. The additional .002 bare drop at radius 2.1 provides the needed margin.
6. **Removing the paired charge fails the same endpoint test.** Keep the same test radii, $T$ and rational proxies. If both hemispheres are integrated independently to $T$, change the bracket of $H_3$ in row I to $2(10.6)$, and replace $C_e$ in $H_4$ by .0417, an upper bound for $(1.43/\pi)(8/15)(2/7)(.60)$. The two new entries are .050253124… and .037406577… with the row I proxies. There is no square-root cost in this control. The guaranteed gain becomes

$$
 .044(.975-.02549973888-.047302248-.050253124\ldots-.037406577\ldots)
       =.0358396857\ldots<.03585 .
$$

Even granting .03585 in place of .0362, the resulting $P_1(10000/38567;1.004)>1.647301$. The required comparison value is below $1.647288$ by $6.12025^4(1.647288)^3>(4/3)^4(4\cdot3.141593)^3$. Thus this independent-hemisphere calculation loses the 29 endpoint. This is a failure of the stated relaxation with the same constants. It is not an impossibility result for other estimates.

## 5. Scope of the further pass

The old lower inputs are precisely those linked in [Report](Report.md), with the two additional uses of the previous derivative and edge tests detailed in §2. The new argument requires no new numerical search, and the finite substitutions are provided above. It has not received outside review or a fresh replay of the predecessor certificates.

Equality in the two-mass inequality alone cannot exclude two small clusters. A stronger estimate at that step would need information such as a third occupied axial band interacting with these sectors, or a bound on overlap of their cross-pair events as the smoothed tangent varies. The present proof avoids assuming either. Its tightest scalar comparison is the multiplicative one near $R=1/.2124$, followed closely by the 29-crossing comparison. These are constraints on this proof only.

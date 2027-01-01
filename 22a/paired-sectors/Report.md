# Earlier estimate and common dependencies

Preliminary estimate, 31 December 2026. Unit tube radius. The corrected mixture inputs imply

$$
 \boxed{\displaystyle \inf_{K:\,c(K)>0}\frac{\operatorname{Rop}(K)}{c(K)^{3/4}}
                   \ \ge\ 6.11781.}
$$

This covers knots and finite links. It is a proposed improvement with an analytical argument using the existing computer-assisted inequalities. It has not had independent human review. The exact constant and attainment remain open.

## What resolves the requested obstruction

At 49 crossings and ratio 6.115691 the corrected estimate leaves less than .000070 in the unnormalized Gauss integral. [Sector](Sector.md) recovers **more than .031** from the angular estimate on axes where the retained projection count is exactly 49. The contradiction has margin greater than .03093. The geometric reason is that the smoothed curve can spend its entire angular allowance only when the projected radius points very nearly opposite its change of tangent. Inside the confinement ball those axes occupy too little volume, even after allowing every direction with excess crossings. Distant volume has already been charged to the kernel. The old crossing split then gives the explicit fallback $C_{22a}\ge6.1156913$.

An unrelated check in [Crosscheck](Crosscheck.md) retains one term in the Gaussian tail estimate and recovers more than .000184 by itself. This second proof clears the same threshold with the original crossing split. It does not rely on a projection-sector estimate.

## Stronger uniform result

[Uniform](Uniform.md) is the recommended argument. The same test function supplies an unused spatial derivative whenever the distance lies outside its inner kink. Near equality of both derivatives forces either a narrow shell or a narrow polar cap, each inside the same narrow longitude interval. The volume of loss below $x$, relative to tube volume in the specified ball, is at most $200 x^{3/2}$ for $0<x\le.021$. Integrating gives a gain of .015 times the weighted total curvature apart from the tail. The old continuation pays for every tail probability, with more than $.029R^3 q$ to spare. The proof ends with five rational comparisons and an explicit normalized margin greater than .000006 at 6.11781. This leaves .002119 in the length ratio above the requested target, after taking both infima.

[Links](Links.md) supplies the topology and analytic bookkeeping. It includes the directionwise short-arc removal, the period-$2\pi$ edge case, cross terms of the total Fourier measures and the approximation of reach-one links. [Crosscheck](Crosscheck.md) gives the independently expanded integer arithmetic and failure tests. In particular the multiplicative coefficient cannot be increased at the original 4.04 threshold without a new kernel test. The switch at 4.1 keeps it within the original certificate.

## Dependencies and scope

The analysis uses the following sources. The [supplied source manifest](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/SHA256SUMS) identifies the local version. The public lower-bound release is [f3390f5, README and replay information](https://raw.githubusercontent.com/andrewaschoen/optimization-constants-certificates/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/README.md).

* [Lower §§1–7](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Lower.md) supplies the corrected Fourier comparison, tensor transfer, monotone kernel continuation, ball overlap and coefficients. [The coefficient audit](https://raw.githubusercontent.com/andrewaschoen/optimization-constants-certificates/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/audit/Lower-audit.md) identifies the expansion. No step uses the earlier disputed 6.128 or 6.138 calculations.
* [Local](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Local.md), [Disk](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Disk.md) and [Gain](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Gain.md) supply the weight, the cumulative masses and the separate constant .1438. These use the corrected [VK analytic framework](https://github.com/ArseniyVarlamov/ropelength-crossing-number/blob/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141/preprint/main.tex).
* [Mixture §§1–5](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/Mixture.md) and [mixture.py](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/mixture.py) supply the corrected angular test, ellipsoid, radial mixture, disk bounds, derivative caps and jumps. The proof uses the published bounds as inputs, including $Q_1=1.02142$, $Q_2=1.026101$, the additive 14.657 and multiplicative .9298. The [old integer split](https://github.com/andrewaschoen/optimization-constants-certificates/blob/f3390f5ffce112224dc0f35f8e3b1b1fd26501b3/22a/lower/budget.py) is used only by Sector and the Gaussian fallback. Uniform replaces that split.

The five scalar substitutions were checked by a separate integer expansion. The three routes share the corrected upstream work. No new replay of the upstream certificates is claimed.

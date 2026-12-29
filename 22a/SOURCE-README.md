# Progress on 22a after Zenodo v1

**Working mathematics · 29 December 2026 · unrefereed**

In the unit-radius convention the proposed bounds are
$$
 \boxed{6.1156906<a<8.5688308233495},\qquad
 \liminf_{c(K)\to\infty}\frac{L(K)}{c(K)^{3/4}}\ge6.15268.
$$
These results postdate the [public preprint](https://doi.org/10.5281/zenodo.25746535). They have separate proofs and checks. The [GitHub pull request](https://github.com/teorth/optimizationproblems/pull/1643) was merged. The [project page](https://teorth.github.io/optimizationproblems/constants/22a.html) lists the published upper bound with an asterisk. The [lower-bound issue](https://github.com/teorth/optimizationproblems/issues/1641) challenges the Fourier comparison used in two earlier certificates. The values 6.138 and 6.128 remain possible as inequalities. This folder makes no claim of independent human verification or priority.

## What the estimates force

**Finite knots.** [The new confinement argument](lower/Mixture.md) gives a diagnostic for a narrow length budget. If a nontrivial unit-thick knot has length at most $6.115691\,c^{3/4}$, it must have bridge number two and 49 crossings. Its entire centerline fits inside a ball of radius 9.847. After dilation to the budget, fewer than 0.00056% of directions retain more than 49 crossings under the short-arc rule. These conditions do not imply that such a knot exists. The numerical threshold is a limitation of the estimate.

A finite knot would attain the infimum if $a<6.15268$. Indeed an approaching sequence then has bounded crossing number, so only finitely many knot types occur. This observation also shows why improving the large-crossing estimate alone is insufficient to settle 22a.

**Large knots.** [Spherical diagrams](Perspective.md) bound the leading crossing count by the mean distance of the tangent lines from a single viewpoint. The estimate survives a vanishing amount of rope escaping to large distances. With radial limiting position density the quotient is at least $4\pi^{3/2}/3$. If the unoriented tangents are also locally isotropic it is at least $32/3$, which exceeds the known upper bound. This rules out a radially distributed and locally isotropic minimizing family. It leaves open anisotropic limits, multiple concentrations and finite minimizers.

**Average versus minimum crossings.** The preprint gives a limiting excess of at least 22.344% for the constructed embeddings before tightening. The additional [topology notes](topology/main.tex) study whether that effect persists outside the construction. They first compare writhe with Rasmussen's invariant, then split the limit into translated concentrations. The [signed-field argument](topology/general-gap.tex) gives a strict gap between unsigned and absolute signed integrals at positive normalized crossing density. The transfer to actual crossing number uses $c(K)=|s(K)|+o(L^{4/3})$. A general comparison for all knots remains open.

**Upper construction.** [The residual calculation](upper/Residual.md) recovers part of the helicity discarded by a polynomial minorant in the submitted degree-58 field. The [variational analysis](upper/Vortex.md) also gives a floor above 7.9246705 for the smooth meridional model's formula. That floor applies to this model alone. One would need additional arguments to control other constructions and what happens when a knot is tightened.

## Verification path

Start with [Lower.md](lower/Lower.md) and its [local estimates](lower/Local.md). Then read [the disk average](lower/Disk.md), [the chord correction](lower/Gain.md) and [the mixture proof](lower/Mixture.md). [Near.md](lower/Near.md) explains an earlier crossing split and supplies two auxiliary arguments used in the final proof. The coefficients in the earlier notes are retained for reproducibility.

Use Python 3.10 or later, from this directory. The scripts use only the standard library. They raise errors explicitly and do not require assertions to be enabled.

~~~sh
(
  set -e
  cd lower
  for f in verify.py disk_average.py gain.py near.py mixture.py budget.py
  do
    python3 -I -B -S -O "$f"
  done
)
(
  set -e
  cd upper
  python3 -I -B -S -O verify_c22a_v1.py upper.json
  python3 -I -B -S -O remainder.py
  python3 -I -B -S -O angular.py
)
~~~

The finite checks passed in the research runs. The last two lower-bound checks include both mixtures, the interval bounds on the disk integrals, the Bernstein tests for the radial kernels, the integer split and the numerical conditions in Section 6. The upper data file is the same one used in the public certificate. All the analytic and topological arguments still require review, including Gu's realization, the Fourier comparison, the new curvature tests and passage to the continuum limits.

The topology sources compile together from the topology folder with Tectonic and main.tex. They are a separate research draft. None of the numerical bounds uses the proposed writhe comparison.

## What would settle the global question

The exact value and whether a finite knot attains it remain undetermined. For the finite cases one can test whether a two-bridge knot can maintain the projection counts and spatial confinement above simultaneously. For unbounded crossing numbers the strongest unresolved step here is to replace signed crossing information by a bound on the unsigned crossings forced by topology, allowing oppositely oriented strands and more than one spatial concentration.

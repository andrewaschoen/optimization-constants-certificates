# A paired-sector lower bound for the tight knot constant

**Proposed lower bound for the tight knot constant, 31 December 2026**

$$
 \boxed{C_{22a}\ge 6.12025}
$$

This is a gain of **.00244** over the previous 6.11781 estimate. It applies to knots and finite links under the same unit-radius convention. At the new cap the normalized crossing budget is below 1.647281 while the required crossing term exceeds 1.647286. The proof covers both infima, without assuming an extremizer exists.

### Why the paired estimate helps

At a smoothed point, low loss outside the test ball requires a direction close to one of two opposite poles. A point in one sector and a point in the other must be more than $2.24R$ apart along the tangent alone. If the sector probabilities are $m_+,m_-$, the old distant-pair probability $q$ therefore satisfies $2m_+m_-\le q$. Charge one third of the loss threshold on the smaller side using $\min m_\pm\le\sqrt{q/2}$. On that side only two thirds of the original threshold remains to be integrated. The proof pays for the resulting square-root term from the amount left after the linear tail charge.

The sharp local obstruction is the equal-mass two-cluster probability model. Stronger bounds on that product would require information about where the rest of the tube lies or how the sectors at different tangents overlap. The gain here uses the two-mass inequality as it stands. With the same parameters and both sides priced independently the 29-crossing scalar comparison fails.

### Reading and checking the argument

1. [Paired](Paired.md) gives the derivative estimates, three radial ranges, two-sector bound and the four volume integrals. It retains .0362 times the fixed curvature deduction on the small-radius branch. In the next ranges the multiplicative deduction uses denominator factors .968 and .971.
2. [Endpoints](Endpoints.md) repairs the exceptional 29-crossing radius. It keeps the physical scale 3.88, then interpolates the certified derivative **lower bound** and the bare edge drops between parameters at 2.1 and 3.88. The Gaussian is bounded separately. Section 3 has all seven integer substitutions and §4 includes the failed independent-hemisphere control.
3. [Links](Links.md) and the [first-pass dependency list](Report.md) still apply. The two additional uses of the old certificates are the derivative bounds from the original confinement test and the bare drop of .002 at 2.04. The latter matters because the older Gaussian ceiling is an upper bound only.

The previous [Uniform](Uniform.md) and [Sector](Sector.md) results stand separately. The savings in this pass replace overlapping terms. They must not be added to those earlier estimates.

### Verification and ownership

The new inequalities were checked symbolically, including the cutoff limit, both volume normalizations and the interpolation buffer. Tiny arithmetic checks included the weighted third moments, the polar cutoffs, the integer polynomial values and derivatives, and the final cross multiplication. The upstream numerical proofs remain inputs. No new batch test is needed to derive the bound, and no new independent human review or upstream replay is claimed.

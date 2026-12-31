# Cube overlaps and the translative packing density of the regular tetrahedron

Andrew Adams Schoen · 31 December 2026 · Unrefereed proof submitted for review

## Result and scope

**Theorem.** Among all packings in three dimensions by translates of one regular tetrahedron, the supremum of upper densities is $18/49$. For translates of one regular cuboctahedron it is $45/49$.

The proof bounds a sum of eight local overlap volumes by a constant plus a contribution from six face integrals. Place an auxiliary cube at each center. At most two such cubes cover a point. Excess pair overlap can be paid for by uncovered volume, measured in the six directed coordinate directions. The main issue is how much to assign to each corner of a cube when several incoming neighbors point toward the same corner.

No periodicity, saturation, generic position, lattice reduction or a priori bound on the number of defects enters the upper bound. All finite decimals in inequalities represent exact rationals. Each part below includes its proofs. For optional exact scalar checks, run `python3 -IB audit.py` in this directory. The [checker](audit.py) uses only the standard library. It tests 175 polynomial inequalities, endpoint evaluations and identities with rational arithmetic. For an inequality on an interval it substitutes the unit-interval parameter and converts powers to Bernstein coefficients. The coefficient at index $i$ of the monomial $t^j$ in degree $n$ is $\binom{i}{j}/\binom{n}{j}$, zero if $i<j$, by the binomial theorem. If the signs are inconclusive it bisects, with a hard failure at the depth limit. Three interior tangencies are checked by exact factorization as positive multiples of squares. The controls include an interior violation with positive endpoint values and a zero endpoint tested against a strict inequality. The script does not verify the geometric argument.

1. [The volume identity and the local geometry](01-geometry.md) give the normalization, lower bound, directional gaps, projections and separation tests.
2. [Distributing the charges](02-charges.md) gives the sharp bound for occupied corners and identifies the exceptional vacancies.
3. [One face using its full area](03-area.md) proves the basic and reduced estimates for occupied corners.
4. [Inactive faces](04-inactive.md) settles all configurations with at least one inactive face.
5. [Two full faces](05-band.md) treats an occupied intersection of two such estimates.
6. [Two marks and diagonal vacancies](06-pairs.md) pays for a vacant corner with two marks and treats any two vacancies sharing a face.
7. [Three marks](07-triples.md) treats a vacant corner with three marks by using either a full face or one adjacent corner.
8. [Simultaneous use and conclusion](08-assembly.md) verifies the remaining interaction of opposite vacancies and completes the proof.

The route through the proof depends on counts at just one center. If three corners or more are vacant, the bound follows from the volume of an individual overlap. After Part 4 the only remaining case has six active faces. For two vacancies sharing a face use Part 6 directly after the estimates of Parts 4 and 5. Otherwise the possibly exceptional vacancies are isolated or opposite, and their four-corner neighborhoods are disjoint. A full face used at one vacancy can still meet the other neighborhood, which explains the final joint estimates.

## Attribution and verification

Groemer gave the attaining lattice and Hoylman proved its optimality among lattices. We include the short verification of the construction to fix all scales. For background on local upper bounds and the conjectured equality, see [Zong’s 2014 paper](https://doi.org/10.1016/j.aim.2014.04.008) and his [later approach via finite optimization](https://arxiv.org/abs/1805.02222). The proof of the upper bound uses elementary geometry, integration over lines and inequalities in real variables. No Fourier certificate or numerical optimization result is an input.

Andrew Adams Schoen selected the problem, directed the research and authorized submission of validated results. OpenAI Codex developed and wrote the proof. Within this research project the original 102f work supplied the cube-volume reduction, local comparison problem, projection and separation estimates and the simultaneous face arguments. A separate Codex analysis in the project supplied the active-face decomposition, charge functions, single-vacancy and diagonal estimates. The final synthesis and checks were automated. No independent human review or formal verification is claimed.

* H. Groemer, [Über die dichteste gitterförmige Lagerung kongruenter Tetraeder](https://doi.org/10.1007/BF01418873), *Monatshefte für Mathematik* **66** (1962), 12–15.
* D. J. Hoylman, [The densest lattice packing of tetrahedra](https://doi.org/10.1090/S0002-9904-1970-12400-4), *Bulletin of the American Mathematical Society* **76** (1970), 135–137.

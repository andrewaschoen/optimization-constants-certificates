# A sharp constrained solution of the Lebesgue universal covering problem

Private research result, 29 December 2026. The equality is for a prescribed circumscribed octagon. No reduction of the unrestricted problem to this case is assumed.

## Theorem

Let \(\ell=\pi/3,\ e(\theta)=(\cos\theta,\sin\theta)\). For \(0<a\le\tan(\pi/12)/2\) put
\[
 \psi=2\arctan(2a),\qquad
 \mathcal P_a=\{z:z\cdot e(\theta)\le\tfrac12\quad
  (\theta\in\{0,\ell,2\ell,3\ell,4\ell,5\ell,-\psi,4\ell-\psi\})\}.
\]
A universal cover is a convex region containing a copy of each convex planar set of diameter one under an independently chosen Euclidean isometry, reflections allowed. Define
\[
  C(a)=\inf\{|\Omega|:\ \Omega\subseteq\mathcal P_a,\quad
                     \Omega\ \text{is a convex universal cover}\}.
\]

For \(a=125314243603025/10^{15}\) there is a unique closed convex minimizer \(\Omega_a\). Its complete boundary and area are given by the explicit construction and equations below. In particular
\[
 0.84408098544462<C(a)<0.84408098544505 .
\]
Thus the unrestricted Lebesgue universal covering constant is less than \(0.84408098544505\). The lower inequality is restricted to \(\mathcal P_a\).

## Exact specification and proof

Use the [construction and motion argument](MANUSCRIPT.md) §§1–7 with the following exact substitutions.

1. Use [the limiting parameters](notes/limiting-parameters.md) for \(b_0,c_0,\delta\) and the bottom root. The two top equations fix a collinear T,R,U and a zero intercept at U. Both statements hold exactly. Drop the second of the coincident adjacent normals at R in §4. In §6 the affine bound is strictly positive at R and zero at U. Its use is confined to exits on the open chord, so strict positivity there suffices.
2. Use the [nonagon parameter](notes/nonagon.md) for \(B_*,\Delta\). It gives a zero intercept in §7. The strict distance from the interior exit to the opposite contact makes the projected inequality strict. No limiting sign ambiguity occurs.
3. These substitutions preserve every other strict inequality and every hypothesis of the construction. The interval verification is given below. The same initial alignment, selection lemma and second alignment therefore put an arbitrary input in all cuts simultaneously. Let \(\Omega_a\) denote this region.

An exact value for \(C(a)\) is the following expression. Take the cyclic list \(\mathcal L\) of vertices in §3, the six triples of arc endpoints and centers \(\mathcal A\) there, and the algebraic curve \(\Gamma\) there, all with the specified substitutions. With \([x,y]=x_1y_2-x_2y_1\), write \(s_{XYo}=[X-o,Y-o]\). Then
\[
 2 C(a)=
 \sum_{XY\in\mathcal L}[X,Y]
 +\sum_{(X,Y,o)\in\mathcal A}\bigl(\arcsin s_{XYo}-s_{XYo}\bigr)
 +\int_0^1[\Gamma(t)-U,\Gamma'(t)]\,dt .
\]
The first sum is over consecutive vertices. The second uses the principal inverse sine. This is the exact area of the constructed cover by Green's formula with chord corrections.

For necessity, let \(\Omega\) be any closed convex universal cover in \(\mathcal P_a\). The disk is necessarily centered at 0 in the hexagon. The following steps prove the area inequality and its equality case.

1. [The two-placement lemma](notes/hexagon-rigidity.md), §6, applies to every aligned constant-width body with weakly one-sign g and prescribed slant signs. The perturbation is performed on the input. It is valid even when the unperturbed test has a continuous set of alignments or an interior double zero. The lemma treats proper and improper motions separately.
2. The [compulsory inner path](notes/compulsory-arcs.md) follows using the equilateral triple, a symmetric pentagon and a symmetric heptagon in two positions each. This already supplies every piece of \(\Omega_a\) except the two sectors \(H\) to \(T_e\) and I to \(P_l\).
3. The [critical nonagon](notes/nonagon.md) and [one-parameter family](notes/nine-family.md) prove that the whole first sector has area at least that of the candidate. Even if some points of its arc are omitted, the forced alternatives elsewhere in the same sector cost strictly more area. Equality therefore recovers that entire sector.
4. On the second sector the [asymmetric pentagons](notes/pentagons.md) force one of two points for every parameter in a continuous strip. The [area comparison](notes/top-comparison-independent.md) uses convexity in the central band and a change of variables of determinant one on the outer bands. The tiny possible deficit close to the critical coordinate is either excluded by convexity or more than paid for in the central band. Equality forces the complete top profile.

The sectors have disjoint interiors. Every other angular interval already contains the candidate's full radial segment. Summing proves the lower inequality and shows that equality recovers all radii by continuity. Conversely the region constructed above is admissible and attains the area. Taking closures preserves area and the ambient closed constraint. This proves the theorem. \(\square\)

## Proof certificate and review

[One-file checker](batches/main1/mini-input/proof.py), [input hashes](receipts/main1i-inputs.sha256), [run log](receipts/bfbcaf112fe3/run.log), [exit code](receipts/bfbcaf112fe3/exit-code). Run the checker using Python 3.10 or newer, standard library only, with assertions enabled.

```
python3 -I -B batches/main1/mini-input/proof.py
```

The checker performs no optimization. It works in outward fixed-point intervals of scale \(10^{50}\) with exact integer arithmetic. The interval primitives and differential enclosures are explained in manuscript §8. For this version the free curve area uses [the three-integral estimate](notes/limiting-parameters.md), which encloses the velocities and accelerations at independent parameters. The two top equations are certified by a contraction on a tiny box. For a continuum of strict checks, the recursive routine divides a closed interval at an integer midpoint, with that midpoint in both halves. Any unresolved branch aborts. It used 4,963 leaves for the asymmetric pentagons. The printed area interval, rounded outward above, is sharper than the final area assertion. The separate numerical tuning experiment after the proof pass in that log is not a premise.

See the independent static reviews of [the initial boundary argument](reviews/first-cut.md), [second alignment](reviews/turn-referee.md), [compulsory path](reviews/forced-review.md), [nonagon family](reviews/sector-review.md) and [top sector](reviews/top-review.md). The last reviewer studied the master proof source before the run. The hash list for the reviewed source and that for the successful run agree. These are internal AI reviews and a separate execution by the lead. They are not external peer review or a proof-assistant formalization. For the literature and priority context see [primary sources](SOURCES.md).

## Open step

There is no justification here that an arbitrary area minimizer has three unit widths 60 degrees apart, two further tangent lines, or this value of a. Indeed the full unrestricted problem allows all of those features to change. A candidate with different a is being investigated separately.

## Stability in the common slant

The same sharp description holds for **all a in an open neighborhood** of the value in the theorem, with the parameters and area varying continuously. Keep the rational root boxes fixed. The contraction inequalities at the center and over the entire rectangle are strict, and the opposite signs at the endpoints of the lower bracket are strict. All defining functions are continuous there. The finite strict checks for each geometric and area comparison persist for sufficiently small changes in a. This assertion needs no stability of a subdivision algorithm: fix the finite successful cover by full cells, or parametrize each closed interval affinely by \([0,1]\) and use compactness for each strict continuous inequality. The incidences, weak signs at endpoints, exact zeros and coincident normals are identities at the chosen roots. The remaining analytic comparisons use only the same open conditions. Thus a root of each kind still exists, with the top one unique in its box. The supporting-line argument of the nonagon theorem again gives uniqueness of the lower one, so both depend continuously on a by compactness of their fixed boxes. The area formula gives continuity of the optimum. This establishes an interval of constrained sharp results without an assertion yet about its endpoints or a minimizer over all slants.

## A sharper certified rational slant

The same statement, including uniqueness at a fixed slant, now holds for
\[
 a_c=\frac{125310885334202342208827172535249372}{10^{36}},\quad
 0.844080985437009<C(a_c)<0.844080985437062 .
\]
The unconditional upper bound is the latter endpoint. Use this a in every definition. The top box of radius \(10^{-24}\) now has center
\(10^{-32}(3683787156715118126832687120160,12569184596728596551505366345741)\).
Use \(10^{-32}408100976482198694028949320447\) as the bottom center with bracket radius \(10^{-26}\). These are rational box centers. The proof is identical, with 1024 cells for the area of the free curve. All strict checks for these parameters, including the limiting equations and the matching lower bound in the octagon, are made by the single file

~~~sh
python3 -I -B batches/localmin/mini-input/limiting.py
~~~

[Input hashes](receipts/lmin11-inputs.sha256) and [receipt](receipts/79cb99b30d8b/run.log), lines 1–43, ending in the area comparison pass. The combined job returned exit code 2. The two failures were in **separate** subsequent scripts for derivative estimates on an interval of slants. They play no role in this assertion. [Static reviewer](reviews/variation-review.md) compared this file to the earlier certificate. The result does not by itself settle optimization over a.


## The minimizing slant near the center

[The variation proof](notes/variation.md) now establishes a unique strictly minimizing slant \(a_*\) within \(10^{-18}\) of \(a_c\), characterized by the vanishing of the first variation of the explicit area. One has \(a_c-9\cdot10^{-21}<a_*<a_c-8\cdot10^{-21}\), and the optimal areas differ by less than \(1.1\cdot10^{-40}\). [Two independent transitions](notes/local-H.md) show this model is also a strict local minimum in Hausdorff distance among universal convex bodies in \(\mathcal H\), even if the two prescribed slant inequalities are removed. No global reduction to this setting is yet proved.

## Optimization over the whole slant family

**Theorem.** Among convex universal regions in any of the above \(\mathcal P_a\), \(0<a\le1-\sqrt3/2\), the unique closed minimizing model in normalized coordinates is \(\Omega_{a_*}\). In particular
\[
 \min_{0<a\le1-\sqrt3/2} C(a)=C(a_*)
   = 0.8440809854370\ldots,\qquad
 0.844080985437009<C(a_*)<0.844080985437062 .
\]
The coordinates and area in this formula are given by the implicit equations above and the [stationarity equation](notes/variation.md). The complete boundary is part of the result. In geometric terms the class consists of covers within a circumscribed regular width-one hexagon which also stay inside two supporting halfplanes of the central disk with outward normals separated by \(2\pi/3\), neither among the hexagon normals. One may normalize the unoriented pair and its offset using a rotation through a multiple of \(\ell\) and, if necessary, vertical reflection to replace \(\psi\) by \(\ell-\psi\).

**Proof.** The [small-slant exclusion](notes/low-slants.md), the [two middle ranges](notes/middle-slants.md) and the [large-slant exclusion](notes/high-slants.md) force every competitor of area at most .844081 into \(.122<a<.1275\). These arguments keep the full interval of rotations for every tested body and include both choices of chirality. The [central area obstruction](notes/central-forcing.md) bounds the competitor below by a signed reference area \(L(a)\), with \(L(a_c)=C(a_c)\). Put \(h=a-a_c\). The [divided remainder calculation](notes/central-remainder.md) gives
\[
 L(a)> C(a_c)+C'(a_c)h+.1h^2\qquad(h\ne0).
\]
The linear coefficient agrees since the two lifted systems describe the same local branch at the center. Substitution of the actual constructions gives the extra lifted coordinates, and the lifted Jacobians are invertible there. This estimate is strictly above \(C(a_c)\) whenever \(|h|\ge10^{-18}\) by \(|C'(a_c)|<10^{-19}\). For the remaining closed interval the [variation proof](notes/variation.md) gives the strict minimum, and the exact fixed-slant comparison gives uniqueness among closed bodies. Taking closures preserves the area. Finally the rational endpoints follow from the actual enclosure in line 7 of the first receipt below and the center-to-minimum error below \(1.1\cdot10^{-40}\). \(\square\)

### Computational record

Run the elementary checkers together with [verify_octagon.py](verify_octagon.py). This is a convenience driver for the checked source slices with frozen input digests. The scripts use outward integer arithmetic, integer square roots, explicit Taylor inequalities and interval differentiation. The logged runs are of the component scripts, with some unrelated trials in the same jobs. Every required numerical assertion belongs to one of the completed portions below.

| Subclaim | Receipt and lines | Input digests |
|---|---|---|
| Center, extra geometric localization | [79cb99b30d8b](receipts/79cb99b30d8b/run.log) 1–43, 84–87 | [lmin11](receipts/lmin11-inputs.sha256) |
| Wide root boxes and area derivatives | [511a96f2d3e2](receipts/511a96f2d3e2/run.log) 1–54 | [var2db](receipts/var2db-inputs.sha256) |
| Small-slant stars, middle ranges, central static tests | [511a96f2d3e2](receipts/511a96f2d3e2/run.log) 76–81, 861–886 | [var2db](receipts/var2db-inputs.sha256) |
| Small-slant areas, large slants | [b53a2ee4aa65](receipts/b53a2ee4aa65/run.log) 26–35 | [var3k](receipts/var3k-inputs.sha256) |
| Central geometry and divided remainder | [b53a2ee4aa65](receipts/b53a2ee4aa65/run.log) 457–486 | [var3k](receipts/var3k-inputs.sha256) |

The first failed small-slant area check contained a strict height test at zero, replaced by an identity in the proof. Only its preceding five successful star tests are used. The later area script retains all three ranges. The central calculation terminated on 32 slant intervals and the lower endpoint of the second divided remainder exceeded .10151 on all of them. This proves a constrained sharp theorem. It leaves the geometric hypotheses on an arbitrary minimizing cover open.


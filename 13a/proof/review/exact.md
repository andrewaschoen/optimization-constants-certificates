# Exact anchored extension, independent desk review

29 December 2026 UTC. I inspected [field.py](../proofs/exact/mini-input/field.py), [check.py](../proofs/exact/mini-input/check.py) and the fixed [anchor table](../proofs/exact/mini-input/anchors.py), with the mixed-area identity in [the earlier review](hinge.md). I read the generator for context. No jobs were run and no particular root polynomial, certificate or decimal was independently evaluated here. The verdict is conditional on checker acceptance for the specified input.

**Verdict.** I found no soundness defect in the claimed exact minimum over direct placements of the specified zigzag relative to the specified fixed anchor. The stronger conclusion that this angle is unique does not follow from the current tests. Describe the half-angle parameter and rotation entries as algebraic. The angle in radians need not be algebraic.

## Root and arithmetic

For nonnegative \([l,u]\), if a Horner tail belongs to \([a,b]\), its product with the input has lower bound \(al\) for \(a\ge0\) and \(au\) otherwise. Its upper bound is \(bu\) for \(b\ge0\) and \(bl\) otherwise. These are the choices in `bounds`. Opposite signs at the two endpoints and a strict derivative sign throughout establish a unique simple interior root \(\alpha\). All coefficients for polynomial division originate as fractions. The Euclidean recurrence updates the coefficient of the element being inverted in the Bézout identity, requires a nonzero constant gcd and rechecks the product modulo the supplied polynomial.

Irreducibility is unnecessary. A zero remainder proves zero at \(\alpha\). Every accepted nonzero sign follows from interval exclusion of zero. A true zero whose polynomial does not reduce to zero, or an invertible value whose representative is a zero divisor modulo a reducible polynomial, may cause rejection. Neither gives a false acceptance. Decimal truncation uses the same inclusion bound and a common positive scaled integer part.

One implementation constraint matters for reuse. `V.setup` replaces class-wide state. Never compare algebraic values returned from separate runs of `verify` after a new setup. The present command-line loop finishes the check and output of each record before the next setup. Save a separate rational enclosure or the full defining data for comparison across records.

## Global lower bound and the shared root

The balance follows identically by the planar determinant identity. Every divided determinant is quadratic or lower since the two normal families are \(rn\) and \(Zn\), with \(\det Z=r^2\). The three evaluations recover quadratic Bernstein coefficients even for endpoints in \(\mathbb Q(\alpha)\). Changing a common sign and subtracting the same lower polynomial preserve balance because all full edge normals sum to zero. The coefficientwise range polynomial \(B\) is strictly positive, and all shifted weights lie between zero and \(B\). Choosing one vertex on a fixed edge bounds a maximum from below. Taking coefficientwise minima of the already subtracted moving-edge expressions bounds their minimum from below.

The quartic product coefficients equal ordinary Bernstein coefficients times \(1,4,6,4,1\), all positive factors. Thus `min(F)>=0` proves
\[
  rB\,(2|P|-2A)+\sum_i c_i b_i\ge0
\]
on the **closed** interval, implying hull area at least \(A\) for every translation. Equality at an endpoint is allowed. Both occurrences of `*` decode to the identical root element. Exact consecutive endpoint comparisons, integer sectors, positive interval widths and the terminal check cover both quadrants without gaps. Exact attainment below is enough, even if other equality points survive. To prove uniqueness modulo half-turn one could additionally require a positive quartic coefficient on every interval and strict endpoint coefficients away from the designated root, accounting for the duplicated boundary directions.

## Attainment and handedness

Write \(v=(x,y)\), \(d=(u,0)\). The path order is \(0,v,d+v,d+2v\), of length \(2a+u=1\). The hull order used is \(0,d+v,d+2v,v\), with adjacent determinant \(uy>0\). Its half-turn about \((d+2v)/2\) explains the two-quadrant reduction up to translation. The normalized numerator in either sector is a rotation, and the mirror placement changes the sign of the second coordinate before a separate rotation.

For the proposed placement the two rows are \(a\cdot t+c=0\) and \(b\cdot t+f=0\). The displayed shift in the checker solves both by Cramer's rule with the correct signs and nonzero determinant. Any translation is allowed. The exact positive-part sum over both sets of full edge normals computes the attained hull area, ties included. No active-set optimality assumption is needed. The separate mirror test checks all vertices against all original anchor inequalities. To infer a strict handedness separation also compare the anchor's own area with \(A\), as is possible by shoelace for these fixed inputs. The argument alone gives no lower bound of \(A\) for an unrestricted cover.

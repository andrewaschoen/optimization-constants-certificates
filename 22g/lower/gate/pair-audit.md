# Audit of the sharp winding bound

I find no substantive gap in [pair.md](pair.md) or its use of [winding-audit.md, §7 and the scalar maximum of §4](winding-audit.md). The argument proves \(L\ge\sqrt3\,|m|\) for finite width-one reflected strips with nonnegative longitudinal rim lengths, positive panel means, and no transverse intersection of the relative interiors of projected creases. It allows either parity, arbitrary angular reversals and omitted gates, and needs no layer order. The result concerns the interpolated ruling line. It imposes no identification of \(m\) with the knot type.

I also obtain rigidity of equality under these hypotheses. Apart from reflection and choice of initial position, equality requires exactly \(3|m|\) successive equilateral panels of unit altitude, repeating on the same triangle. The argument is at the end.

## Conventions worth making explicit

1. In the general endpoint test one may take \(T\in[0,\pi]\) to be the angle between the two **directed** gate vectors with the matched material labels. For record masses, sums and (5), always use the actual **lifted** angular advance. It can exceed \(\pi\). The applications to endpoint estimates first force the lifted span below \(\pi\), so the numbers then agree. Reducing an arbitrary large record span modulo a turn before computing its mass would be incorrect.
2. In the sentence on the optimum in §1, for arbitrary pairs with \(S\le A+\delta\) the minimum allowed by (1) is \(\max(0,X_0)\) when the denominator is positive. For \(T< b-a\), \(D\) may be negative. All uses on advancing record intervals with \(T<\pi\) have \(T>b-a\), hence \(D>0\). The optimum here is for the scalar necessary condition. There is no assertion that all data attaining it extend to a folded ribbon.
3. For two material periods, replace \(L,m\pi\) in the accounting by \(2L,2m\pi\) before division. This takes care of a sign reversal of the directed ruling and the case of a single switch per physical period. At \(t=k\) in (10), the formula for \(R(k,k)\) uses \(k>0\), guaranteed by record selection.

## Records and actual material costs

Put \(\gamma=\arctan p\) on the developed cover. On each panel the fixed unit velocity has angle \(\theta+\sigma(\pi/2-\gamma)\). Thus \(\Delta\theta=\sigma\Delta\gamma\) there, with no sign condition on either increment. The angle can be lifted through each panel by this equality since \(\gamma\in(-\pi/2,\pi/2)\). For the reflected panel signs, \(z_i=-\sigma_i\gamma_i\), so \(v_i=\theta_i+z_i\) has steps \(v_i-v_{i-1}=2z_i\). The signed \(z_i\) are periodic even at a reversing material seam. Reflect for drift \(m\pi>0\). The zero-drift bound is immediate.

Records strictly exceeding the whole past exist in both time directions and are periodic up to translation. The interval of a record starts at the preceding actual walk value, at or below the preceding record height. Their union covers the line. Among records retain those whose left endpoint is strictly smaller than every subsequent record's left endpoint. Each discarded interval is contained in the record given by the last minimizer of left endpoints on the corresponding suffix. Positive drift ensures this minimum exists. The rule is periodic, the two endpoint lists are strictly increasing and the intervals still cover the line, so consecutive retained intervals meet. This confirms the earlier selection independently of the material sign pattern.

For any two actual gate times the two rim advances are \(L_{ij}\pm(p_j-p_i)/2\). Each bounds the corresponding planar endpoint displacement by the triangle inequality. Also \(2L_{ij}\ge\operatorname{Var}(p)\) on the interval, since \(p\) interpolates monotonically on each single panel. These statements hold across omitted gates, arbitrary changes of angular direction and reversing seams, using consistent labels on the cover.

## Two-gate test and homogeneous blocks

For nonparallel gates a transverse intersection of both relative interiors occurs exactly when each supporting line strictly separates the two ends of the other segment. If this fails, the normal components of the two matched displacements at one supporting line have the same weak sign. Their difference has absolute value \(s=r\sin T\) or \(R\sin T\), so one has absolute value at least \(s\). Even if this is the shorter displacement, the proposed tangential allowance holds because \(\sqrt{v^2-s^2}-v\) is increasing for \(v\ge s\). With \(H=|Q_j-Q_i|\), the necessary squared length is at least \(s^2+(\sqrt{H^2-s^2}-X)_+^2\). This is nondecreasing in \(s\). Substitution of the smaller \(s\) gives (1) in the note. Parallel contact permits the same inequality with \(s=0\). For \(X\le A\), expansion gives \(2X(A+\delta)\ge 2rR D\), with \((A+\delta)/(rR)=\cos b\,D+(1+\sin b)\sin(b-a)\).

I checked both the short version in §2 and the extended ranges of [the homogeneous theorem](winding-audit.md). The following details are useful for the latter.

* When \(X\le A\), use \(D=2\sin x\sin y\) and \(\sin(b-a)/D=(\cot y-\cot x)/2\). The inequality \(y\cot y<1\) is strict for distinct advancing records. At \(x\le.62\), \(\cot x>4/3\), and at \(x\le.716\), \(\cot x>1.14\). The second upper bound on \(y/X\) is \(.83+.716(1-.83\cdot1.14)<.869\). The factors multiplying \(1-y\cot x\) can be bounded from above since this difference is nonnegative.
* For \(X>A\), weight \(A\) by \(\tan(b/2)\) and \(r\sin T-\delta\) by 1 before normalization. The identity \(\tan(b/2)\tan b=\sec b-1\) gives the printed formula. The two ratios \((\cos x+k\sin x)/(1+k)\) exceed .75 and .72 respectively. For instance \(\cos .62>.813,\ \sin .62>.580,\ \cos .716>.754,\ \sin .716>.656\) suffice at the right endpoints, and \(1/1.38>.72\) at zero. Monotonicity in \(k\) and concavity in \(x\) justify these tests. Therefore \(X/y\) is greater than \(1.5(1-.62^2/6)>4/3\) or \(1.44(1-.716^2/6)>c\), respectively. The alternate normal-reach test gives strict bounds as well. In both endpoint ranges \(0<T\le1.432<\pi\), excluding accidental use of two copies of one physical crease.
* For consecutive same-sign records orient \(\gamma\) positively at the ends. Its variation is at least \(T=a+b-2r_i\) even when its net change is small. If the minimum \(t\) exceeds \(r_i\), split at that minimum. The variation of \(\gamma\) beyond \(a+b-2t\) equals twice the rises before it and drops after it. Their tangent increments cost at least \(\sec^2t\) per unit angle since \(t>r_i\ge0\). Thus \(\operatorname{Var}(p)\ge\tan a+\tan b-2\tan t+2(t-r_i)\sec^2t\ge\tan a+\tan b-2\tan r_i\). For \(t\le r_i\) the two net changes to and from the minimum already suffice. This proves the nonnegative edge excess in §7.2 without monotonicity of the physical walk.
* For the scalar bound \(f(v)=cv-\tan v\), its maximum occurs at \(\tan v=\sqrt{c-1}<.322\). The expression \((1+t^2)\arctan t-t\) increases in \(t\). At .322 the alternating upper bound is \(2t^3/3-2t^5/15+t^7/5<.0219<.022\). In particular \(\kappa=4/3-c>.2306\), \(\eta+.022/\kappa<.620\), and \(\eta+.044/\kappa<.716\).
* For all-low blocks, a split at a shared internal record subtracts \(\tan a_j-ca_j\le0\) from the two surpluses. Without such a split into two large parts, the first prefix reaching \(\eta\) supplies the disjoint small parts, with the initial-\(\eta\) exception handled in §7.3. If the direct bound is insufficient, the middle chain between the two maxima has larger endpoint increment at most \(\eta+.022/\kappa\) by subtracting the smaller maximum from the full mass. Adding its endpoint estimate and the two outer bounds subtracts exactly the two shared tangents. There is no double counting.
* Within a high group match each nonmaximal record, choosing one distinguished maximum even in a tie, to the adjacent internal overlap toward that maximum. Distinct choices use distinct overlaps. This leaves the maximum's entire surplus. Every small low chain chooses only one neighboring high edge. If the half-transfer criterion fails, \(A+2u<.716\) and the joined estimate leaves \(\tan A-cA\) intact, so the adjoining edge and low chain together contribute at least zero surplus. If it succeeds only the corresponding half of the group is needed. At a block boundary the outward half of the group is available for the endpoint. The two halves can both be reserved even when the group is a singleton. I found no use of a surplus on an unassigned edge.

## Joining the blocks

The gap across a switch has core length \(Z+(\tan a+\tan b)/2\). Every angular mass is the full interval union of its homogeneous block divided by two. Hence subtracting just the successive switch overlaps gives the angular identity, even in the presence of triple overlaps, by telescoping the strictly advancing right endpoints. The two flanking records of a shallow block have the same material shear sign. Their total core separation is \(C+Z_1+Z_2+(\tan h+\tan k)/2\). Subtracting half their absolute shear difference gives \(X=C+Z_1+Z_2+\tan h\). Their lifted angular separation is \(2w+h+k-e\).

Divide (7) by two before summing. Each switch edge contributes at most \(Z\) and each angular overlap at most \(c\Delta/2\), exactly the allowances in the two telescoping identities. A positive \(s(k)\) can occur only on a large neighboring block. Only its actual incident exterior half-surplus is used. This also covers two-block cycles and the same physical high record seen at both ends. With no switches the long-block comparison over arbitrarily many periods and division by the period count give the claimed coefficient.

## Scalar comparison at a shallow block

The active branch can even be taken as \(c(w-u)+s(k)\le2f(w)\) for \(0<w<\eta\). The strict bounds \(f(w)<(c-1)w\), \(f(w)<\kappa(\eta-w)\), \(f(w)<.022\) give \(u>.813w\), \(2u+k<\pi/2\), \(k<.66\). For the last estimate the quadratic lower bound at .66 exceeds .045. Thus \(T=2u+k+h<\pi\). In particular two flanking appearances of the same physical line cannot invalidate this endpoint test. The needed inequality is \(B+s(k)\ge cu+cw-C\), so (8) suffices. The numerical tests \((c-1)(1+1/.813)<.231\) and \(c+(c-1)/.813<1.23\) hold with \(c<1.103\).

For \(X>A\), the weighted average before the half-angle substitution is
\[
 \frac{\cos t\sec k-(1-\sin t)(1+\tan k)}
      {\cos t+1-\sin t}.
\]
Its value at \(u=0\) is \(\sec k-1\) and its derivative is at least \((1+\sin k+\cos k)/(2\cos k)\ge1+k/2\). The large-\(k\) test uses \(.16+.32^2/(2\eta)>.25\). For \(k\le.32\) the left-end coefficient \(1-k(1+k)^3/6-.4k\) exceeds .74. At the other end use \(\cos .32>.9492,\ .3145<\sin .32<.3146,\ \tan .32<.3315\) to get \(\sin(\pi/3+.32)-\tan .32>.647\). Concavity fills the interval.

For \(X\le A\), putting \(v=\tan h\) gives
\[
 D/\cos h=\cos k-\cos t+v(\sin k+\sin t)
          =(\tan u+v)(\sin k+\sin t).
\]
Dividing the denominator of (2) by \(\cos h\) now gives exactly (9). The numerator before adding \(v\)-terms is nonnegative since \(\cos t/(1+\sin t)\le\cos k\), and the full denominator remains positive. The dropped terms are indeed favorable. The derivative test for \(R+1\) has decreasing sign numerator \((1+\sin k)\cos t-\cos k(1+\sin k\sin t)\), so each interval minimum is at an endpoint. The three polynomial tests for the linear portions in (10) have the following strict lower values by rational substitution.

| Row | At zero | At \(p_0\) |
|---|---|---|
| \(K=.60,\ d=.45\) | .120 | .003 |
| \(K=.66,\ d=.40\) | .143 | .037 |
| \(K=.66,\ d=.45\) | .062 | .017 |

The polynomials are concave. The first two constant tests give \(.435/1.565>.24\) and \(.386/1.614>.17\). For the final quadratics on \([.19,.40]\), the first row of (10) yields \(.9u(\eta-u)>.0444\) and the second yields \(.8u(\eta-u)+(.23-.4u).076>.0448\) by endpoint checks. On \([0,.19]\) comparison with \(.231u\) follows at the two ends, strictly for positive \(u\). For \(u\ge.40\), \(\tan .40>.42\) gives \(2\tan u\sec^2u>.98\), so \(f\) is strictly decreasing there and the Taylor upper bound on \(f(u)+f(w)\) is strict. The possible loss satisfies \(2\rho(.60\rho-.028)_+\le.98\rho^2\) since \(.22\rho<.056\). This closes the scalar proof. The elementary trigonometric bounds here follow by the alternating sine and cosine sums on arguments at most .716.

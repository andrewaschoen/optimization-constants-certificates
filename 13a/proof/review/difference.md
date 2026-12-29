# Independent desk review of the difference-body arguments

I reviewed the three-test proof, the extension by independent rotations and [check.py](../diameter/diff/mini-input/check.py), then the mixed-area proof in [two-prices.md](../diameter/two-prices.md). I did not run the checker or inspect any completed certificate. The source review covers event completeness and error accounting. It cannot certify any particular computational threshold.

## Theorem 11 and the definition of asymmetry

The initial \(507/500\) proof is sound provided \(s(K)\) is minimized over **nonnegative** dilations, equivalently \(s\ge1\) by area. Without this convention, arbitrarily large negative multiples would qualify by translating and expanding \(-K\). The lower estimate for the hull of the hexagon and opposite unit vectors counts disjoint added triangles. Indeed if a point is in both single-point extensions, average its two representations with weights canceling the two exterior coefficients. This puts it in the original hexagon. The two larger absolute horizontal components of the half-length normals are \(\cos(\pi/6-\theta)/2,\cos(\pi/6+\theta)/2\). For the diamond the maximum in the displayed estimate is \(y|X-xY/y|+|Y|\), which gives the claimed absolute-coordinate bound. The link offsets are measured from the endpoint chord. Reflecting the inclination in an absolute-coordinate inequality permutes the two projected links, without changing any required placement. The consequences for \(s(K)\) follow from \(2A+2V(K,-K)\le2(1+s(K))A\).

The same proof reaches \(203/200\). Under the contrary area assumption one gets \(\cos\theta<9221/10000\) since \((1732/1000)(1/8+9221/20000)=10150386/10^7>203/200\). Then \(\sin\theta>3869/10000,\ x<63/1000,\ y>496/1000\). Hence \(496|X|+937|Y|\le519\). With these new coefficients in \(f\), one has \(f(\alpha)=(3472+5622\sqrt2)/11>1038,\ f'(\alpha)=(6559-2976\sqrt2)/11>213\). At \(t_0=\arcsin(39/100)\), \(df(t_0)>519\) and \(f(t_0+\alpha)>(92\cdot1038+39\cdot213)/100>1038\). This gives symmetric area \(>203/800\) and \(s(K)>104/99\) under the stated area cap.

## Independent rotations and the integer verifier

* Convexity gives \(D=K-K\supset R_\phi(W-W)\). When normalizing by a reflection of the entire configuration, a direct universal cover remains universal since both paths and their mirrors are required. To formulate a finite-family version, take the mirror closure of the checked list. The checker need not see a second copy of every path to imply a direct universal bound. A reflection-allowed bound for an asymmetric last test needs both chiral choices on each interval, unless its difference body is congruent to its mirror by a rotation. The existing checker only enforces one orientation per interval. Including both tests in the input library would by itself be insufficient for that stronger claim.
* Both hulls have an interior origin. For the chord hull this follows from opposite pairs and the rejection of dimension below two. Standard monotone chains remove collinear non-extreme vertices. A change of the cyclic labeled list requires a coincidence or a supporting collinearity involving both sources. Two vertices on the support from the same source must be adjacent in that source's strict hull. Each event equation is nonconstant because its normal and vertex are nonzero. On a complementary interval the constant terms of twice area come from same-source edges. The mixed determinants are positive because the origin is strictly to the left of each counterclockwise hull edge. Their second derivatives are their negatives. This proves concavity on each component, including a constant area when there are no mixed edges. Continuity handles the endpoints, simultaneous events and tangencies.
* The half-angle grid covers the required interval since \(2-\sqrt3<9/32\). The checker enforces consecutive positive-length tiles and both endpoints. The points with ordinate \(4330127018\) lie **inside** the regular hexagon, by their abscissae and the checked inequality \(16h^2\le3R^2\). Compare each rounded point with the true-angle rotation of that same rational inner point. This avoids any error for approximation of the radical. The derivative of \(2\arctan t\) is at most two, giving displacement at most \(Rw/2+\sqrt2\) after rounding. The residual disk radius is at least \(Rw/2+12/5\). Negating a rounded point is safe by central symmetry. The fixed diamond contains a disk of radius \(2R/\sqrt{29}>R/4\).
* The edge normal \((j-y,x-i)\) is outward, and the sine coefficient is \(n\cdot Jp\). The second orientation in the loop inverts the computed rotation, as required when the edge belongs to the moving source. For integer \(d=a^2+b^2\ge1\), replacing \(\sqrt{d-c^2}\) by the integer root divided by \(R\) causes Euclidean rotation-vector error at most \(1/(R\sqrt d)\), since the coefficient vector has length \(\sqrt d/d\). Each vertex error is at most \(1+\sqrt2<3\) after contracting and flooring. The unused fraction \(12/R\) of the disk of radius \(R/4\) supplies exactly three units. Convexity therefore puts every rounded hull in the true hull at that event. The zero rotation is covered too.
* The integer ceiling of each positive link is \(1+\lfloor\sqrt{d-1}\rfloor\). The length budget and chord-norm checks are exact. The area comparison uses twice area, with \(2R^2\) on the right and \(10^9\) on the left. The proof does not require the untrusted generator to find all events, because the checker recomputes both orientations of the edge/vertex pairing and both square-root signs using integers.

## Theorem 12

I checked the draft with target \(2057/2000\) and \(d=63/100\). Its mixed-area inequality has the correct factor. The four edge-length normals occur in opposite pairs in a centrally symmetric \(D\), so \(\frac12\int h_D\,dS_P=h_++h_-\). The counterclockwise next vertex after \((x,y)\) gives the stated negative-normal support by taking its negative. The derivative of \(3y/2+\sqrt3/8+\sqrt3 x/2\) is \(\sqrt3/2-3x/(2y)\ge0\) up to \(x=1/4\). At \(x=1/10\), \(y=\sqrt{24}/10>4898/10000\), giving a sum above \(10378/10000\).

The switch equation \(y=\sqrt3(1/4+x)\) gives \(64x^2+24x-1=0\), with nonnegative root \(a=(\sqrt{13}-3)/16\), \(b=(\sqrt{39}+\sqrt3)/16\) and \(c=1-a\). The stated bounds on \(a,b,c\) follow by squaring, as does \(s>77659/100000\). The stated \(r>10834/10000\) already follows from \(b>4985/10000,\ c>962/1000\). In (2) the increasing-branch derivative exceeds \(866/1000-52/100-(115/100)(100/489)>0\). On the opposite side the endpoint comparison follows from \(137\cdot15>11\cdot165\) with common denominator \(10^5\). For small \(Y\) the upper estimate \(975/1000\) is below \(2y\).

For the balance angle \(u\), \(f(u)=rs\) and \(f(u+\alpha)=2rds\). If the link angle crosses a right angle, dropping the absolute value of its cosine weakens the bound. The positivity and interval lengths in the concavity argument are sufficient. The lower rational substitutions in (3) give \((bd+cs)/2>53056729/10^8\), \(rds>53005529178/10^{11}\) and \(dc>60606/10^5\). In particular the narrowest comparison still exceeds \(53/100\). Finally \((2057/2000)/(2\cdot99/400)-1=1067/990\).

## An elementary strengthening by retaining both link supports

**Claim.** A segment and the two isosceles arcs with half-unit links and endpoint distances \(1/2\) and \(17/25\) force
\[
 |K-K|>83/80.
\]
Thus a centrally symmetric cover has area \(>83/320\) and an arbitrary universal cover of area at most \(99/400\) has \(s(K)>217/198\). This applies to both placement conventions.

**Proof.** Suppose \(|D|\le83/80\). Keep (1) of Theorem 12. The value at \(x=1/10\) just checked exceeds \(83/80\), so still \(x<1/10,\ y>489/1000\), and \(Y\le |D|/2<52/100\). Extend (2) to \(X\le68/100\) by taking the small-\(Y\) cutoff \(135/1000\). Below it the right side is at most \(975/1000\). Above it the increasing-branch derivative exceeds
\[
 866/1000-52/100-(118/100)(100/489)>0 ,
\]
and in the opposite-sign case \((137/1000)(135/1000)>(11/1000)(168/100)\). These are the only changes to that proof.

Take \(d=17/25,\ 7332/10000<s=\sqrt{1-d^2}<7333/10000\). Let \(\epsilon t\) be the signed endpoint inclination modulo \(\pi\), with \(\epsilon=\pm1,\ 0\le t\le\pi/2\). Insert the link vector at angle \(\epsilon t+\alpha\) into \(h_+\), and the other at \(\epsilon t-\alpha\) into \(h_-\). Reversing vectors is permissible since \(D=-D\). Their combined projections give
\[
 |D|\ge (yd+s)\cos t-\epsilon x d\sin t .
\]
For \(\sin t\le172/1000\), \(\cos t>985/1000\), and the right side exceeds
\[
 (106572/10^5)(985/1000)-(1/10)(68/100)(172/1000)
 =10380382/10^7>83/80 .
\]

Now set \(t_1=\arcsin(172/1000)\). For \(t\ge t_1\) use Theorem 12's uniform chord estimate and the same balance angle \(u\). On \([u,\pi/2]\), \(df(t)\) is bounded below by \(\min(rds,dc)>539/1000\). On \([t_1,u]\), when nonempty, the other endpoint value satisfies
\[
 f(t_1+\alpha)>(985/1000)(10443/10000)+(172/1000)(2875/10000)
 =10780855/10^7>1078/1000 .
\]
Here \(f(\alpha)=bd+cs>10443/10000\) and \(f'(\alpha)=cd-bs>2875/10000\) use the displayed bounds on \(s,b,c\) and \(b\le1/2\). At \(u\), \(f(u+\alpha)=2rds\) as before. Positivity and concavity show that the maximum in Theorem 12 exceeds \(539/1000\) throughout. Adding \(b>4985/10000\) gives \(|D|>83/80\), a contradiction. The consequences follow by the mixed-area inequality of Theorem 11. \(\square\)

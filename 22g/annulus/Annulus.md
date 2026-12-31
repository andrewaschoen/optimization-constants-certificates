# An analytic annular bound of 3361/1000

**Claim.** A width-one admissible annulus with disjoint projected fold segments and nontrivial core has length at least \(T=3.361\). The proof works for each finite competitor, without a uniform bound on the number of folds, a fixed knot type, or a symmetry condition. It does not use the previous numerical subdivision of the space of four angles.

## 1. Earlier inputs and notation

Assume a competitor has length \(L<T\). If necessary trim its width slightly and rescale, keeping the strict inequality. This gives the [strict model](../lower/gate/model.md) as in [the earlier proof](../lower/README.md). In particular side advances are positive and the lift and section arguments apply. On the trimmed strip (L1) provides transitive comparisons, (L2) makes comparisons consistent at a fold, and (L3) has no overlapping folds to resolve. See the model and width restriction in the earlier proof. Use the continuously transported ruling Q between material rims A and B and its lifted angle \(\theta\). The [winding estimate](../lower/gate/pair.md) gives zero winding, since the annular winding in units of π is even and \(T<2\sqrt3\). Write
\[
 k=2\sqrt3/\pi,\quad F=k\arctan\sqrt{k-1}-\sqrt{k-1},\quad
 m=\sqrt3-2F,\quad K=2T+4F,\quad S=K-4m<.051754.
\]
The [open span estimate](../lower/angle/sharp-span.md) for an arc of length P between actual folds is \(2P\ge k|\Delta\theta|-2F\). Thus the oscillation of \(\theta\) is at most \((L+2F)/k<3.088\). Its extrema occur at actual folds by monotonicity on each panel.

Use the [essential path of alternating lines](../lower/gate/dual-lines.md), in particular §§3–5 and 7. Along it four actual folds in cyclic order lie strictly on alternating sides of an oriented line. Between continuous pieces one fold at a time is replaced while fixing a common line. The lifted normal angle \(\nu\) can be followed through arbitrarily many turns. Only the essential path is used here.

In the upward normal coordinate the four folds are alternately low and high. The signed inclinations are \(\theta_i-\nu\), with one choice of angular orientation. We work in the acute cone where every Q has positive upward component and write each vector as \(r_i(\sin\theta_i',\cos\theta_i')\) in tangent and normal coordinates. Use \(x_i=|\theta_i'|\). The [diagonal lemma](Diagonal.md) gives endpoint charges on each edge, always orienting it from low to high. The signed shear used there changes sign on reversing the traversal. On the two edges incident at a low fold, one traverses forwards and the other backwards from that fold. At a high fold one arrives forwards and the other backwards. Thus their charges at a shared fold use **opposite** shears.

Write \(M,M_*,q_x\) as in that lemma, \(h(x)=kx+M(x)-m,\ h_*(x)=kx+M_*(x)-m\). Then \(h\ge0\) by definition of F. We have \(M'=-1-q_x^2,\ h'=k-1-q_x^2,\ h''=q_x(1+q_x^2)\). On \([0,\pi/6]\) the function \(h_*\) is concave. Both M functions decrease.

Two elementary tests from [pair balance](../lower/angle/balanced.md) will be used. Opposite physical folds of magnitudes t,u have \(\cos t+\cos u<T/2=1.6805\), by variation of their common outward rim. For an edge joining opposite **angular** signs of magnitudes t,u, \(2P\ge2\cos((t-u)/2)\). Indeed the two rim displacements have combined absolute normal components at least \(\cos t+\cos u\) by the low-high separation. Their combined absolute tangent components are at least \(\sin t+\sin u\), by taking their difference. Both tests extend by continuity to the endpoint of the acute cone.

## 2. An acute pose with both opposite pairs straddling zero

Put \(v=\max\theta-\pi/2,\ u=\min\theta+\pi/2\), so \(v<u\). Trim the path of normals to a passage from u to v with its interior in \((v,u)\), by taking a first v and a last preceding u. Finite piecewise linear motions in line charts suffice, since the supporting conditions are open. At u take an actual minimum fold. It is parallel to the line, so translate the line slightly if needed to put it strictly on one side while preserving the four signs. If unselected, replace the same-side endpoint of the material gap containing it. The gap has endpoints of opposite sides. At v do the same with a maximum. These replacements survive a small rotation inside the cone. At the new normal the old quadruple can be connected to the cut path by varying the offset, since admissible offsets for fixed strict signs form an interval. This gives a connected finite chain with the specified extra end poses, arbitrarily close to the endpoint normals.

At u the selected extreme has inclination \(-\pi/2\). It must have a strictly negative companion among the three others. Otherwise write the cyclic list as \((-\pi/2,t,b,z)\) with \(t\ge z\ge0,\ b\ge0\). Every other angle is below 1.52 by oscillation, and \(t>.573\) by the normal test. All following inequalities may be read as limits from the open cone since the strict separation survives rotation. Charges involving a zero inclination use its absolute magnitude.

If \(z\ge.10\), use open span on the two extreme edges, and the diagonal lemma on the two edges via b. They would require
\[
 K-k\pi >2M_*(b)+kt+M_*(t)+kz+M_*(z)
 \ge 2M(1.52)+2m+\min(0,h_*(.10))>3.345>K-k\pi ,
\]
where \(h_*(\pi/6)=2F\). For t use its full M price, and for z use concavity up to \(\pi/6\) and nonnegativity of h beyond. If \(z<.10\), use diagonals on both edges incident at z. By (2) there, those two charges at z alone sum to at least \(2\sqrt{4\cos^2(.10)-1}\). Use the diagonal on bt and open span on the remaining edge from the extreme to t. Together the latter two pay at least \(m+\sqrt3-2F=2m\), dropping the nonnegative b charge. These prices already exceed \(2T\). The claim follows. Reversing the angular signs gives a positive companion at the other endpoint. The strict companion signs persist on rotating inward.

Consequently along the chain there is a pose with two weakly positive and two weakly negative angles. Otherwise a strict majority sign would be locally constant on continuous pieces and unchanged at one-slot jumps. Assign zeros so each sign occurs twice. These signs cannot alternate. An opposite-angular-sign edge has price
\[
 2P\ge\max\{2\cos((t-u)/2),k(t+u)-2F\}>1.50
\]
by splitting at \(t+u=1.44\). If both magnitudes exceed .573, split instead at 1.77 and use \(|t-u|\le1.77-2(.573)\) below the split, giving \(>1.90\). Two small magnitudes at most .573 also give \(>1.90\) by the chord test. Each physical opposite pair contains at least one large magnitude by the normal test. Thus either at least two edges join large magnitudes or there is a large-large and a small-small edge. The four prices would sum above 6.80.

We may therefore use the signed inclinations
\[
                     (-a,-d,b,c),\qquad 0\le a,b,c,d<\pi/2
\]
in cyclic order, with slots 0 and 2 low. Start at the low negative slot and read toward the high negative one. There is no ordering assumption on the magnitudes. The same-sign edges 01 and 23 are both traversed from low to high.

## 3. Each crossing pays for its own two endpoints

Use the diagonal charges \(G_i\) on 01 and 23. Group each crossing edge 12 or 30 with the two charges at its ends, writing \(J=2P+G_x+G_y\) for the group with magnitudes x,y. The two J's sum to at most \(2L-2D\), where D is the total of the four nearest depths. We do not assume that the other crossing has large endpoints.

On \([.40,\pi/6]\), concavity and the endpoint values give \(h_*\ge2F>.04299\). Thus if \(x,y\ge.40\), open span gives \(J\ge2m-2F>3.335\).

Suppose \(x\le.40\). If \(y\le\pi/6\), the crossing chord gives \(J\ge2\cos(\pi/12)+4/\sqrt3>4\). Otherwise use a fraction \(\lambda\) of the diagonal bound for the crossing itself, and \(1-\lambda\) of its open span. For the x charges use (2) of [Diagonal](Diagonal.md) with opposite signs of p. With \(d_x=4\cos^2 x\), their weighted sum is at least
\[
  (1+\lambda)\sqrt{d_x-1+d_xp^2}-(1-\lambda)p
 \ \ge\ \sqrt{d_x-1}\sqrt{(1+\lambda)^2-(1-\lambda)^2/d_x}.
\]
The second step is Cauchy–Schwarz. On the y side
\((1+\lambda)M(y)+(1-\lambda)ky\ge(1-\lambda)\sqrt3\), by monotonicity for the two choices below. Thus
\[
 J\ge\sqrt{d_x-1}\sqrt{(1+\lambda)^2-(1-\lambda)^2/d_x}
                  +(1-\lambda)(kx+\sqrt3-2F)>3.39 .
\]
Use \(\lambda=1\) on \([0,.15]\) and \(1/3\) on \([.15,.40]\). It suffices to check both ends in each row, since \(d_x\) is concave and the geometric mean is concave and increasing in both nonnegative arguments, themselves concave. Even one such crossing would give \(2L>3.39+3.335>2T\).

Now the two open spans and four diagonal charges imply \(\sum h_*<S\). Write \(S_0=S-2F<.008761\). A remaining \(x\le\pi/6\) would leave \(h_*(y)<S_0\) at its crossing partner. Thus \(.74<y<1.20\) by convexity of h on the larger angles and substitution at those endpoints. But the improvement of the chord price over open span is at least
\[
  2\cos((1.20-\pi/6)/2)-k(\pi/6+1.20)+2F>S_0 ,
\]
more than the remaining allowance. Here the difference of the two prices decreases in both variables since k exceeds one. Therefore all magnitudes exceed \(\pi/6\).

## 4. The common inequality

Put \(E_i=G_i-M(x_i)\ge0\) on the two same-sign edges. The open spans on the other two edges give
\[
             2D+\sum E_i<\delta:= S-\sum h(x_i).                \tag{1}
\]
Every excess in a doubled edge length above its basic M-sum or open span is less than \(\delta\), since the sum of these four basic bounds is \(2T-\delta\).

By [signed separation](Separation.md) one opposite pair must be far. By relabeling, make its larger magnitude a. For slot 2 shift by two and reflect the tangent coordinate. For slot 1 read \((1,0,3,2)\) after a half-turn of the plane and swapping material rims. For slot 3 read \((3,2,1,0)\) with an additional tangent reflection. Reversing traversal and swapping rims together preserve p. These operations preserve the two same-sign edges and the near and far alternatives. We can also apply (1) afresh with these labels. The [last comparison](Cap.md) contradicts (1) in both orders of the remaining high inclinations. This proves the claim.

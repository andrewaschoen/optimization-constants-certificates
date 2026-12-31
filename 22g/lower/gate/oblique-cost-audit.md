# Audit of the sharp oblique variation estimate

The updated analytic argument in [oblique cost](oblique-cost.md) §§1–3 passes for the full range \(3+\sqrt5/3\le T\le4\), conditional on the separate geometric proofs of the floors. At \(T=3.8\) it gives **\(L>3.0308527\)**. I also give a qualitative strictness argument for the three listed floors in the physical model using the material phases. This does not yield a larger rounded constant.

## Updated uniform concentration and third row

The case \(T=4\) is immediate. Otherwise \(0<A<.254\) and \(8(1-\cos A)\ge(4-A^2/3)A^2>3.97A^2\). Also \(2\sqrt{\cos A(1-\cos A)}>1.38A\) by using \(\cos A\ge1-A^2/2,\ 1-\cos A\ge A^2/2-A^4/24\) in the two factors. The maximum test gains at least \(2(.38)^2(1.38)A^3=.398544A^3\). Two points of D at distance at least A give coefficient directions at distance at least \(.24A\). The additional cap then gives \(4\sin(.12 A)-.12 AT>(.12(3.97)-2(.12)^3/3)A^3=.475248A^3\). Hence the containing arc has length strictly below A, and the integration check below uses \(w-u\ge A>b-a\).

The angle bounds follow from \(\sin(B/2)=\sqrt3\sin(A/2)\) and \(.875-(.875)^3(.254)^2/6>\sqrt3/2\). In particular \(z<.35,\ u<.05,\ \sin z\ge(1-.35^2/6)(1+\sqrt3)A/2>1.33A\). The excess above \(L_0\) is less than \(A^3/(1.99\cdot1.33)<.378A^3\).

At \(T=3.8\) the degree-seven sine polynomials at \(.224,.39\) exceed \(.222131456,.380188414\), respectively. The lower expression with the given downward rounding equals \(3.030852728\). Since the optimized two objectives are bounded below by evaluating any tests in the first quadrant, these decimal checks are independent of whether the trial p itself exceeds A.

## 1. Original two-row concentration, integral and constants

For reference the former row-specific \((e,j,k,d_0)\) tests used \((.0062,.018,.095,.24)\) and \((.0052,.016,.090,.23)\). The updated argument above supersedes those choices.

At each direction S is the maximum of scalar products with a fixed set of coefficient vectors, and its maximum bounds their norms. On the H-circle one may rotate any supporting vector by a multiple of H. The two rows of the concentration test satisfy \(j\sin\alpha>e\) and \((4+j)\cos k<4\). Two points of D at distance at least \(d_0\) then give coefficient directions at distance at least .05. On either half of the longer gap one can integrate the whole cap above T, since \(H/4>\alpha\). On either half of the shorter gap use at least .025 in angle. The gain after division by two is \(4\sin(.025)-.025T>e\). The small diameter gives a containing arc by lifting either way from any member, since \(3d_0<H\).

At \(c=a-u\), the argument \(a-2u+H\) is inside the complementary high interval, while \(a+H\) is its high endpoint by continuity. This gives \(t(c-u)<2\le t(c+H+u)\). At \(c=b+u\) use the other endpoint and \(b+2u\) to reverse this comparison. A balance exists. The two arguments in Y are strictly inside the high interval whenever \(w\le s\le v\), by \(w-u>d_0\) and \(v+u+d_0<H\). The identity \(X(s)+Y(s)=(S(c+s)+S(c-s))/2\) gives the normalization of the integral. The central interval \([-w,v]\) has midpoint u, so the symmetric support estimate needs no reflection symmetry of t.

The change to \(p=z-2u,\ q=z+2u\) gives the two claimed sine objectives with strictly negative second derivatives at the two critical points. The angle ranges agree with the concentration and parameter inequalities. The excesses above \(L_0\) are at most \(.255^2/(16(1.99)(.338))<.0062\) and \(.228^2/(16(1.99)(.320))<.0052\) respectively.

For the first row \(.347-.347^3/6+.347^5/120-.347^7/5040>.34007815030\), and \(1-.093^2/2+.093^4/24-.093^6/720>.99567861\). The weaker sine bound printed in the note still gives \(F>3.008232\). For the second row the degree-seven lower polynomials at \(.2393,.4165\) exceed \(.237022631,.404562149\), so the displayed lower expression using the weaker decimals is \(3.01895301552\).

# Rounding for phase and edge bounds

With Q = 10^14 we use \(314159265358979\le\pi Q\le314159265358980\), and `at` encloses sine and cosine at an integer-scaled point in \([0,1.571]\) by directed rational Horner evaluation through degrees 23 and 22. The next terms are bounded by \(2^{25}/25!\) and \(2^{24}/24!\), both below \(1/Q\). Use \(c_0>1.10265\), which follows for example from the displayed upper bound on \(\pi\) and \(\sqrt3>1.73205\).

## Phase bound

Use [the phase cubic](../phase.md). For the largest absolute endpoint inclination x of an acute interval, the phase lower bound at x is a lower bound on all its inclinations by [the monotonicity argument](../balanced.md). Write \(s=\sin x,C=\cos x\). At zero the exact optimum is \(4/3\) since the test at this value is \(2(v-1/3)^2\). At positive x, multiplying the cubic for a proposed lower bound m by C gives
\[
 -C^2s\,v^3 + (1+C^2)C\,v^2
       + [(m^2-C^2)s-m C]v +(1+C^2-m^2)C-ms.
\]
It must be nonnegative on \([0,\cot x]\). The function `phase_test` takes lower bounds \(a,b,g,d\) for these four coefficients, in scale \(Q^3\). These give a pointwise lower polynomial on the nonnegative half-line. The two differences involving \(C^2\) are multiplied using the appropriate endpoint according to their lower bound's sign. The right endpoint t in the code rounds \(\cot x\) upward.

The lower polynomial has negative leading coefficient a and positive quadratic coefficient b. Require it to be strictly positive both at zero and at t. When \(g\ge0\), its derivative changes sign on the open positive ray only from positive to negative, so those endpoints suffice. Otherwise we require nonpositive cubic discriminant. If it were negative anywhere between the endpoints there would be two distinct roots there, plus a third strictly to the right since a is negative. This contradicts nonpositive discriminant. The discriminant formula in `phase_test` is homogeneous of degree four in the polynomial coefficients, so the positive scale does not affect its sign.

Starting from the valid trivial lower bound \(C\), `phase` tries sixteen bisections and raises its lower bound **only** on success. A failed sufficient test cannot add to the lower endpoint. On obtuse intervals use \(|\cos x|\) at the smallest absolute inclination x, with \(\cos(\pi-x)\) evaluated at an upward enclosure of its argument. A straddling interval gets zero. The signed lower magnitudes returned in the first field of `endpoint` serve only the rim test (3). Opposite or undetermined signs cannot make a sum whose absolute value exceeds one, so any acceptance here has matching known signs.

## Edge bounds

The two endpoint intervals give interval enclosures of \(m_0=|x+y|/2\) and \(h=|x-y|/2\). Round out, then intersect with \([0,1.524]\) by (2). If the intersection is empty no feasible pose exists. The `link` sign normalizations only reflect both inclinations. In its last branch the first interval is symmetric about zero, so negating that interval leaves it unchanged.

Use the maximum of (4), (5), and (6) with \(\rho=0\) immediately. Also try (6) at \(\rho=j/N\) for \(N=16,\ 1\le j\le7\). Write
\[
 C^2 = \cos^2(m_0-\arctan(\rho\tan h))
   =\frac{(N\cos m_0\cos h+j\sin m_0\sin h)^2}
          {N^2\cos^2 h+j^2\sin^2 h}.
\]
The minimum is at one of the two cross corners of the rectangle since the difference increases with its first argument and decreases with its second, and lies in \((-\pi/2,\pi/2)\). The function `weighted` evaluates a lower bound in scale \(Q^2\) at each corner by using a lower numerator and upper denominator. Each trigonometric factor is nonnegative. Negative lower radicands are skipped. All square roots round downward. Omitting the extra \(\rho\) tests for an already good edge is safe.

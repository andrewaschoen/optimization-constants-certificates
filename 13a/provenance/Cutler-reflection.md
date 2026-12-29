# A reflected cover for the finite family

From the directory containing the model tables and the two Python files run

    python3 refcheck.py list.h patterns.h results

The final argument is the direct verifier's output. The checker takes the IDs on its two-field count lines and adds L and T. It verifies 77 placements plus the separate broad.py check for the 148-member family. A mirror pair needs just one placement because reflections are permitted. Omitting the last argument instead checks the full reserve of 2,002 recorded placements. Use Python 3.10 or later with assertions enabled.

The polygon in `refdata.py` has five counterclockwise vertices H on the grid of denominator S = 10^10. The checker verifies each supporting line and computes the shoelace area

    48557014224460876291 / 200000000000000000000
      = 0.242785071122304381455.

The integers (sign,t,x,y) apply (u,v) ↦ (u, sign·v), rotate by twice the arctangent of t/S, then translate by (x/S,y/S). The first rotation column is (S²−t², 2St)/(S²+t²).

IDs −1 and −2 are L and T. For types 1 and 4 the lengths are h, 1−2h, h with h equal to the first length parameter divided by 12000. Their headings are (−p,0,p) and (p,0,p) respectively, where p is the angle parameter in hundredths of a degree. Type 2 in the reserve has lengths h, 1/2−h, 1/2−h, h and headings (−p,−q,q,p). For types 6, 7 and 8, divide each integer vertex by the total Euclidean link length in the same integer units. This checks the normalized unit paths even when the direct lower proof uses only their unscaled vertices.

Integer square roots give lower and upper bounds on the length denominator. The checker verifies that the extremes change each normalized coordinate by less than one grid unit. For trigonometric coordinates, Machin's formula and alternating bounds on arctangent enclose π. The Taylor polynomial of degree 24 has remainder at most 2^25 / 25! on the required angles. Including downward rounding, all model coordinates err by less than two grid units. The orthogonal motion and a final rounding give errors below five units per coordinate. The checker adds five times the ℓ¹ norm of each edge normal to the supporting-line test, enclosing the entire uncertainty square. Convexity covers each link.

The optional reserve includes polynomial arc 1494. Its checker integrates the squared complex polynomial and its speed as in `curves.py`, then converts each face slack on each half interval to Bernstein coefficients and verifies strict positivity, with bisection as needed. This reserve arc does not enter the 148-member family.

The pentagon certifies an upper bound with reflections for this finite family. Together with the direct-motion certificate it demonstrates a strict difference for that family.

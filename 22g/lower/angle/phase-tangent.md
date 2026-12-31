# A signed supporting line for the phase cost

Consider a forced transition along a fixed material orientation. Use the extended [phase estimate](balanced.md), so the intermediate angles may be obtuse. Its height change has sign \(\lambda\). For an acute endpoint inclination of absolute magnitude \(x\), write \(a=\cos x,\ s=\sin x\) and
\[
 D=\sqrt{1+3a^2+4a^4},\qquad
 R(x)=\frac{D-s}{2a},\qquad
 t(x)=\frac{2a^2(1+a^2)}{D(D+(1+2a^2)s)}.
\]
At a right angle take both values zero. For an obtuse endpoint use \(R=|\cos x|,t=0\). Then
\[
                 2\ell_{ij}\ge R_i+R_j
                    -\lambda(t_i p_i+t_j p_j)+2(b_i+b_j),    \tag{1}
\]
where b is the distance from the nearer end of the gate to the separating line. In particular the cyclic sum on an annular alternating quadruple gives
\[
                        L\ge\sum_i R_i+2\sum_i b_i .
\]

## Proof

In the [phase argument](phase.md), put \(v=\lambda p=\tan u\) and allow signed u rather than replacing negatives by zero. When \(x+u<\pi/2\), the same minimization over \(0<W\le\pi/2\) gives
\[
 B(x,u)=\sqrt{(a\sec u+\tfrac12\sec(x+u))^2-\tfrac14}
                 -\tfrac12\tan(x+u).
\]
In fact \(x+u>-\pi/2\), and the positive optimizer given by the cosine formula in the phase argument is always admissible. For \(x+u\ge\pi/2\), use the lower bound \(a\sec u\). In either case any extra height distance b contributes at least \(2b\) since \(\sin W\le1\).

The value and derivative with respect to v of the first expression at zero are \(R(x)\) and \(-t(x)\). For the latter differentiate at zero and rationalize using
\[
                  D^2-(1+2a^2)^2 s^2=4a^4(1+a^2).
\]
Also \(0<t(x)\le a\), since
\[
 1+3a^2+4a^4-2a(1+a^2)=(1-a)^2+a^2(2-2a+4a^2)>0.
\]
When \(s>0\) one has \(R\le\cot x\) from \(D^2s^2=(1+a^2)^2-4a^6\).

We claim the line \(m(v)=R-tv\) is a lower bound. For \(s>0,\ v\ge\cot x\) this follows at once from \(a\sec u\ge\cot x\). On the remaining range, a sufficient test is nonnegativity of the phase cubic with m replaced by this line,
\[
 P(v)=(a^2(1+v^2)-m(v)^2)(1-v\tan x)
                          +1+v^2-m(v)(\tan x+v).
\]
Indeed it is the squared comparison with \(m(v)+\frac12\tan(x+u)\) after multiplication by the positive factor \(1-v\tan x\). If this last comparison term is negative the desired inequality is automatic. Since the line has first order contact at zero, \(P(0)=P'(0)=0\). The cubic coefficient is \(-(a^2-t^2)\tan x\le0\). For \(s>0\), evaluation at \(v=\cot x\) is nonnegative by \(m(v)\le R\le\cot x\). Thus the linear factor after removing \(v^2\) stays nonnegative on the full ray to its left. For \(s=0\) substitute \(R=\sqrt2,t=1/2\) to get \(P(v)=(9/4)v^2\). This proves (1). At the four consecutive transitions the sign \(\lambda\) alternates, so the p terms cancel exactly.

## A bound for two arcs meeting a high gate

Let \(i,j,k\) be consecutive low, high and low marks, and suppose \(c_j=\cos x_j\ge0\). The positive material rim pays at least \(c_j r_j\) on each incident arc, so
\[
 2\ell_{ij}\ge2c_j r_j+p_i-p_j,\qquad
 2\ell_{jk}\ge2c_j r_j+p_j-p_k .
\]
Add these inequalities with weights \(t_i,t_k\) to (1) on the two arcs. The tilt terms at i and k cancel. The minimum of the remaining radial and tilt terms at j gives
\[
 2(1+t_i)\ell_{ij}+2(1+t_k)\ell_{jk}
 \ \ge\ R_i+R_k+2R_j+
        \sqrt{4(t_i+t_k)^2 c_j^2-(t_i-t_k)^2}                 \tag{2}
\]
whenever the radicand is nonnegative. The same inequality holds for successive high, low and high marks by using the other rim and reversing the signs of the two tilt charges. The left side can be converted to a lower bound on the ordinary sum by subtracting a known lower bound for each arc first and bounding the remaining coefficient by their maximum.

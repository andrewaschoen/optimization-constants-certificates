# How much longer can one rim be on a two-edge path?

Use the [annular four-gate notation](../angle/depth.md). Let the length be below T and put \(l=T/2\). Consider cyclically alternating actual gates \(i,j,k,h\), all four cosines positive, with the tangent coordinate oriented so that \(s_i\le0\) and \(s_j,s_h\ge0\). The sign of \(s_k\) is unrestricted. The first side can be high or low. Use F for the rim farther from the separating line at i and k, and N for the one farther at j and h. Write \(c_a=\cos x_a,\ s_a=\sin x_a,\ r_a=\sqrt{1+p_a^2}\), and
\[
 W=c_i+c_k,\qquad H=c_j+c_h,\qquad m=\min(c_j,c_h).
\]
Let B be any lower bound on the sum of the four nonnegative depths. We can use successive applications of [the opposite-pair depth bound](../angle/depth.md) for i,k alone. As in that argument the tangential diameters of F and N are bounded by
\[
 D_F=\sqrt{l^2-(W+B)^2},\qquad D_N=\sqrt{l^2-(H+B)^2}.
\]
If \(s_k\ge0\), put \(u=(|s_i|+s_k-D_F)_+\), otherwise take \(u=0\). In the first case the signed tangential difference between the two rims' i,k displacements has magnitude \(r_i|s_i|+r_k s_k\), so the tangential range on N is at least u. In either case we need \(u\le D_N\).

**Shear budget.** Bound the total variations of N in the tangential and normal directions separately from below. They are at least \(2u\) and \(2(B+c_jr_j+c_hr_h)\). The norm of the pair of variations is at most the total length of N, by the triangle inequality applied to absolute velocity components. It follows that
\[
 \begin{aligned}
 \sqrt{l^2-u^2}-B-H
 &\ge c_j(r_j-1)+c_h(r_h-1)\\
 &\ge m\left(\sqrt{4+(p_j-p_h)^2}-2\right).
 \end{aligned}
\]
The last inequality uses \((1,p_j)+(1,-p_h)\). In particular with \(e=\sqrt{l^2-u^2}-B-H\) we must have \(e\ge0\) and
\[
 |p_j-p_h|\le\Delta=\sqrt{(2+e/m)^2-4}.
\]

**Compare the same paths.** On the arc from j to h through i, the tangential variation of F is at least
\[
       Z=(2|s_i|+s_j+s_h-2D_N)_+.
\]
For each of its two edges the difference between the two rim displacements is a difference of ruling vectors, giving an absolute tangential difference at least \(|s_i|+s_j\) or \(|s_i|+s_h\). The tangential endpoint distance on N is at most \(D_N\) on each edge. The normal variation on F on this arc is at least \(2c_i\). Thus this F arc has length at least \(\sqrt{4c_i^2+Z^2}\).

On the complementary arc through k, N pays at least H in normal variation. Its length on the arc through i is therefore at most \(T-H\). The **difference** between the F and N lengths through i is, up to sign, exactly \(p_j-p_h\). Indeed in the developed annulus the advances of the two sides are the same core advance plus or minus half the change of signed shear. This also holds across the period seam by translation closure. Hence the required new constraint is
\[
                   \sqrt{4c_i^2+Z^2}+H\le T+\Delta.
\]
It applies after interchanging i and k or interchanging sides, whenever the sign conditions hold. It does not extend as stated to a transverse reversal seam.

**Directed integer test.** In [the checker](../check_annulus.py), all sines in a nonnegative sum are rounded down in magnitude, as are all positive cosines and the depth lower bound. Both rim diameter bounds and the available normal sum are rounded upwards using an integer square root plus one grid unit. The lower bound on u uses the upper diameter of F. The upper estimate on e is divided by the lower m with upward rounding. The last square root defining the shear cap is rounded upwards, and the path length on the left is rounded down. A test is skipped whenever an angle or sign prerequisite fails. The sharpened estimate rejects a box only for a strict contradiction.

## Retaining the depth payment

The implemented test uses the stronger left side \(\sqrt{(2c_i+2B)^2+Z^2}+H\). Indeed let \(b_a\) denote the actual depth at a. The F arc through i pays \(2c_i+e_i\) normally, where \(e_i=2b_i+b_j+b_h\). On the N arc through k the normal payment is at least \(H+e_k\), where \(e_k=2b_k+b_j+b_h\). Their sum has the additional depth \(e_i+e_k\ge2B\). The function \(x\mapsto\sqrt{x^2+Z^2}\) is increasing and 1-Lipschitz for \(x\ge0\). Hence
\[
 \sqrt{(2c_i+2B)^2+Z^2}+H
 \le\sqrt{(2c_i+e_i)^2+Z^2}+H+e_k
 \le T+\Delta .
\]
No angular charge occurs in this inequality.

# Cancellation for a single exceptional sign

Use the annular pose and [phase price](../angle/phase-radius.md). Put \(K_e\) for any lower bound on twice the core length of edge e, \(k=1.10265779\), \(d_0=.04299283\). Then \(K_e\) may be taken to include \(k|\theta_i-\theta_j|-d_0\).

For nonnegative absolute inclinations \(s,t\) use \(M,Z\) of the phase price. For \([l,r],[n,o]\) enclosing s and t set \(h(s)=M(s)+ks\). With any lower enclosure H of h on its interval, a valid lower bound on twice this arc length plus \(k(s+t)\) is
\[
 P(s,t)=\max\{K_e+k(l+n),\ \min((1+k)(l+n)-2Z(\min(l,n)),\,H(l,r)+H(n,o))\}.
\]
Indeed the sum in the second alternative has discarded only nonnegative depth. Below \(\pi/2\) the derivative of h is \(k-2/(1+\sin s)\), increasing. Above \(\pi/2\) it is k. Thus one can use the left endpoint if the first derivative there is nonnegative and the right endpoint if the derivative there is nonpositive. Otherwise use 1.689 from the span debit. If an interval starts at or above the **lower** enclosure of \(\pi/2\), one can simply use \(kl\), since \(M\ge0\) everywhere.

The signed angles are \(x,y,z,w=(-a,-d,b,c)\) with \(a\ge|b|,\ c\ge |d|\).
For \(b\ge0,d\le0\), take the prices on yz and zw. The remaining angular increments have sum of absolute values \(2a-d+c\). Hence
\[
 2L\ge P(b,-d)+P(b,c)+2k(a-b)-2d_0.
\]
For \(b\le0,d\ge0\), take the prices on xy and yz to get
\[
 2L\ge P(a,d)+P(-b,d)+2k(c-d)-2d_0.
\]
For both b and d nonnegative use \(P(a,d)+P(b,c)-2d_0\) from the two opposite edges. A lower bound for either surplus is rounded down and clipped at zero since the pose guarantees nonnegativity. The integer test uses .08598565 as a direct upper bound on \(4F\) from [the rational checks](../check_constants.py), then compares against \(2T\). No assertion in this calculation requires the four inclinations to occur in symmetric pairs.

# A nonlinear price for a matching of two edges

Consider four cyclically alternating actual gates in the annular pose. Suppose all four cosines are positive. Let \(i,j\) be one adjacent pair with \(s_i s_j\le0\), \(s_i=\sin x_i,\ c_i=\cos x_i\). Let k,h be the complementary pair. Let B be a lower bound for the sum of the four depths, obtained by iteration of [depth §§1–2](../angle/depth.md).

Define \(F(u)=\sqrt{(c_i+c_j+2u)^2+(|s_i|+|s_j|)^2}\). For \(u=b_i+b_j\), twice the core length of the arc ij is at least \(F(u)\). Indeed on that arc the two physical rim lengths sum to twice the core length. Take the endpoint displacement on each rim oriented from low to high. Their normal components add to \(r_i c_i+r_j c_j+2u\), where \(r_i,r_j\ge1\) are the gate lengths. Their tangent components differ in absolute value by \(r_i|s_i|+r_j|s_j|\), in the sense of the absolute value of the **signed difference**. Reflect the tangent coordinate of one displacement and use the triangle inequality.

Write \(v=b_k+b_h\), \(x=|x_k|,\ y=|x_h|\), and let M and Z be as in [the endpoint price](../angle/phase-radius.md). Twice the other arc length is at least \(\min\{x+y-2Z(\min(x,y)), M(x)+M(y)+2v\}\). Since \(u+v\ge B\), F is increasing and \(F(u)+2v\ge F(B)\). Consequently
\[
 2(\ell_{ij}+\ell_{kh})\ \ge\
 \min\{F(0)+x+y-2Z(\min(x,y)),\,F(B)+M(x)+M(y)\}.
\]
This combines two estimates on separate arcs. No depth is charged twice. Add the two ordinary edge prices on the complementary matching to compare against \(2T\). Either matching and either choice of the first edge can be tested.

The code takes lower bounds on the positive cosines, absolute sines, depths and angles entering the first sum. It uses the upper estimate on Z at the smaller lower endpoint, the lower estimate on M at each upper endpoint, and integer square roots rounded down. The same depth iteration is valid for any finite number of steps.

## Second annular cover

The [additional run](../second_annulus.py) disables the three new primary tests. It retains the inherited arc and box tests, visits children in the opposite order, reverses the coordinate preference on ties and applies a second implementation to every surviving box.

* For the angular test, h is convex, including the upward jump of its derivative at \(\pi/2\). A tangent at the interval midpoint gives a lower enclosure. If the midpoint may be at or beyond the corner, use the constant floor and \(kl\) instead. On intervals of fixed signs with exactly two sign changes, give each endpoint a coefficient of +1 for every incident sign-changing edge and −1 for each other edge. Multiplying these coefficients by the absolute inclinations and summing gives the surplus before multiplication by k. When the changes are opposite, this sum is zero. With adjacent changes it is \(2(a-b)\) or \(2(c-d)\), nonnegative by the pose inequalities, as in the two exceptional-sign cases above. Zero angles can be assigned either consistent sign for the angular charges. In the code the first slot is nonpositive, and the last nonnegative. If the first slot is exactly zero the pose forces every angle to vanish.
* The depth iteration uses a lower bound on the smaller cotangent instead of dividing by the larger tangent. In the nonlinear matching test, subtract the known terms from the target before squaring the nonnegative remainder.
* For the shear test, take the positive part of \(\sqrt{(2c_i+2B)^2+Z^2}+H-T\) as a required shear magnitude d. Reject when
\[
        \left[B+H+m\left(\sqrt{4+d^2}-2\right)\right]^2+u^2>l^2 .
\]
The required magnitude and all terms on the left are rounded down. This is the same obstruction expressed without the explicit upper bound on the shear.

The [additional estimates](JOINT.md) explain the strengthened version used now. The alternate run visits 286,971 nodes with 143,486 accepted leaves, including 26,001 from the common-phase test. The two implementations share the earlier arc routines and the basic interval arithmetic.

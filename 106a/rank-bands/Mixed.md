# Using mixing during the greedy clique construction

This note refines [Clique.md](Clique.md) when X=Qz⊂A. Use vertex counts divided by |A| unless expressly stated. Suppose X has upper limiting density B in A and limiting upper cost ℓ in units of n². For every regular t>u suppose the minimum internal degree of H(t)[X] has liminf at least η>0 in these units, and f(t)/m≥F. Write d=1−B−F≥0. In the uses here F≥.409, B≥.474 and S≤.300 is a bound for the limiting densities s=ω(t+ℓ)/m at almost every such t. Recall ω uses divisor n.

Define on 0≤x≤S
$$
 M(x)=\max\{\eta,(x-d)_+^2/(4x)\},\qquad M(0)=\eta.
$$
If $K\ge\int_0^S 1/M(x)\,dx$, then for almost every t>u
$$
 2R(t+\ell)\le K(R(t)-R(t+\ell)),\qquad R(t)=(\omega(t)-mB/2)_+ . \tag{4}
$$
The upper endpoint may be replaced by any larger S≤.300. We only use K as a real upper bound.

**Proof.** Take t,t+ℓ to be continuity points of ω, t regular, and s>B/2. As in [Clique.md](Clique.md), each vertex of X is covered by a slow set in X of a common size s_n with s_n/|A|→s. Write Y=|X|/|A| and B_n=max(B,Y), so B_n→B. Start with one such set and let I,U denote the intersection and union. Keep adjoining covering sets while (|I|+|U|)/|A|>B_n. Write x=|I|/|A|+Y−B_n. All neighbours in X of points of I are outside U. Thus 0<|X∖U|/|A|<x, and the minimum degree estimate guarantees x≥η−o(1).

Choose a point of X∖U of largest degree into I. In units of |A| its degree is at least η−o(1) by averaging, since |I|/|A|≥x. There is a second bound. Along any subsequence where x and Y converge, WD Theorem 4.1 applied to I,X gives
$$
 \liminf e(I,X)/|A|^2\ \ge\ (\lim x-d)_+^2/4 .
$$
Indeed choose the normalized parameter (lim x−d)₊/2, which is at most min(lim |I|/|A|,lim Y,F), since x≤|I|/|A|≤Y and lim x≤S≤.300. The sum of the limiting densities of I and X is lim x+B. Divide by the upper bound x for the density of X∖U. The chosen degree into I is therefore at least M(x)−o(1). No independence of the choices is used. Uniformity along the greedy path follows by a subsequence contradiction, or just by the bounded number of steps from the positive minimum degree.

Adjoin a covering set containing the chosen point. The intersection, and hence x, decreases by at least M(x)−o(1). The endpoint x after the last step may be negative. For each step except the last, the integral of 1/M between the new and old x is at least 1−o(1), since M is nondecreasing. In the limit the initial x is at most S. Hence the number of additions minus one is at most K along every subsequence with constant number of additions. By the finite Hajnal argument the first addition costs zero in the intersection-plus-union sum, and each further one costs at most the global independence number at t minus s_n. Passing to limits and multiplying by m gives (4). If s≤B/2 the left side vanishes.

## Explicit integral majorants

For B=.486, F=.409, η=.00235, S=.300 take K=90. Here d=.105. For B≥.474, F=.419, η=.004, S=.295 take K=55. Here d≤.107. The following left-endpoint bounds on M give the comparison by summing interval length divided by the lower bound.

| K | consecutive endpoints | lower bounds for M on successive intervals |
|---|---|---|
| 90 | 0, .15, .18, .22, .26, .300 | .00235, .00337, .00781, .01502, .02310 |
| 55 | 0, .165, .195, .235, .275, .295 | .004, .00509, .00992, .01742, .02565 |

For example (.165−.107)²/(4·.165)>.00509. The sums are respectively less than 84 and 55. Thus neither use depends on an exact evaluation of a logarithm.

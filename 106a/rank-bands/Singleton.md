# Singleton correction to the kernel degree estimate

Use WD v2 §§2–8 with all counts divided by |A| (time is still divided by n²). Write a=α/m with 1/3<a≤1/2, r=3a−1, L=κ₃, κ=κ₂, and Y=Qz ⊂ A with |z|/n²→ℓ, |Y|/|A|→y. Take regular h>0 satisfying ℓ+h<L−κ. Let F=f(h)/m, and let D be a subsequential limit of the maximum degree of H(h)[Y] divided by |A|. Then
$$
 \boxed{\qquad (1-2(2a-y)_+)_+ D\ \ge\ r F^2.\qquad} \tag{1}
$$
In particular a positive F rules out a zero prefactor. The uncorrected bound is WD Corollary 7.3. The new factor matters precisely for images of density below 2a in these units.

**Proof.** Use the kernel partition of A from WD §5.2, whose number of cells divided by |A| tends to a. Let C be the points in cells hit just once by Y. Then |C|/|A|≥(2a−y)₊−o(1) by WD (10) and double counting. For every q in Y the operation of Proposition 5.3 retains q and discards all but o(n) of its neighbours. The subimage still hits all but o(n) kernel cells, uniformly over the choices of q. Hence every q has o(n) neighbours in C, uniformly. Consequently e(C,Y)=o(n²).

Let W be the half of A of lowest degree into Y. Write d for the function of degree into Y divided by |A|. By WD (16) with U=Y, all but o(n) points of W have d≤D+ε for every fixed ε>0. Indeed the upper tail on Y vanishes at any common continuity level strictly between D and D+ε, and 2r>0. One may first pass to a subsequence with weak limits. By the ordering defining W, the least half uses as much of the o-degree mass on C as possible. Explicitly the average sum over W divided by |A| is at most the sum over C divided by |A| plus (1/2−|C|/|A|)₊(D+ε)+o(1), by sorting or by bounding the truncated degree function min(d,D+ε). Therefore
$$
 \limsup e(W,Y)/|A|^2\le (1/2-(2a-y)_+)_+D .
$$
On the other hand WD (17) with U=W gives e(W,Y)≥2r e(W,W_{m/2}(W))−o(n²). Both sets in the last expression have normalized size 1/2, so WD (6) with p=f(h)/2 in its original units gives e(W,W_{m/2}(W))/|A|² ≥ F²/4−o(1). Combining proves (1). For F=0 it is immediate.

## Tail form

In the repeated removal sequence of WD (22), put k=c²/2 and let B_i bound y_i from above. At every subsequent positive step j the strict gap inequality holds before taking slacks to zero. Thus with q_i=1−2(2a−B_i)₊ and z=(L−(i+3)k)₊,
$$
 q_i (B_i-a)\ \ge\ 4r \sum_{j>i} (L-(j+2)k)_+^2
 \ \ge\ 4r\left(\frac{z^3}{3k}+\frac{z^2}{2}\right)\qquad(k>0).
$$
Indeed y is nonincreasing, B_i≥a and 1−2a≥0. The jth loss is at least the maximum degree in the stated normalization. The second inequality is the trapezoid estimate for a convex decreasing function. At k=0 use any finite number of positive steps, which forces rL²=0. Taking r=0 in the conclusion gives only the trivial bound and does not require the half-size statement when a≤1/3.

All word choices may vary with the step, the automaton and the target. The proof uses the sum of degrees on C, never a bound on the maximum degree of an individual point of C.

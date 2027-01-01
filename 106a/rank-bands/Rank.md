# A pointwise lower bound for the degree inside an image

Standing inputs from [Wang–Dong v2](https://arxiv.org/html/2612.32328v2), abbreviated WD, use the displayed HTML section numbers. Work on their extracted sequence of strongly connected synchronizing complete automata, with right actions, arbitrary finite alphabets, and arbitrary increasing sizes. Use n as divisor for vertex counts and n² for times. Let A = Qv have density m = 1 − c and |v| = o(n²). Let α be the lower limit on rank density for every o(n³)-length word sequence. Denote the graph of distinct pairs mergeable in at most ⌊tn²⌋ letters on Q by E(t), and its restriction to A by H(t). At regular times let f(t) be the limiting maximum degree on A divided by n. It is nondecreasing. For any Y ⊂ A of limiting density y > 0, WD Corollary 4.2 gives
$$
 \liminf \Delta(H(u)[Y])/n \ge P_m(y,f(u)).
$$
The function P is defined by WD (8). For F ≤ f(u), y ≥ α, and 0 ≤ p ≤ min(α,F), this is at least
$$
 p(2y+F-m-p)/y.
$$
In particular if α ≤ m/2 and F=m-2α+2x with 0<x≤α, the lower bound is x²/α by putting p=x and using monotonicity in y.

## Additive iteration lemma (O23)

Let X = Qz be any sequence of word images in Q with limsup |z|/n² ≤ ℓ, and t > u > 0 with u regular. Let N ≥ 1 be fixed with (N−1)ℓ < t−u. Suppose, along a subsequence, some p in X has at most (η+o(1))n neighbours in E(t)[X], where η ≥ 0. Then there exist numbers y₀=m, y₁,…,y_N ≥ α satisfying
$$
 y_{i+1}\le y_i-\big(P_m(y_i,f(u))-\eta\big)_+,\qquad 0\le i<N.
$$
This allows an arbitrary initial image X, including one outside A.

**Proof.** Start with w₀=v, Y₀=A. Having constructed wᵢ with limsup |wᵢ|/n² ≤ iℓ and Yᵢ = Qwᵢ ⊂ A, choose a maximum degree point q of H(u)[Yᵢ]. Route p in fewer than n letters by r to a preimage of q under wᵢ, using strong connectivity. Set wᵢ₊₁=zrwᵢ. Then Yᵢ₊₁=Xrwᵢ is a subset of Yᵢ containing q. Each neighbour of q retained in Yᵢ₊₁ lifts through rwᵢ to a distinct neighbour of p in E(t)[X], since iℓ+u<t with fixed slack. At most (η+o(1))n such neighbours can be retained. All wᵢ have length O(n²)+o(n²), hence limiting rank densities at least α. Extract limits for the finitely many sizes and apply Corollary 4.2 at u. This proves the claim.

The same p and z are used at all steps. The route and target may change. No closure of X under returns, density of X, or bound on the increment of d(2ℓ) is needed. The image need not retain a previously targeted vertex. The lower bound uses α, never m, at positive quadratic time.

For the small-defect application see [Small.md](Small.md). The required minimum degree is established there by twelve fixed iterations.

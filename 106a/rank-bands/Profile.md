# A general correction to the linear compression profile

**Theorem.** Fix an arbitrary sequence of strongly connected synchronizing complete automata on increasing numbers n of states. Alphabets are finite and need not be fixed. Make the profile extractions of Wang and Dong [v2, §§2 and 5](https://arxiv.org/html/2612.32328v2). Let m=1−c>0 be the least limiting rank density at subquadratic length. At every fixed 0<s≤m/2 set
$$
 \ell=\min\{s,\,2(m-2s)\},\qquad
 P=\big(\ell-4c-4c^2/(1+c)\big)_+ .
$$
For every choice of subsets S of limiting density s,
$$
 \boxed{\displaystyle
 \limsup_{n\to\infty}\frac{\tau(S)}{n^2}
 \le \frac12-s-c(s-c/2)_+ - \frac{1+c}{32m}P^2 .}             \tag{11}
$$
Here τ(S) is the shortest length of a word compressing S. In particular the improvement over the linear part of WD (9) is strictly positive on the entire open interval
$$
 4c+4c^2/(1+c)<s<m/2-c-c^2/(1+c)
$$
whenever this interval is nonempty. This result is independent of the global reset ratio and of the rank achievable at subcubic cost. It improves the **linear** estimate in (9), which need not be the smallest of all available caps at every rank.

## Proof by the weighted block estimate

Use divisor n for counts. If P=0 this is the cited linear bound. Otherwise s>4c, and write D=1/2−s−c(s−c/2)=c²+(1+c)(m−2s)/2. The proposed upper bound exceeds k=c²/2 since P≤2(m−2s) and m−2s>0.

Pass to a subsequence attaining a putative larger compression time. Take a regular t between the proposed bound and that time. As in [Direct.md](Direct.md) replace S by Sv, so S lies in the stable image A and all its short returns remain independent at t. Let
$$
 X=D-t,\qquad e=m-2s-f(t).
$$
We have 0≤e≤2X/(1+c), since f(t)>0 by t>k and f(t)≤m−2s by WD mixing. In particular f(t)<m.

Take λ=P/8, so 0<λ≤m/16. The block construction in [Direct.md](Direct.md) applies unchanged. The matching branch has total weight at least m/4 in the limit. The crossing branch has total weight at least λ. For every sufficiently small ε>0 we obtain a regular u<k+ε with d(u)≤2c+λ+ε and the stated blocks. Choose regular h in (t−u−ε,t−u) and set γ=f(t)−f(h)+d(u)−c. Here f(h)≤f(t)<m; no positive lower bound on f(h) is needed.

Let z and x denote limiting masses at zero and on [0,γ] in the degree distribution into S at time t, with mass 1/n per point of A. The single weighted test of [Direct.md](Direct.md) gives
$$
 s\le z\le s+e,\qquad x-s\ge s-(m/\lambda-2)e.              \tag{12}
$$
This step used neither the particular numerical λ there nor a restriction on f(t) beyond positivity. Equivalently (12) follows by the simultaneous two-test argument of [Fibres.md](Fibres.md), retaining 2z before using z−s≤e.

The only change needed for general s is to truncate the extra low-degree set at the value that keeps the mixing parameter admissible. Define
$$
 y=\min\{x-s,\ s,\ 2(m-2s)-e\}.
$$
This is nonnegative since m−2s≥e. By (12) and m/λ−2≥1,
$$
 y\ge\ell-(m/\lambda-2)e.
$$
A set outside S of density y can be taken with degrees into S at most (γ+o(1))n by descending continuity cutoffs. Apply WD (6) between S and its union with this set. The parameter (y−e)₊/2 is at most s and at most m−2s−e=f(t). Hence
$$
 (y-e)_+^2/4\le\gamma y,\quad
 y\le4\gamma+2e,\quad
 \ell\le4\gamma+(m/\lambda)e.
$$
Since γ≤2(X+k+2ε)/(1+c)−e+c+λ+ε, the bound e≤2X/(1+c) gives, on sending ε to zero,
$$
 \ell\le 4(c+\lambda)+4c^2/(1+c)+
                  \frac{2m}{\lambda(1+c)}X .
$$
Rearranging gives X≥λ(1+c)(P−4λ)/(2m)=(1+c)P²/(32m), contradicting t. This proves (11).

## An absolute quadratic saving across a fixed interval

For 0<s≤m/2, put σ=min(s,2−4s). If c≤(1+√15/4)s then
$$
 \limsup \tau(S)/n^2\le 1/2-s-\sigma^2/32.                 \tag{13}
$$
If c≥σ/30, minimize c(s−c/2) on [σ/30,(1+√15/4)s] by concavity. The lower endpoint contributes at least 59σ²/1800>σ²/32, the upper exactly s²/32. If c<σ/30, then ℓ≥σ−2c and 4c²/(1+c)≤c. Hence P≥σ−7c>0. The total saving in (11) is at least c(s−c/2)+(σ−7c)²/32≥σ²/32.

Consequently (13) holds whenever .253≤s≤m/2, since then c≤1−2s≤(1+√15/4)s. In particular the entire interval [.253,.4] within this rank range receives the explicit saving s²/32. The formula remains valid at s=1/2, where σ=0. For 0≤c≤.01 and .26≤s≤.33, (11) also gives the improvement 3/2000 **on top of** the c-dependent linear correction, because ℓ≥.26 and P≥.26−.04−.0004.

## Integrated form

The improvement over the linear part alone, integrated on 0<s<m/2, is exactly
$$
 \frac{5(1+c)}{384m}
 \left(\frac{2m}{5}-4c-\frac{4c^2}{1+c}\right)_+^3 .
$$
Indeed ℓ is a tent with slopes 1 and −4 meeting at 2m/5. Its squared positive excess integrates to (1+1/4)/3 times the cube of the height. Multiplication by (1+c)/(32m) gives the displayed coefficient. This integral is relative only to the linear part and must not be added to another saving on the same interval without taking a maximum.

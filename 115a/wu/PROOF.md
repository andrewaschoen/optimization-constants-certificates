# A strict upper bound below the kagome bond value predicted by Wu

We prove $p_c(K)<52442970/10^8$ for independent bonds on the infinite line graph of the honeycomb lattice. The final section deduces the exclusion of Wu’s proposed value. We use the [overlap argument](../overlap/PROOF.md) for the local comparison, its [second integer recurrence](../overlap/Replay.md) for a replay, and the [rectangle argument](../rectangles/PROOF.md) for the infinite-volume conclusion. Those proofs and their definitions are part of this proof. Here we specify precisely the hypotheses to check, the directions of time, and how the weights were obtained.

## What the certificate proves

Use the rational numbers and signs in the [parameter table](README.md). Each file has the five integers $P,R,Q,M,N$ on the first line. Set $p=P/10^8$, $r=R/10^8$ and $q=Q/10^4$. Define
$$
 u_0=r^2,\quad v_0=r^3,\qquad u_1=p+p^2-p^3,\quad v_1=3p^2-2p^3.
$$
Let $\sigma=+1$ for a lower bound or $-1$ for an upper bound. The primary program checks $\sigma(3u_0u_1-v_0v_1-1)<0$, the validity of the two three-terminal probability vectors, and the strict inequalities allowing each modified exterior law. The first test puts the martini model strictly in the exponential-decay phase for a lower certificate and strictly in the percolating phase for an upper certificate, by [Bollobás and Riordan, Corollary 2.3](https://arxiv.org/pdf/1001.4674) and the reduction in Section 1 of the overlap argument. The labelled triangular generators have full probability $v_0v_1$ and empty probability $1-3u_0u_1+2v_0v_1$.

Use the fixed 22-cell triangle $S$, the distinguished A cell $g$, the 14-cell overlap $T$ with the adjacent triangle, and reflection $\rho$ from the overlap proof. At time $t$ each B cell has law 1, and each A cell independently uses law 0 with probability $1-t$ and law 1 with probability $t$. The integer triples after the hex words specify
$$
 c_t(w)=\big(c_0(1-t)^2+2c_1t(1-t)+c_2t^2\big)/M.
$$
Use its negative on the reflected word and zero at fixed words or dead states. The primary program checks that every nontrivial pair occurs exactly once. Put $\Delta u=u_1-u_0$ and $\Delta v=v_1-v_0$. For a live state at a single A cell put $L=j\Delta u-\mathbf1_{j=2}\Delta v$ where $j$ counts the pairs joining different marks. Use zero on dead states. For each exterior word test the six-placement sum (or equivalently the distinct orbit sum) of
$$
 E_q\left[-\sigma L_{\{g\},S} L+L_{T,S}(\Delta v\,c_t)\right].
$$
Here $L_{V,S}$ integrates out $S\setminus V$ and $E_q$ independently retains each contact with probability $q$, splitting it off as an unmarked singleton otherwise. This is the negative of the derivative in the direction used for transporting exponential decay, plus a cancelling correction. No derivative of $c_t$ occurs.

All original noncrossing words are generated, with zero at the cemetery. A word is required at the final step if the marked blocks remain noncrossing upon merging. For a rectangle crossing this is exhaustive, since the two wired ends can be joined in the outside face. The condition applies before the twelve retentions. The signed sum is evaluated as a homogeneous polynomial in $1-t,t$ of degree nine, with ten strictly positive lower bounds on every required orbit. The integer denominator for $p$ is now $10^8$. The earlier checker first multiplied a six-place numerator by 100. Here the input provides the eight-place numerator directly. The integer units, three-terminal mass denominator $10^{24}$, directed arithmetic and separate normalized replay are unchanged. The programs use different partition recurrences and different cofacial tests.

## Passage to the infinite lattice

Take the nested rectangles, interior displacements, and constant-width boundary strip in the rectangle proof. Use time $s=t$ for the lower inequality and $s=1-t$ for the upper inequality. In both cases $ds/dt=\sigma$. Thus the bulk bound is in exactly the direction that gives an upper bound on $dP/ds$. For a fixed modified exterior the six images use that same exterior. Their signs suffice without invariance of its distribution. After integrating back to the ordinary product law, the correction terms at placements $h$ and $h\rho$ cancel by antisymmetry, up to unpaired placements confined to the strip. The exceptional supports are connected and have uniformly positive probability of becoming completely discrete or fully joined. The boundary comparison of the rectangle proof therefore gives, with $C$ uniform in time,
$$
 \frac{dP}{ds}\le Cn(P^+-P^-).
$$
The unpaired terms have bounded scores for both signs. The proof using $\sum e^{-\alpha k}P_k$ and the uniform increment $1/(48b(C+1))$ transports exponential decay of connectivity over the entire time interval. This calculation is independent of the choice of sign once the displayed inequality holds.

For a lower certificate start from martini exponential decay. The kagome endpoint consequently has exponential decay and hence $p\le p_c$. For an upper certificate, supposing $p<p_c$ gives exponential decay by [sharpness for independent kagome bonds](https://arxiv.org/abs/1502.03050). Transport to the martini endpoint would contradict its percolation, so $p\ge p_c$. In each case strictness follows by a sufficiently small change of $p$ toward the inside of the claimed interval, keeping $r,q,c_t$ fixed. The martini sign, probability conditions and all finitely many exact coefficient signs are strict and continuous in $p$. This last argument uses the underlying real inequalities, not continuity of a rounded output.

## Search coordinates

The certificate consists solely of the integer files. Here is the numerical device that made the larger fits tractable. On the ten contacts of $T$ let $D_i$ split contact i into an unmarked singleton, with a dead result evaluated as zero. These commuting operators are idempotent. For $E_i(q)=qI+(1-q)D_i$ one has
$$
 E_i(q)^{-1}=q^{-1}I+(1-q^{-1})D_i.
$$
The product over the ten contacts commutes with reflection. For a variable part $x$ of the correction we can thus search over $y=\prod_i E_i(q)x$ without losing any allowed table. When applying the lift from $T$ to $S$ the inverse on a shared cut edge cancels against the exterior retention. Indeed the edge remains untouched by the filling, so splitting off its leaf commutes with filling. Only four inverses have to be applied explicitly. They are signed, and are used solely to generate weights.

We started from earlier fits and used minimum-norm projections onto successive sets of violated inequalities, with a diagonal rescaling of these coordinates. After solving at the endpoints, we transformed back to ordinary coordinates. A remaining adjustment $4t(1-t)z$ changes only the middle entry. Its degree-nine multiplier is $j(9-j)/18$ at index j. We used the worst interior deficit per orbit after dividing by that multiplier and a numerical sensitivity at the midpoint to choose $z$. This last step is an approximation. The final integer checks start from the actual rounded triples, evaluate all ten coefficients, and do not depend on the fit, sparsity, sensitivities or the starting table.

## The algebraic prediction

[Wu (1979)](https://doi.org/10.1088/0022-3719/12/17/002) proposed a critical curve for the kagome Potts model. In the bond-percolation specialization the state parameter is one and the edge variable is $z=p/(1-p)$. The proposed equation, in the notation of [Jacobsen and Scullard, equation (6)](https://arxiv.org/pdf/1204.0622), becomes
$$
 z^6+6z^5+9z^4-2z^3-12z^2-6z-1=0.
$$
Multiply by $(1-p)^6$ and put $u=p+p^2-p^3$, $v=3p^2-2p^3$. The left side becomes
$$
 W(p)=-1+3p^2+6p^3-12p^4+6p^5-p^6=3u^2-v^2-1.
$$
Here $u-v=p(1-p)^2>0$ on $(0,1)$, so $W'(p)=6(1-p)((1+3p)u-2pv)>0$. Since $W(0)=-1$ and $W(1)=1$, there is a unique physical root $p_W$. Direct integer substitution gives

| $a$ | $10^{48} W(a/10^8)$ |
|---:|---:|
| 52442970 | −56157395738960433986285103879161329000000 |
| 52442971 | −24106419779760875798357833471547407781321 |
| 52442972 | 7944556210869920661261964005578532253696 |

The [rational test](signs.py) evaluates the three forms independently at each input and also checks the martini and exterior laws. Consequently
$$
 p_c(K)<0.52442970<0.52442971<p_W<0.52442972.
$$
In particular the gap between the proposed value and the threshold is greater than $10^{-8}$. No inference from a numerical estimate of the threshold enters this conclusion. The argument concerns the independent bond specialization only.

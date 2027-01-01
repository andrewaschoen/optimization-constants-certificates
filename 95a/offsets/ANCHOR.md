# Moving the common anchor to a change of end branch

We refine the simultaneous history of [Qian, §3](https://hexagonmath.org/pdf/2612.09229v1). Use the notation and the two references of [NORMALIZATION](NORMALIZATION.md) with $Q\ge38$.

Among **all** body strip paths with initial label in $[-f,f]$, minimize the lower and upper endpoint deficits separately. Denote the minima by $A,B$ and the realizing paths by the lower and upper guides. These minima are attained by compactness of the closed strip conditions for each of finitely many words. By the two references, $A+B\le A_0+B_0<2f$. The guides are fixed before constructing any simultaneous history. Put

$$
                  l=B-f,\qquad u=f-A .
$$

Thus $-f\le l<u\le f$. We call an end central if $|t+Y|<r$. Otherwise it is on the upper or lower outer branch according as $t+Y>H-f$ or $t+Y<-H+f$, by the strict splice test at zero join cost.

**Claim.** There is a family of strip tracks from all labels

$$
  -Q+1-f\le t\le Q-1+f,
$$

ordered by a common nonincreasing up-bit rule (ties may split in the closure), and a center $l\le c\le u$, with the following features.

* At $c$ either one track ends centrally, or two tracks from the *same start* end on the two opposite outer branches. Use the central track for both signs in the former case. Denote these small tracks by $S_+,S_-$.
* For $u\le t\le c+Q-1$, every selected track ends at $Y$ with $|Y+t|<r$ or $|Y+t-H|\le f$. For $c-Q+1\le t\le l$ the reflected assertion holds. Thus the extreme tracks $L_\pm$ at $c\pm(Q-1)$ have signed accuracy with no extra cap loss. The small tracks have the same respective accuracies.
* For a pair of these selected tracks with labels $x<y$, write $D=y-x$. If the higher label has positive type or the lower label has negative type, then at every vertex their unsigned gap $g$ obeys

$$
  m(D)<g<N-m(D),\qquad m(D)=\min(D-2\max(f,r),H-D-2).
$$

The statement of the upper bound is meant for $m(D)>0$. At $D=Q-1$ the separation exceeds $Q-5$, and at $D=Q$ it exceeds $Q-4$. When a suffix of an opposite-type pair is used, either one works. This also applies to the inward bridge against the other prefix whenever that suffix takes its inward move at the row.

**Proof.** The whole label range fits since $|w|\le R=Q+1-f$. At each label put

$$
 k_+(t)=\min(t+A-f,H-t-A-r),\quad k_-(t)=\min(-t+B-f,H+t-B-r).
$$

At most one is positive since $A+B<2f$. If positive, require the gap from the corresponding reference (lower for +, upper for −) to be at most $N-k$. The strict lower bound $g>k$ follows from the splice inequality at every vertex since $|t-H+A|=H-t-A$ and the analogous identity holds for the other sign. The upper bound holds initially since the initial gap is at most $Q-1+2f<N-k$. At any step follow the guide when legal, moving inward otherwise. If the distance changes from $g$ to $|g-d|$, the inequalities $k<g\le N-k$, $d\le N$ preserve the upper bound.

These controls admit a common nonincreasing rule at each step. For clarity, if $p\le p'$ are forced down and up, respectively, both moves are legal at both positions by monotone legality. Only outward moves can break control. The two corresponding guides therefore lie below $p$ moving down and above $p'$ moving up, with gaps $g,g'$. For row width $d$ this gives $g+d>N-k, g'+d>N-k'$ and $g+g'+(p'-p)+d\le N$, impossible by $g>k,g'>k'$. Assign up on the downward closure of the forced ups, down elsewhere. Alternatively, in the region left free after imposing the downward closure of forced ups and the upward closure of forced downs, take up below zero and down otherwise. This is the choice used in CAPPED. Take the closure of the resulting labelled full paths in the compact product of the label interval and the finitely many words. The strip and upper controls remain closed, the latter expressible as $g\le N-k$ even for nonpositive $k$. Distinct heights still obey the common order constraint. A split at equal heights causes no issue on pairs proven strictly separated.

At $l$ an upper outer endpoint would have deficit strictly less than $B$, impossible. At $u$ a lower outer endpoint is likewise impossible. The endpoint alternatives follow from $0>\Phi(t+Y)$. If no central endpoint occurs on $[l,u]$, the compact sets of labels with $Y\ge H-2f$ and with $Y\le-H+2f$ cover this connected interval and must meet. Both sets are nonempty by the exclusions at the two ends. Their intersection supplies the asserted $c$. At a central label take the same path twice. At a switch the deficits of the two small tracks satisfy $H-Y_+<f+c$, $H+Y_-<f-c$. Since $|c|\le f$, the claimed outer errors follow.

For $u\le t\le c+Q-1$ the opposite outer branch is impossible, by the definition of $A$ when $t\le f$, and by the strip otherwise. Put $k=t+A-f\ge0$. Then $t+A\le Q-1+f$ gives $k\le H-t-A-r$. The gap to the path realizing $A$ is at most $N-k$ throughout. This is exactly the imposed upper control when $k>0$, and automatic when $k=0$. At the endpoint this implies $Y\le H+A-k=H-t+f$, as required. Reflection handles negative type.

Finally a central suffix gives price at least $\min(D-2r,H-D-2)$ and an outer suffix in the specified direction gives at least $\min(D-2f,H-D-2)$, by substitution into $\Phi$. For the latter bound one can use $|H-D+\xi|\ge H-D+\xi$, $|H-D+\xi|\le H-D+f$ since $D\le H$. The initial gaps $D\le H-2$ permit propagation of the upper bound by the common rule. For the inward bridge, splice the other prefix after its opposite move into the tracked suffix just after the row. A landing outside the strip at this single join is allowed because the translated vertex coincides with the in-strip suffix start. This gives $|g-d|>m(D)$. ∎

**Important limitation.** The two small tracks need not agree away from their common start. Also this proof does not assign an arbitrary desired sign in the open interval $(l,u)$. Skipping the interval can cost up to $2f<4$ in a mesh comparison.

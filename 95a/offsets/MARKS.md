# Marking and count transfer at Q = 38

Use [CAPPED.md](CAPPED.md) with

$$
 Q=38,\quad T=30,\quad M=Q-5=33,\quad B=Q-9=29.
$$

All terminating decimals in this note are exact. Thus $T=Q-8<Q-7$. A marked body row has $d=H+\tau$ with $-10<\tau\le T$, by SHORT. Put $k=|\tau|, W=H+k$. In particular $W\le106$. All unmarked rows are either narrower than $Q+5$ or wider than $H+T$.

Use coordinates $x$ in the uniform subdivision of $[4,Q-1]$ of mesh $\eta=0.1$ (330 intervals). Use the two tracks

$$
       P_x\text{ at }c+x,\qquad N_x\text{ at }c+x-Q-3.
$$

These are outside the type gap. As in CAPPED, use the two odd cycles running from $P_{Q-1}$ to $N_{Q-1}$ to $P_{Q-1-\eta}$ etc., reaching $N_4$, then through the respective small track back to $P_{Q-1}$. Write their common length as $2n+1$. The initial descent count on both is $n$.

## A bound on every alternative large move

Let the extreme positive track have label $s=c+Q-1$, height $p$ and lower reference of deficit $A$. Write $K=s+A-f$, so $M<K\le Q-1$ (at least $M$ is enough). At any marked row a legal move from $p$ admits a continuation ending centrally or at $H-s+\xi$, with

$$
                  -f<\xi\le \max(f+4,\tau+r).
$$

In particular the splice price against the small prefix at $c$ is at least $Q-1-\lambda$, where $\lambda=\max(8,\tau+2,4-\tau)$. Reflection gives the negative case.

To prove this, follow the lower reference when legal after the prescribed move, moving inward otherwise. Every gap exceeds $K$. If the terminal gap is at most $N-M$ we have the ordinary capped error. Otherwise the gap remains above $N-M$ from just after the prescribed move onward, since a gap at most that large would persist. Order cannot reverse on those steps, and the continued trajectory lies above the reference, since the latter ends at $-H+A$. Write $z$ for the reference input. The pre-gap is at most $N-M$, so the prescribed move must have been up and the reference must have gone down, and $0<p-z\le N-d$ (use $d<N-M$). Every later gap is at least the terminal gap and hence larger than $p-z$, as $N-d\le H+10<N-M$. Translating the reference suffix by $p-z$ is legal since the translated positions stay between the two paths. It gives a continuation from $p$ ending at $-H+A+p-z$. This must be central since the height is at most $A+10$, the label exceeds $f$, and $s+A+10<H-f$. Thus $-H+A+p-z<-s+r$. The prescribed continuation ends at most $d$ higher, proving the assertion.

## Projection estimates

If the row has magnitudes $u_0,v_0$, project by moving up below $p_0=\min(H-v_0,\max(0,u_0-H))$, down otherwise. This step is legal. The outputs lie in an interval of length $W$. When $d\ge H$ this interval is $[p_0-u_0,p_0+v_0]$, with $|p_0|\le\tau$. Otherwise it is $[-H+v_0,H-u_0]$. The two input branches each have width at most $(W+d)/2$.

For pre-gap $g\in(a,N-a)$, $|g-d|>a$ implies the projected distance lies in $(a,W-a)$. Different steps give $|g-d|$ and the upper bound follows from $W=\max(d,N-d)$. Equal steps give $g\le(W+d)/2$, so either $g<d-a$ or $g>d+a$ and $g\le W+d-g<W-a$.

For the edges $P_x,N_x$ and their immediate cross neighbors the projected cyclic separation therefore exceeds $M$ and $M-\eta$, respectively, by CAPPED. For opposite types meeting at the small track, the bound is $B$. For each same-type closing edge the distance exceeds $Q-1-\lambda$ by the previous lemma if the large inward move is legal. If illegal, use the following clamping proof.

### Illegal large inward moves

By reflection take the large label positive, $s=c+Q-1$. Use the same lower reference as in the alternative-move argument (in the two-outer case one may use $S_-$). Let $D=Q-1$ and $a=D-\lambda$. An illegal inward move from the large track at height $p$ lands outside the strip, beyond the other inward landing. The small track can take its inward step legally. The distance between the two landings is $d-g$. Suppose $d-g\le a$. Clamp the large landing to the adjacent boundary, at distance $e\le d-g$, and from there follow the lower reference when legal, moving inward otherwise. For its endpoint $Y$, splicing gives $\Phi(s+Y)<e$, hence either $|s+Y|<r+e$ or $s+Y>H-f-e$, as $s>e+f$.

The clamp costs $e$ in **every** subsequent lower gap test. Thus the guide gap stays strictly greater than $K-e\ge M-e$, and the upper bound $N-M+e$, once true, persists under equal or inward steps. If the terminal gap is at most $N-M+e$, then $Y\le H-s+f+4+e$. Otherwise all gaps after clamping exceed $N-M+e$ and are nonincreasing, with the continued path above the reference. A reversal would restore the upper bound. Thus the clamped point must be $H$, the prescribed move was up and the reference went down. With $z$ the reference input, $0<p-z\le N-d+e$. This is less than $N-M$, and translation by $p-z$ of the reference suffix again yields a strip continuation from $p$. To see it is central, use

$$
 s-H+A+p-z\le s+A-\tau+e
 \le Q-1+f-\tau+Q-1-\lambda < H-f,
$$

since $\lambda+\tau\ge4$ and $f<2$. Its other outer alternative is impossible since $s>f$. Consequently $Y<H-s+\tau+r$. In either case the price against the small prefix is at least $D-\lambda-e$ by direct substitution into $\Phi$. Yet this prefix can bridge into that same suffix with gap precisely $d-g-e$, a contradiction.

### A common complementary arc

Write $X,Y$ for the projections of $L_+,L_-$. In the central case, both comparisons to the common small track have projected separation greater than $B$, since at least one actual step is inward and both tracked suffix prices are at least $B$. In the two-outer case, at least one small track has projected separation greater than $B$ from both extremes. In fact the opposite comparisons are already strong. In a weak same-type comparison the large inward move, legal or clamped, would have to give a terminal gap above $N-M+e$ against the opposite small reference. Otherwise the same proof with $a=B$ and $e\le B$ gives full claimed separation $>B$, without the translation subcase. This requires for the positive large label an up move from below $S_+$, with $S_-$ below it moving down. For simultaneous weakness on the other side one would need $S_+$ above the negative large track moving up. The strict order $S_-<S_+$ contradicts the common rule.

In the two-outer case the argument actually gives both distances $>M$ for one small track. For this use the opposite small track as reference with deficit $\delta$, as in SHORT, and its exact control level $k'=s+\delta-f$, in place of the cap throughout the preceding clamping proof. For a proposed separation failure up to $e\le M$ one still has $s>e+f$. Since $k'>M$, a gap at most $N-k'+e$ at the end gives upper error $f+e$, so a failure forces the same strictly ordered down/up configuration.

In the central case both small tracks coincide and have distances greater than $B$ to both extremes. In the two-outer case one of the two circular arcs between $X,Y$ contains the good small track and has length greater than $2M>W/2$. The other small track also lies in that long arc. This follows at once when $3M+Q-1-\lambda\ge W$. If not, $\tau>29$. Suppose by reflection that the weak comparison is $p=L_+, q=S_+$, with $z=S_-, v=L_-$, now denoting pre-heights. The short arc would have length below $W-2M$, and the two projected distances on it would have sum below $W-2M$. In particular the weak projected pair has distance below $W-3M\le7$. We claim $q-p>3M$. Only an up move can be weak, so $p<q$, and $q-p>M$. If $q-p\le 3M$, then $q-p\le d-(W-3M)$, so the projection bound with $a=W-3M$ gives separation at least $a$ (use any slightly smaller positive threshold), impossible. The weak-case proof forces $z<p$ moving down, so all three move down. Let

$$
    k_p= Q-1+c+(H+Y_z)-f,\qquad
    k_q= Q-1-c+(H-Y_q)-f ,
$$

where $Y_z,Y_q$ denote the terminal heights of the two small paths. These are their prices against the corresponding opposite large labels and satisfy $k_p+k_q\ge 2(Q-1)-2f>2M+4$. The pre-gap $p-z>k_p$ is less than $N-3M$, hence less than $d-k_p$. Thus the projected distance of $p,z$ exceeds $k_p$. Also $q-z>4M$. By the opposite price bounds $|q-v|<d-M$, so $v>z$ goes down and $v-z<d-M$ by its actual inward move. Hence $q-v>4M-(d-M)>Q$. Its actual down bridge gives $q-v<d-k_q$, and the projected separation exceeds $k_q$. The two arcs together would require length greater than $k_p+k_q+M+(Q-1-\lambda)>70+33+5=108\ge W$, a contradiction. If $X=Y$, interpret the long arc as the whole period and the short one as a point.

## Entrance count

For any edge, the projected up-bits $i_p,i_q$ change the descent indicator by $i_p-i_q$, except if the pre-gap exceeds $d$ and the two steps differ. In that case the count change is zero. Whenever all cycle edges have $|g-d|>k$ on a short mark (and strictly positive on a long mark), pre-gaps exceeding $d$ must use distinct projection bits by the branch width bound. Summing gives

$$
 D_{\rm pre}=D_{\rm proj}+(\#\text{ long increases}-\#\text{ long decreases}).
$$

For $D_{\rm post}$ the same formula holds with only those long edges retained on which the two actual bits are equal. Here long means pre-gap greater than $d$. All statements below about a long edge use legal inward moves, so the illegal-step issue above does not enter these estimates.

A retained long increase with both actual steps up has high input $p$ strictly positive, since the lower endpoint is at least $-H$ and $g>d+(Q-1-\lambda)>H$. There is a forced up at a height $y\ge p$, or arbitrarily close to that range in the closure. The down step there is legal since $p>\tau\ge u_0-H$. The forcing original reference is above $y$ and goes up. Its gap $G$ satisfies $G+d>N-\kappa$, $y+G+v_0\le H$, with $\kappa\le M$. Therefore

$$
 p\le y\le u_0-H+\kappa,\qquad g-d\le\kappa-v_0\le M ,
$$

using non-strict inequalities for closed limits. In particular the lower input's actual up move cannot have price $\ge M$ against the higher label.

On every edge other than one with a same-type outer small lower track, the actual lower inward price is at least $M-4$. With that price in $[M-4,M)$ the lower label must have offset greater than $M$. In this case the higher label has offset at most 8. We have $0\le y-p<4$, $\kappa>M-4$. The forcing label $t$ obeys $|t|>Q-11$, since its uncapped level is at most $|t|+2$. The higher label has modulus at most 10, so their label separation is in $(Q-21,Q+11]$. The forcing track's terminal height differs from its ideal central or correct outer endpoint by less than 10, using $|t|\le Q+1$, deficit below 4, and cap or actual control level. More explicitly let $D_0=A$ for a positive forcing label and let $D_0$ be the upper guide deficit for a negative one. From the upper gap $N-\min(|t|+D_0-f,H-|t|-D_0-r,M)$, the worst excess is bounded by $\max(f,2|t|+2D_0+r-H,|t|+D_0-M)$. Indeed $|t|\le Q-1+f$ and $D_0<2f$ bound the second and third terms strictly by $5f$ and $4+3f$, both below 10. Thus its price exceeds $\min(Q-21,Q-11)-12=5>4$, impossible. These inequalities remain strict when taking the common-rule closure.

Thus only a same-type outer small lower track can cause a retained long increase with both steps up. It lies on the positive cycle. Reflection and reversal of the directed edge show that the both-down case can occur only on the negative cycle. The two are incompatible by monotonicity because one needs a positive input going up, the other a negative one going down. Consequently on at least one cycle $D_{\rm post}\le D_{\rm proj}$.

At a marked row with $\tau\ge10$, CAPPED proves there are no long descents on either cycle up to $\tau=Q-15$. To extend its final argument, use the legal alternative move estimate above. In its notation $q-p>d+Q-1-(\tau+2)=3Q-3$. The opposite small prices give $p-z>k_p$ and $q-v<d-k_q$, with $k_p+k_q>2M+4$, since $q$ takes its inward down step (and $q>v$ by $q-z>3Q-3+M$ and $v-z<d-M$). It follows that $3Q-3+2M+4<2d-M$, requiring $\tau>Q-7$, impossible. Thus $D_{\rm pre}\ge D_{\rm proj}$ there.

## Lift and orientation without an endpoint ambiguity

Write $F_x$ for a real lift of the projection of $P_x$, and $G_x$ for a lift of the projection of $N_x$ minus $W/2$. Set $b=W/2-M$. The nearest cross representatives satisfy $|F_x-G_x|<b$ and $|F_x-G_{x+\eta}|<b+\eta$ on the real line, by successively choosing lifts along this chain from $x=4$ upward. Consecutive same-letter changes are less than $2b+\eta$.

Let $L=Q-1$ and $D_* = F_L-G_4$. We show $|D_*|<W$ using two interior pivots. In the specified 330-interval mesh take the grid point $a=13$ and $a'=Q+3-a=28$. For $a'\le x\le L$, the opposite pivot $N_{a'}$ has offset 13, so the pair distance in labels is $D=x+13$. Both prices are at least $24$ since $\min(D-8,H-D-2)\ge24$. The projection estimate gives distance of $F_x-G_{a'}$ from $W\mathbb Z$ less than $W/2-24$. It holds on the real line about zero at $x=a'$, hence continues throughout this interval since each consecutive lift change is below $2b+\eta\le40.1<48$. By reflection $|G_4-F_a|< W/2-24$. Finally $|F_a-G_{a'}|<W/2-22$, since in advancing the negative coordinate from $a$ to $a'$ the label separation lies in $[26,Q+3]$, both errors are zero, and each step is less than $40.1<44$. Consequently $|D_*|<3W/2-70<W$.

Since the two extremes $X,Y$ have a short arc of length less than $W-2B$, $D_*$ lies within $W-2B$ of either $W/2$ or $-W/2$, never both. Its sign $\sigma\in\{+1,-1\}$ marks the row. The short arc is well defined even in the case of coincidence.

The two projected odd cycles have the same descent count $n+(1-\sigma)/2$. To see this, take every directed increment as its representative strictly between zero and $W$. Their sum divided by $W$ is the number of descents. Along the alternating path from $P_L$ to $N_4$, the sum equals $(2n-1)W/2-D_*$, because each forward increment adds $W/2$ to the difference of the respective $F,G$ values. From $N_4$ back to $P_L$ via either small track, the two increments sum to a quantity congruent to $D_*+W/2$ modulo $W$. For $\sigma=+1$ that sum equals $D_*+W/2$, and for $\sigma=-1$ it equals $D_*+3W/2$. Indeed the small track lies on the long arc, so if the directed short displacement from $Y$ to $X$ is $e\in(-W/2,W/2)$, the sum is $W+e$. Here $e=D_*-\sigma W/2$. This proves the count.

Declare the initial vertex positive and terminal vertex negative. Choose two consecutive marks with signs positive then negative. Take the block of intervening rows, excluding both row marks. At the entrance the actual post-count on at least one cycle is at most $n$, and at the initial vertex both counts are $n$. The actual counts persist along the unmarked rows by CAPPED. If the exit is a row with $\tau\ge10$, its pre-count is at least $n+1$ on *both* cycles, impossible. Therefore the exit is terminal or has

$$
                          |d-H|<10.
$$

This is a conditional reduction under the counterexample assumption. It does not yet contradict the close exit or the terminal exit.

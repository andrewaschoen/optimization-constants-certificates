# The cylindrical comparison

## Theorem

Let $PE$ be a unit segment. Let $Q,X,Y,U,Z$ be a four-step unit path, with its vertices and $P,E$ all at pairwise distances at least one. Write $t_W=(W-P)\cdot(E-P)$ for longitudinal coordinate and $r_W$ for distance to the infinite line $PE$. Let $R=\sqrt3/2$ and $\alpha=\arccos(1/3)$.

Suppose

* $|Z-Q|\le |Z-P|$,
* $0\le t_Z\le1$,
* $r_Q,r_X,r_Y,r_U,r_Z\ge R$.

Project normally to $PE$, starting the azimuth at zero at $Q$. Lift it continuously along the path. Every point up to and including $U$ has absolute lifted azimuth **at most $5\pi/6$**. Closing the projected path from $Z$ to $Q$ by the shorter angular arc gives total angular variation strictly below $2\pi$.

## Proof

Let $\gamma_{AB}\in[0,\pi]$ denote the angle between projected rays. Each step has angle at most $\alpha$ by the planar cosine law and the radius lower bound. A projected segment avoids the origin and sweeps monotonically, including a constant ray. Define

$$
B=\gamma_{QZ}+\gamma_{ZU},\qquad C=\gamma_{YU}.
$$

We prove $B\le5\pi/6$ and $B+C<2\pi-2\alpha$. Indeed the first three steps have total variation at most $2\alpha+C$. Either the lift at $U$ has absolute value at most $\gamma_{QU}\le B$ or it has absolute value at least $2\pi-\gamma_{QU}\ge2\pi-B$, the latter impossible. The first two steps total at most $2\alpha<5\pi/6$. The full variation including closure is strictly below $2\pi$.

### What the bisector gives

Write $s=t_Z$, $L=|Q-P|$ and $k=1-\max(s,1/2)\in[0,1/2]$. Then

$$
r_Z\cos\gamma_{QZ}\ge \frac{L^2-2st_Q}{2r_Q}.
$$

By hypothesis $0\le s\le1$.
On this interval the right side is at least $k/\sqrt3$. If $t_Q<0$, use $L/2$. Otherwise replace $s$ by $1-k$. We have $t_Q\le L^2/2$ by $|Q-E|\ge1$. If $L\ge2/\sqrt3$, use $kL/2$. For smaller $L$, the expression with $r_Q=\sqrt{L^2-t_Q^2}$ decreases in $t_Q$ up to $L^2/2$ since the derivative has sign $t_Q-2(1-k)$. Its minimum there is $kL/(2\sqrt{1-L^2/4})\ge k/\sqrt3$.

### Both costs at the last shared edge

If $r_Z\ge1.2$, then $B\le \pi/2+\arcsin(5/6)<2.557$ by the tangent to a unit disk about the projection of $Z$. This suffices since $C\le\alpha<1.231$.

Otherwise put $v=|s-1/2|$, $u=\min(1,|t_U-1/2|)$, and $r=\sqrt{3/4+u-u^2}\in[R,1]$. Separation from $P,E$ and the radius hypothesis give $r_U\ge r$, $r_Z^2\ge 3/4+v-v^2$. For $s\ge1/2$ we have $v=1/2-k$. For $s\le1/2$ apply the following argument with $k=1/2-v=s$, which only weakens the bisector estimate. Thus in either case write $k=1/2-v$. The cosine law gives

$$
\cos\gamma_{ZU}\ge\frac{r_Z^2-k+k^2+2ku}{2r_Zr},\qquad
\cos C\ge\frac{r^2-1/4}{\sqrt3 r}.
$$

For the first, lower the absolute height difference to $|u-v|$, then lower $r_U$ to $r$. This last substitution is valid if $r_Z^2+(u-v)^2\le1+r^2$, since the cosine lower bound increases thereafter. In the remaining case the projected length of the step is at most $\sqrt{1-(u-v)^2}<\sqrt{r_Z^2-r^2}$. By the tangent bound $\gamma_{ZU}\le\arccos(r/r_Z)<.78$, which already suffices with $\gamma_{QZ}\le\pi/2$ and $C\le\alpha$. The second uses the minimum planar radii $R,r$.

By concavity of arccos on $[0,1]$, taking tangents at $0$ and $1/2$ gives

$$
B\le\frac{5\pi}{6}-\frac{1}{\sqrt3}
\left(\frac{r_Z^2+k^2+k(r+2u-1)}{r_Zr}-1\right).
$$

Here $(r_Z^2+k^2)/r_Z\ge1/\sqrt{1-k^2}\ge1+k^2/2$, since $r_Z\ge\sqrt{1-k^2}\ge k$. When $r+2u\ge1$, the bracket is at least $1/r-1$. Otherwise $u<.067$, $r<.905$ and the numerator after division by $r_Z$ is at least $1+k^2/2-.155k>.987$. In all cases $B\le5\pi/6$. If $r\le.92$, the improvement is at least $(.987/.92-1)/\sqrt3>.042$. If $r\ge.92$, the second cosine bound gives $C<\alpha-.04$, since $(.92^2-.25)/(.92\sqrt3)>1/3+.04$. Either improvement suffices, since $3\alpha+5\pi/6-.04<2\pi$.

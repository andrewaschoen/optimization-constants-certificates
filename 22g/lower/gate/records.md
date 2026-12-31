# Winning more cases of the winding inequality by selecting angular records

This strengthens [the signed-slope result](winding.md) to a class permitting both signs, backtracking angular pieces, and arbitrary added folds. All notation for \(\theta,z_i,\sigma_i\) is as in that note. On the developed cover put
\[
                v_i=\theta_i+z_i=\theta_{i+1}-z_{i+1}.
\]
In the \(Q\) plane, \(Q_i\) is the intersection of the two unit-circle tangents with normals \(e(v_{i-1}),e(v_i)\) when these are distinct. A panel walks along the common tangent. The scalar walk of normals has steps \(2z_i\) and net \(m\pi\) per period. We may assume \(m>0\).

**Alternating cover theorem.** Select a periodic subsequence of actual gates in material order with \(z_i>0\), reindexing the subsequence cyclically. Require the following for each two successive selected gates.
* Their signs \(\sigma_i\) are opposite on the cover.
* Their angle centers increase and their closed angle intervals \([\theta_i-z_i,\theta_i+z_i]\) overlap or touch, so
\[
            0<\theta_{i+1}-\theta_i=z_i+z_{i+1}-\delta_i,\qquad \delta_i\ge0 .
\]
Then \(L\ge\sqrt3\,m\), strictly for strict finite strips.

One way to obtain intervals with the second property is to follow the successive record increases of \(v_i\) from the infinite past. Every increase is covered by the associated positive step. Delete a record if its covered part is subsumed by a later record and delete redundant intervals. The right endpoints strictly increase, and after deleting contained records so do the left endpoints. Selections are periodic on the cover. Their signs need not alternate. This last requirement is the unsolved restriction here.

## Setup

Let \(c=2\sqrt3/\pi\), \(q=\pi/6\), and \(p_i=\tan z_i>0\) for the **selected** list. For each gap between successive selected gates let \(X_i\) be its shorter total material rim advance. The longitudinal shear at these two gates has opposite signs and magnitudes \(p_i,p_{i+1}\), so the other total advance is \(X_i+p_i+p_{i+1}\). This statement uses no straightness of the intervening panels. Also \(X_i\) bounds the planar distance between those two matched short endpoints. Consequently
\[
 L=\sum_i(p_i+X_i),\qquad
 m\pi=\sum_i(2z_i-\delta_i).
\]
Set \(d(z)=(cz-\tan z)_+\), \(s(z)=(\tan z-cz)_+\) for positive \(z<\pi/2\). It suffices to prove for each deficient gate \(0<z=z_i<q\), with neighboring angles \(a,b\), gaps \(X,Y\) and angular overlaps \(\delta,\epsilon\),
\[
          2d(z)\le X+Y+\tfrac c2(\delta+\epsilon)+s(a)+s(b).       \tag{1}
\]
Indeed every gap and every surplus is charged at most twice. This gives \(L\ge c m\pi/2\). With positive gaps strictness also follows if there is no deficient gate.

## A clearance estimate without straight panels

Let \(p=\tan z,\ R=\sec z,\ u=z+a-\delta,\ v=z+b-\epsilon\). We may assume \(\delta+\epsilon<4d(z)/c<0.38z\), since \(d(z)\le(c-1)z\). We may also assume \(M=\max(a,b)<\pi/2-2z\). Otherwise, since \(s\) is convex and increasing beyond \(q\), the surplus at that larger neighbor alone suffices by
\[
 s(\pi/2-2z)-2d(z)=\cot(2z)+2\tan z-\sqrt3>0 .
\]
Thus \(u,v\in(0,\pi/2)\). Put the central gate along the horizontal from 0 to \(R\), choosing the transverse order to make its outgoing sign positive. The previous selected gate, directed at angle \(-u\), has its final endpoint within \(X\) of the right endpoint of the central one. The following selected gate, directed at angle \(v\), has its initial endpoint within \(Y\) of the left endpoint. This follows by taking differences of their two signed longitudinal shears as above. In their ideal positions with these deviations zero the two gates would be the segments from \((R,0)\) along \((-\cos u,\sin u)\) of length \(\sec a\), and from \((0,0)\) along \((\cos v,\sin v)\) of length \(\sec b\).

For a transverse interior crossing all four oriented endpoint-to-opposite-line distances have the prescribed strict signs. The four signed margins in this ideal picture are
\[
 R\sin u,\quad R\sin v,\quad E_a=\sec a\,\sin(u+v)-R\sin v,\quad
 E_b=\sec b\,\sin(u+v)-R\sin u.
\]
Their changes under the two translations have magnitude at most \(X+Y\). Hence \(X+Y\) is at least the minimum of these four quantities by noncrossing. This statement is automatic if the minimum is negative. A subsequence with just two gates per period presents no exception in this calculation: the preceding and following lines would agree, whereas \(0<u+v<\pi\).

The first two margins exceed \(2d(z)\), since \(u,v>0.62z\), \(\sin u\ge 2u/\pi\), and \(2(c-1)<0.206\). For the third, expanding in \(a\) and dropping a nonnegative term gives
\[
 E_a=\sin(z+v-\delta)+\tan a\cos(z+v-\delta)-R\sin v
       \ge p\cos(z+v)-\delta\cos(z+v)-\delta^2/2.
\]
Here \(0<z+v-\delta\le z+v<\pi/2\). If \(\cos(z+v)\le0.44\), then \(\delta<0.38q<0.2\) gives \(E_a+c\delta/2\ge p\cos(z+v)\ge p\cos(2z+M)\). Otherwise
\[
 E_a+c\delta/2\ge(p-\delta)\,0.44+(c-\delta)\delta/2
       \ge0.44p>2d(z).
\]
The estimate for \(E_b\) is symmetric. It remains to check just
\[
                     p\cos(2z+M)+s(M)\ge2d(z).                  \tag{2}
\]

## Scalar check

Put \(\lambda=4/3-c\). The tangent at \(q\) gives \(d(z)\le\lambda(q-z)\) and \(s(M)\ge\lambda(M-q)_+\). Since \(\cos(2z+M)\ge(2/\pi)(\pi/2-2z-M)\), the left side of (2) is at least
\[
                  2(q-z)\min(2p/\pi,\lambda).
\]
When \(2p/\pi\ge\lambda\) this suffices. Otherwise \(p<\pi\lambda/2=2\pi/3-\sqrt3<0.363\), whence \(z<0.35\), using \(\tan(0.35)\ge0.35+0.35^3/3>0.363\). Then \(4(q-z)/\pi>0.22>2(c-1)\) so (2) follows from \(d(z)\le(c-1)p\). All strict comparisons use \(3.1415<\pi<3.1416,\ 1.7320<\sqrt3<1.7321\). The tangent bound for a strictly deficient gate is strict. Thus (1) proves the assertion.

## Remaining geometry

If successive selected gates have equal signs, the shorter rim is no longer determined by the sum of tangents. In that case a gap of length \(\ell\) with angles \(a,b\), angular advance \(h\), satisfies
\[
 2\ell\ge\max\left\{|\tan a-\tan b|,\ |Q_j-Q_i|,\
                2\min(\sec a,\sec b)|\sin h|-|\tan a-\tan b|\right\}.
\]
The last bound uses the same-side endpoint test against either supporting line, giving one rim displacement at least \(\min(\sec a,\sec b)|\sin h|\). For near-duplicate overlapping angular intervals these estimates cannot pay both deficits at full price. A promising alternative is to combine a maximal run of equal signs as a single gate with two physical ends, charging its angular span against the longer of the two actual rim advances and using the opposite-sign transitions just outside the run.

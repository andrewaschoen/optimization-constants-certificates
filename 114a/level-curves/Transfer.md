# Normalization and transfer

The [problem statement](https://github.com/teorth/optimizationproblems/blob/be3012cf0ea155cd6d472bda05acdb08785e6cf6/constants/114a.md) uses the unit Dirichlet square, real orthonormal bases ordered by eigenvalue *with* multiplicity, and the number of connected components of the open nonzero set. Computations in this folder use radian coordinates $x,y\in(0,\pi)$. Energy $q$ there is $\pi^2q$ on the unit square. Basis normalization does not change the count.


## Proved scaling identity

Let $u$ be any nonzero real linear combination of the products $\sin(mx)\sin(ny)$ with positive integral $m,n$ and $m^2+n^2=q$. Define $u_r(x,y)=u(rx,ry)$ by the same trigonometric expression on the full plane. Its energy is $r^2 q$. Every line of the grid with step $\pi/r$ is zero. On a tile numbered $i,j=0,\ldots,r-1$, take the local coordinates $rx-i\pi,ry-j\pi$ and reflect each about $\pi/2$ when its index is odd. The resulting value of $u$, multiplied by $(-1)^{i+j}$, equals $u_r$ identically, since reflection at a multiple of $\pi$ negates every integer sine. The grid prevents every connection between open tiles, including through vertices. Thus $\nu(u_r)=r^2\nu(u)$ exactly.

The count of positive lattice points in a quarter disk of squared radius $Q$ is $\pi Q/4+O(\sqrt Q+1)$, for either strict or weak inequality, by bracketing with unit squares and changing the radius by $\sqrt2$. Consequently every index in a block at energy $Q$ has this leading term. Complete the normalized $u_r$ to real orthonormal bases in the distinct blocks $r^2q$ simultaneously, choosing arbitrary bases elsewhere. Their index ratios converge to $4\nu(u)/(\pi q)$. Conversely the largest count $M(q)$ exists because counts are positive integers bounded by the finite block endpoint by Courant. Every ordered eigenbasis satisfies $\nu(u_k)\le M(q_k)$, giving

$$
 \mathrm{Pl}(Q_{\rm unit})=\frac4\pi\sup_q\frac{M(q)}q.
$$

The lower direction only needs a basis separately for each fixed test vector. No interchange of a supremum with an arbitrary limsup is needed. A witness of excess $e=2\nu-q>0$ would improve the constant by exactly $2e/(\pi q)$ as a lower bound.

# Two strict improvements for 93a

All displayed decimals in inequalities are exact. This is a proof using Yamaguchi’s spline sign result as a dependency. See [the verification notes](README.md). The new arithmetic is confined to the origin and a single left boundary jet.

## Statement

Put $\lambda=190519/100000,\ r=\sqrt{\lambda/(2\pi)}$. With the Fourier kernel $e^{-2\pi i x\xi}$, define $A(f)$ to be the infimum of $s>0$ for which $f\ge0$ on $|x|\ge s$. The infimum of $A(f)A(\widehat f)$ among nonzero real even continuous functions with both $f,\widehat f\in L^1$ and both values at zero nonpositive satisfies

$$
 C_{93}\le {190519\over200000\pi}
  \left(1-{2135801\over10^{13}}\right)^2
 <0.303220276505573.
$$

A different perturbation staying inside exactly the old 64 pieces, degree seven and denominator $2^{147}$ gives
$$
 C_{93}\le {190519\over200000\pi}
  \left(1-{18618\over10^{11}}\right)^2
 <0.303220293123.
$$
The two constructions are alternatives. Use only one correction at a time.

## Imported theorem and scale

Use Natsuki Yamaguchi's [spline](https://github.com/copull-ai/proofs/blob/4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2/certificates/sign-uncertainty/SPLINE.md) at commit 4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2. The [Lean source](https://github.com/copull-ai/proofs/blob/4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2/certificates/sign-uncertainty/proof/SignUncertaintySplineRecord.lean#L8133-L8140) has blob c09ac9728a243bb5d3dd0179f0fa9bd355e4e8ac. Use its theorem `c93_upper_bound_record`, **second conjunct**. The unrefereed dependency remains explicit. The field is the reals, the trigonometric pair the usual cosine and sine, and the zero of cosine in [0,2] is $\pi/2$. The alternating global polynomial inequalities follow by starting with $\cos x\le1$, successively integrating on $x\ge0$, and using parity for cosine. This specializes the radius hypothesis $4(\pi/2)r^2=\lambda$.

In detail, take the 448 numerators from lines 7609–7612 (local extract Yamaguchi.txt), append 0 and divide by $Z=2^{147}$. The resulting controls are $c_0,\ldots,c_{448}$. Set $m_0=0,\ m_{k+1}=m_k+w_k$ with $w_k=1,3,3,1$ repeated 16 times. On $[m_k/8,m_{k+1}/8]$, $G(v)=\sum_{j=0}^7 c_{7k+j} B_j^7((8v-m_k)/w_k)$ in the Bernstein basis. Extend by zero past 16 and by evenness. Write
$$
 H(s)=2\int_0^{16}G(v)\cos(sv)\,dv,\quad
 f(x)=G(x/r)+rH(2\pi r x),\qquad F(u)=f(ru).
$$
The scale in the imported finite transform follows by $y=8v,\theta=s/8$, doubling and dividing by 8. The endpoint primitive is the real part of
$e^{i\theta y}\sum_{j=0}^7(-1)^j P^{(j)}(y)/(i\theta)^{j+1}$
for $P(y)=Z3^7G(y/8)$ on each piece. Differentiation telescopes. This gives the same primitive and factor $1/(4Z3^7)$ as the source, with the ordinary polynomial integral at zero. The imported statement is
$$
 F(u)=G(u)+rH(\lambda u)\ge0\qquad (u\ge1).
 \tag{Y}
$$
In particular this includes arbitrarily high frequencies. The definitions make $f=g+\widehat g$, where $g(x)=G(x/r)$. A continuous compactly supported piecewise polynomial has integrable Fourier transform by two piecewise integrations by parts, since its first derivative has bounded variation. Fourier inversion and evenness give $\widehat f=f$. Both perturbations below also have compact support and piecewise polynomial form. Their integrals are taken over their full supports.

## The small interval left of 1

[Boundary.md](Boundary.md) proves the following bounds by two finite formulas. The primes are derivatives with respect to $u$, taken from the left at 1.
$$
\begin{aligned}
 -3.87181977946\,10^{-7} &<F(0)<-3.87181977945\,10^{-7},\\
 1.13830553718\,10^{-7} &<F(1)<1.13830553719\,10^{-7},\\
 2.345679062183 &<F'(1-)<2.345679062184,\\
 22.400020273 &<F''(1-)<22.400020274 .
\end{aligned}
$$
On the left piece $7/8\le u\le1$, the third differences of its eight controls have magnitude below 1. Thus $|G'''|\le210\cdot8^3$. Using the right endpoint in each piece and the Bernstein integrals $1/8$ gives
$$
 2\int_0^{16}v^3|G(v)|\,dv
 \le {1\over32\cdot8^3}\sum_k w_k m_{k+1}^3 \sum_{j=0}^7 |c_{7k+j}|<93400.
$$
Hence $|F'''|<210\cdot512+0.6\cdot 2^3\cdot93400<600000$. In particular $F''>22$ throughout $0\le d=1-u\le 2.2\cdot10^{-7}$ on this left piece, so
$$
 F(1-d)>p(d):=a-sd+11d^2,\qquad
 a=1.13830553718\cdot10^{-7},\quad s=2.345679062184 .
 \tag{1}
$$
This lower bound retains the favorable quadratic term. No differentiability across the knot at 1 is used.

## A common perturbation lemma

For $N\ge3$ set $v_j=j(N-j)$ for $1\le j<N$, zero for other integers. Let $A_k=\sum_j v_jv_{j+k}$. Finite summation gives
$$
 T=\sum_j v_j=(N^3-N)/6,\quad A_0=(N^5-N)/30,\quad
 A_1=A_0-T,\quad \sum_k A_k=T^2 .
$$
The third identity follows from $2(A_0-A_1)=\sum_{j=0}^{N-1}(N-2j-1)^2=2T$.
For a nonnegative even compact bump $P$ with $P(0)=1$ and nonnegative angular Fourier transform $H_P$, put
$$
 K(u)=\sum_{k=2-N}^{N-2} A_k P(u-kb),\quad
 H_K(t)=H_P(t)\left|\sum_{j=1}^{N-1}v_j e^{ijbt}\right|^2 .
$$
Then $K,H_K\ge0$ everywhere. For the choices below the bump half-width is less than $b$. Replace $G$ by $G+\eta K$. The new self-Fourier function at $ru$ is
$$
 F_\eta(u)=F(u)+\eta L(u),\qquad
 L(u)=K(u)+rH_K(\lambda u)\ge0.
$$
At the origin its change equals $\eta(A_0+r T^2\int P)$.

The sign on the full old domain is preserved pointwise because the added function and its transform are both nonnegative. Only the interval immediately to the left of 1 and the value at the origin need to be checked.

## A. Eight original controls

Use $N=9,\ b=1,\ \eta=201450000/2^{60}$ and $P(t)=(1-8|t|)_+^7$. This bump is a positive mixture of tents, since for $x\ge0$
$P(x)=\int_0^{1/8} (q-x)_+ P''(q)\,dq$
with the second derivative taken on the open positive interval. The transform of $(q-|x|)_+$ is a nonnegative squared sinc times $q^2$. Here $\int P=1/32,\ A_0=1968,\ A_1=1848,\ T=120$. Only $c_{28j}$ for $0\le j\le7$ change. Add $201450000\cdot 2^{87} A_j$ to each such **numerator**. Indeed, the rising and falling pieces of each bump are the last and first Bernstein basis elements on adjacent eighth intervals. Both use the same control at the knot. The terminal zero at 16 is untouched.

The new origin is $F(0)+\eta(1968+450r)<-1.6\cdot10^{-11}$. Put $\delta=18618/10^{11}$. On $0\le d\le\delta$, Bernoulli's inequality gives
$$
 F_\eta(1-d)>a-s\delta+1848\eta(1-56\delta)>9\cdot10^{-12}.
$$
This proves the second bound with the original grid.

## B. Narrow tents

Instead use $N=510,\ \eta=33664233/10^{26}$, and
$$
 \delta=2135801/10^{13},\quad b=1-\delta,\quad
 w=1650525/10^{13},\quad P(t)=(1-|t|/w)_+.
$$
The integral is $w$ and $H_P(t)=w(\sin(wt/2)/(wt/2))^2$, continued at zero. Here $(A_0,A_1,T)=(1150084169983,1150062061568,22108415)$.
The two equal origin values are
$F(0)+\eta(A_0+r w T^2)<-8\cdot10^{-15}$.
For $0\le d\le\delta-w$, (1) and the monotonic decrease of $p$ give $F_\eta(1-d)>p(\delta-w)>4\cdot10^{-13}$. For $\delta-w\le d\le\delta$ keep just the $k=1$ tent in the correction, giving the lower polynomial
$$
 Q(d)=p(d)+\eta A_1\left(1-{\delta-d\over w}\right).
$$
Its right endpoint exceeds $2.5\cdot10^{-13}$. Its left endpoint is $p(\delta-w)$. The difference between its linear interpolant and $Q$ is $11(d-\delta+w)(\delta-d)\le11w^2/4<8\cdot10^{-14}$. Thus the full new interval has margin $>1.7\cdot10^{-13}$. Checking the two endpoints alone without accounting for convex sag would not suffice.

Each construction now has a nonzero self-Fourier witness with both origin values negative and both radii bounded by $r(1-\delta)$. No assertion that this is its exact last root is needed. Squaring gives the displayed strict decimal bounds. The improvement in B over the previous decimal ceiling exceeds $1.29523675\cdot10^{-7}$.

The tent-comb mechanism has earlier uses in 93a, including [Tiruviluamala](https://github.com/theslyprofessor/sign-uncertainty-c93a-v2/tree/bb8da906562982e15d68ee8e8edcfa3ac96fd36a) and [Coleman](https://github.com/c1theo/c93a-sign-uncertainty-certificate/tree/9ada5a043a463ed03603172caa1842643ed6d404). The calculations here concern the later spline, its left jet, the original-grid perturbation and the stated new parameters.

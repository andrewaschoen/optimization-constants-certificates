# Single-point arithmetic for 93a

Read [Certificate.md](Certificate.md) for notation and the imported sign theorem. The source extract is [Yamaguchi.txt](Yamaguchi.txt), lines 7609–7612 inclusive of the [pinned source](https://github.com/copull-ai/proofs/blob/4cb63c8b7a0ed6b3c0b7e1a31794e1e9b5851eb2/certificates/sign-uncertainty/proof/SignUncertaintySplineRecord.lean#L7609-L7612), including their final LF. Its SHA-256 is 244a3feac99b15e310e31451f2c03243070d63a2e466f9029f932637c14c4349. Integer constructors ofNat n and negSucc n mean $n$ and $-1-n$. See [the source license](Yamaguchi-LICENSE.txt). The extract contains no interval certificates from the old proof. The two verifiers check only the additional claim relative to (Y).

## Reproduction

From this directory with Node supporting BigInt, the two pure functions can be called by

```sh
shasum -a 256 Yamaguchi.txt
node -e "const s=require('fs').readFileSync('Yamaguchi.txt','utf8'); for(const f of ['./verify.cjs','./crosscheck.cjs']) console.log(f,require(f)(s))"
```

Compare the hash with the preceding one or compare the four lines directly to the pinned source. Each function throws if any claim fails. No package dependencies or network calls. Both methods were checked with Node.js using separate formulas. The calculations are automated checks within this project. The upstream Lean proof was not rebuilt.

## I. Endpoint primitive

Write $A=190519,\ B=800000,\ \theta=A/B=\lambda/8$. The integers in verify.cjs represent the two accumulated quantities
$$
 32Z H(0)=90648508822550242077249552139991637902699024492830,
$$
$$
 \sum_k w_k m_{k+1}^3\sum_j |Zc_{7k+j}|=
 272978227044169494349916682418065223799433689679176843.
$$
The first comes from the integral of each degree-seven Bernstein basis function being $1/8$. In the second, divide by $32\cdot512\cdot Z$ to get the third-moment majorant. At $1-$, the compact contributions to orders 0, 1, 2 are
$c_{28},56(c_{28}-c_{27}),2688(c_{28}-2c_{27}+c_{26})$.

On piece $k$, let $D_j$ be the endpoint derivative of order $j$ with respect to the unit piece coordinate. Obtain the next derivative control list by replacing the present list by its forward differences times $7-j$. For a knot $m$ of that piece put $z=m\theta$, $p=j+1$, $Y=\sin z$ for even $j$ and $\cos z$ for odd $j$, and let $W$ denote the derivative of that trigonometric function at $z$. Each right endpoint contributes, with the left endpoint subtracted,
$$
 {(-1)^{\lfloor j/2\rfloor}D_j\over 4w_k^j\theta^{j+1}}
 \big(Y,\ zW-pY,\ (p(p+1)-z^2)Y-2pzW\big).
$$
These are the value and the first two derivatives of $H(\lambda u)$ at $u=1$. The formula follows by differentiating $u^{-p}Y(zu)$ in the endpoint primitive. In this notation $Y(zu)$ means the selected sine or cosine at $zu$. Importantly, clearing $w_k^j$ uses $3^7/w_k^j$, not $(3/w_k)^j$. The common denominators in the code are $4DZ A^8 3^7 B^i$ for derivative $i$ and fixed-point scale $D=10^{55}$.

Here are explicit truncation bounds.

* Use $\pi=16\arctan(1/5)-4\arctan(1/239)$ by tangent addition in the principal quadrant. On each arctangent, 42 signed terms truncated towards zero cost at most 42 units of $1/D$ plus the omitted term, below one unit. Thus 900 units suffice for $\pi$. Squared comparisons certify $R/D<r<U/D$ with $R=55065452511465668945549253472745673\cdot10^{20}$, $U=R+10^{20}$.
* Evaluate sine and cosine of $\theta<1/4$ through degrees 45 and 44. Their omitted terms are less than $1/D$. Each recurrence step propagates less than $1/16$ of the last error and adds at most one unit, so the individual term errors are below two units. The initial two terms are exact. The combined complex error of the summed phase is less than $100/D$.
* Complex multiplication by that phase, truncating both coordinates, increases the modulus error $e$ to at most $(1+100/D)e+102/D$. At all 128 steps it is below $20000/D$.
* There are at most $64\cdot2\cdot8=1024$ endpoint terms. Each $|D_j|<12000\cdot2^7\cdot7!<10^{10}$, $1/(4w_k^j\theta^{j+1})<5^8/4<10^5$. The absolute coefficient sum in the trigonometric factors is at most $31^2+72+16\cdot31<1600$. Thus the total absolute transform error for each derivative is below $1024\cdot10^{10}\cdot10^5\cdot1600\cdot20000/D<10^{-28}$. The code keeps this error even after multiplication by $r<1$. All remaining computations including the two bridge inequalities use integer comparisons.

## II. Direct Bernstein moments

The second check avoids endpoint derivatives of the spline for the Fourier integral. Independently set $M=2^{192}$. For each of the two distinct widths $w=1,3$ evaluate
$$
 I_j^n=\int_0^1 B_j^n(t)e^{iw\theta t}\,dt,\qquad
 iw\theta I_j^n =
 {\bf1}_{j=n}e^{iw\theta}-{\bf1}_{j=0}
 -n(I_{j-1}^{n-1}-I_j^{n-1}).
$$
Use zero for out-of-range subscripts. This is integration by parts and the derivative formula for Bernstein basis functions. With $m=m_k$, the term from control $c=c_{7k+j}$ for derivative order $h=0,1,2$ is
$$
 {wc\over4}\operatorname{Re}\!\left[e^{im\theta}(i\theta)^h
 \sum_{\ell=0}^h {h\choose\ell}m^{h-\ell}w^\ell
 { (j+1)^{\overline\ell}\over8^{\overline\ell}} I_{j+\ell}^{7+\ell}\right].
$$
The overbar denotes a rising factorial. The identity follows by multiplying $B_j^7(t)$ by $t^\ell$ under the integral. It gives, in particular, the integer multipliers $72m^2,18m(j+1)w,(j+1)(j+2)w^2$ for the second moment with denominator 72. Multiply the resulting sum by $r$, then add the compact contribution.

* For $\pi$, use $4(\arctan(1/2)+\arctan(1/3))$ with 64 terms in each series. The truncation and alternating-series errors measured in units of $1/M$ sum to less than $512+4M(2^{-129}+3^{-129})/129<2^{62}$. Squaring certifies the adjacent $10^{-28}$ brackets used in crosscheck.cjs.
* For $e^{iw\theta}$, truncate the exponential through degree 55, rounding each individual term towards zero. Since $w\theta<1$, the remaining modulus is at most $1/56!$ by the integral remainder. The total error is below $60/M$. The propagated phase error after 64 multiplications is below $5000/M$.
* The error of $I^n$, measured in units of $1/M$, is bounded by $E_n=5(60+2nE_{n-1})+2$, with $E_{-1}=0$, since $1/(w\theta)<5$. In particular $E_9<10^{18}$. Since $|I_j^n|\le1$, each product with a phase has error below $10^{19}/M$. The positive moment factors sum to at most $(m+w)^h$ before the common $\theta^h$ factor. The resulting transform errors are below $8\cdot32\cdot12000\cdot31^2\cdot10^{19}/M<10^{-25}$. The test reserves $10^{-23}$.
* This check sums the comb weights directly, evaluates the seventh power for A without Bernoulli's inequality, and compares the two products by squaring the upper bracket for $r$. It returns $(N,A_0,A_1,T)$ for each branch.

## Controls

The two methods checked the four strict bounds and rejected a sign reversal of the first coefficient. As further tests, each verifier rejected each of three separate changes to construction B, raising the amplitude numerator from 33664233 to 34000875, increasing the displacement numerator from 2135801 to 2135901, or tightening the proposed decimal to 0.303220276505572. Rejection only means this particular test no longer passes.

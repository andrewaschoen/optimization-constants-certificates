# Sharpening the bridge comparison at an acute owner angle

**Result.** Two further whole-edge terms add more than $0.00001358$ to [TRIPLES](TRIPLES.md). All numbers here are per unit area at intensity one. The combined new whole-edge saving over Gupta is greater than **0.00013228**. This gives the conditional bound **0.64949202**, even without either four-point modification.

Use the notation for the endpoint or middle owner from [BRIDGE](BRIDGE.md) and [CENTER](CENTER.md). In both cases take $s>0$, that is, the angle $\theta=3L-s$ is acute, $L=\pi/6$, and $0<s<a/2$. The range for $\eta$ in the endpoint case has width $2L+a/2-s$. The free portion $\lambda\ge4L$ of the middle case has width $2L+s$. All other positions, cut conditions and exterior sector tests from TRIPLES apply unless explicitly changed.

## 1. An acute claim has no reciprocal

Every allowable neighbor of a **far** endpoint closer than r is at angle at least 90 degrees to the exit. This includes the additional sector in TRIPLES §6 and the trade below. An acute owner B has a nearer point A making angle strictly below 90 degrees with BC. B can therefore never be the far endpoint of an opposing claim on this same exit.

In particular, for n = 2 in the extra-sector class of TRIPLES §6, credit the other half of the gain when $s>0$. This is an addition to an existing half credit on the same shapes, with no extra substitution. The extra angular factor relative to the old n = 2 lower integral is $R_2/2=3/8$, now restricted to the acute part. It applies also to the middle case with an internal comparison.

## 2. A new one-neighbor trade across the exit

For n = 1 only, allow D in the additional sector $(-3L,-2L)$ with length $0<d<a$. This was excluded in TRIPLES, where n = 1 required the far angle to be at least 120 degrees. Keep all endpoint shapes with $s>0$, and in the middle case require $\lambda\ge4L$ so the internal corner is free. The chord checks in TRIPLES §6 apply. No eligible corner using AB is accepted, by the same directional screen as before.

Now BC can be used by a proposal at C. B still cannot propose. If the C corner was accepted, undo it, restore CD, and replace AB,BC. Otherwise add the B corner. With $x=L+s$ and $y=-2L-\delta\in(0,L)$, even the greater possible cost gives normalized net gain
$$
 g(a,1,2\pi/3-x)-g(d,1,2\pi/3-y)
 \ge \frac{a}{1+a}(\cos y-\cos x)
 \ge .41\frac{a}{1+a}(x^2-y^2)>0.
$$
Here $d<a$ allows monotonicity in the outer leg. Rationalizing the two square roots bounds their denominator by $2(1+a)$. The last step uses the same sine lower bound as in CENTER.

A restored CD cannot interfere with any other change. If C was accepted, its proposal certificate requires the mutual pair C,D to have no shorter outgoing edge than BC. Thus C and D form a component of size two immediately below r. At r they join T, forming a component of at least five. Neither can lie in another owner triple or four-point component at any scale. No accepted pair can simultaneously use CD elsewhere. If the C corner was not accepted, CD is not touched. This also settles possible interactions with an exterior leg of a four-point modification. The selected exit cannot be reciprocal, by Section 1.

## 3. Arithmetic and weights

For the n = 2 supplement use the angular polynomial in the respective shape proof restricted to $s>0$, with the full middle angular range. Write $u=a/2$, $B_E(s)=2L+u-s$ and $B_M(s)=2L+s$. Explicitly the acute portions for type $i=E,M$ are
$$
 H_{i,2}(a)=3L\int_0^u\left[
 .456B_i(s)(L+s)^2+
 \mathbf1_{i=M}\,.41\left(L(L+s)^2-L^3/3\right)\right] ds.
$$
For the n = 1 trade, the integration over the additional D sector and the shorter radial interval gives
$$
 H_{i,1}(a)=.41 a^2 L\int_0^u B_i(s)\left((L+s)^2-L^2/3\right)ds.
$$
The factor $a^2$ replaces the original D radial integral $1/2$ by $a^2/2$. In both formulas the trigonometric bounds are unchanged. Every power of L in the evaluated polynomials has nonnegative coefficient, as can be seen by writing $B_E=2L+(u-s)$ and integrating the nonnegative summands separately.

Use exactly the moment functional and scale bound of TRIPLES §§3–4 for the indicated n and each $H_{i,n}$, with the factor $3/8$ on n = 2 only. Jensen over $\eta$ or $\lambda$ remains valid because the new one-neighbor gain bound depends only on s, a and y, and the respective ranges of the free internal direction are unchanged. With the same tangent in a the independent p density is unchanged. [check_acute.py](check_acute.py) gives the following lower expressions, rounded down for display.

| Type | Additional n = 2 credit | New n = 1 trade |
|---|---:|---:|
| Endpoint | $2.1600\cdot10^{-6}$ | $4.2719\cdot10^{-6}$ |
| Middle | $2.8042\cdot10^{-6}$ | $4.3493\cdot10^{-6}$ |

The sum exceeds $1.3585\cdot10^{-5}$. Adding just 0.00001358 to the 0.00011870 of TRIPLES gives the claimed whole-edge result. Adding the compatible 0.00000611 from [RESULT](RESULT.md) gives a total additional saving greater than **0.00013839**, hence **0.00740809** including Gupta's weaker input and the conditional ceiling **0.64948591**.

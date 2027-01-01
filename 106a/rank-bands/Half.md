# Further sharpening for positive excess rank

These estimates are used in the [11/100 proof](Eleven.md). Normalize state counts by |A| and keep word lengths divided by n². Use a>1/3, r=3a−1, a≤1/2, Y, ℓ, y, C, W, F and D as in [Singleton.md](Singleton.md).

## A stronger recursion

Under the same strict time condition one also has
$$
 (1-2(2a-y)_+)_+D \ \ge\
  2\max_{0\le p\le\min(F,1/2,y)} p(y+F-1/2-p).
$$
The upper bound on e(W,Y) is identical. For the lower bound apply WD Theorem 4.1 directly to W and Y instead of applying another kernel average. At F≤1/2 and y≥a≥1/3 this gives zero if y≤1/2−F, then (y+F−1/2)²/2 up to y=1/2+F, then 2F(y−1/2). The optimizing p never exceeds y on this domain.

For iterated removal, replacing y by an upper bound is safe even after dividing the right side by q=min(1,1−4a+2y). For q>0, the derivative of the middle loss with respect to y is X−X²≤1/4 when q<1, where X=(y+F−1/2)/q. On the last piece with q<1 the derivative is 4F(1−2a)/q²≤1/4 since q≥2(1−2a+F). For q=1 on an interval both derivatives are at most 2F≤1. The maps after loss are continuous and nondecreasing. For q=0, a=y=1/2, and a positive F is already impossible. Taking the maximum of the losses from this estimate, (1), and WD (8) preserves monotonicity of the map after subtraction.

## A stronger bound on the next tuple gap

For every image Y at cost ℓ with y<1/2, one has
$$
 D_*\le \ell+g-(1-c^2)(1/2-y)/2,
$$
provided the right hand correction is used with a>1/3, a≤1/2, and g=(1+5c²)/6−(1−c²)r/3 as in [Eleven.md](Eleven.md). To check this, choose any regular h with 0<h<D_*−ℓ. Some tuple gap exceeds h+ℓ. The argument of WD (12) gives e(C,Y)=o(n²) and normalized |C|≥2a−y−o(1)>0. WD Theorem 7.2, last sentence, then forces e(C,W_{m/2}(C))=o(n²). Thus either F=0 or mixing implies F≤1/2−2a+y. This upper bound is nonnegative because y≥a and a≤1/2. It is less than one, so WD Lemma 5.2 gives h≤c²+(1−c²)(1/2−2a+y)/2. Take h up to D_*−ℓ. The same inequality is immediate when D_*≤ℓ. This applies to the actual images before sending the iteration slacks to zero, with y replaced in the limit by any upper bound B_i<1/2.

These improvements require a>1/3. At a=1/3 the half-sized kernel conclusion need not follow. The right side is nonnegative even when a=y=1/2.

## Another correction, valid even at zero excess

Keep the strict time condition but allow any a≤1/2. Apply WD (6) to Y,Y. In bounding e(Y,Y) from above by the maximum internal degree times |Y|, all of C can be discounted, since e(C,Y)=o(n²). Thus
$$
 \big(y-(2a-y)_+\big)D\ge
 \max_{0\le p\le\min(y,F)} p(2y+F-1-p).
$$
No half-sized kernel conclusion is required. This is a stronger version of the P₁ term at all y<2a and can be combined with (1) and the preceding recursion by taking the largest loss.

For 0≤F≤1 and a<y<2a the corrected degree lower bound is zero up to y=(1−F)/2. It equals (y−(1−F)/2)²/(2(y−a)) on the middle piece, and F(y−1/2)/(y−a) on the upper piece beginning at (1+F)/2. On the middle piece its derivative is (1−((1−F)/2−a)²/(y−a)²)/2≤1/2. On the upper piece the derivative is F(1/2−a)/(y−a)²≤1/2 by y−a≥1/2−a+F/2. At y≥2a this is the ordinary WD map. Hence subtraction preserves monotonicity. At y=a a positive numerator is immediately impossible, and if the numerator vanishes the conclusion y_next≤a follows by nesting. One can always use a smaller fixed lower bound on a in the denominator.

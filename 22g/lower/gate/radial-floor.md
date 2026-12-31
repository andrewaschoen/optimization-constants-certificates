# Three-point support and extra crossings

## 1. Three points constrain the enclosing radius

The radius R of the least closed disk enclosing the projected ribbon satisfies
\[
          \boxed{R\le R_L:=\frac{(L^2+1)^{3/2}}{4L^2}} .         \tag{1}
\]
Here it suffices to assume \(L\ge\sqrt3\). Every panel lies in the hull of its rim vertices. By the convex-hull criterion for the minimum disk we need only a diameter pair or three rim points surrounding the center. Put \(D=(L+1/L)/2,\ P=(L-1/L)/2\). A diameter pair gives \(R\le D/2<R_L\) by the intrinsic chord bound.

For three points use their successive **physical rim arclength** gaps \(s_i\), summing to \(2L\). Write \(d_i\) for the projected distance across that gap and \(q_i=\sqrt{(d_i^2-1)_+}\). Nonexpansion on the two developed chords gives \(d_i\le D,\ q_i\le P,\ q_i\le |L-s_i|\). In fact
\[
                           q_1+q_2+q_3\le L .                    \tag{2}
\]
If every gap is at most L sum the last bounds. If \(s_3>L\), use \(q_3\le L-s_1-s_2\) and \(q_i\le d_i\le s_i\) for the others.

Suppose \(R>R_L\). The three half central angles, all at most \(\pi/2\), sum to \(\pi\). These unordered pairs are the same three pairs in either cyclic order. The function \(f(q)=\arcsin(\sqrt{1+q^2}/(2R))\) is increasing convex on \([0,P]\), being a composition of increasing convex functions. Thus
\[
 \pi=\sum_i\arcsin(d_i/(2R))\le\sum_i f(q_i)
                         \le 2f(P)+f(1/L)<\pi ,
\]
a contradiction. The second inequality concentrates (2) into the largest two coordinates up to P, since \(L=2P+1/L\) and \(1/L\le P\). For the strict last inequality, at \(R=R_L\) we have \(D/(2R_L)=L/\sqrt{L^2+1}\), \(\sqrt{1+1/L^2}/(2R_L)=2L/(L^2+1)\). Hence the sum is \(2\arctan L+2\arctan(1/L)=\pi\), and it decreases strictly with R. This proves (1).



## 2. Extra crossings and slab width

Take v to be a common lower bound on the center widths. In each direction at least v levels in the band of depths below one have six or more hits, by [three rays](three-rays.md).

In one unit direction let t be half the variation of the rim, W its projected width, and G the measure of generic levels having both depths below one and just two hits. The basic width is at least one by a ruling parallel to the direction, using Möbius reversal, and below two by diameter. The band of levels of depths below one therefore has length \(2-W\). Pay two hits over the full range, two more in the band away from the good levels, and two further hits on the small-disk interval. Hence
\[
                   t\ \ge\ W+(2-W-G)+v=2-G+v.                   \tag{3}
\]

Suppose that x has good cuts. Then by [perpendicular exclusion](rectangle-tilt.md) there are no good y cuts. Write
\[
       t_x=1+v+u,\qquad t_y=2+\epsilon,\qquad\epsilon\ge v.
\]
By [thin slab §§1–2](../slab/thin-slab.md) there are one- or two-cut slabs with limiting width \(w\le1-G_x\le u\). With only one type of short side the extreme cut leaves depth at most \(1-G_x\) in the limit. With both types use the extreme gap at most \(2-W_x-G_x\le1-G_x\). The same common interval construction works because the depth and endpoint hypotheses on the chosen cuts are unchanged.

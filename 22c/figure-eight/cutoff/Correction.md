# Correction to Proposition 151

[Published version 1.0.0](https://zenodo.org/records/25746537) · 29 December 2026 · supplement, p. 361 · “A return on the inner arc”

In the paragraph beginning “An independent bound”, replace the two sentences beginning with “Put” and ending just before “Consequently” with the following.

Put $\alpha'=\angle cdz'$. By the estimate for $z'\in P$ just below the five-row table in the proof of Proposition 121,

$$
\lambda \ge P_*+q+u\ge P_0+\pi+F(R')+\alpha'+E(W').
$$

Here $F(R')\ge k$ and $W'=|cz'|$. If $\alpha'\ge\pi/2$, then the cosine law gives $W'^2=t^2+R'^2-2tR'\cos\alpha'\ge2$. This yields

$$
\lambda\ge2.299+\pi+k+\pi/2+E(\sqrt 2)
=3.299+\sqrt3+11\pi/12>7.91,
$$

contrary to $\lambda\le7.90$. Hence $\alpha'<\pi/2$. Also $\alpha'\le 7.90-P_0-\pi-k$, which gives $\alpha'<1.074$ when $P_0\ge3$.

---

The published upper bound on $\alpha'$ alone can exceed $\pi/2$ when $P_0<3$. The replacement retains a term already present in the earlier bound. The use of $2.299$ in place of $2.30$ covers downward rounding. The arithmetic follows from $k=\sqrt3-\pi/3$, $E(\sqrt2)=1-\pi/4$, $\sqrt3>1.73205$ and $\pi>3.14159$. The subsequent tests and the stated intervals are unchanged. The correction appears in the Zenodo Notes and the description of [PR 1646](https://github.com/teorth/optimizationproblems/pull/1646).

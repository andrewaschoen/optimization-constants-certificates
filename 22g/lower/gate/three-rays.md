# Three rim crossings on every generic ray

Work with the strict finite Möbius model of [model](model.md), width one, nontrivial core, and disjoint closed projected actual creases. Take a continuous foliation of the panels by straight gates including the actual creases, with linear interpolation of developed shear. Use station s on the rim lift \(A(s+2L)=A(s),\ B(s)=A(s+L),\ Q=B-A\).

**Theorem.** Suppose \(L\le3.377\). Let O be a point whose orthogonal projection to every gate support belongs to the relative interior of that gate. Then **each generic ray from O meets the projected rim at least three times**, counted with multiplicity. In particular the total absolute polar variation of the rim about O is at least \(6\pi\), and every generic full line through O has at least six rim crossings.

The condition on O holds throughout the open intersection of the unit disks centered at the projected rim points. This intersection is nonempty whenever \(L<\sqrt3+\sqrt2\). It is enough to test the finitely many rim vertices for disk membership. The angle-variation conclusion also holds at any O in the gate-foot region lying on a gate support, by a limit from generic centers.

## 1. Center and lift

The gate lengths are at least one. If the endpoints of a segment of length at least one both lie in an open unit disk about O, its perpendicular foot from O is strictly internal, since otherwise its farther endpoint would be at distance at least one. By [Möbius diameter §1](mobius-diameter.md) the rim diameter is at most \(D=(L+1/L)/2\), less than \(\sqrt3\) in the indicated range. The minimum enclosing disk then has radius at most \(D/\sqrt3<1\). For the last assertion its support consists of a diameter pair or of three points enclosing the center, by the convex hull criterion for the minimum disk. In the latter case a central gap is at least \(2\pi/3\) and at most \(\pi\), giving a chord at least \(\sqrt3\) times the radius.

Write \(\theta_s=\arg(-Q_s)\) on a continuous lift. Reflect the projection if necessary, to have
\[
                      \theta_{s+L}=\theta_s+\pi .
\]
Indeed the change is an odd multiple of \(\pi\), of magnitude at most \(2L<3\pi\) by the gate angular speed bound. The foot condition is equivalent to \((A_s-O)\cdot(-Q_s)>0\) and its translate by L. It gives a unique continuous polar lift
\[
           \alpha_s=\arg(A_s-O),\qquad
           |\alpha_s-\theta_s|<\pi/2,\qquad
           \alpha_{s+2L}=\alpha_s+2\pi.                          \tag{1}
\]
Thus the winding number of the true rim around O is one. A generic ray has at least one rim occurrence. Generic here excludes the directions of rim vertices and counts transverse crossings in the parameter, even for repeated projected edges.

For any subinterval with one end an actual crease and duration \(d\le L\), its absolute lifted gate turn obeys
\[
          \frac{c}{2}|\Delta\theta|\le d+2F,\qquad
          c=2\sqrt3/\pi,\qquad F<.0216 .
\]
This is [sharp open span](../angle/sharp-span.md) at the actual ends with at most one extra partial-panel debit F as in [time pairs §2](time-pairs.md). That debit directly bounds lifted turn on the partial panel, since there it is the difference of two arctangents of signed shear. If both endpoints are in one panel only the partial-panel bound is needed. The complementary subinterval has the same estimate. Consequently
\[
    \frac c2 (|\Delta\theta|+|\pi-\Delta\theta|)\le L+4F
                < 2\sqrt3,\qquad
             -\pi/2<\Delta\theta<3\pi/2 .                       \tag{2}
\]

## 2. A unique ray would violate the signed order theorem

Suppose the ray meets the rim just once, at station zero. Rotate the plane and choose the common additive full-turn constant in (1) to have \(\alpha_0=0\). The winding gives
\[
                  0<\alpha_s<2\pi\quad (0<s<2L).                 \tag{3}
\]
Use [signed Möbius order](signed-mobius-order.md) on the open period \((0,L)\), for either height sign and with the indicated A label. It supplies \(0<a<b<L\), either \(A(a)=B(b)\), or \(B(b)\) strictly before \(A(a)\) along an actual crease \(G_k\) directed from \(A(k)\) to \(B(k)\), \(a<k<b\). For either type the positive passage turn of [passage turn proof §§1–4](../passage/three-passages-audit.md) gives \(\theta_b>\theta_a\). Therefore
\[
         \alpha_{b+L}-\alpha_a
           > (\theta_b+\pi)-\theta_a-\pi >0 .                    \tag{4}
\]
An ordinary contact is impossible by (3)–(4). Equivalently the rim subarc continuing through zero has polar advance strictly below \(2\pi\).

First take O off the actual crease supports. To examine the directed alternative put \(u=(A(k)-B(k))/|Q_k|\), of angle \(\theta_k\). Relative to this direction every point of \(G_k\), measured from O, has polar argument in one of the fixed open semicircles \((0,\pi)\) or \((-\pi,0)\) modulo \(2\pi\).

* In the first case the argument increases strictly from \(A(k)\) to \(B(k)\), because the segment goes in direction \(-u\) at positive height in this frame. The foot condition gives the lifted endpoint arguments relative to \(\theta_k\) in \((0,\pi/2)\) and \((\pi/2,\pi)\), respectively, by (1). Thus the gate sweeps precisely the interval from \(\alpha_k\) to \(\alpha_{k+L}\), entirely inside \((0,2\pi)\) by (3). Its marks in directed order would have \(\alpha_{b+L}<\alpha_a\), contradicting (4).
* In the second case write the relative argument as \(-\eta\) with \(0<\eta<\pi\). Along the directed gate \(\eta\) **increases** strictly. At \(A(k)\) and \(B(k)\) it takes values \(\eta_A<\pi/2<\eta_B\). By (1), \(\alpha_k=\theta_k-\eta_A\) and \(\alpha_{k+L}=\theta_k+2\pi-\eta_B\). By (3), \(0<\theta_k<\pi\). Put \(\eta_a,\eta_b\) for the values at \(A(a),B(b)\) respectively. From (1) and (2) on \([a,k]\) and \([k,b]\),
  \[
       -2\pi<\alpha_a-\theta_k<\pi,\qquad
                0<\alpha_{b+L}-\theta_k<3\pi .
  \]
  The only representatives of the negative open semicircle in these ranges give
  \[
        \alpha_a=\theta_k-\eta_a,\qquad
        \alpha_{b+L}=\theta_k+2\pi-\eta_b .
  \]
  Applying (3) again gives \(\eta_a<\theta_k<\eta_b\), whereas the directed mark order gives \(\eta_b<\eta_a\). This is impossible.

This eliminates the unique crossing. The algebraic ray count is one, so the unsigned count must be at least three. The foot condition is open in O by compactness, and the number of crossings of a generic ray is locally constant in its center. A center on an actual crease support follows by a small perturbation. Integrating the multiplicity over all angles gives the claimed polar variation without any strict convexity or generic-position assumption on entire rim edges.

# Independent six-box proof and an optional additional credit

This proof gives β > 0.644851684142759080 from the old 0.644851684142758830 assembly and the Hazenix finite-window residual alone, without using the selection, mesh, or isolation comparisons of [PROOF.md](PROOF.md). Its gain is also disjoint from every event in that note. The relevant upstream facts are specified in [BASE.md](BASE.md).

Use the same standardized endpoints A=(−0.5,0) and B=(0.5,0). In each of the following open boxes require exactly one point. All endpoints are exact decimals.

| point | horizontal interval | vertical interval |
|---|---|---|
| q | (−1.45,−1.07) | (−0.10,−0.01) |
| w | (−1.49,−1.385) | (0.72,0.80) |
| j | (−0.778,−0.68) | (1.07,1.27) |
| p | (0.060,0.136) | (0.868,0.89) |
| d | (−0.60,−0.51) | (0,0.03) |
| e | (0.56,1.30) | (−0.5,0) |

Let U be the union of these six boxes, the lens, the upper Q+ and lower P− crescents, the upper half annulus of radii 1 to 1.105 around A, and the lower half annulus of radii 1 to 1.95 around B, all within Ω. In U outside the six boxes require no points. Points outside U are unrestricted. Call this event B₆.

The chain A,q,w,j,p,B has squared edge lengths bounded above by

    0.9125, 0.9864, 0.9586, 0.9970, 0.9857.

Here the w–j bound is 0.81²+0.55². The boxes q,d lie in Q−,Q+ and p,e lie in P+,P−. Both w and j are outside the two disks. Thus the lens is empty. For the upper half, only d can start from A. Its distance from A is <0.105, so every potential upper neighbor outside A's disk belongs to the specified annulus. The other assigned upper boxes have distances from d above one, using respectively

    0.785²+0.69²,    1.04²,    0.57²+0.838²

as lower bounds on the squared distances to w,j,p. In the lower half only e can start from B. It has distance <0.95 from B and is horizontally separated from q by at least 1.63. The lower annulus therefore rules out any continuation. Free points elsewhere cannot repair either one-sided path.

All four crescents are occupied, excluding every one-empty or two-empty credit. The unique Q+ point has distance at least 0.01 from A. This also excludes the tiny quarter disk in §6 of PROOF.md.

Let V be the product of the six box areas. Since d,e are already in the charged crescents, the union bound gives

    |U| ≤ π + (π/2)(1.105²−1 + 1.95²−1) + 0.0342+0.0084+0.0196+0.001672
        < 8,
    V = 0.000000000009405095825664.

Poisson probabilities give B₆(t)=V t⁶ exp(−|U|t). On 0.49≤t≤1, t⁶ exp(−8t)>1/4000 by checking the two endpoints of this log-concave function. Consequently

    πν[B₆] > 3 · V · (1−0.49) · (1.14−1)/2 · (1/4000)
            > 0.000000000000000250.                                  (B)

The factor (1.14−1)/2 is a lower bound for the density after setting t=x².

**Why the integral can be added directly.** Apply the original positive-mass residual to the event “no path of at most eight edges, or B₆”. The two events are disjoint. Conditional on the window count the new event probability remains a fixed number in [0,1]. At each node this union still implies empty lens and both half failures. It is disjoint from the other crossing events used to reduce the failure estimate at the nodes. Thus H+B₆ obeys exactly the previous node upper bounds. Subtract ν[B₆] after applying the residual once. This step does not require a new quadrature error or a second charge for any realization of B₆.

Applied with Yoo's cases alone, (B) gives the standalone lower bound stated at the top. Applied with all the cases in PROOF.md it gives

    β > 0.644852508451227287543625425 + 0.000000000000000250
      > 0.644852508451227537.

The checks in [boxes.py](boxes.py) use rational squared distances and the elementary estimate exp(1)<68/25, with no spatial search.

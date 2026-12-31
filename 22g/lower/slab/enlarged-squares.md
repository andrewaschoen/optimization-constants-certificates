# Averaging larger squares

**Claim under review.** Under the hypotheses of [the square-grid theorem](squares.md), a folded Möbius strip of width one with nontrivial core satisfies \(L>2.4202\). The proof is independent of a lower bound for the annulus.

Normalize the trimmed width to one. Work first on the planar trimmed strip, before inserting the arbitrarily thin walls of the embedded lift. Write l for the rescaled core length and use the foliation by linear interpolation of the slopes across trapezoids, so each ruling has length at least one and its endpoints move with the same unit tangent direction on each panel. Each boundary edge may follow a shorter or longer path, but their total length is \(2l\).

Use a generic square grid of side \(1/\sqrt2<a<1\). Exclude in particular grid corners on the finite set of actual creases and grid lines through any endpoint of a crease. Count n boundary crossings of all interfaces, and let M be the number of episodes, meaning connected intervals of unoriented ruling labels on which both endpoints lie in a single closed square. A simultaneous interface event at the two endpoints is avoided for almost every grid. For nonparallel interfaces this follows by the two independent coordinates of translation. For parallel interfaces it suffices to exclude angles where the projected ruling component is constantly an integral multiple of a on some panel. Otherwise this event occurs at finitely many labels and a generic translation excludes it. All crossing events have nonzero edge speeds and are transverse after trimming. The closed intervals of episodes are therefore separated, and both endpoints are strictly inside their cell on the open episode.

## Count with no episode

When \(M=0\), the spare distance from a pair of endpoints to any single closed square is uniformly positive by compactness, since the strip meets only finitely many nearby cells. Inserting walls of sufficiently small offsets preserves the absence of whole rulings, the number of boundary crossings, and their order. The same conclusion holds with a strict lift. We claim that \(n\ge8\).

The only modification of [the square-grid proof](squares.md) concerns the selection of its three connecting rulings in the case \(n=6\). The three neighbors are distinct. Two of the three switches necessarily involve adjacent sides of the central cell. In either of these two switches there is still an actual crease.

Indeed suppose instead that the switch were in one flat panel. Put the square at \([0,a]^2\), with one boundary point leaving through the left side and the opposite boundary point entering through the top side later in the switch's direction of traversal. The same unit vector \(e\) is the direction of motion of these endpoints, so \(e_x,e_y<0\). If the two events occur at \(X=(0,s)\), \(Y=(t,a)\), then the distance between the two parallel lines of the boundary edges is
\[
 |\det(e,Y-X)|=|e_x(a-s)-e_y t|\le a<1,
\]
which is impossible. Rotation and reflection cover every adjacent pair. An inserted wall cannot contain a grid crossing because its endpoints are all in their original cells. If a switch contains a wall, it contains the whole wall and the middle ruling may be used.

Select these two actual creases and any interior ruling in the third switch. The resulting section has the same three independent prism isotopies as before. The two crease connectors are disjoint in projection. The third straight connector meets each in at most one transverse crossing, hence a generic diagram has at most two crossings. For collinear contacts one may take a small straight perturbation of the third connector, moving its endpoints on the faces of the prisms and adjusting the incident caps. All switches have their chosen endpoints strictly interior to their assigned cells, so this is possible even if the original end meets a grid corner on leaving that cell. Alternatively choose the third connector to avoid the finitely many grid corners in the first place. If there is an isolated contact or overlap in projection, the arcs remain disjoint in space by the lift, and a sufficiently small perturbation is an isotopy. Any knot with a diagram of at most two crossings is trivial. For instance one crossing is removable, and with two crossings there must be neighboring equal labels in the Gauss word by parity, again allowing removal. This contradiction proves the count.

## Count with an episode

A whole period cannot be a single episode. Both components of the difference vector between the two endpoints are nonzero while they remain in one square, since the other component has magnitude at most \(a<1\). They cannot reverse signs as required by Möbius exchange.

If \(M>0\), choose a starting ruling interior to an episode in a cell H. Each of the two continuously tracked endpoints returns to H after one period. If \(n=2\), one endpoint stays in H while the other makes a single excursion into a neighboring cell and returns through the same face. During the whole episode from return to the next exit the roles swap. At the beginning and end of that episode it is thus opposite tracked endpoints which lie on the same face. Their signed coordinate difference normal to this face changes sign, impossible as above. The crossing count is even by checkerboard coloring, so \(n\ge4\).

We have shown in all cases that
\[
                     n+4M\ \ge\ 8.
\]

# A proposed lower bound of 3.36 for knotted folded Möbius ribbons

Andrew Adams Schoen · 31 December 2026 · AI-assisted, pending independent review

**Claim.** Under the disjoint projected fold and (L1)–(L3) conditions of [problem 22g](https://github.com/teorth/optimizationproblems/blob/7ae97081fe22dddf0032de7b07a399c08e6e44ae/constants/22g.md), every finite folded ribbon of Möbius type whose core is a nontrivial knot has length divided by full width at least \(84/25=3.36\). No knot type, symmetry or fold count is prescribed. This branch alone leaves the [proposed uniform lower bound](../lower/README.md) at 3.35.

Read [the proof](Mobius.md) with the preceding proof in the adjacent lower directory. The new argument charges half the entire vertical variation in the diameter calculation. It then keeps the same supporting contact when bounding two of the distances to a fourth rim point. Separating the ranges of the two long sides allows nonsymmetric lists of disk centers, and ultimately a joint bound on the widths in every two perpendicular directions. The two-wall case uses the altitude of the triangle of contacts.

## Replay

From this directory, with Python 3.10 or later and the standard library, run the following commands. The programs require assertions enabled.

```sh
shasum -a 256 -c SHA256SUMS
python3 -IB replay.py
```

[Recorded output](mobius.txt) gives 20,269 integer subdivision nodes and 483 Decimal nodes in the diameter calculations. The rectangle test checks 384 proposed centers in 32 cases with 202,220 nodes. The vertical-section check visits 47,012 nodes. The two angular meshes have different parameterizations. Both certify the claimed .384 lower bound on the sum of clipped widths with slack. The negative controls check a truncated subdivision, an excessive lower width, a disk center too far off axis and an empty list of centers. A failed assertion or an interrupted run is inconclusive.

## Credits and limitations

Andrew Adams Schoen directed this work and authorized submission. OpenAI Codex developed these refinements and ran both implementations. The earlier proof, including contributions from Grok Bot, is credited in [the preceding guide](../lower/README.md). The programs share the mathematical reductions and rational inputs. They check the finite inequalities, and the geometric and topological arguments still need independent review. No formal verification or human referee report is claimed.

The new notes and software are supplied under the [Apache License 2.0](LICENSE). Earlier sources retain their existing terms.

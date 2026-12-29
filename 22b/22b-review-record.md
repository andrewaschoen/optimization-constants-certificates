# 22b review and verification record

**29 December 2026 · Follow-up to revision 3**

[Manuscript](22b-beyond-the-slab.pdf) · [Reproduction instructions](README.md) · [Earlier submission](https://github.com/teorth/optimizationproblems/pull/1642)

## Publication status

Tao’s project merged pull request 1642 on 29 December 2026 at 08:55:37 UTC in [commit 8d3e1d2](https://github.com/teorth/optimizationproblems/commit/8d3e1d283d8a90d5e6c58e711ef3fbd1c262912c). The [22b entry](https://github.com/teorth/optimizationproblems/blob/main/constants/22b.md) marks the earlier 1.81846 and 6.961982326570 estimates as unverified. The new proposed 1.82106 and 6.961950375776 estimates and the global argument are local research only.

## What the reviewers examined

I sent targeted mathematical arguments to the four services. The interactions were iterative and covered different stages of the proof. All are AI critiques. None constitutes a referee report on the final text.

| Reviewer | Main challenge | Revision |
|---|---|---|
| Gemini | Separated components could collide during local isotopies. Interleaved endpoints might reverse the required crossings. | Sections 6.1–6.2 separate the physical height layers first, then use a common cyclic order and put physically higher layers lower on the page. Gemini found these changes addressed both objections. |
| Grok | The optimized visit values cannot bound the physical oscillations inside a passage. | Section 4 uses those values only to count steps of a directed path. Every jump descends in physical height. Sections 4–5 separately bound tall passages. Grok reviewed the corrected argument and the independent auxiliary grids. |
| Claude Opus 5.5 Max via Perplexity | The shear must use original height. Conditioning on a cyclic passage can bias grid counts. Small height thresholds and dyadic rounding need explicit treatment. | Sections 5–9 specify the original coordinates, fix the collars, separate the auxiliary and drawing shifts and round the root scale. Opus checked the quantitative argument. Opus 5.6 was unavailable in the model selector. |
| Claude Fable 5.2 Max via Perplexity | The shear must stay affine on the occupied region. The early slab-free sketch lacked a full account of chord radius, boundary tracks, gluing and localization. | Sections 2, 6–8 supply a radius argument, identify the seam by a disk isotopy, glue adjacent ports directly and use the original unit tile for locality. Fable reviewed an earlier version. The final expanded drawing proof still needs independent checking. |

## Verification priorities

1. Check the relative tangle isotopies in Sections 6–8, especially where a child drawing is transported into its parent and all port ends are fixed. Verify that each change preserves the knot and uses only the charged number of bends.
2. Check that the occurrence of a passage in a directed cycle persists when its square is enlarged. The independent shift estimate relies on this inclusion for entire source intervals.
3. Check the new numerical arguments separately. The reviewers above were asked to examine the global proof. They did not independently certify the final angular calculation or the new Fourier construction. Both local arithmetic checks passed. The included revision 3 is needed for the lower-bound reduction.

## Remaining gap

The proposed projection theorem bounds the number of selected alternating visits up to an unspecified factor. A selected subsequence need not itself give a plane knot diagram. Even the weighted optimum misses a positive amount of variation per period on the analytic examples of Section 10. The new competitor improves on the earlier fixed shape, leaving optimality among all shapes and knot families unresolved. There is no claim of equality in problem 22b.

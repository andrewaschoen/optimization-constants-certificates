# Local exchanges for random planar Steiner trees

Andrew Adams Schoen · 31 December 2026 · AI-assisted, unrefereed

**Latest estimates.** [Distant arrivals and twelve witnesses](TWELVE.md) gives **0.649389626** with the stronger input from Gupta’s second program or **0.649482626** with the saving supported by both programs. Both remain conditional on earlier computations. See [the transfer note](TRANSFER.md) for these inputs. To verify the new arithmetic use check_twelve.py and audit_twelve.py with the flags below.

**Earlier estimates.** [Up to seven witnesses](SEVEN.md) gives **0.649392128** conditional on Gupta’s second program, or **0.649485128** with the saving supported by both programs. See the [transfer note](TRANSFER.md) for the inputs. Run check_seven.py and audit_seven.py with the same flags as below. This version also corrects a floating-point division in the original check_triples.py. The separate rational audit and corrected check both support the original estimate.

## Earlier four-witness calculation

The [main proof](PROOF.md) proposes **0.64948591** as an upper bound for the random Euclidean Steiner tree constant [112a](https://teorth.github.io/optimizationproblems/constants/112a.html). It compares a new rule to the actual saving of M. Gupta's dominant-corner rule on the same point set. At unit intensity the expected additional saving per unit area is greater than 0.00013839.

## Accounting for the gain

| Disjoint contributions | Lower estimate |
|---|---:|
| [Three-point components and exits](TRIPLES.md) | 0.00011870 |
| [Additional acute sectors](ACUTE.md) | 0.00001358 |
| [Two mutual pairs](RESULT.md) | 0.00000601 |
| [Four-point paths, two outer-longest cases](PATH.md) | 0.00000010 |
| Total | 0.00013839 |

The first two rows alone give 0.64949202. The full comparison gives 0.656894 − 0.0072697 − 0.00013839 = 0.64948591. Both endpoints are conditional on the earlier numerical estimates by Coleman and Gupta. See [the sources and assumptions](SOURCES.md). The five-point examples supply separate illustrations and contribute nothing to the table. The individual notes include intermediate bounds with fewer terms. Only the rows above enter the earlier sum.

## Verification

Use Python 3.11 or newer with assertions enabled. The checks require only the standard library. From this directory run

```sh
set -e
python3 -IB check_star.py
python3 -IB check_five.py
python3 -IB check_bridge.py
python3 -IB check_center.py
python3 -IB check_triples.py
python3 -IB check_acute.py
python3 -IB check_final.py
python3 -IB check_path.py
python3 -IB audit_triples.py
python3 -IB audit_acute.py
python3 -IB crosscheck.py
```

The programs check the scalar inequalities. The written argument supplies the geometry, resolves reciprocal claims and establishes compatibility of the replacements. The [audit](AUDIT.md) explains several potential pitfalls and the independent arithmetic formulas.

Andrew Adams Schoen directed the research and authorized submission. OpenAI Codex developed the proofs and programs, reviewed the ownership, angle and integration arguments in separate passes and ran the checks. An earlier Gemini discussion concerned matching compatible corners. No numerical credit is taken from that suggestion. The earlier large computations remain cited inputs. No human verification or formal proof of the new argument is claimed.

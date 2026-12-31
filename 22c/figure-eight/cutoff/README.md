# Lower bound for a figure-eight of tube diameter one

Use this packet with the supplement to [version 1.0.0](https://doi.org/10.5281/zenodo.25746537), including its correction in the public Notes and in Correction.md. The change is in the tests that depend on the budget in S160, S161 and S162. The earlier certificates in Figure-Eight-Verification.zip are still needed for the full proof.

From this directory, with Python 3.10 or later and clang++ supporting C++20, run

    sh replay.sh

The script runs serially, compiles with signed overflow traps, writes one log per test to replay-output and returns nonzero on failure. Compare the successful box counts with the manuscript. The script requires ordinary integer arithmetic and assertions enabled. The Python programs use a grid of step 2⁻⁴². The three C++20 checks use step 2⁻³¹ and the final transverse cut uses a grid of step 2⁻²⁴.

## Changes from the earlier files

The files originate in general/ of the verification archive. The radial table still tests the same eight additional entries. The endpoint assertions use 7.822. The common and post checks use upper bounds 7.822 and 3.911. The position check for the first hit uses the exact budget 782200/100000 and its half, rounded upwards on the fixed point grid. In locations.py the argument to cap for a table value B is the upward rounding of (782200−100B)/100000, since B is stored in thousandths. Ecap uses fifteen bisections. The angular search in shrink uses fourteen when the width of the r interval is below the downward rounding of .002, and six otherwise. No accepted box depends on the plotting values printed in decimal.

The second-hit Python tests change upper budgets only. For example, the three fixed lower bounds at 3.91 remain fixed. The C++ programs use LIMIT=7822 or BUDGET=78220 as appropriate. The C++ static assertion in pre782.cpp is widened for this value. See the proof of the new lemma for the analytical margins.

## What the logs establish

The first run used the original subdivision in post782.py and obtained one unresolved box. Its other tests passed. The separate locations.py checks that box first and then the entire original four-dimensional domain. The replay script divides the earlier post782.py program into the other two checks and this replacement check. Neither the first box alone nor an empty result counts as a pass. In evidence/ the successful components are retained together with the original unresolved diagnostic in the first log. All raw inputs and logs remain in the research workspace. The proof is a computational argument subject to review.

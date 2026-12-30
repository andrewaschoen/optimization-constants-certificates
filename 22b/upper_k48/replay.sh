#!/bin/sh
# Replay for C_22b <= 7838413089272593/2^50 < 6.961909350587 (48 Fourier modes, twist 387/25).
# The verifier reads the candidate from standard input, so feed_k48.py converts the JSON file.
set -eu
cd "$(dirname "$0")"
echo "=== Compiling C++20 verifier ==="
clang++ -O3 -std=c++20 verify_cand_k48.cpp -o verify_cand_k48
echo "=== Positive verification ==="
python3 -IB feed_k48.py best_k48_387_25.json | tee positive.log
grep -q "PASS_VERIFIED" positive.log
grep -q "rc= 0" positive.log
echo "=== Negative control: R_num - 100000 (must fail) ==="
python3 -c 'import json; d = json.load(open("best_k48_387_25.json")); d["R_num"] -= 100000; json.dump(d, open("neg_control_R_minus_100000.json", "w"))'
python3 -IB feed_k48.py neg_control_R_minus_100000.json | tee negative.log
if grep -q "PASS_VERIFIED" negative.log; then echo "NEGATIVE CONTROL FAILED TO REJECT"; exit 1; fi
grep -q "FAIL" negative.log
echo "NEGATIVE CONTROL REJECTED AS EXPECTED"
echo "ALL 22b MAXK=48 POSITIVE + NEGATIVE CHECKS PASSED"

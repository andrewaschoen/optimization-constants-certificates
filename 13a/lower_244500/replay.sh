#!/bin/sh
# Replay for C_13a > 0.244500. Needs the 13a data directory of the certificate repository
# (13a/verifier, which holds grid, p5, points, *.paths and cert/<root>.zst).
# Usage: sh replay.sh [DATA_DIR]      (default: ../../verifier)
# Requires a C++20 compiler and Python 3.14+ (compression.zstd). Run Python without -O.
set -eu
# Checker parameters (run_w1_loop.py arguments: THRESHOLD jobs SECONDS13 LIMIT EFFORT SPAN):
#   negative control: 300000 1 120 50000 10 128
#   positive replay:  244500 1 1800 50000 10 128
# SECONDS13 is a CPU-time budget (the checker compares clock() against SECONDS13).
cd "$(dirname "$0")"
DATA_DIR="${1:-../../verifier}"
DATA_DIR="$(cd "$DATA_DIR" && pwd)"
sh build.sh check_bin
HERE="$(pwd)"
run_w1() {  # threshold seconds
  (cd "$DATA_DIR" && python3 -u -B "$HERE/run_w1_loop.py" "$1" 1 "$2" 50000 10 128)
}
echo "=== Negative control: W1 at the impossible threshold T=300000 (must NOT pass) ==="
run_w1 300000 120 > neg_control.log 2>&1 || true
cat neg_control.log
# The control counts as rejected only if the checker actually ran W1 and reported a failure.
if grep -q "1/1 PASSED" neg_control.log || ! grep -q "\[T=300000\] W1 *FAIL" neg_control.log; then echo "NEGATIVE CONTROL DID NOT REJECT AS EXPECTED"; exit 1; fi
echo "NEGATIVE CONTROL REJECTED AS EXPECTED"
echo "=== Positive replay: W1 at T=244500 (about 6 minutes on one core) ==="
run_w1 244500 1800 | tee w1_244500_replay.log
grep -q "1/1 PASSED" w1_244500_replay.log
echo "W1 PASSED AT 244500"
echo "The other 110 roots are recorded as PASS at 244550 in receipts/ (see roots_244500.md)."

#!/bin/sh
# One-command replay for C_22f >= 103/50 = 2.060.
set -eu
cd "$(dirname "$0")"
JOBS="${JOBS:-2}"
STAGGER="${STAGGER:-30}"
echo "=== SHA256SUMS ==="
shasum -a 256 -c SHA256SUMS > /dev/null
echo "checksums OK"
echo "=== Full 128-root cover at 2060 (--split-hard 8, jobs=$JOBS, stagger=$STAGGER) ==="
nice -n 19 python3 replay.py 2060 --jobs "$JOBS" --stagger "$STAGGER" --split-hard 8 | tee replay-run.log
grep -q "^ALL ROOTS: 128/128 CLEAR," replay-run.log
echo "=== Targeted neighborhoods and negative controls ==="
nice -n 19 sh replay-bottlenecks.sh --neighborhoods | tee bottlenecks-neighborhoods-run.log
grep -q "PASS: both endpoint exclusions failed and returned status 1" bottlenecks-neighborhoods-run.log
echo "=== Logged parents and negative controls ==="
nice -n 19 sh replay-bottlenecks.sh --parents | tee bottlenecks-parents-run.log
grep -q "PASS: both endpoint exclusions failed and returned status 1" bottlenecks-parents-run.log
echo "ALL 22f 2.060 CHECKS PASSED"

#!/bin/sh
# One-command replay for C_22f >= 411/200 = 2.055.
set -eu
cd "$(dirname "$0")"
echo "=== SHA256SUMS ==="
shasum -a 256 -c SHA256SUMS > /dev/null
echo "checksums OK"
echo "=== Full 128-root cover at 2055 ==="
nice -n 19 python3 replay.py 2055 --jobs 2 | tee replay-run.log
grep -q "^COMPLETE COVER: 128/128 CLEAR" replay-run.log
echo "=== Pocket checks and negative control ==="
nice -n 19 sh replay-pockets.sh | tee pockets-run.log
grep -q "PASS: the intentionally invalid clearance claim exited 1" pockets-run.log
test "$(grep -c ': CLEAR$' pockets-run.log)" -eq 8
echo "ALL 22f 2.055 CHECKS PASSED"

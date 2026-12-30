#!/bin/sh
# Replay for C_13a > 0.244550 = 4891/20000.
# Checks the W1 root at 244550 with the original checker (13a/verifier sources) plus the single
# search-order line "if(depth>=17)k=int(v.size());" in adaptive.h (see depth17.patch).
# Data: ../verifier (grid, p5, points, jobs, xp.h, cert/W1.zst). Override: sh replay.sh [DATA_DIR]
# Needs a C++20 compiler and Python 3.14+ (compression.zstd). Run Python without -O.
# Defaults of the checker: EFFORT=4, SPAN=96, LIMIT=1500. SECONDS13=1800 is a CPU-time budget.
# About 6-8 minutes on one core with UBSan, plus about 8 minutes for the 244600 negative control.
set -eu
cd "$(dirname "$0")"
HERE="$(pwd)"
DATA_DIR="${1:-../verifier}"
DATA_DIR="$(cd "$DATA_DIR" && pwd)"
shasum -a 256 -c SHA256SUMS > /dev/null
echo "SHA256SUMS OK"
sh build.sh check_ubsan ubsan
sh build.sh check_noubsan noubsan
WORK="$(mktemp -d "${TMPDIR:-/tmp}/13a-w1-244550.XXXXXX")"
cd "$WORK"
for f in grid jobs p5 points xp.h prepare.py; do cp -p "$DATA_DIR/$f" .; done
cp -p "$DATA_DIR/cert/W1.zst" .
test "$(shasum -a 256 W1.zst | cut -d' ' -f1)" = 31a4040b464e44317edb7219990bb58c56813466a8334ef618c5dd258ed3e496
python3 -B prepare.py W1 > prepare.log
test "$(shasum -a 256 tree | cut -d' ' -f1)" = a47d3dc752852e2c114be53205d1a041a80a341d4d48ef34a1cadababf096288
test "$(wc -l < challenges | tr -d ' ')" = 79
echo "W1 tree and 79-path list prepared in $WORK"
run() { # binary threshold
  SECONDS13=1800 nice -n 19 "$HERE/src/$1" 14 -1428 0 2 1 2 1 "$2" < tree > "$1_$2.out" 2> "$1_$2.err" && rc=0 || rc=$?
  echo "rc=$rc"
}
accepted() { # binary threshold
  [ "$rc" = 0 ] && [ ! -s "$1_$2.err" ] && grep -q '^INDEPENDENT ADAPTIVE ACCEPTED '"$2"'/1000000$' "$1_$2.out" \
    && grep -q '^PASS 386912 leaves ' "$1_$2.out" && grep -q ' base 386912 pending 256019 open 0 ' "$1_$2.out" \
    && ! grep -q '^OPEN ' "$1_$2.out"
}
echo "=== Negative control: W1 at T=244600 (must NOT be accepted) ==="
run check_ubsan 244600 || true
tail -n 3 check_ubsan_244600.out; cat check_ubsan_244600.err
if accepted check_ubsan 244600; then echo "NEGATIVE CONTROL WAS ACCEPTED"; exit 1; fi
grep -q ' base 386912 .* open [1-9]' check_ubsan_244600.out || { echo "NEGATIVE CONTROL DID NOT RUN TO COMPLETION"; exit 1; }
echo "NEGATIVE CONTROL REJECTED AS EXPECTED"
for b in check_ubsan check_noubsan; do
  echo "=== Positive replay: W1 at T=244550 ($b) ==="
  run $b 244550 || true
  tail -n 3 "$b"_244550.out; cat "$b"_244550.err
  accepted $b 244550 || { echo "W1 NOT ACCEPTED AT 244550 ($b)"; exit 1; }
  echo "W1 PASSED AT 244550 ($b)"
done
echo "Logs are in $WORK"
echo "The other 110 roots are the receipts pinned at 8438e33, copied in receipts_110/."

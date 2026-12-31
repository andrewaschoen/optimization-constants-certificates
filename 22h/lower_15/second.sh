#!/bin/sh
set -eu
# Additional ten-vertex covers with integer rotations and overflow trapping.
out=$(mktemp -d ./replay.XXXXXXXX)
trap 'rm -f "$out/high" "$out/low"; rmdir "$out"' EXIT
for band in high low; do
    "${CXX:-clang++}" -std=c++17 -O2 -ftrapv "ten/$band.cpp" -o "$out/$band"
    "$out/$band"
done
echo 'Both C++ checks passed'

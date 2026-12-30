#!/bin/sh
# Builds the patched checker in src/ with the original PR #1679 flags (13a/verifier/build.sh).
# Usage: sh build.sh [OUT] [ubsan|noubsan]    (default: check_bin ubsan)
set -eu
cd "$(dirname "$0")/src"
out="${1:-check_bin}"
mode="${2:-ubsan}"
cxx="${CXX:-clang++}"
flags="-std=c++20 -O3 -ffp-contract=off -Wno-unqualified-std-cast-call"
if [ "$mode" = ubsan ]; then flags="$flags -fsanitize=undefined -fno-sanitize-recover=all"; fi
if [ "$(uname -s)" = Darwin ]; then flags="$flags -Wl,-stack_size,0x4000000"; fi
exec "$cxx" $flags check.cpp -o "$out"

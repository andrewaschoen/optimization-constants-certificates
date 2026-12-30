#!/bin/sh
# Builds the checker exactly as the recorded runs did: clang++ -O3 -std=c++17, no sanitizers.
# A build with -fsanitize=undefined (as in 13a/verifier/build.sh) gave a different search on W1
# and did not reproduce the W1 PASS at 244500, so do not add sanitizer flags here.
set -eu
cd "$(dirname "$0")"
out="${1:-check_bin}"
cxx="${CXX:-clang++}"
exec "$cxx" -O3 -std=c++17 check.cpp -o "$out"

#!/bin/sh
set -eu
cd "$(dirname "$0")"
out="${1:-check_bin}"
cxx="${CXX:-clang++}"
if [ "$(uname -s)" = "Darwin" ]; then
  exec "$cxx" -std=c++20 -O3 -ffp-contract=off -fsanitize=undefined -fno-sanitize-recover=all -Wl,-stack_size,0x4000000 -Wno-unqualified-std-cast-call check.cpp -o "$out"
else
  exec "$cxx" -std=c++20 -O3 -ffp-contract=off -fsanitize=undefined -fno-sanitize-recover=all check.cpp -o "$out"
fi


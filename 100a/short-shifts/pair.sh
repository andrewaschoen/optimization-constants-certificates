#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp/complex" "$tmp/real" "$tmp/input.json"; rmdir "$tmp"' EXIT
src=${1:-"$tmp/input.json"}
if [ "$#" = 0 ]; then
  curl -fsSL https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4/certificate.json -o "$src"
fi
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra phase.cpp -o "$tmp/complex"
"${PYTHON:-python3}" -B phase.py "$tmp/complex" "$src" 3960 1003960 8 16
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra second.cpp -o "$tmp/real"
"${PYTHON:-python3}" -B second.py "$tmp/real" "$src" 3960 1003960 5 20
if [ "$#" -gt 1 ]; then
  shift
  "${PYTHON:-python3}" -B clear.py "$@"
  "${PYTHON:-python3}" -B stress.py "$tmp/complex" "$tmp/real" "$@"
fi

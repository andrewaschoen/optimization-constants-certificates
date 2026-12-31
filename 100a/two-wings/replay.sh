#!/bin/sh
# Run from this folder with a C++17 compiler and Python >=3.10 with python-flint.
set -eu
tmp=$(mktemp -d)
trap 'rm -f "$tmp/table" "$tmp/certificate.json"; rmdir "$tmp"' EXIT
data=${1:-"$tmp/certificate.json"}
if [ "$#" = 0 ]; then
  curl -fsSL https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_100a_ub_v4/certificate.json -o "$data"
fi
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra -pedantic check.cpp -o "$tmp/table"
"${PYTHON:-python3}" -B check.py "$tmp/table" "$data"
"${PYTHON:-python3}" -B controls.py "$tmp/table" "$data"
"${PYTHON:-python3}" -B radial.py "$data"

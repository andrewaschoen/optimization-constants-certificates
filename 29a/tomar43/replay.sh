#!/bin/sh
set -eu
cd "$(dirname "$0")"
p="${PYTHON:-python3}"
out=$(mktemp -d "${TMPDIR:-/tmp}/tomar-replay.XXXXXXXX")
trap 'rm -rf "$out"' EXIT
export MINI_RESULTS_DIR="$out"
cp inputs.py features.py parse.py pd.py zon.py quad.cpp sos.py residual.py controls.py "$out/"
cd "$out"
"$p" -IBu inputs.py "$@"
"$p" -IBu features.py
"$p" -Bu pd.py
"$p" -Bu zon.py
c++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all quad.cpp -o quad
"$p" -Bu sos.py ./quad
"$p" -IBu residual.py
"$p" -Bu controls.py
echo 'PASS five-dimensional upper bound 43 using the rounded certificate'

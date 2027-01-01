#!/bin/sh
# Run in this directory with the pinned certificate as the sole parameter.
set -eu
test "$#" = 1
src="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/real" "$tmp/phase"; rmdir "$tmp"' EXIT
py=${PYTHON:-python3}
(cd ../further && sh replay.sh "$src")
(cd ../short-shifts && sh pair.sh "$src") > "$tmp/phase"
cat "$tmp/phase"
grep -F 'lowest finite (4088, 4104, -13187485233, 1030) tail lower -3488947326' "$tmp/phase"
"${CXX:-c++}" -std=c++17 -O3 ../short-shifts/second.cpp -o "$tmp/real"
"$py" -B ceiling.py "$tmp/real" "$src"
"$py" -B band.py "$src"
"$py" -B cubic.py "$src"
cap=$("$py" -B -c 'import json; print(sum(json.load(open("../further/claim.json"))["maxima"]))')
"$py" -B heat.py "$src" "$cap"
"$py" -B tangent_audit.py "$cap"

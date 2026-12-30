#!/bin/sh
set -eu
cd "$(dirname "$0")"
build=$(mktemp -d ./pocket-replay.XXXXXXXX)
nice -n 19 clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall \
    -Werror=return-type pockets.cpp -o "$build/pockets"
nice -n 19 "$build/pockets"
rc=0
nice -n 19 "$build/pockets" --negative || rc=$?
if [ "$rc" -ne 1 ]; then
    printf 'Negative control should exit 1; got %s\n' "$rc" >&2
    exit 1
fi
printf 'PASS: the intentionally invalid clearance claim exited 1\n'

#!/bin/sh
set -eu
case "${1:-}" in
    ''|--neighborhoods|--parents) ;;
    *) exit 2 ;;
esac
cd "$(dirname "$0")"
build=$(mktemp -d ./bottleneck-replay.XXXXXXXX)
printf 'Build directory %s\n' "$build"
nice -n 19 clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall \
    -Werror=return-type bottlenecks.cpp -o "$build/bottlenecks"
nice -n 19 "$build/bottlenecks"
result=0
nice -n 19 "$build/bottlenecks" --negative || result=$?
if [ "$result" -ne 1 ]; then
    printf 'Negative control should exit 1, got %s\n' "$result" >&2
    exit 1
fi
printf 'PASS: both endpoint exclusions failed and returned status 1\n'
if [ "$#" -gt 0 ]; then
    nice -n 19 "$build/bottlenecks" "$1"
fi

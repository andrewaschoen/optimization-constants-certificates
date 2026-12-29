set -eu
export CLANG_MODULE_CACHE_PATH="$TMPDIR/clang"
ulimit -t 1150
/usr/bin/clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -Wall -Werror=return-type main.cpp -o "$TMPDIR/test"
"$TMPDIR/test" 2050 85000
"$TMPDIR/test" 2055 90000
"$TMPDIR/test" 2060 60000
"$TMPDIR/test" 2070 40000
"$TMPDIR/test" 2100 18000
"$TMPDIR/test" 2050 tree 128 0 128 340000 29

set -eu
p="$1"
r="$2"
file="$p.txt"
shasum -a 256 "$file" *.cpp signs.py
python3 -IB signs.py "$file"
sed '/#include <omp.h>/d; /#pragma omp/d' bernstein_oracle.cpp >serial.hpp
clang++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG -fsanitize=undefined -fno-sanitize-recover=all check.cpp -o "$TMPDIR/check"
clang++ -O3 -std=c++17 -w replay.cpp -o "$TMPDIR/replay"
"$TMPDIR/check" "$file"
"$TMPDIR/replay" "$file"
for control in '1s/52442970/524429/' '1s/8191/8000/' "1s/$r/80600000/" '3d' '2p' '2s/^[^ ]*/0000000000/' '2s/ [^ ]* / 2000000000 /' '2,$s/ .*/ 0 0 0/' '2,$s/ -\{0,1\}[0-9][0-9]* \(-\{0,1\}[0-9][0-9]*\) / 0 \1 /'; do
    sed "$control" "$file" > "$TMPDIR/control.txt"
    echo "negative test $control"
    code=0
    "$TMPDIR/check" "$TMPDIR/control.txt" >"$TMPDIR/reject.log" 2>&1 || code=$?
    test "$code" -eq 1
    grep 'failed check' "$TMPDIR/reject.log" | sed 's|FAIL .*/control.txt |FAIL control.txt |'
done
echo "All controls passed"

set -eu
p="$1"
r="$2"
file="$p.txt"
shasum -a 256 "$file" *.cpp outer.py branch.py direct.py spots.py
python3 -IB outer.py "$file"
python3 -IB direct.py "$p:$r"
sed '/#include <omp.h>/d; /#pragma omp/d' bernstein_oracle.cpp >serial.hpp
clang++ -O3 -std=c++17 -Wall -Wextra -Werror -DNDEBUG -fsanitize=undefined -fno-sanitize-recover=all check.cpp -o "$TMPDIR/check"
clang++ -O3 -std=c++17 -w replay.cpp -o "$TMPDIR/replay"
"$TMPDIR/check" "$file" > "$TMPDIR/log"
cat "$TMPDIR/log"
"$TMPDIR/replay" "$file"
read -r w0 v0 w1 v1 < <(awk '$1=="0"{a=$4" "$3} $1=="18"{print a,$4,$3}' "$TMPDIR/log")
python3 -IB spots.py "$file" "$w0" "$v0" "$w1" "$v1"
for control in "1s/$p/524429/" '1s/2875/10000/' "1s/$r/80500000/" '3d' '2p' '2s/^[^ ]*/0000000000/' '2s/ [^ ]* / 2000000000 /' '2,$s/ .*/ 0 0 0/' '2,$s/ -\{0,1\}[0-9][0-9]* \(-\{0,1\}[0-9][0-9]*\) / 0 \1 /'; do
    sed "$control" "$file" > "$TMPDIR/control.txt"
    echo "negative test $control"
    code=0
    "$TMPDIR/check" "$TMPDIR/control.txt" >"$TMPDIR/reject.log" 2>&1 || code=$?
    test "$code" -eq 1
    grep 'failed check' "$TMPDIR/reject.log" | sed 's|FAIL .*/control.txt |FAIL control.txt |'
done
sed '1s/2875/3000/' "$file" > "$TMPDIR/control.txt"
sed 's/eta==2875/eta==3000/' outer.py > outer_negative.py
if python3 -IB outer_negative.py "$TMPDIR/control.txt" > "$TMPDIR/reject.log" 2>&1; then exit 1; fi
grep -q 'ValueError:' "$TMPDIR/reject.log"
echo "All controls passed"

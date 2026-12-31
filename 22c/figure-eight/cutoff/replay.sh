#!/bin/sh
set -eu
d="${MINI_RESULTS_DIR:-$PWD/replay-output}"
mkdir -p "$d"
tmp="$(mktemp -d "${TMPDIR:-/tmp}"/comparison.XXXXXXXX)"
status=0
check_part() {
  name=$1
  shift
  if "$@" >"$d/$name.log" 2>&1;then
      printf 'Completed %s\n' "$name"
  else
      printf 'Failed %s\n' "$name"
      status=1
  fi
  tail -6 "$d/$name.log"
}
for p in rt782 post782 s782; do
  check_part "$p" python3 -BESs -u "$p.py"
done
check_part locations python3 -BESs -u locations.py 782200
for p in pre782 pb782 inside782; do
  clang++ -pipe -fno-modules -O3 -std=c++20 -DLIMIT=7822 -ftrapv "$p.cpp" -o "$tmp/$p"
  if [ "$p" = pb782 ];then
    check_part pb-out "$tmp/$p" out
    check_part pb-in  "$tmp/$p" in
  else
    check_part "$p" "$tmp/$p"
  fi
done
clang++ -pipe -fno-modules -O3 -std=c++17 -DBUDGET=78220 -ftrapv smark780.cpp -o "$tmp/contact"
check_part smark "$tmp/contact"
exit "$status"

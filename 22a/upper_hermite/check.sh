#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$#:${1-}" in
    0:|1:--new) ;;
    *) echo "Usage: sh check.sh [--new]" >&2; exit 2 ;;
esac
python3 -IB - <<'PY'
import sys,hashlib
from pathlib import Path
if sys.version_info<(3,10) or not __debug__:sys.exit('Use Python 3.10+ with assertions enabled')
for line in Path('SHA256SUMS').read_text().splitlines():
    digest,name=line.split('  ',1)
    if hashlib.sha256(Path(name).read_bytes()).hexdigest()!=digest:sys.exit('Mismatch: '+name)
print('Package hashes verified.')
PY
cmp ../upper_dx8/upper.json moments/mini-input/upper.json
cmp ../upper_dx8/upper.json partition/mini-input/upper.json
tmp=$(mktemp -d "${TMPDIR:-/tmp}/check22a.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
tmp=$(cd "$tmp" && pwd)
mkdir "$tmp/small" "$tmp/large"
if [ "$#" -eq 1 ]; then
    (cd ../upper_dx8 && python3 -IBu verify_c22a_v1.py upper.json)
else
    echo "Using saved grid enclosures. V1 and the two grids require --new."
fi
if [ "$#" -eq 1 ]; then
    (cd moments/mini-input && MINI_RESULTS_DIR="$tmp/small" python3 -IBu moments.py 7)
    cmp "$tmp/small/moments.json" moments/results/moments.json
    (cd partition/mini-input && MINI_RESULTS_DIR="$tmp/large" python3 -IBu partition.py 11)
    cmp "$tmp/large/moments.json" partition/results/moments.json
fi
python3 -IB moments/certify.py moments/results/moments.json > "$tmp/m.log"
grep -F 'ceiling 8.56883080201964407' "$tmp/m.log"
python3 -IB partition/certify_parts.py partition/results/moments.json moments/results/moments.json > "$tmp/p.log"
cmp "$tmp/p.log" partition/bound.log
python3 -IB verify_final.py
python3 -IB compare_grids.py

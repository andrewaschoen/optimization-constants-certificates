#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$#:${1-}" in
    0:|1:--summary|1:--sample) ;;
    *) echo "Usage: sh replay.sh [--summary|--sample]" >&2; exit 2 ;;
esac
python3 -IB - <<'PY'
from pathlib import Path
import hashlib
import shutil
import subprocess
import sys
import tempfile

for row in Path("SHA256SUMS").read_text().splitlines():
    digest, name = row.split()
    if hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest:
        sys.exit("Bad manifest entry: " + name)
print("Manifest verified.")
with tempfile.TemporaryDirectory() as tmp:
    for name in ("verify_c22a_v1.py", "upper.json", "remainder_strip_dx8.py"):
        shutil.copyfile(name, Path(tmp) / name)
    with (Path(tmp) / "upper.json").open("ab") as f:
        f.write(b" ")
    r = subprocess.run([sys.executable, "-IB", "remainder_strip_dx8.py", "--summary"],
                       cwd=tmp, capture_output=True, text=True)
    if r.returncode != 1 or r.stderr.strip() != "SHA-256 mismatch: upper.json":
        sys.exit("Negative control failed: " + r.stderr)
    print("Rejected altered upper.json for the expected SHA-256 mismatch.")
PY
if [ "$#" -eq 0 ]; then
    python3 -IBu verify_c22a_v1.py upper.json
fi
python3 -IBu remainder_strip_dx8.py "$@"

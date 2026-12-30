#!/bin/sh
# Replay for C_22a < 8.5688308144112 (exact-rational remainder post-check, dx8 on jy=1023..1017, dx7 on jy=1015..997).
set -eu
cd "$(dirname "$0")"
echo "=== Negative control (corrupted upper.json digest) ==="
python3 -IB - <<'PY'
import subprocess, sys, tempfile, shutil, os
with tempfile.TemporaryDirectory() as d:
    for fn in ("verify_c22a_v1.py", "upper.json", "remainder_strip_dx8.py"):
        shutil.copy2(fn, os.path.join(d, fn))
    p = os.path.join(d, "remainder_strip_dx8.py")
    s = open(p).read()
    old = "de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935"
    assert old in s
    open(p, "w").write(s.replace(old, old[:-1] + "6", 1))
    r = subprocess.run([sys.executable, "-IB", "remainder_strip_dx8.py"], cwd=d, capture_output=True, text=True)
    if r.returncode == 0:
        sys.exit("NEGATIVE CONTROL FAILED TO REJECT")
    print("NEGATIVE CONTROL REJECTED AS EXPECTED (rc=%d)" % r.returncode)
PY
echo "=== Positive replay (dx=8 on strips jy=1023..1017, dx=7 on jy=1015..997) ==="
python3 -u -IB remainder_strip_dx8.py

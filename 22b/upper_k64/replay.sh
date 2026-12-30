#!/bin/sh
set -eu
cd "$(dirname "$0")"
c++ -O3 -std=c++17 verify_cand_k64.cpp -o /tmp/verify_cand_k64_replay
python3 -IB - << 'PY'
import json, subprocess, sys
d = json.load(open("best_k64_387_25.json"))
MAXK = d["MAXK"]
def run_cand(d_in):
    toks = [str(d_in["R_num"]), str(d_in["pitch_num"]), str(d_in["P_N"]), str(d_in["Q_N"])]
    cn = d_in["coeff_nums"]
    for j in (0, 1):
        for f in (0, 1, 2):
            for k in range(0 if f == 0 else 1, MAXK + 1):
                toks.append(str(cn[j][f][k]))
    return subprocess.run(["nice", "-n", "19", "/tmp/verify_cand_k64_replay"], input=" ".join(toks)+"\n", text=True, capture_output=True, timeout=180)
p = run_cand(d)
print(p.stdout.strip())
if p.returncode != 0 or "PASS_VERIFIED" not in p.stdout:
    sys.exit(f"POSITIVE FAILED: rc={p.returncode} err={p.stderr}")
d_neg = json.loads(json.dumps(d))
d_neg["pitch_num"] = int(d_neg["pitch_num"] * 0.9999)
p2 = run_cand(d_neg)
if p2.returncode == 0:
    sys.exit("NEGATIVE CONTROL FAILED TO REJECT")
print(f"NEGATIVE CONTROL REJECTED AS EXPECTED (rc={p2.returncode}: {p2.stderr.strip()})")
PY

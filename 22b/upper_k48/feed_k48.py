import json, subprocess, sys
o = json.load(open(sys.argv[1]))
MAXK = 48
assert o.get("MAXK", 48) == MAXK
toks = [str(o["R_num"]), str(o["pitch_num"]), str(o["P_N"]), str(o["Q_N"])]
for j in (0, 1):
    for f in (0, 1, 2):
        for k in range(0 if f == 0 else 1, MAXK + 1):
            toks.append(str(o["coeff_nums"][j][f][k]))
p = subprocess.run(["./verify_cand_k48"], input=" ".join(toks) + "\n", text=True, capture_output=True)
print(p.stdout + p.stderr)
print("rc=", p.returncode)

#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/alternating64.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++20 verify_cand_k64.cpp -o "$tmp/check"
python3 -IB - "$tmp/check" <<'PY'
import json, subprocess, sys
from pathlib import Path

if not __debug__: raise RuntimeError('assertions required')
a=json.loads(Path('best_k64_387_25.json').read_text())
assert a['MAXK']==64 and (a['P_N'],a['Q_N'])==(387,25)
assert 2*64*400 < 65536 and 2*9**401*2**50 < 10**401
def run(d):
    values=[d[k] for k in ('R_num','pitch_num','P_N','Q_N')]
    values += [d['coeff_nums'][j][f][k] for j in (0,1) for f in (0,1,2)
               for k in range(0 if f==0 else 1,65)]
    return subprocess.run([sys.argv[1]],input=' '.join(map(str,values))+'\n',
                          text=True,capture_output=True,timeout=600)
p=run(a)
print(p.stdout.strip(),flush=True)
if p.returncode or p.stderr or not p.stdout.endswith('PASS_VERIFIED\n'):
    sys.exit('unexpected verifier result '+p.stderr)
assert 'body cost [7838413051543696, 7838413051599324] / 1125899906842624\n' in p.stdout
assert 'boxes 1158584 max dyadic denominator 32768 ' in p.stdout
assert 7838413051599324*10**12 < 6961909317127*2**50
for name,n,d in [('R_num',99,100),('pitch_num',9999,10000)]:
    bad={**a,name:a[name]*n//d}
    r=run(bad)
    if r.returncode!=1 or not r.stderr.strip().endswith('FAIL separation') or 'PASS_VERIFIED' in r.stdout:
        sys.exit('unexpected negative control result '+name+' '+r.stderr)
    print(name,'multiplied by',str(n)+'/'+str(d),'and floored. Rejected for separation.')
print('Verified the strict ceiling 6.961909317127 and both negative controls.')
PY
